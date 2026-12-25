# Circuit notes

Source: a published schematic (not included here), an overdrive built from two TL072 dual op-amps: an input buffer, a gain stage with a ganged gain pot, germanium diode clipping, a summing amp that blends clean and clipped signal, and a treble control. This plugin is an independent model inspired by the circuit and is not affiliated with or endorsed by any pedal maker.

## Signal path

| Stage | Parts | Model (`Source/dsp/GoldCircuit.h`) |
|---|---|---|
| Input buffer (U2:A) | R1 10k, C1 0.1u, R2 1M | unity buffer, HPF ~1.6 Hz |
| Drive input and low clean path | C3 0.1u, R6 10k with C5 68n, RV-GAIN_A 100k, R7 1k5, C16 1u, R19 15k | `InputNetwork` (trapezoidal nodal solve). The gain pot also turns the drive input up, so nothing reaches the diodes at zero |
| Gain stage (U2:B, non-inverting) | RV-GAIN_A, R10 2k, R11 15k in parallel with C7 82n, R12 422k, C8 390p | `gainStageCoeffs()`: H = 1 + Zf/Zg with Zg = R10 + pot + (R11 with C7): 4.6x at minimum, 26x at DC and 100x at 1 kHz at maximum |
| Clipper | C9 1u, R13 1k, D2/D3 1N34A | the diode equation as a table, germanium knee ~0.3 V |
| Mid/high clean path and blend | R5 5k1 with C4 68n, R8 1k5, R9 1k, C6 390n, RV-GAIN_B 100k, R16 47k, R15 22k, C11 2n2, R17 27k, R18 12k, C12 27n | `BlendNetwork` (trapezoidal nodal solve): this clean path fades as gain rises |
| Summing amp (U3:A) | R20 392k, C13 820p | 495 Hz low-pass on everything, clean up to ~10 V |
| Treble (U3:B) | RV2 10k, R21 1k8, C14 3n9, R22 100k, R23 4k7, R24 100k | `trebleCoeffs()`: shelf above ~400 Hz, -8 to +17 dB, +3 dB halfway |
| Output | C15 4u7, R25 560R, RV3 10k LEVEL | HPF + audio taper (knob squared) |

The bypass switching network on the schematic is modelled only as an on/off crossfade.

## How it was checked

- Component values and wiring: the published analyses at electrosmash.com and coda-effects.com, and the SPICE schematic in Jatin Chowdhury's KlonCentaur project (BSD 3-Clause). Values and wiring only; no code was copied.
- `tests/DspTest.cpp` compares the whole model with a separate nodal solution of that schematic (within 0.4 dB).
- Drive level: `inputVolts` (1.5 V for a full-scale sample) was set by matching the peak-to-average ratio of a published NAM capture of a hardware klone (gain 6, treble 6) on the same dry guitar recording. The capture was only measured; nothing from it is in the plugin.

## Diode choices

Not in the circuit, apart from the germanium pair. Each side of the clipper can hold a different diode (`diodeModel()`), solved with R13 as I = Is (exp (V / slope) - 1). Values are typical ones, not measured parts:

| Choice | Is | slope | Driven hard, clips near |
|---|---|---|---|
| Germanium (1N34A) | 200 nA | 33.6 mV | 0.33 V |
| Schottky (BAT41 type) | 160 nA | 28.4 mV | 0.29 V |
| Silicon (1N4148) | 2.52 nA | 45.3 mV | 0.65 V |
| Red LED | 1.4e-20 A | 43.9 mV | 1.75 V |
| Zener (two 3.3 V back to back) | 1 uA | 470 mV | 3.3 V |

- An uneven pair leaves DC, so it gets a 3.4 Hz high-pass for C10. An even pair makes none and skips it.
- `diodeMakeup()` matches the level to germanium. Its table is the K-weighted level difference on three dry Telecaster recordings at eight gain settings.
- Germanium on both sides gives the same samples as version 0.2.0, bit for bit.

## Before December 24, 2026

The first version read R11 and C7 as a second leg to ground instead of in series with the gain pot, had no drive input control, and gave the treble a 2 kHz corner. The gain stage ran at about 29 dB in the mids even at zero gain, so every setting was heavily clipped and then low-passed: the plugin only got darker.

## Still assumptions

1. **Diodes.** Germanium parameters (Is = 200 nA, n = 1.3) are typical values, not measured from a 1N34A.
2. **Clean Fade and Clip Filter** are extra controls, not in the circuit. They are neutral at 7 and 1500 Hz.
3. **Output level** is scaled for DAW use, not matched to the original's output voltage.
