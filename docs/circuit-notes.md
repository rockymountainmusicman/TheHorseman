# Circuit notes

Source: a published schematic (not included here), an overdrive built from two TL072 dual op-amps: an input buffer, a gain stage with a ganged gain pot, germanium diode clipping, a summing amp that blends clean and clipped signal, and a treble control. This plugin is an independent model inspired by the circuit and is not affiliated with or endorsed by any pedal maker.

## Signal path

| Stage | Parts | Model (`Source/dsp/GoldCircuit.h`) |
|---|---|---|
| Input buffer (U2:A) | R1 10k, C1 0.1u, R2 1M | unity buffer, HPF ~1.6 Hz |
| Gain stage (U2:B, non-inverting) | RV-GAIN_A 100k, R10 2k, R11 15k, C7 82n, R12 422k, C8 390p | `gainStageCoeffs()`: H = 1 + Zf/Zg biquad; about 5x at DC and 13x to 30x in the mids at minimum, over 100x at maximum, rolling off above ~1 kHz |
| Clipper | C9 1u, R13 1k, D2/D3 1N34A | `DiodeClipper`: Newton solve, germanium knee ~0.3 V |
| Clipped path to sum | R16 47k, C11 2n2, summing feedback R20 392k | LPF ~1.5 kHz, gain R20/R16 = 8.3x |
| Clean path | R8 1k5, C6 390n, RV-GAIN_B 1k | HPF 60 Hz, level fades as gain rises |
| Summing amp (U3:A) | R20 392k, C13 820p | adds the two paths with a soft rail limit |
| Treble (U3:B) | RV2 10k, R21 1k8, C14 3n9, R23 4k7, R24 100k | first-order shelf, +-14 dB above ~2 kHz |
| Output | C15 4u7, R25 560R, RV3 10k LEVEL | HPF + audio taper (knob squared) |

The bypass switching network on the schematic is modelled only as an on/off crossfade.

## Assumptions to verify

This model was derived from reading a schematic image. Please check these against the original:

1. **Clean path level.** The **Clean Fade** knob exposes this. I assumed the clean path gets quieter as GAIN rises (`8 x (1 - 0.7 x gain)`). The actual wiring of RV-GAIN_B decides this, and it may be the other way round.
2. **Clipped path filter.** The **Clip Filter** knob exposes this. I used a single 1.5 kHz low-pass on the clipped path. The real circuit shapes this through R16, C11, R15 and the summing feedback network (R20 with C13), which I have not solved in full.
3. **Treble shelf.** Modelled as a symmetric +-14 dB shelf with a 2 kHz corner, not the exact RV2 network.
4. **Diodes.** Germanium parameters (Is = 200 nA, n = 1.3) are typical values, not measured from a 1N34A.
5. **Gain pot direction.** The gain pot is treated as reverse-wired (knob up means less resistance in the ground leg), which is what produces maximum gain at the top.
6. **Output level** is scaled for DAW use, not matched to the original's output voltage.

The best next step is to compare against an ngspice simulation of the netlist.
