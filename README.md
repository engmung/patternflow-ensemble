# Patternflow Ensemble

**[Open Ensemble](https://engmung.github.io/patternflow-ensemble/)** · [한국어](README.ko.md) · [Show guide](https://engmung.github.io/patternflow-ensemble/show-guide.html#en) · [Hardware setup](docs/hardware.md) · [Offline ZIP](https://github.com/engmung/patternflow-ensemble/releases/latest/download/Ensemble-Portable.zip)

Ensemble connects [Patternflow](https://github.com/engmung/Patternflow) LED panels, routes MIDI and lets you play visuals and music together in a browser. Try the four sets below with just a laptop.

## Play your first set

1. Open [Christmas Eve](https://engmung.github.io/patternflow-ensemble/#christmas) in desktop Chrome or Edge. Leave **Demo** and **Local only** selected.
2. Turn the volume down and click **Play**. Drag **K4 · Spark** up. The lights on the tree sparkle and sleigh bells join the music. Double-click the knob to reset it.
3. Press **2** to crossfade into Saturn Eclipse. Try the other number keys while the music plays. Press **X** to stop.

| Preview | Key | Set | Try this |
| --- | :---: | --- | --- |
| [<img src="app/public/art/winter.webp" width="152" alt="Christmas tree">](https://engmung.github.io/patternflow-ensemble/#christmas) | **1** | [Christmas Eve](https://engmung.github.io/patternflow-ensemble/#christmas) | Raise **K2** to open the branches into a spiral and let the piano notes ring out. |
| [<img src="app/public/art/saturn.webp" width="152" alt="Saturn and its rings">](https://engmung.github.io/patternflow-ensemble/#saturn) | **2** | [Saturn Eclipse](https://engmung.github.io/patternflow-ensemble/#saturn) | Turn **K1** to tilt the rings and bring the strings forward. |
| [<img src="app/public/art/neon.webp" width="152" alt="Neon city at night">](https://engmung.github.io/patternflow-ensemble/#neon) | **3** | [Neon Shift](https://engmung.github.io/patternflow-ensemble/#neon) | Raise **K3** to add traffic and layer in drums. |
| [<img src="app/public/art/origin.webp" width="152" alt="Repeating grid pattern">](https://engmung.github.io/patternflow-ensemble/#origin) | **0** | [Origin](https://engmung.github.io/patternflow-ensemble/#origin) | Fade to silence. Turn **K2** all the way down to freeze the pattern. |

## Put the visuals on a second screen

Extend your desktop to a TV or projector. In **Perform**, click **Screen ↗** and allow the pop-up. Move the new window to the display and press **F** there. Keep the controls on the laptop.

[See how one panel controlled the big screen and music at the Seoul Design Startup Center networking party.](https://patternflow.work/inside/seunghun-sdsc-seoul)

**Offline** · Extract the entire [portable ZIP](https://github.com/engmung/patternflow-ensemble/releases/latest/download/Ensemble-Portable.zip) and open `Ensemble/Open Ensemble.html`. All four sets are included. Keep the folder together.

## Connect panels and MIDI

The [hardware guide](docs/hardware.md) walks you through installing Ensemble firmware on a Patternflow panel and a spare ESP32-S3-DevKitC-1 board. This board is the Ensemble hub. It connects to your computer over USB and to the panels over Wi-Fi.

- **Panels → USB** connects the hub. Turn a knob to check that Perform follows. If the bottom bar says **Local only**, click it and select your panel.
- **Panels → Map** lets you arrange panels and link them. Set **K4 → Fourth knob** to control Spark from the panel, or **Steps patterns** to cycle through patterns instead.
- **Nodes → Hub graph** routes MIDI between devices. **Nodes → Connections** maps knobs and MIDI to the current project.

To switch patterns with the sets, open **Perform → Panel sync**, select a panel and choose **Read patterns**. Check the assignments, then click **Link panel**.

The optional [panel ZIP](https://engmung.github.io/patternflow-ensemble/Ensemble-Panel-Trio.zip) contains three patterns for a 64 × 128 panel with knobs on the right. Origin is built in. **Back up your custom patterns before installing. Installation replaces them on the selected panels.**

## Make a copy and share it

Choose **Remix** in Perform and edit the visuals or music in **Create**. **Save** keeps a checkpoint in this browser. Use **Share → Export .pfensemble** to send your version to someone else. They can open it from **Home → Open file**.

[Developer guide](app/README.md) · [License and credits](LICENSE.md)

By [Seunghun Lee (@engmung)](https://github.com/engmung) and the Ensemble contributors. Code is MIT. Original media and documentation are CC BY-SA 4.0 unless otherwise noted. Keep the credits with your remix.
