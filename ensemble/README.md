# Ensemble devices

One hub coordinates a group of panels over Wi-Fi. Each panel runs its own patterns. The hub handles knob changes, pattern selection, wires, saved scenes and USB MIDI. Use **Panels → Map** in the [browser app](https://engmung.github.io/patternflow-ensemble/) to set the rules and check which panels follow a turn.

[Connect the hardware](../docs/hardware.md) · [Eight-panel festival setup](../examples/seoul-design-festival/) · [Try the virtual panels](../README.md#try-eight-panels-in-your-browser)

| Directory | Purpose |
| --- | --- |
| [hub](hub/) | PlatformIO project for the ESP32-S3 hub |
| [panel](panel/) | Installer and feature bundle for a separate Patternflow firmware checkout |
| [core](core/) | Shared panel, conductor, simulator and MIDI code |
| [console](console/) | Embedded console served over the hub’s Wi-Fi |
| [screen](screen/) | Standalone JavaScript pattern display for MIDI |
| [tools](tools/) | Utilities for panels, the console and the simulator |
| [tests](tests/) | Device protocol and graph checks using simulated devices |

## This computer as a screen

To send an Ensemble set to a projector, select **Perform → Screen**. For a screen that follows the hub’s pattern changes, open **Screen options** and link the screen in **Panel sync**. The [show guide](https://engmung.github.io/patternflow-ensemble/show-guide.html#en) explains both paths.

## MIDI

Use **Nodes → MIDI monitor** to inspect messages. A panel sends knob changes on CC 24–27 on its own channel. The direction matters when sending messages back. See the [MIDI table](PROTOCOL.md#midi-the-hubs-usb-jack) for absolute and relative messages. **Nodes → Hub graph** routes messages between devices and **Nodes → Connections** maps controls to the active project.

## Checks

From the repository root, run `python ensemble/tests/run_tests.py` with Python 3, Node and a C++17 compiler. This runs on a computer with no hub attached. Test your own USB ports, panel firmware and audio output before a performance.
