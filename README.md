# Patternflow Ensemble

[한국어](README.ko.md) · **[Open Ensemble](https://engmung.github.io/patternflow-ensemble/)** · [Play Christmas Eve](https://engmung.github.io/patternflow-ensemble/#christmas) · [Connect your panels](docs/hardware.md) · [Offline ZIP](https://github.com/engmung/patternflow-ensemble/releases/latest/download/Ensemble-Portable.zip)

**Patternflow Ensemble connects several [Patternflow](https://github.com/engmung/Patternflow) LED panels to one hub.** Turn a knob on one panel and decide which others follow. They can respond together, pass the change across the room in a wave, or stay independent. Save a combination of patterns and knob positions as a scene and bring it back with one button or a MIDI note.

## Eight panels at Seoul Design Festival

[<img src="examples/seoul-design-festival/wall.jpg" width="52%" alt="Eight Patternflow panels showing different patterns in two rows of four at COEX">](https://patternflow.work/inside/seunghun-sdf-seoul) [<img src="examples/seoul-design-festival/controls.jpg" width="46%" alt="The operator’s view with the hub, Ensemble on a laptop, a MiniLab 3 and the panels on the wall">](examples/seoul-design-festival/)

Ensemble started with this wall at COEX in November 2026. Visitors could walk up and turn the knobs on any panel. When it was time to show another group of patterns, a single press on a MiniLab 3 recalled a scene across all eight through Ableton Live. A fader brought up the brightness for photos and brought it back down to save battery power.

[Watch the wall in action](https://www.instagram.com/p/DgTXBUSSGrv/) · [Festival photos](https://patternflow.work/inside/seunghun-sdf-seoul) · [Setup, Live set and pattern decks](examples/seoul-design-festival/) · [Try eight virtual panels](#try-eight-panels-in-your-browser)

## Christmas Eve on the big screen

[<img src="docs/images/christmas-eve-seoul.jpg" width="30%" alt="A hand turning a knob on a Patternflow panel with the same Christmas tree on the LED wall behind it">](https://www.instagram.com/p/Dg68BQmyeos/) [<img src="app/public/art/winter.webp" width="67%" alt="Open Christmas Eve in Ensemble to play the tree and its music">](https://engmung.github.io/patternflow-ensemble/#christmas)

At the [Seoul Design Startup Center networking party](https://patternflow.work/inside/seunghun-sdsc-seoul), the four knobs on one Patternflow controlled both the tree on the LED wall and the music in the room. A laptop ran both in Ensemble.

**[Play Christmas Eve in your browser](https://engmung.github.io/patternflow-ensemble/#christmas)** · [Watch the party video](https://www.instagram.com/p/Dg68BQmyeos/) · [Set up a panel and second screen](https://engmung.github.io/patternflow-ensemble/show-guide.html#en)

You can try it with just a mouse. Leave **Demo** and **Local only** selected, lower the volume and click **Play** in the bottom bar.

- Drag **K4 · Spark** up to make the lights twinkle and bring in sleigh bells.
- Raise **K2 · Bloom** to open the branches into a spiral and let the piano notes ring out.
- Press **2** to crossfade into Saturn Eclipse, **1** to return to the tree or **X** to stop.

<details>
<summary>Explore all four sets, connect a second screen or make a remix</summary>

| Preview | Key | Set | Try this |
| --- | :---: | --- | --- |
| [<img src="app/public/art/winter.webp" width="152" alt="Christmas tree">](https://engmung.github.io/patternflow-ensemble/#christmas) | **1** | [Christmas Eve](https://engmung.github.io/patternflow-ensemble/#christmas) | Double-click a knob to reset it as the music plays. |
| [<img src="app/public/art/saturn.webp" width="152" alt="Saturn and its rings">](https://engmung.github.io/patternflow-ensemble/#saturn) | **2** | [Saturn Eclipse](https://engmung.github.io/patternflow-ensemble/#saturn) | Turn **K1** to tilt the rings and bring the strings forward. |
| [<img src="app/public/art/neon.webp" width="152" alt="Neon city at night">](https://engmung.github.io/patternflow-ensemble/#neon) | **3** | [Neon Shift](https://engmung.github.io/patternflow-ensemble/#neon) | Raise **K3** to add traffic and layer in drums. |
| [<img src="app/public/art/origin.webp" width="152" alt="Repeating grid pattern">](https://engmung.github.io/patternflow-ensemble/#origin) | **0** | [Origin](https://engmung.github.io/patternflow-ensemble/#origin) | Fade to silence. Turn **K2** all the way down to freeze the pattern. |

Extend the desktop, click **Perform → Screen ↗**, move the new window to the audience display and press **F** there. To use a physical panel, select it in place of **Local only**. Set **K4 → Fourth knob** on the map to control Spark, or **Steps patterns** to cycle through patterns.

To switch the panel’s artwork with the music, use **Perform → Panel sync → Read patterns** and check the assignments before choosing **Link panel**. The optional [panel ZIP](https://engmung.github.io/patternflow-ensemble/Ensemble-Panel-Trio.zip) has three patterns for a 64 × 128 panel with knobs on the right. Origin is built in. **Installing replaces custom patterns on the selected panels. Back them up first.**

Choose **Remix** in Perform, edit in **Create**, then use **Share → Export .pfensemble**. Open the file on another computer with **Home → Open file**. **Save** keeps checkpoints in the current browser.

</details>

## Try eight panels in your browser

No hardware or music software needed. The map shows each panel’s pattern number and four bars for its knobs. Watch the **top bar** for K1.

1. [Open Ensemble](https://engmung.github.io/patternflow-ensemble/) in desktop Chrome or Edge. Choose **Panels → Map** and select **Demo**.
2. In the **Demo** section, move **Panels** from 10 to **8**. Above the map, select **2D → Arrange … → Grid** for two rows of four.
3. Under **When a knob turns**, choose **Ripple**. Leave **Only along wires** off.
4. Click panel **1**. Under **Set from the console**, switch from **This panel** to **By the rules**, then drag **K1** all the way up. The nearest panels follow first. Select panel **8** and drag K1 back down to send the wave the other way.

Try **Sync** to move all eight bars together, then **Solo** to change just the panel you touch. Under **Knob by knob · Speed · Glide**, you can give each knob and the pattern selector a different rule. On a narrow screen, expand the rules below the map.

**Want two separate rows?** Turn on **Wire**, drag between neighbors along each row, then turn **Wire** off. Set **Only along wires → On** and try **Sync** again. Each row now responds on its own.

## Build your own installation

Each panel runs its own patterns and needs power. One **ESP32-S3-DevKitC-1** acts as the hub for the whole group. It talks to the panels over Wi-Fi and connects to the computer over USB. The hub runs the panel rules even when the browser is closed.

| What you want to do | Where to start |
| --- | --- |
| Connect the first pair | [Install the hub and panel firmware](docs/hardware.md), then open **Panels → USB**. Pair each panel and match its position on the map to the room. |
| Give every panel a different pattern | Select one panel at a time and use **This panel → Pattern**. Choose **Scenes → Edit → Save** in an empty slot. The hub keeps up to eight scenes. |
| Change patterns together | Set the pattern rule to **Sync**. Panels follow slot numbers, so use the same deck in the same order if they should show the same artwork. |
| Use a music controller | In **Nodes → Hub graph**, route MIDI to the panels. Use **MIDI monitor** to inspect messages. **Nodes → Connections** maps controls to a project playing on this computer. |

The hub sends panel 1’s K1 on MIDI channel 1, CC 24. To set that knob from a DAW with **Nodes** off, send CC 20 on channel 1. With **Nodes** on, the hub follows your graph for incoming CC messages. Either way, Note On messages 36–43 on channel 16 recall scenes 1–8. See the [MIDI reference](ensemble/PROTOCOL.md#midi-the-hubs-usb-jack).

[Show guide](https://engmung.github.io/patternflow-ensemble/show-guide.html#en) · [Device firmware and protocol](ensemble/) · [App development](app/README.md) · [License and credits](LICENSE.md)

For offline use, extract the entire [portable ZIP](https://github.com/engmung/patternflow-ensemble/releases/latest/download/Ensemble-Portable.zip) and open `Ensemble/Open Ensemble.html`. Keep the folder together.

By [Seunghun Lee (@engmung)](https://github.com/engmung) and the Ensemble contributors. Code is MIT. Documentation and original media, including the festival photos, are CC BY-SA 4.0 unless otherwise noted.
