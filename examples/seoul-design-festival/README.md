# Eight panels at Seoul Design Festival

[한국어](README.ko.md) · [Back to Ensemble](../../README.md) · [Festival photos](https://patternflow.work/inside/seunghun-sdf-seoul) · [Watch the wall](https://www.instagram.com/p/DgTXBUSSGrv/)

At COEX in Seoul, 26–29 November 2026, visitors played eight Patternflow panels arranged in two rows of four. The person giving the demonstration could switch the whole wall to the next group of patterns without leaving the desk.

![The MiniLab 3 beside the laptop running Ensemble, with the hub on the left and the panel wall above](controls.jpg)

The small board at the lower left is the hub. Visitors turned knobs directly on the panels. From the desk, a MiniLab 3 sent MIDI through Ableton Live to the hub over USB. The hub sent the changes to the panels over Wi-Fi.

## Start with two scenes

The [festival Live set](sdf.als) contains the MIDI cues. The hub kept the actual scenes and node program. **The original hub scenes and graph are not included.** Build a pair of your own first. You can practice in **Panels → Map → Demo** without Live.

1. In [Ensemble](https://engmung.github.io/patternflow-ensemble/), set the Demo **Panels** slider to **8** and choose **Arrange … → Grid**. With [real panels](../../docs/hardware.md), choose **USB** instead, identify each unit and drag its tile to match the wall.
2. Under **When a knob turns**, select **Solo**. Choose one tile at a time, select **This panel** and set its pattern and knobs. Try a different pattern on every panel.
3. Open **Scenes → Edit**. Choose an empty slot, give it a name and click **Save** on that row. The example below assumes slots 1 and 2 are free.
4. Pick one tile and choose **All at once** under **Set from the console**. Change **Pattern** to put the same slot on all eight. Save this as the second scene. Click **Done**, then alternate between the two scene buttons.

A single cue can now change the whole wall while visitors keep individual control of their knobs. To keep a different routing program with each scene, enable **Save the nodes too** when saving. To share one routing program across scenes, leave it off.

## Use the festival patterns

| Date | Community deck | Patterns |
| --- | --- | ---: |
| 26 November | [1126.](https://community.patternflow.work/community/d/7cd074ee6daf48c9) | 19 |
| 27 November | [sdf_1127](https://community.patternflow.work/community/d/c8f06759fa064811) | 20 |
| 28 November | [sdf_1128](https://community.patternflow.work/community/d/a68d3039623949e4) | 20 |

For real hardware, copy one deck link into **Create → Patterns** and choose **Add**. Review the order and target panels. **Installing replaces the custom patterns on every selected panel. Back up the originals first.** Scenes refer to slot numbers. After changing a deck, check each scene before opening the installation.

Some firmware builds have less space for large patterns than the festival build. If you see `Still not enough memory after a restart`, leave out the largest pattern and try again. See the [festival memory notes](https://github.com/engmung/patternflow-exhibition-2026/tree/main/ensemble#limits-and-known-problems).

## Recall scenes from Ableton Live

The included [sdf.als](sdf.als) was saved in Live 12.4 Suite with the Core Library and Suite devices. Connect the hub’s **USB** port before opening the set. Check **MIDI To** on both tracks.

| Track | Output | What to try |
| --- | --- | --- |
| **Scene** | Patternflow Ensemble, channel 16 | Launch the first two clips to call scenes 1 and 2. Each of the eight one-bar clips sends one note, 36–43 in order, with Loop off. |
| **2-MIDI** | Patternflow Ensemble, channel 1 | Map a fader to a control in **CC Control**. In **Nodes → Hub graph**, add a **MIDI CC** node, select **Learn** and move the fader. Connect it to **Panel Output → Brightness**, check which panels it targets and turn **Nodes** on. |

With another DAW, send the same [MIDI messages](../../ensemble/PROTOCOL.md#midi-the-hubs-usb-jack). With **Nodes** off, you can set the brightness of all panels using the default mapping. Send **CC 28 on channel 16** directly to the hub. Start at a low value.

## Credits

Photos and Live set by [Seunghun Lee](https://github.com/engmung), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The [wall photo](wall.jpg) comes from the [build map](https://patternflow.work/inside/seunghun-sdf-seoul). The operator photo and Live set are unchanged from the [festival archive](https://github.com/engmung/patternflow-exhibition-2026/tree/main/ensemble). See each community pattern for its author and license.
