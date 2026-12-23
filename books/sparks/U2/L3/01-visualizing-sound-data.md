# Visualizing Sound Data

::::{todo}
Needs for [SOUND VISUALIZER](https://snap.berkeley.edu/versions/dev/snap.html#present:Username=mfries&ProjectName=BJC%20Sparks%20-%20Sound%20Visualizer&editMode) (see also project by same name + solution)

:::{dropdown} Needs
- +, - (2.1.7 Song Mapper √)
- stop (2.1.1?)
- when key pressed (with `stop` on 2.1.1?)
- forever (2.1.1)
- set variable (2.1.3?)
- go to (here page 1)
- clear (here page 1)
- pen down (here page 1)
- if else (2.1.4 Mystery Song Game √)
- not (chat bot)
- microphone (with visualizer)
:::
::::

:::{learn}
In this activity, you will explore the sound data from your computer's microphone and learn to draw in Snap!.
:::

Snap! can access your computer's microphone, so you can create a virtual *oscilloscope* that shows how the volume detected by the microphone changes over time.

```{image} ../../../../sparks/img/U2/lab03/sound-visualizer-with-labels.gif
:alt: "animation of an oscilloscope in Snap! that looks like a rapidly changing, horizontal wavey line; the horizontal axis is labeled 'volume intensity' and the vertical axis is labeled 'time'"
:class: indent
```

{anchor}`vocab-1`

::::{vocab}
:size: full

\: **Oscilloscope**

- An **oscilloscope** is an instrument that graphs a signal's intensity over time. You'll create a sound oscilloscope that shows volume (loudness) over time.

  :::{sidenote}
  <span class="small">Image from Wikipedia user Pittigrilli.</span>
  :::

  ```{image} ../../../../sparks/img/U2/lab03/Tektronix_Oscilloscope_475A.png
  :alt: "real oscilloscope with many buttons and knobs and a display screen showing the plot of a wave"
  :class: indent
  ```
::::

:::{endnote}
**Sound Waves**

Sound is created by pressure waves traveling through a material (like air or water). When you hear music, an instrument or speaker (think of a vibrating guitar string, a vibrating drum head, or a vibrating speaker) creates waves of pressure that travel through the air to your eardrum, which transmits the signal through your nerves to your brain. Have you ever heard a sound that was so loud you could feel it? Those were pressure waves that were so big you could sense them with more than just your eardrum!
:::

:::::::{for-you-to-do}
1. :::{div}
   :class: newProject

   <span class="text">"Sparks-Making-Noise"</span>![Create a new project called Sparks-Making-Noise](../../../../img/icons/new-project-called.png)
   :::

2. Test that your microphone works with Snap!.

   ::::::{div}
   :class: narrower

   :::::{dropdown} Testing a Microphone in Snap!
   ::::{div}
   :class: list-lower-alpha

   1. Click the **"Sounds..."** tab above the scripting area.

      ```{image} ../../../../sparks/img/U2/lab02/select-sounds.png
      :alt: "image of the 'Sounds' tab, which is located between the 'Scripts' and 'Costumes' tabs above the scripting area"
      :class: indent
      ```

   2. :::{sidenote}
      :size: big

      The browser may ask you for permission to access the microphone. Click "Allow."

      ![screenshot of browser message requesting microphone access for snap.berkeley.edu. Click 'Allow.'](../../../../sparks/img/U2/lab02/microphone-allow.png)
      :::

      Click the record button (<img src="../../../../img/sys/button-record.png" alt="record button" class="nopadtb">) to open the "Sound Recorder."

   3. In the "Sound Recorder," click the record button (the circle), make some sounds (talk, laugh, etc.), and press the stop bottom (the square).

      ```{image} ../../../../sparks/img/U2/lab02/sound-recorder.png
      :alt: "picture of the Sound Recorder window, which has a five buttons: a circle for record, a square for stop, a right-pointing triangle for play, 'Save,' and 'Cancel'"
      :class: indent
      ```

   4. Click the play button (the triangle) to check that the microphone recorded your sound.

      :::{take-note}
      If you aren't able to record a sound, check the audio settings in the computer's system settings/preferences. If you can't figure it out, ask your teacher.
      :::

   5. Click "Cancel" since you are just testing the microphone.
   ::::
   :::::
   ::::::

3. Explore the `microphone` block. Drag it out of the "Sensing" palette, and click it several times for each of the following inputs: <img src="../../../../sparks/img/U2/lab03/microphone-dropdown.png" alt="picture of microphone block with drop-down menu open showing seven options: volume, note, frequency, samples, sample rate, spectrum, resolution" class="imageRight">

   ::::{div}
   :class: list-lower-alpha

   1. ![microphone (volume)](<../../../../sparks/img/U2/lab03/microphone(volume).png>) reports the current volume value detected by the microphone (Try clicking it while you are making a quiet sound, a loud sound, and no sound.)

      ```{image} ../../../../sparks/img/U2/lab03/microphone(volume)-reporting.png
      :alt: "microphone (volume) reporting 5.4169..."
      :class: indent
      ```

   2. ![microphone (samples)](<../../../../sparks/img/U2/lab03/microphone(samples).png>) reports a list of current microphone volume values sampled across a small period of time.

      ```{image} ../../../../sparks/img/U2/lab03/microphone(samples)-reporting.png
      :alt: "microphone (samples) reporting"
      :class: indent
      ```

      :::{endnote}
      You may get zeros as output at first. It can take a moment for Snap! to tell your browser to tell your computer to listen to the microphone.
      :::

   3. ![microphone (resolution)](<../../../../sparks/img/U2/lab03/microphone(resolution).png>) reports the number of values in a `microphone (samples)` list. Notice that this number appears in the upper left corner of `microphone (samples)` output (shown above).

      ```{image} ../../../../sparks/img/U2/lab03/microphone(resolution)-reporting.png
      :alt: "microphone (resolution) reporting 512"
      :class: indent
      ```
   ::::
:::::::

In Snap!, you can use a sprite as a pen that draws on the stage. To create an oscilloscope, you will need to use drawing blocks. Here are a few that may come in handy:

- ![pen down](../../../../img/blocks/pen-down-full-size.png) puts the sprite's pen tip down so it can draw on the stage.
- ![pen up](../../../../img/blocks/pen-up-full-size.png) picks the sprite's pen tip up so it stops drawing.
- ![clear](../../../../img/blocks/clear-full-size.png) clears all pen drawings from the stage.
- ![go to x: (0) y:(0)](../../../../img/blocks/go-to-x-y-0-0-full-size.png) and ![glide (1) secs to x: (0) y:(0)](../../../../img/blocks/glide.png) move the sprite to the (*x*, *y*) position typed in the input slots. (`go` does it instantly, and `glide` lets you see the movement.)

:::{endnote}
You learned about "Ways to Figure Out Snap! Coordinates" in [Lab 2 Activity 12: Choosing Your Click Areas](../L2/12-choosing-click-areas.md)
:::

::::::{for-you-to-do}
4. Experiment with drawing on the Snap! stage.

   :::::{div}
   :class: list-lower-alpha

   1. Make the sprite go to (0, 0), clear the stage, put the pen down, and then make the sprite travel to each of these points in a row:

      - (50, 154)
      - (100, 0)
      - (-31, 95)
      - (131, 95)
      - (0, 0)

      What did the sprite draw?

   2. Clear the stage, and create a simple line drawing (using just a few points) that has *at least two separate shapes* by using `pen up` to stop the sprite from drawing while it moves to the second shape and then `pen down` to make the sprite start drawing when it moves again.

      ::::{endnote}
      :::{dropdown} Click for an example of a simple line drawing with two separate shapes.
      ![](../../../../sparks/img/U2/lab03/drawing-animation.gif)
      :::
      ::::
   :::::

5. ![Now Is a Good Time to Save](../../../../img/icons/save-now.png)
::::::

:::{learn}
In this activity, you learned about oscilloscopes, accessed the sound data from your computer's microphone, and learned how to use the sprite to draw.
:::
