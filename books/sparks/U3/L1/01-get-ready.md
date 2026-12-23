# Get Ready

:::{todo}
I'd like to rename this something like "Setting Up Your micro:bit." I'd also like to consider breaking this into multiple pages: "Using the Display Block" and "Saving Your Project" seem like they could each stand alone, if not also "Adding Blocks," which I'd like to rename "Adding a Library" and cover some of the library standard there. --MF, 3/16/22

**2-AP-16: Incorporate existing code, media, and libraries into original programs, and give attribution.** Building on the work of others enables students to produce more interesting and powerful creations. Students should use portions of code, algorithms, and/or digital media in their own programs and websites. At this level, they may also import libraries and connect to web application program interfaces (APIs). For example, when creating a side-scrolling game, students may incorporate portions of code that create a realistic jump movement from another person's game, and they may also import Creative Commons-licensed images to use in the background. Students should give attribution to the original creators to acknowledge their contributions.

MARY TODO: go through U3 workshop notes and add any suggestions about trouble-shooting that we ran into in the PD. --MF, 3/16/22
:::

:::{learn}
In this activity, you'll set up your micro:bit and write your first program in MicroBlocks.
:::

## Collect Materials

:::{for-you-to-do}
1. ```{image} ../../../../sparks/img/U3/L1/microbit.jpeg
   :alt: "micro:bit hardware board"
   :class: imageRight noshadow
   :height: 140px
   ```

   <img src="../../../../img/icons/gather-materials.png" alt="Gather Materials" class="noshadow">

   - micro:bit
   - USB cable
   - Battery pack (optional)
:::

## Set Up Your micro:bit with MicroBlocks

For this unit, you'll use a program called MicroBlocks, a Snap!-like programming language designed to control tools like micro:bit.

```{image} ../../../../sparks/img/U3/L1/MicroBlocks.png
:alt: "MicroBlocks logo"
:class: indent noshadow
:width: 250px
```

::::{for-you-to-do}
2. Open [MicroBlocks](https://microblocks.fun/run/microblocks.html) in a Chrome browser.

   :::{endnote}
   <strong>Why Chrome?</strong>

   Chrome supports connecting a micro:bit to your web browser.
   :::

3. Connect your micro:bit board to your computer with a USB cable. (You don't need the battery pack shown in the first video below to be attached yet, but you may need a USB to USB-C adapter to connect to your computer.)

   ```{image} ../../../../sparks/img/U3/L1/connect-microbit.gif
   :alt: "animation of two expressions on micro:bit"
   :class: indent
   :height: 250px
   ```

   ```{image} ../../../../sparks/img/U3/L1/connect-computer.gif
   :alt: "animation of two expressions on micro:bit"
   :height: 250px
   ```

4. Make [MicroBlocks](https://microblocks.fun/run/microblocks.html) connect with USB. Click the "Connect" plug icon in the upper left corner of the MicroBlocks window, choose "connect (USB)," select the board from the dialog box, and click "Connect." (You may get a message about connecting to a port; select the paired port and connect.)

   ```{image} ../../../../sparks/img/U3/L1/connect-icon.jpg
   :alt: "Connect menu with 'Connect(USB)'' selected"
   :class: indent
   :height: 98px
   ```

   ```{image} ../../../../sparks/img/U3/L1/browser-connect-dialog.png
   :alt: "dialog box to connect micro:bit"
   :class: indent
   :width: 300px
   ```

5. A green circle should appear behind the plug icon showing that the micro:bit is connected. If not, try updating the firmware on the board in the MicroBlocks settings menu and then save (or drag) the HEX file onto the micro:bit. Or ask your teacher for help.

   ```{image} ../../../../sparks/img/U3/L1/connected-new.jpg
   :alt: "Connect menu showing green circle around plug icon"
   :class: indent noshadow
   :width: 250px
   ```
::::

:::{todo}
I suggest a page break here. --MF, 3/16/22\
Second page could be "Controlling the LED Display." Keep adding libraries and using display block together. Page 3: Saving (with more details). --MF, 7/28/26
:::

{anchor}`vocab-1`

:::{vocab}
:size: big

\: **Software Library**

A **software library** is a collection of procedures (blocks) that can be used in programs.
:::

## Adding Blocks

Your micro:bit is now connected, but you'll need to add more blocks to program it. You'll do this by adding a couple of *libraries* to MicroBlocks.

:::{for-you-to-do}
6. Click the "Add Libraries" button.

   ```{image} ../../../../sparks/img/U3/L1/add-libraries.png
   :alt: "'Add Libraries' button"
   :class: indent
   ```

7. Select "Basic Sensors" and then click "Open."

   ```{image} ../../../../sparks/img/U3/L1/select-libraries.png
   :alt: "plus sign next to Libraries circled"
   :class: indent
   ```

8. Do the same to load the "LED Display" library.
:::

:::{todo}
I suggest a page break here. --MF, 3/16/22
:::

## Using the `Display` Block

One block that's unique to micro:bit is the `display` block. It's designed to look like the grid of LEDs on the front side of the board. There are 25 LEDs that you can turn on and off individually.

```{image} ../../../../sparks/img/U3/L1/display.png
:alt: "display block"
:class: indent
:width: 150px
```

:::{for-you-to-do}
9. Drag the `display` block into the Scripts area (the large open area on the right), and design your own pattern by clicking the LED rectangles to turn them on or off.

10. Click on the block once and a your pattern should appear on your micro:bit! (If not, work with your classmates or teacher to fix the problem.)

    ```{image} ../../../../sparks/img/U3/L1/smiley-1.jpg
    :alt: "smiley face on a micro:bit next to computer code"
    :class: indent
    :width: 350px
    ```
:::

:::{todo}
I suggest a page break here. --MF, 3/16/22
:::

## Saving Your Project

:::{todo}
We should include instructions for saving UBP files. Here's a suggestion... --MF, 1/28/22
:::

Saving in MicroBlocks is different from saving in Snap!.

:::{for-you-to-do}
11. ```{image} ../../../../img/icons/save-mini.png
    :alt: "Save Your Work"
    :class: imageRight
    ```

    Download your project:

    1. Click the MicroBlocks "File" menu (<img src="../../../../sparks/img/general/microblocks-file-menu.jpg" alt="MicroBlocks File menu icon" class="nopadtb noshadow">).
    2. Choose "Save."
    3. Selecting a location on your computer.

    A file will download to your computer that you can open using MicroBlocks later.
:::

:::{learn}
In this activity, you learned how to set up a coding environment for micro:bit and made a pattern on the micro:bit LED display.
:::
