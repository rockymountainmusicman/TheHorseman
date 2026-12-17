# The Horseman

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
Source/PluginProcessor.*   parameters, 4x oversampling, mono/stereo handling
Source/PluginEditor.*      simple GUI
tests/DspTest.cpp          standalone DSP tests
docs/circuit-notes.md      schematic-to-DSP mapping and assumptions
```

## Parameters

On, Gain, Treble, Level, Input Trim (-12 to +24 dB, default 0) and Output Trim (-12 to +12 dB).

Two extra voicing controls let you dial in the parts of the circuit that were hard to read from the schematic:

- **Clean Fade** (0 to 10): how much the clean path fades as Gain rises. 0 keeps the clean level constant; the default is 7.
- **Clip Filter** (600 to 6000 Hz): low-pass on the clipped path. Lower is darker, higher is brighter; the default is 1500 Hz.

Factory presets are in the menu at the top right of the window. They are starting points and do not change the Input or Output Trim.

Supported layouts: mono in/mono out, stereo in/stereo out (each side processed independently with the same settings), and mono in/stereo out.

## Installer and window size

The GitHub Actions run also builds a Windows installer (`TheHorseman-Setup.exe`, in the `TheHorseman-installer` artifact). It installs the VST3 into `C:\Program Files\Common Files\VST3` and can optionally add the standalone app. The installer is unsigned, so Windows SmartScreen may warn when you run it.

The plugin window is resizable (drag the bottom-right corner) and keeps its proportions.

## Status

First draft. The DSP tests pass, but the plugin target has not been compiled in this environment, and the sound has not been compared with the hardware. See `docs/circuit-notes.md` for the assumptions to check.
