# Making Notes and Instruments

:::{learn}
In this activity, you will create notes by repeating a set of volume intensities and instruments by changing the intensities that you repeat.
:::

```{image} ../../../../sparks/img/U2/lab01/play-emoji-note.png
:alt: "play ♪ pitch: () beats: ()"
:class: imageRight
```

In Lab 1: Song Player, you used Snap! to play specific pitches. You can create pitches by repeating a sample of noise. The frequency at which the static repeats will determine the pitch of the note you hear.

## Making a Note

:::::{for-you-to-do}
1. Open your "Sparks-Making-Noise" project if isn't open already.

2. Now instead of creating a noise with 44100 intensity values, as you did in the previous activity, create a new variable called <img src="../../../../sparks/img/U2/lab05/short-noise.png" alt="short noise" class="nopadtb"> and load the list with fewer intensity values (such as 240).

   ::::{endnote}
   :::{dropdown} Click for walk-through images.
   ```{image} ../../../../sparks/img/U2/lab05/show-short-noise.png
   :alt: "show variable (short noise)"
   :class: indent
   ```

   ```{image} ../../../../sparks/img/U2/lab05/play-sound-short-noise.png
   :alt: "play sound (short noise)"
   :class: indent
   ```

   ```{image} ../../../../sparks/img/U2/lab05/generator-short-noise.png
   :alt: "warp { set (short noise) to (list) repeat (240) { add (pick random (-0.99999) to (1)) to (short noise) } }"
   :class: indent
   ```

   You'll need to move the watcher on the stage to see all variables at the same time.
   :::
   ::::

3. Then create another variable called <img src="../../../../sparks/img/U2/lab05/repeated-short-noise.png" alt="repeated short noise" class="nopadtb">, add enough copies of the intensity values from {var}`short noise` to make one second of sound, and play {var}`repeated short noise`. The repeated short noise sample should sound more like a note than the plain noise in the last activity did.

   ::::{endnote}
   :::{dropdown} Click for walk-through images.
   ```{image} ../../../../sparks/img/U2/lab05/show-repeated-short-noise.png
   :alt: "show variable (repeated short noise)"
   :class: indent
   ```

   ```{image} ../../../../sparks/img/U2/lab05/play-sound-repeated-short-noise.png
   :alt: "play sound (repeated short noise)"
   :class: indent
   ```

   ```{image} ../../../../sparks/img/U2/lab05/generator-repeated-short-noise.png
   :alt: "warp { set (repeated short noise) to (list) repeat ((sample rate) of sound (microphone (samples)) / (length) of (short noise)) { for each (sample) in (short noise) { add (sample) to (repeated short noise) } } }"
   :class: indent
   ```
   :::
   ::::
:::::

:::{if-time}
:open:

4. ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner.png) How does the `for each` loop in this version of the code work to fill up the {var}`repeated short noise` list?

   ```{image} ../../../../sparks/img/U2/lab05/generator-repeated-short-noise-for-each.png
   :alt: "for each (sample) in (short noise) { add (sample) to (repeated short noise) }"
   :class: indent
   ```

5. ```{image} ../../../../img/icons/talk-with-your-partner-mini.png
   :alt: "Talk with Your Partner"
   :class: imageRight
   ```

   The example code in the walk-through images above uses this expression to determine how many copies {var}`short noise` to put in {var}`repeated short noise`. How does this code ensure that {var}`repeated short noise` contains exactly one second of sound samples?

   ```{image} ../../../../sparks/img/U2/lab05/repeat-times-repeated-short-noise.png
   :alt: "(sample rate) of sound (microphone (samples)) / (length) of (short noise)"
   :class: indent
   ```
:::

## Making Other Notes

::::{if-time}
:::{sidenote}
:size: big

If your Snap! stage gets too crowded with variable watchers, use the `show variable` and `hide variable` blocks to control which watchers are displayed.
:::

6. Create a two new variables, <img src="../../../../sparks/img/U2/lab05/shorter-noise.png" alt="shorter noise" class="nopadtb"> and <img src="../../../../sparks/img/U2/lab05/repeated-shorter-noise.png" alt="repeated shorter noise" class="nopadtb">.

7. Load the {var}`shorter noise` variable with even fewer intensity values (such as 60).

8. Add enough copies of {var}`shorter noise` to {var}`repeated shorter noise` to make one second of sound, and play {var}`repeated shorter noise`. It should sound higher in pitch than the {var}`short noise`.

   :::{endnote}
   A shorter length of repeated sound means that the sound will be repeated more frequently, which makes for a higher frequency.
   :::
::::

## Making Other Instruments

:::{if-time}
9. Change the way the notes sound by changing the signal intensity values in the short sample that gets repeated. For example, you might make {var}`square sample` and {var}`repeated square sample` variables and load the sample with 60 negative values followed by 60 positive values to make a "square wave":

   ```{image} ../../../../sparks/img/U2/lab05/generator-square.png
   :alt: "warp { set (square sample) to (list) repeat (60) { add (-0.5) to (square sample) } repeat (60) { add (0.5) to (square sample) } }"
   :class: indent
   ```

   Or you might have the values in the short sample start negative and then go up slowly.

   ```{image} ../../../../sparks/img/U2/lab05/generator-sawtooth.png
   :alt: "warp { set (sawtooth sample) to (list) for (-50) to (50) { add (i / 100) to (sawtooth sample) } }"
   :class: indent
   ```

   ```{image} ../../../../sparks/img/U2/lab05/sawtooth-sample-watcher.png
   :alt: "sawtooth variable watcher showing a list containing 101 items: {-0.5, -0.49, -0.48, -0.47, -0.46, -0.45, -0.44, -0.43, ...}"
   :class: indent
   ```
:::

## Visualizing Your Own Sounds

:::{for-you-to-do}
10. ```{image} ../../../../img/icons/talk-with-your-partner-mini.png
    :alt: "Talk with Your Partner"
    :class: imageRight
    ```

    Run your oscilloscope or the spectrum analyzer while you play the sound you created. How does the visualization correspond with what you hear?

11. ![Now Is a Good Time to Save](../../../../img/icons/save-now.png)
:::

:::{learn}
In this activity, you created your own notes and intruments by creating and repeating a set of sound intensity values, and you used your oscilloscope or the spectrum analyzer to "see" the sounds you created.
:::
