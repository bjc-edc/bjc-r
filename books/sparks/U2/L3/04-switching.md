# Switching Back and Forth

:::{learn}
In this activity, you will create a way to switch back and forth easily between your oscilloscope and your spectrum analyzer.
:::

The oscilloscope plots signal intensity over time, and the spectrum analyzer plots signal intensity over frequency:

```{image} ../../../../sparks/img/U2/lab03/sound-visualizer-with-labels.gif
:alt: "animation of an oscilloscope in Snap! that looks like a rapidly changing, horizontal wavey line; the horizontal axis is labeled 'volume intensity' and the vertical axis is labeled 'time'"
:class: indent
```

```{image} ../../../../sparks/img/U2/lab03/spectrum-analyzer-with-labels.gif
:alt: "animation of an oscilloscope in Snap! that looks like a rapidly changing, horizontal wavey line; the horizontal axis is labeled 'volume intensity' and the vertical axis is labeled 'time'"
:class: indent
```

:::::{for-you-to-do}
1. Open your "Sparks-Making-Noise" project if isn't open already.

2. Create a way to switch back and forth between the oscilloscope and the spectrum analyzer:

   :::{sidenote}
   :size: big

   You learned about event blocks in [Unit 2 Lab 2 Activity 9: Responding to Events](../L2/09-responding-events.md)

   You learned about the `if else` block in [Unit 2 Lab 1 Activity 4: Mystery Song Game](../L1/04-mystery-song-game.md).
   :::

   ::::{div}
   :class: list-lower-alpha

   1. Create a global variable (such as {var}`show volume samples?`) that will store a true/false value to control whether the program displays an oscilloscope or a spectrum analyzer, and set the variable to start with the value ![true](../../../../img/blocks/true.png).

   2. Use an event block together with an `if else` block *inside* the `forever` block to control which visualizer is displayed by pressing a key (such as the space bar). Click for an example.

      :::{dropdown} Click for an example
      ```{image} ../../../../sparks/img/U2/lab03/toggle-when.png
      :alt: "when (space) key pressed: set (toggle) to (not (toggle))"
      :class: indent
      ```

      ```{image} ../../../../sparks/img/U2/lab03/toggle-forever.png
      :alt: "forever { if (toggle) { show volume samples } else { show frewuencies } }"
      :class: indent
      ```
      :::

   3. Turn your visualizer on, and make some noise while you switch back and forth between the oscilloscope and the spectrum analyzer using your toggle. Fix any issues with your code.
   ::::

3. ![Now Is a Good Time to Save](../../../../img/icons/save-now.png)
:::::

:::{learn}
In this activity, you created a way to switch back and forth easily between your oscilloscope and your spectrum analyzer by using a key press to toggle between the displays.
:::
