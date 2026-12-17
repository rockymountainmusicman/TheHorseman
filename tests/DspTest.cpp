// JUCE-free sanity checks for the Gold Drive circuit model.
#include "GoldCircuit.h"
#include <cstdio>
#include <vector>

static int failures = 0;
#define CHECK(cond, msg) do { if (!(cond)) { std::printf ("FAIL: %s\n", msg); ++failures; } } while (0)

static double tone (const std::vector<double>& x, double f, double fs)
{
    double re = 0, im = 0;
    for (size_t n = 0; n < x.size(); ++n)
    {
        const double w = 2.0 * gold::pi * f * (double) n / fs;
        re += x[n] * std::cos (w);
        im -= x[n] * std::sin (w);
    }
    return std::sqrt (re * re + im * im) * 2.0 / (double) x.size();
}

static std::vector<double> run (gold::ChannelParams p, double f, double amp, double fs)
{
    gold::GoldChannel ch;
    ch.setTarget (p);
    ch.prepare (fs);
    const int n = (int) fs;
    std::vector<double> out;
    for (int i = 0; i < n; ++i)
    {
        if (i % 64 == 0) ch.updateCoefficients();
        const double y = ch.process (amp * std::sin (2 * gold::pi * f * i / fs));
        if (i >= n / 2) out.push_back (y);
    }
    return out;
}

static double peakOf (const std::vector<double>& v)
{
    double p = 0; for (double x : v) p = std::max (p, std::abs (x)); return p;
}

int main()
{
    const double fs = 192000.0;

    // 1. Gain stage: modest gain at minimum (DC 1 + 422/102 = 5x, more in the mids); max gain is much larger
    {
        const auto lo = gold::gainStageCoeffs (0.0, fs);
        const auto hi = gold::gainStageCoeffs (1.0, fs);
        const double gLo = gold::biquadMagnitude (lo, 50.0, fs);
        const double gHi = gold::biquadMagnitude (hi, 400.0, fs);
        std::printf ("gain stage: min=%.2f (50 Hz)  max=%.1f (400 Hz)\n", gLo, gHi);
        CHECK (gLo > 3.0 && gLo < 20.0, "min gain between 3x and 20x (DC ~5x plus mid-band lift)");
        CHECK (gHi > 50.0, "max gain above 50x (34 dB)");
        CHECK (gold::biquadMagnitude (hi, 10000.0, fs) < gHi / 5.0, "gain stage rolls off at high frequencies");
    }

    // 2. Germanium clipper: soft knee ~0.3 V, bounded, monotonic
    {
        gold::DiodeClipper d;
        double prev = -10; bool mono = true; double peak = 0;
        for (double v = -5; v <= 5; v += 0.01)
        {
            const double y = d.process (v);
            if (y < prev - 1e-6) mono = false;
            prev = y; peak = std::max (peak, std::abs (y));
        }
        CHECK (mono, "clipper monotonic");
        CHECK (peak < 0.6, "clipper bounded below 0.6 V");
        d.reset();
        const double y = d.process (1.0);
        std::printf ("clipper(1 V) = %.3f\n", y);
        CHECK (y > 0.15 && y < 0.45, "germanium forward drop 0.15..0.45 V");
    }

    // 3. Treble shelf: flat at noon, +-14 dB at the extremes
    {
        const auto flat = gold::trebleCoeffs (0.5, fs);
        const auto up   = gold::trebleCoeffs (1.0, fs);
        const auto down = gold::trebleCoeffs (0.0, fs);
        CHECK (std::abs (gold::biquadMagnitude (flat, 5000, fs) - 1.0) < 0.01, "treble flat at noon");
        CHECK (gold::biquadMagnitude (up, 10000, fs) > 3.0, "treble boost > 3x at 10 kHz");
        CHECK (gold::biquadMagnitude (down, 10000, fs) < 0.33, "treble cut < 0.33x at 10 kHz");
        CHECK (std::abs (gold::biquadMagnitude (up, 20, fs) - 1.0) < 0.03, "treble unity at low frequencies");
    }

    // 4. Whole channel
    {
        gold::ChannelParams p;
        p.volume = 1.0;

        // more gain -> more harmonic content (3rd harmonic relative to fundamental)
        p.gain = 0.1; const auto a = run (p, 192.0, 0.1, fs);
        p.gain = 0.9; const auto b = run (p, 192.0, 0.1, fs);
        const double ra = tone (a, 576.0, fs) / tone (a, 192.0, fs);
        const double rb = tone (b, 576.0, fs) / tone (b, 192.0, fs);
        std::printf ("3rd/1st  gain0.1=%.3f  gain0.9=%.3f   peaks %.3f %.3f\n", ra, rb, peakOf (a), peakOf (b));
        CHECK (rb > ra, "more gain -> more distortion");
        CHECK (peakOf (a) > 0.02 && peakOf (b) > 0.02, "audible output level");

        // silence in -> silence out, finite and bounded with a hot input
        p.gain = 1.0;
        CHECK (peakOf (run (p, 192.0, 0.0, fs)) < 1e-6, "silence stays silent");
        const auto h = run (p, 192.0, 1.0, fs);
        bool finite = true; for (double v : h) finite = finite && std::isfinite (v);
        std::printf ("hot input peak = %.3f\n", peakOf (h));
        CHECK (finite && peakOf (h) < 3.0, "bounded with hot input");

        // volume scales output
        p.gain = 0.5; p.volume = 0.5; const auto q = run (p, 192.0, 0.2, fs);
        p.volume = 1.0;               const auto r = run (p, 192.0, 0.2, fs);
        CHECK (peakOf (r) > 2.5 * peakOf (q), "volume taper: full is >2.5x half");

        // bypass passes input at unity
        p.active = false;
        const auto byp = run (p, 192.0, 0.3, fs);
        CHECK (std::abs (tone (byp, 192.0, fs) - 0.3) < 0.01, "bypass passes input at unity");
    }

    std::printf (failures ? "%d FAILURES\n" : "All DSP tests passed\n", failures);
    return failures ? 1 : 0;
}
