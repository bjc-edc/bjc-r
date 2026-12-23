# Visualizing Loops

:::{learn}
In this activity, you will experiment with *loops* and see how they control the order in which the commands are run.
:::

## Using Visible Stepping

Snap! has a tool called **Visible Stepping** that allows you to watch Snap! process the blocks of your code in order.

:::::{for-you-to-do}
1. ```{image} ../../../../img/icons/headphones.png
   :alt: "Set Up Your Headphones or Speakers"
   :class: imageRight
   ```

   Open this [Für Elise Example Song](snap:sparks/prog/U2/lab01/sample-song-player-fur-elise.xml), click the Visible Stepping button (<img src="../../../../img/2-complexity/visible-stepping.png" alt="Visible Stepping button with two footprints" class="nopadtb">), click the script to play the song, and watch how Visible Stepping shows how the program moves through the nested repeat blocks.

   :::{todo}
   It feels like Snap speeds up the playback in each subsequent repeat, maybe due to having the audio cached? I felt like it was getting faster and faster. Not sure if thats in my head or not! Also, another Snap music bug- it seems like the final note sometimes persists for way longer, perhaps related to me being in a separate tab. -PF 3/3/22

   Yes, that's by design. ;) There is a `change tempo` block inside the repeat. I was hoping that students would discuss this script and realize what is happening. I do generally experience weird sound stuff, but not a long last note; I get shortened first notes! I believe Michael thinks that has to do with the way sounds are implemented. --MF, 3/6/22

   TODO: change set tempo to 60 instead of 100 so it builds up more slowly. --MF, 7/6/23
   :::

   ::::{endnote}
   :::{dropdown} Click for an example of visible stepping in action.
   ```{image} ../../../../sparks/img/U2/lab01/sample-song-player-fur-elise.gif
   :alt: "animation of Snap! script with a repeat block inside a repeat block with several sound blocks. At the beginning of the animation, the mouse clicks the Visible Stepping button (two footsteps), and then when the script is run, each block lights up as it is run showing how the computer follows instructions through nested repeats."
   :class: indent
   ```
   :::
   ::::

2. ```{image} ../../../../img/icons/talk-with-your-partner.png
   :alt: "Talk with Your Partner"
   :class: imageRight
   ```

   Discuss what happens when the script is run. In what order does Snap! run these instructions? Why does the song get faster?

3. Now, open your "Song Player" project from the previous activity page, click the Visible Stepping button, and play your song.
:::::

::::{endnote}
:::{todo}
What's the point of this box? Does it say anything that isn't obvious? That the kids don't already know? --bh 3/3/22
:::

Visible Stepping (<img src="../../../../img/2-complexity/visible-stepping.png" alt="Visible Stepping button with two footprints" class="nopadtb">) can be useful when reading code because you can see what block is running.
::::

## Looping Your Song

::::{for-you-to-do}
{anchor}`vocab-1`

:::{vocab}
\: **Looping** or **Iteration**

Repeating the same set of commands (such as with `repeat` or `forever`) is called **looping** or **iteration**.
:::

4. If you haven't already, try using the `repeat` block to repeat a note or a sequence of notes in a song. Play your song with Visible Stepping turned on.

   ```{image} ../../../../img/blocks/repeat.png
   :alt: "repeat () {}"
   :class: indent
   ```

5. Try nesting one `repeat` inside another as in the "Für Elise" example above.

6. Try using a `forever` block to repeat a command (or group of commands) forever, and play your song with Visible Stepping on.

   ```{image} ../../../../img/blocks/forever-full-size.png
   :alt: "forever"
   :class: indent
   ```

   :::{take-note}
   The sequence of blocks *inside* the `forever` block will repeat until you stop it. You can **click the red stop sign** (![red stop button](../../../../img/1-introduction/stop_button.png)) to stop all scripts in your project from running, or you can click an individual script to stop it.
   :::

7. ![Now Is a Good Time to Save](../../../../img/icons/save-now.png)
::::

:::{learn}
In this activity, you used *iteration* by repeating a set of commands.
:::
