# Adding Interactivity

:::{learn}
In this activity, you'll bring your pet to life with code.
:::

:::{todo}
Mary stopped reviewing here for now. --MF, 3/15/22
:::

## Collect Materials

:::{for-you-to-do}
```{image} ../../../../img/icons/gather-materials.png
:alt: "Gather Materials"
:class: noshadow
```

- micro:bit
- USB cable
- Battery pack (optional)
- Interactive Pet body (see [Activity 2](02-building-your-pet.md))
:::

To make your pet interactive, you will need to use at least two different **inputs** that cause at least two different **outputs**. Consider the following inputs and decide which one to use to enhance your pet’s personality or story.

- `light level` (like from [Lab 1](https://bjc.edc.org/bjc-r/sparks/student-pages/U3/L2/bjc-r/sparks/student-pages/U3/L2/01-designing-pet.html))
- `button A` or `button B`
- `tilt x` or `tilt y` or `tilt z`

## Create with Code

::::{for-you-to-do}
:::{todo}
Need to include link to MicroBlocks again. copy from L1. --MF, 3/16/22

Open [MicroBlocks](https://microblocks.fun/run/microblocks.html) in a Chrome browser.

Also, are we having them create a new project? I think we should, and if so, we should tell them. Will they need to load the libraries again? --MF, 3/16/22
:::

1. Open [MicroBlocks](https://microblocks.fun) in a Chrome browser and start a new project. Load the additional libraries by selecting **Library**, then **LED Display.ubl** and **Basic Sensors.ubl**.

2. Use a `when` block to start your script.

   ```{image} ../../../../sparks/img/U3/L2/when-block.png
   :alt: "when block in MicroBlocks"
   :class: indent
   :width: 200px
   ```

3. Select an input for your interactive pet. Note that you'll need to include an inequality with `light level` and `tilt x`. Experiment with different values to trigger the script (100 may not be the right value). For a reminder about inequalities, check out 1.6.2, 1.6.3, and 1.7.

   ```{image} ../../../../sparks/img/U3/L2/when-blocks-start.png
   :alt: "when block in MicroBlocks"
   :class: indent
   :width: 800px
   ```

4. Create an animation using the `LED display`, `wait`, and `repeat` blocks.

   ```{image} ../../../../sparks/img/U3/L2/starting-blocks.png
   :alt: "LED display, wait, and repeat blocks in MicroBlocks"
   :class: indent
   :width: 600px
   ```

   :::{todo}
   If you want your pet to make sound.... <img src="../../../../sparks/img/U2/lab01/play-emoji-note.png" alt="play ♪ pitch: () beats: ()" class="nopadtb">
   :::
::::

:::{learn}
In this activity, you created an interactive pet using code, paper, and storytelling.
:::
