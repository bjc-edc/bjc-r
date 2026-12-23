# Creating an Oscilloscope

:::{learn}
In this activity, you will create an *oscilloscope* to visualize the sounds detected by your computer's microphone.
:::

## Writing Code to Draw One Set of Samples

:::{sidenote}
You learned about the `for each` block on [Unit 2 Lab 1 Activity 5: Beat Repeat](../L1/05-beat-repeat.md).
:::

There is a `for each` block at the core of the oscilloscope code. In order to draw a plot of the microphone volume intensity (loudness) over time, the sprite should go to each microphone volume sample, tracing out the intensities for each sample across the Snap! stage.

```{image} ../../../../sparks/img/U2/lab03/oscilloscope-core-2-no-inputs.png
:alt: "for each (sample) in (microphone (samples)) { go to x: () y: () }"
:class: indent
```

As you've seen, every time `microphone (samples)` runs, it reports a set of samples recorded over a brief period of time. For our oscilloscope, we want to plot that set of samples across the stage, then replace the drawing with the next set of sound samples detected, then replace it again, and so on in order to visualize the changing signal intensity over time.

Since we'll plot the samples across the stage horizontally, we need to keep track of the width each sample should get on the stage.

::::{for-you-to-do}
1. Open your "Sparks-Making-Noise" project if isn't open already.

2. :::{sidenote}
   You learned about global variables in [Unit 2 Lab 1 Activity 6: Storing Songs](../L1/06-storing-songs.md).
   :::

   Create a global variable called {var}`sample width` to store the width each sample gets on the stage. Set it to the width of the stage divided by the microphone resolution (the number of values in the sample set).

   :::{endnote}
   <strong>Why set {var}`sample width` to the width of the stage divided by the microphone resolution?</strong>

   Since we need to know how much space each sample gets on the stage, we need to divide up the stage width into enough pieces for all the microphone samples to fit.
   :::

3. The sprite needs to draw the set of volume samples across the stage. For each sample, the sprite should move forward horizontally (the width of one sample) and move vertically to the intensity (loudness) of that sample. Create the `for each` code by copying the code shown above and completing the inputs to the `go to` block.

   :::{endnote}
   Since the sprite will move across the stage throughout one whole set of samples, the horizontal movement must be based on where the sprite is already. Since the volume samples are small, you will need to multiply the intensity value by some scaling factor in order to see the values on the stage. How much you need to multiply by depends on your microphone and the sounds you make.
   :::

   :::{dropdown} Click if you need an example.
   ```{image} ../../../../sparks/img/U2/lab03/oscilloscope-core-2.png
   :alt: "for each (volume sample) in (microphone (samples)) { go to x: (x position + sample width) y: (volume sample × 150) }"
   :class: indent
   ```
   :::

4. You'll need a few more blocks (such as `pen down`) to make your code actually draw the samples, but first: ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner.png) Discuss how this `for each` code will help your sprite draw a set of samples across the stage.
::::

## Drawing Microphone Samples Continuously

::::{for-you-to-do}
5. Now finish the oscilloscope. Create a new block ![show volume samples](../../../../sparks/img/U2/lab03/show-volume-samples.png) that:

   :::{sidenote}
   The ![warp](../../../../img/blocks/warp.png) block runs all of the code inside it quickly without taking the time to draw anything at a speed people can see.
   :::

   - Moves the sprite to the middle of the left side of the stage (*x* = -240, *y* = 0)
   - Clears the stage
   - Puts the pen down
   - Draws one set of microphone samples across the stage using the `for each` code you already developed
   - Lifts the pen up (so you don't draw a line across the stage when you draw the next set of samples)
   - Does all of these steps *quickly*. Do this by wrapping all of the `show volume samples` code inside of a `warp` block.

   Try to build the code yourself, but if you need it, you can see an example here.

   :::{dropdown} see an example here
   ```{image} ../../../../sparks/img/U2/lab03/set-variable-forever-show-volume-samples.png
   :alt: "set (sample width) to (width of (Stage) / microphone (resolution)) forever { show volume samples }"
   :class: indent
   ```

   ```{image} ../../../../sparks/img/U2/lab03/show-volume-samples-definition.png
   :alt: "show volume samples: warp { go to x: (-240) y: (0) clear pen down for each (volume sample) in (microphone (samples)) { go to x: (x position + sample width) y: (volume sample × 150) } pen up }"
   :class: indent
   ```
   :::

6. Close the block editor, and put a `show volume samples` block inside a `forever` block so that not just one set of samples is drawn, but many sets are drawn continuously.

7. Try out your code, make some noise, watch the results on the stage, and work with your partner and classmates to debug any issues. The oscilloscope should move according to the sounds you make and should look something like this:

   ```{image} ../../../../sparks/img/U2/lab03/sound-visualizer.gif
   :alt: "animation of an oscilloscope in Snap! that looks like a rapidly changing, horizontal wavey line"
   :class: indent
   ```

8. :::{sidenote}
   You learned about adding comments in [Unit 1 Lab 6 Activity 1: Texting Time](../../U1/L6/01-texting-time.md).
   :::

   Once your oscilloscope is working, add Snap! comments to your code so you remember how it works. What kinds of comments should you make?

   :::{dropdown} What kinds of comments should you make?
   You don't need comments to say anything that can be read easily from the code (such as, "this CLEAR block will clear the stage"), but it might help to explain *why* you included some code or what a complicated part of your code *does*. As an example, these comments explain the `warp` block for anyone who hasn't used it and describe what that `for each` code is doing:

   ```{image} ../../../../sparks/img/U2/lab03/show-volume-samples-comments.png
   :alt: "show volume samples block definition with two comments: 'WARP makes the code run fast' and 'the FOR EACH code moves the sprite for each volume sample: it moves one sample width beyond the current x position and up or down according to the (scaled up) intensity of the sample'"
   :class: indent
   ```
   :::

9. ![Now Is a Good Time to Save](../../../../img/icons/save-now.png)
::::

:::{if-time}
10. ```{image} ../../../../img/icons/talk-with-your-partner-mini.png
    :alt: "Talk with Your Partner"
    :class: imageRight
    ```

    ![Predict What Will Happen](../../../../img/icons/predict.png) Without using Snap!, try to predict what will happen to the oscilloscope if you change the number in the <img src="../../../../sparks/img/U2/lab03/samplex150.png" alt="sample × 150" class="nopadtb"> input to the `go to` block. *Why* do you think that will happen?

11. Try it out in Snap!. Try a larger value (like 1000) and a smaller value (like 25). If your prediction wasn't correct, can you explain why what you see happens?
:::

:::{learn}
In this activity, you built an *oscilloscope* that displays the intensity of the sounds detected by the microphone over time.
:::
