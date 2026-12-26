# The Unicorn

Called The Horseman until December 2026. The repository, the file names, the plugin IDs and the presets folder keep the old name, so
sessions and presets still open. Since 0.3.1 DAWs list it as The Unicorn. A DAW that looks a saved plugin up by its name, not its ID, needs it loaded again in sessions saved with "The Horseman".

A VST3 (and standalone) plugin modelling a classic clean-blend overdrive: a frequency-dependent gain stage, germanium diode clipping, and a summing amp that mixes the clipped signal with a clean path, followed by a treble shelf.

## Build

Requires CMake 3.22+ and a C++17 compiler. JUCE 8 is fetched automatically.

```bash
cmake -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build --config Release --parallel
ctest --test-dir build -C Release --output-on-failure
```

The VST3 lands in `build/TheHorseman_artefacts/Release/VST3/`. The GitHub Actions workflow builds for Windows, macOS and Linux and uploads the plugin as an artifact.

## Layout

```
Source/dsp/GoldCircuit.h   JUCE-free circuit model (filters, gain stage, diode solver)
Source/PluginProcessor.*   parameters, presets, mono/stereo handling
Source/PluginEditor.*      the face (its look is in PrintLook.h)
art/                       the panel picture, the scripts that draw it, and the fonts
tests/DspTest.cpp          standalone DSP tests
docs/circuit-notes.md      schematic-to-DSP mapping and assumptions
```

## Parameters

On, Gain, Treble, Level, Input Trim (-12 to +24 dB, default 0) and Output Trim (-12 to +12 dB).

Two extra voicing controls go beyond the original circuit:

- **Clean Fade** (0 to 10): how much the clean path fades as Gain rises. 7 is the circuit as built; lower keeps more clean at high gain.
- **Clip Filter** (600 to 6000 Hz): brightness of the clipped path. Lower is darker, higher is brighter; 1500 Hz is the circuit as built.

**Clipping diodes**: Germanium (the circuit as built, and the default), Schottky, Silicon, Red LED or Zener, picked separately for the top
and the bottom of the wave. *Matched* keeps both sides the same. Two different sides clip unevenly, which adds even harmonics. The output
level is matched to germanium for every choice.

Factory presets are in the menu at the top right of the window. They are starting points and do not change the Input or Output Trim. They set the diodes back to germanium.

Supported layouts: mono in/mono out, stereo in/stereo out (each side processed independently with the same settings), and mono in/stereo out.

## Installer and window size

The GitHub Actions run also builds a Windows installer (`TheHorseman-Setup.exe`, in the `TheHorseman-installer` artifact). It installs the VST3 into `C:\Program Files\Common Files\VST3\Umberfield Audio` and can optionally add the standalone app. The installer is unsigned, so Windows SmartScreen may warn when you run it.

The plugin window is resizable (drag the bottom-right corner) and keeps its proportions.

## Status

The circuit model matches the published component values to within 0.4 dB (small signal), and that is part of the DSP tests. See `docs/circuit-notes.md` for how it was checked and what is still an assumption.

## Installing (Windows, Mac and Linux)

Every push builds all three on GitHub. Open the run under **Actions** and download from its artifacts:

- **TheHorseman-Windows** (from *Build*): run `TheHorseman-Setup.exe`. The VST3 goes to `C:\Program Files\Common Files\VST3\Umberfield Audio`, the app to
  `C:\Program Files\Umberfield Audio`, with a Desktop shortcut if you want one.
  A copy from before the Umberfield Audio folder is removed. The bare VST3 is in the download too.
- **TheHorseman-Mac** (from *Build Mac*): open `TheHorseman-Mac.pkg`, for Intel and Apple Silicon, macOS 11 or later. It installs the VST3, the Audio
  Unit (Logic, GarageBand), and the app in *Applications / Umberfield Audio* with a Desktop shortcut if you want one. It is not signed with an Apple developer account, so the first time macOS
  blocks it: open *System Settings > Privacy & Security* and click *Open Anyway*.
- **TheHorseman-Linux** (from *Build*): unpack `TheHorseman-Linux.tar.gz` and run `./install.sh`. The VST3 goes to `~/.vst3/Umberfield Audio`, the app to
  the applications menu, with a Desktop shortcut if you want one.
  `./install.sh --uninstall` removes it. Built on Ubuntu 24.04 (needs glibc 2.39 or later).

## Bookends

The strip along the bottom puts the two amplifiers of Umberto's hand-built pedal around the whole plugin: a MOSFET booster with a
fixed 5k resistor in front and a Fetzer Valve JFET stage behind, with a volume knob ahead of the JFET. It is off by default and then a plain wire, so songs
saved before it sound the same. **Volume** at 0 dB is as loud as without Bookends; higher is louder and warmer. Switched on, the
two stages add about one sample of delay (0.02 ms), which is not reported to the host. Factory presets leave the strip as it is.
