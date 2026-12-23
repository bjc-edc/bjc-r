# Creating a Spectrum Analyzer

:::{learn}
In this activity, you will reuse your oscilloscope code to create a spectrum analyzer.
:::

For the oscilloscope, the horizontal axis showed time, and the vertical axis showed volume intensity (loudness). In a spectrum analyzer, the horizontal axis shows *frequency*, and the vertical axis still shows volume intensity.

```{image} ../../../../sparks/img/U2/lab03/spectrum-analyzer-with-labels.gif
:alt: "animation of an oscilloscope in Snap! that looks like a rapidly changing, horizontal wavey line; the horizontal axis is labeled 'volume intensity' and the vertical axis is labeled 'time'"
:class: indent
```

## Creating the Spectrum Analyzer

{anchor}`vocab-1`

:::{vocab}
:size: full

\: **Frequency** and **Spectrum Analyzer**

- The **frequency** of a sound is its pitch. High frequencies sound "high" (sharp), and low frequencies sound "low" (boomy).
- An **spectrum analyzer** is an instrument that graphs a signal's intensity at each frequency. You'll create a sound spectrum analyzer that shows the volume of each frequency.
:::

::::{endnote}
:::{dropdown} Want to know more about frequency?
Frequency is how often a repeating sound pressure wave repeats. Music (when its more than just percussion) is about playing different frequencies in a way that people enjoy hearing.
:::
::::

:::{for-you-to-do}
1. Open your "Sparks-Making-Noise" project if isn't open already.

2. Explore the {var}`spectrum` input to the `microphone` block by changing its input and clicking the block several times. (Try it both while you are making noise and while you aren't.)

   ```{image} ../../../../sparks/img/U2/lab03/microphone(spectrum).png
   :alt: "microphone (spectrum)"
   :class: indent
   ```
:::

Selecting the `samples` option from the `microphone` block makes it report a list of current microphone volume values sampled across a *small period of time*. Since reports the volumes set of samples over time, you used it to build your oscilloscope.

```{image} ../../../../sparks/img/U2/lab03/microphone(samples)-reporting.png
:alt: "microphone (samples) reporting"
:class: indent
```

Selecting the `spectrum` option from the `microphone` block makes it report a list of current microphone volume values across a *range of frequencies*. Since it reports the volumes of a spectrum of frequencies, you'll use it to build a spectrum analyzer.

```{image} ../../../../sparks/img/U2/lab03/microphone(spectrum)-reporting.png
:alt: "microphone (spectrum) reporting"
:class: indent
```

:::::{for-you-to-do}
3. Since you will reuse your oscilloscope code, find the `show volume samples` block in the palette on the left, right-click it, and select "duplicate block definition..."

   :::{sidenote}
   **Don't see "duplicate block definition..."?** Make sure you are clicking the block *in the palette on the left*.
   :::

   ```{image} ../../../../sparks/img/U2/lab03/duplicate-block-definition.png
   :alt: "show volume samples block with menu open showing 'duplicate block definition...' option selected"
   :class: indent
   ```

   This will create a new block called `show volume samples (2)`.

4. Rename this block `show frequencies` by clicking on the name of the block in the Block Editor window and changing or deleting the text in the title.

5. :::{todo}
   The previous activity page shows the final code behind a click. Is that too helpful? Should we do it here too? --MF, 7/29/26
   :::

   Edit the ![show frequencies](../../../../sparks/img/U2/lab03/show-frequencies.png) block with these critical changes:

   ::::{div}
   :class: list-lower-alpha

   1. The second input to the `for each` block should be `microphone (spectrum)` instead of `microphone (samples)` so that it draws the intensity for each frequency in the spectrum instead of the intensity at each sample over time.

   2. Since you'll be plotting the volume of frequencies not volume samples, the first input to the `for each` block should be {var}`frequency` instead of {var}`volume sample`. Be sure to change the variable in the *y* input for the `go to` block also.

      :::{endnote}
      To rename a variable and all the places it appears *at the same time*, right-click the variable and choose "rename all..."
      :::

   3. Finally, that *y* input to the `go to` block doesn't need to be scaled up by multiplying by 150, but the value could be lowered (using subtraction) so that the drawing starts near the bottom of the stage (for example, you might subtract 150 instead).

      :::{endnote}
      To change a block (like <img src="../../../../img/blocks/times.png" alt="× (times)" class="nopadtb">) to a similar block (like <img src="../../../../img/blocks/minus.png" alt="- (minus)" class="nopadtb">), right-click the block, and choose "relabel..."
      :::

   4. Click "OK" to close the Block Editor.
   ::::

6. Replace the `show volume samples` block with the `show frequencies` inside the `forever` block, and test your code. Make some noise, watch the results, and work with your partner and classmates to debug any issues. The spectrum analyzer should look something like this:

   ```{image} ../../../../sparks/img/U2/lab03/spectrum-analyzer.gif
   :alt: "animation of an oscilloscope in Snap! that looks like a rapidly changing, horizontal wavey line"
   :class: indent
   ```

7. ![Now Is a Good Time to Save](../../../../img/icons/save-now.png)
:::::

:::{if-time}
:open:

8. Try playing a song while you watch your spectrum analyzer.
:::

:::{learn}
In this activity, you changed your oscilloscope into a spectrum analyzer by plotting the intensity of each frequency separately instead of plotting the total intensity across time.
:::
