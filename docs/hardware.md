# Connect Patternflow panels to one hub

[한국어](hardware.ko.md) · [Back to Ensemble](../README.md) · [Seoul Design Festival setup](../examples/seoul-design-festival/)

Start with one panel, then add a second to check the link. Each needs power and Ensemble-compatible firmware. One ESP32-S3 hub serves the whole group. Connect the computer to the hub by USB and leave the computer on its usual Wi-Fi. The panels join the hub’s Wi-Fi.

**Already paired?** [Test the controls](#test-the-controls) or [use one panel with a screen](#optional-screen-and-sound). You can practice with [eight virtual panels](../README.md#try-eight-panels-in-your-browser) before flashing a board.

## Prepare the hub

For a first build, use an ESP32-S3-DevKitC-1, a USB data cable, desktop Chrome or Edge, Git, Python 3, [PlatformIO](https://platformio.org/) and Bash (Git Bash on Windows). Start each command block at the root of this repository.

1. Connect the hub's **COM** jack for the first flash. In [ensemble/hub](../ensemble/hub/), copy `hub_secrets.example.h` to `hub_secrets.h`. Set a private hotspot name and password in the copy. Keep it out of version control.
2. Replace `COMx` with the board's serial port.

   ```bash
   cd ensemble/hub
   python -m platformio run -e hub
   python -m platformio run -e hub -t upload --upload-port COMx
   ```

3. Move the cable to the hub's **USB** jack for Ensemble, MIDI and future uploads. Allow about 12 seconds for the hotspot to start.

## Build the panel firmware

Skip the build if your panel already runs compatible Ensemble firmware. For a stock panel, keep a copy of its original firmware and custom pattern files before updating. Neither the laptop ZIP nor the panel pattern ZIP installs firmware.

Use a fresh [Patternflow](https://github.com/engmung/Patternflow) checkout. The [installer](../ensemble/panel/install.py) adds the Ensemble feature and bundle and changes two show-player settings in that checkout.

```bash
git clone https://github.com/engmung/Patternflow.git ../patternflow-panel
python ensemble/panel/install.py ../patternflow-panel
cd ../patternflow-panel
PF_BUILD_DIR="$HOME/pf-build" ./firmware/bundles/build.sh ensemble
```

If the installer reports a version mismatch, stop and check the checkout. Use only the panel image at `$HOME/pf-build/firmware/firmware.bin` in the next step.

## Pair the panel

Pair panels before opening the installation. Pairing briefly interrupts the hub's Wi-Fi. Keep the hub and panels powered during updates.

1. Close other consoles or serial monitors using the hub. In [Ensemble](https://engmung.github.io/patternflow-ensemble/), choose **Panels → USB → Patternflow Ensemble**. **Demo** shows simulated devices.
2. Open **Settings → Device setup**. Check **Firmware** before adding a panel. The browser can remember an image and send it automatically when versions differ. For a stock panel, select **Choose firmware.bin** and verify the panel build above.
3. Power on the panel and follow the matching path.

   | Panel state | Action |
   | --- | --- |
   | Broadcasting a `patternflow-…` hotspot | Wait about 30 seconds, click **Look for new panels**, check only your panel and choose **Bring 1 panel in**. |
   | Already on another Wi-Fi network | Join that network on the laptop. Under **Panels on this computer's Wi-Fi**, add the panel's name or address, select it and choose **Send 1 panel to the hub**. |

4. Wait for the panel to appear online in **Panels**. Under **Settings → Device setup → Panel settings**, use **Identify** to verify the target before changing sensitivity.

If the panel refuses an update, hold K2 on the panel to open **NETWORK**, turn K4 to **UPDATE**, then retry.

## Test the controls

1. Turn a knob on the first panel. In **Panels → Map**, check that the corresponding bar moves on the correct tile. Repeat [pairing](#pair-the-panel) for each additional panel. Use **Identify** to match the tiles to the physical panels before arranging them.
2. With two or more linked panels online, set **Only along wires → Off**. Under **When a knob turns**, choose **Solo**. Turn K1 on the first panel and check that only its top bar moves. Switch to **Sync** and turn again. All linked panels should follow. If you use the on-screen slider, select **By the rules** first.
3. Choose **Ripple** and turn K1 at one end of the installation. Check that nearby tiles respond first. Move the tiles to change the delay or adjust **Speed** under **Knob by knob · Speed · Glide**. If K4 changes patterns and you want a fourth control instead, choose **K4 → Fourth knob**.
4. Use **This panel** to set different patterns and knob values on each unit. Under **Scenes → Edit**, save to an empty row. Click **Done**, change a value and recall the scene. See the [festival example](../examples/seoul-design-festival/) for a second scene and MIDI control.

**For eight panels**, keep the computer on USB and phones off the hub hotspot. Budget eight Wi-Fi clients on the hotspot, including any computers and phones. For larger groups, configure the hub and panels on the same dedicated 2.4 GHz router using the [router settings](../ensemble/hub/hub_secrets.example.h). Verify every unit on site.

The hub remembers panel identities, positions, rules, wires and stored scenes. After a restart it reads live values from the panels. Recall your opening scene explicitly. Keep the hub powered when closing the console. A connected computer is needed for the browser’s sound and screen projects.

## Optional screen and sound

1. Open **Home → Origin** for a silent start. In **Perform**, select **Internal**, then **Start show** or **Connect show** if already playing. Allow the screen window.
2. Look for **Panel #1 → Screen #2**. Numbers vary. If you see **Local only**, click it and choose your physical panel. Turn a knob to check that the picture responds.
3. In **Panels → Map → K4**, select **Fourth knob**. Return to **Perform**, lower the volume and press **1** for Christmas Eve. Turn K4 to hear the bells and light up the tree. Press **X** to stop.

**Optional LED pattern switching.** Open **Perform → Panel sync → Pattern targets**, select the panel and choose **Read patterns**. If all four assignments match, choose **Link panel**. Knob control works without installing patterns. **Installing a set from Ensemble replaces the panel's custom patterns.** Back up the originals first and follow the [show guide](https://engmung.github.io/patternflow-ensemble/show-guide.html#en) for installation and switching.
