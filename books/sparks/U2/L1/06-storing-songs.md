# Storing Songs

:::{todo}
In the future, there could be an optional exercise at the end of this page to go back and modify their mystery song project to make it tally correct responses and perhaps even deduct points for wrong answers. --MF, 2/27/22
:::

:::{learn}
In this activity, you will use a variable to store a list of notes.
:::

In the [Super Short Stories](https://bjc.edc.org/bjc-r/sparks/student-pages/U1/L2/03-creating-editing-blocks.html?topic=sparks%2F1-functions-data.topic&course=middle-school.html) lab, you began using *local variables* to access the inputs to a block you were editing. Those variables were only available within that block.

```{image} ../../../../sparks/img/U1/lab02/super-short-story-block-editor.png
:alt: "Super Short Story, feeling: (feeling) job: (job) action: (action 1) place: (place) action: (action 2) number: (number #) color: (color) plural animal: (animals) food: (food): {report (join words ('The') (feeling) (job) (action 1) ('through') (place) ('and') (action 2) ('over') (number) (color) (animals) ('eating') (food))}"
:class: indent
```

When you need a variable to be available *anywhere* in your project, you can use a *global variable*.

{anchor}`vocab-1`

:::{vocab}
:size: full

\: **Global Variable**

A **global variable** is a variable that is usable by all scripts in the program.
:::

For example, you can use a global variable to store the pitches of a song.

```{image} ../../../../sparks/img/U2/lab01/set-mary-lamb.png
:alt: "set ('Mary Had a Little Lamb') to (list (64) (62) (60) (62) (64) (64) (64) (0) (62) (62) (62) (0) (64) (67) (67)))"
:class: indent
```

```{image} ../../../../sparks/img/U2/lab01/play-song-mary-lamb.png
:alt: "play song (Mary Had a Little Lamb)"
:class: indent
```

::::::{for-you-to-do}
:::{todo}
The "your latest project" below has to be changed to go along with whatever decision was made on the previous page about what project they should work in. -bh 3/3/22
:::

1. If your latest project isn't open already, log in to Snap!, and open it.

2. Create a global variable to store your song. Here's how...

   ::::{div}
   :class: narrower

   **Making a Global Variable**

   :::{div}
   :class: list-lower-alpha

   1. Click ![make a variable button](../../../../img/1-introduction/make-a-variable.png) in the Variables palette. (It's not a block; you can't drag it into the scripting area.)
   2. Type the name for your variable. (Use the name of the song or something else to help you remember it. Don't forget that the name can have spaces in it—it doesn't have to be just one word.)
   3. Click "OK."
   :::
   ::::

3. Set your global variable to store your song. Here's how...

   :::::{div}
   :class: narrower

   **Setting a Global Variable**

   ::::{div}
   :class: list-lower-alpha

   1. Drag the `set variable` block out of the Variables palette and into the scripting area.

   2. In the first input slot, select the name of your global variable by clicking the triangle (▼) to open the menu.

   3. Drag the `list` block with your song pitches into the second input slot.

   4. Click the `set variable` block to run it.

   5. Notice that a watcher containing the pitches to your song appears on the Snap! stage.

      ```{image} ../../../../sparks/img/U2/lab01/set-mary-lamb.png
      :alt: "set ('Mary Had a Little Lamb') to (list (64) (62) (60) (62) (64) (64) (64) (0) (62) (62) (62) (0) (64) (67) (67)))"
      :class: indent
      ```

      :::{endnote}
      You learned about watchers on [Unit 1 Lab 7 Activity 2: Setting Up Your Survey](../../U1/L7/02-setting-up.md).
      :::
   ::::
   :::::

4. Use your global variable as the input to your `play song` block, and make sure that it works.

   ```{image} ../../../../sparks/img/U2/lab01/play-song-mary-lamb.png
   :alt: "play song (Mary Had a Little Lamb)"
   :class: indent
   ```

5. Create another global variable and make it store a different song.

   ```{image} ../../../../sparks/img/U2/lab01/set-twinkle-twinkle.png
   :alt: "set ('Twinkle Twinkle Little Star') to (list (60) (60) (67) (67) (69) (69) (67) (0) (65) (65) (64) (64) (62) (62) (60)))"
   :class: indent
   ```

6. Try out your second variable in your `play song` block, and check that it works too.

   ```{image} ../../../../sparks/img/U2/lab01/play-song-twinkle-twinkle.png
   :alt: "play song (Twinkle Twinkle Little Star)"
   :class: indent
   ```

7. Your global variables will appear in *watchers* on the Snap! stage. You can use the <img src="../../../../img/blocks/show-variable-full-size.png" alt="show variable" class="nopadtb"> and <img src="../../../../img/blocks/hide-variable-full-size.png" alt="hide variable" class="nopadtb"> blocks to control whether your variables show on the stage. Try showing and hiding your song variables.

   ```{image} ../../../../sparks/img/U2/lab01/song-watchers.png
   :alt: "two watchers showing on the Snap! stage: one for 'Mary Had a Little Lamb' showing a list with the elements 64, 62, 60, ... and one for 'Twinkle Twinkle Little Star' showing a list with the elements 60, 60, 67, ..."
   :class: indent noshadow
   ```

   :::{endnote}
   Recall that you can also show or hide a watcher by using its checkbox in the palette on the left of the Snap! window.
   :::

8. ![Now Is a Good Time to Save](../../../../img/icons/save-now.png)
::::::

::::{if-time}
:open:

9. ```{image} ../../../../img/icons/save-mini.png
   :alt: "Now Is a Good Time to Save"
   :class: imageRight
   ```

   :::{comment}
   For example...
   :::

   You can use variables to store pieces of a song and then snap several `play song` blocks together to play the same parts of a song more than once. Try building a more complicated song that way.
::::

:::{learn}
In this activity, you stored lists of pitches in variables and used your `play song` block to play them.
:::
