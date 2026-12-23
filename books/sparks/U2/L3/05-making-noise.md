# Making Noise

:::{learn}
In this activity, you will make a noise sample from scratch by making the computer play a set of random volume intensities.
:::

::::{todo}
:::{dropdown} Needed for SOUND GENERATOR...
[SOUND GENERATOR](https://snap.berkeley.edu/versions/dev/snap.html#present:Username=mfries&ProjectName=BJCMS%20-%20Sound%20Generator)

- pick random ([1.2.2](https://bjc.edc.org/bjc-r/sparks/student-pages/U1/L2/02-refining-the-story.html?topic=sparks%2F1-functions-data.topic&course=middle-school.html))
- / ([1.5.1](../../U1/L5/01-numbers-computers.md), where it's introduced and [1.7.6](../../U1/L7/06-combining-data.md), where they use it to build `average`)
- length of list ([1.7.5](../../U1/L7/05-keeping-specific-data.md))
- (sample rate) of sound (2.1.1?)
- play sound ([2.1.1](../L1/01-playing-notes.md))
- repeat ([2.1.1](../L1/01-playing-notes.md))
- for each ([2.1.2](https://bjc.edc.org/bjc-r/sparks/student-pages/U2/L1/02-beat-repeat.html?topic=sparks%2F2-sequencing-iteration.topic))
- show/hide variable (2.1.3?)
- set variable (2.1.3?)
- global vars (with generator?)
- warp (with generator)
- add (?)
:::
::::

Sound is pressure waves, and the patterns of those waves determine what the sound *sounds like*. In Snap!, sounds can be generated as lists of volume intensities. You'll start by creating one second of "noise", which is just random intensities that sound like static.

## Making Noise

:::::{for-you-to-do}
1. Open your "Sparks-Making-Noise" project if isn't open already.

2. Create a variable called `noise` to store the intensity values, and make it start as an empty list.

   ```{image} ../../../../sparks/img/U2/lab05/declare-vars.png
   :alt: "show variable (noise); set (noise) to (list)"
   :class: indent
   ```

3. ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner.png)

   What is the difference between the inputs of the following two expressions? What is the difference between their outputs?

   ```{image} ../../../../sparks/img/U2/lab05/pick-random-integers.png
   :alt: "pick random (-1) to (1)"
   :class: indent
   ```

   ```{image} ../../../../sparks/img/U2/lab05/pick-random-floats.png
   :alt: "pick random (-0.99999) to (1)"
   :class: indent
   ```

4. ```{image} ../../../../sparks/img/U2/lab05/noise-watcher.png
   :alt: "noise variable watcher showing a list of long decimals between -1 and 1"
   :class: imageRight
   ```

   ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner.png) What will this code do?

   ```{image} ../../../../sparks/img/U2/lab05/generator-sample-rate.png
   :alt: "warp(repeat((sample rate) of sound (microphone(samples)))(add(pick random (-0.99999) to (1)) to (noise)))"
   :class: indent
   ```

   Look at the variable watcher on the Snap! stage to confirm. Drag its corner to expand, and then scroll.

   ::::{endnote}
   :::{dropdown} Click for a break-down of how this code works.
   - The above code repeatedly adds a random number between -1 and 1 to the {var}`noise` variable.
   - The first input to `pick random` is -0.99999 instead of -1 to force that block to output decimals rather than only integers.
   - The `add` block is repeated {var}`sampling rate` number of times.
   - The `warp` block acts like a time-warp to speed things up.
   :::
   ::::

   {anchor}`vocab-1`

   :::{vocab}
   :size: full

   \: **Sample Rate**

   The **sample rate** is how many intensity samples fit in one second of sound samples detected by the microphone.

   ```{image} ../../../../sparks/img/U2/lab05/sample-rate-mic-samples-reporting.png
   :alt: "(sample rate) of sound (microphone(samples)) reporting 44100"
   :class: indent
   ```
   :::

5. ```{image} ../../../../img/icons/headphones.png
   :alt: "Set Up Your Headphones or Speakers"
   :class: imageRight
   ```

   Build that code in Snap!, then drag the {var}`noise` variable into the `play` block, **turn down the volume**, and play the noise. Debug your code if needed.

   ```{image} ../../../../sparks/img/U2/lab05/play-sound-noise.png
   :alt: "play sound (noise)"
   :class: indent
   ```

6. ![Now Is a Good Time to Save](../../../../img/icons/save-now.png)
:::::

:::{learn}
In this activity, you created noise by making the computer play a bunch of random volume intensities.
:::
