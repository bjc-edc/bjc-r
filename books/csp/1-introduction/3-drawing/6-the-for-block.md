# Looping with a Counter

:::{learn}
**On this page,** you will use `for` loops not only to repeat, but also to count the repetitions and then use that counter to draw shapes with repeated patterns:

```{image} ../../../../img/prog/spiral.png
:alt: "spiral"
:class: indent
```

```{image} ../../../../img/1-introduction/nested-squares.png
:alt: "nested squares"
:class: indent
```
:::

You've seen these ways to repeat a set of commands:

:::{sidenote}
:size: big

The `forever` block generates an *infinite loop* that goes on forever. An infinite loop can sometimes be the result of a bug, but in some interactive programs, you *want* the program to keep running until stopped by the user.
:::

- ![the forever block](../../../../img/blocks/forever.png) repeats the same commands *forever*. (You used it to make Alonzo keep moving in [Unit 1 Lab 1 Page 3: Make It a Game](../1-building-an-app/4-keeping-score.md).)
- ![the repeat block](../../../../img/1-introduction/repeat.png) repeats them *a specific number of times*. (You used it to draw shapes in [Unit 1 Lab 3 Page 1: Exploring Motion](1-exploring-motion.md).)

{anchor}`vocab-1`

:::{vocab}
:size: full

\: **Iteration**

{ap-standard}`AAP-2.J.1`

Computer scientists describe a repeating program structure as *looping*, *repetition*, or **iteration**.

{ap-standard}`AAP-2.K.1`

The code can be repeated `forever`, a specific number of times (such as when using `repeat`), or until something specific happens (such as when using `repeat until` as you'll see in Lab 5).

```{image} ../../../../img/1-introduction/repeat-4(move-100-turn-right-90).png
:alt: "repeat (4) (move (100), turn clockwise (90))"
:class: indent
```

```{image} ../../../../img/1-introduction/move-tiny-no-hat.png
:alt: "repeat until (touching (Leader)?) { point towards (Leader) move (1) steps }"
:class: indent
```
:::

Sometimes the script inside a loop needs to know which time through the loop it's in (first, second, etc.). You can use

```{image} ../../../../img/prog/for.png
:alt: "for(i)=(1) to (10){}"
:class: imageCenter
```

to keep track, and you can use its counter (the default name is ![i](../../../../img/blocks/variable-i.png)) in the repeated script. For example, the `for` block lets you simplify long scripts like:

```{image} ../../../../img/looping/for-loop-equivalent.png
:alt: "say (1) for (2) secs, say (2) for (2) secs, say (3) for (2) secs... say (10) for (2) secs"
:class: indent
```

&nbsp; &nbsp; &nbsp; to <img src="../../../../img/looping/for-loop-drag-i.gif" alt="for (i)= (1) to (10) {say (i) for (2) secs}" class="noshadow" height="180">

Each time the `for` block runs the script inside, it changes the value of the counter by 1, beginning with the first input number and ending after the second.

:::{take-note}
The `for` block's default counter name, ![i](../../../../img/blocks/variable-i.png) stands for "index." You can change this name by clicking it. To use the counter, drag it into the script.
:::

::::{for-you-to-do}
1. Build this script that makes the sprite say the numbers 1 through 10.

   ```{image} ../../../../img/1-introduction/for-i-1-10-say-i.png
   :alt: "for (i) = (1) to (10) {say (i) for (2) secs}"
   :class: indent
   ```

   1. Then modify it so that the sprite says 0, 2, 4, 6, 8, ... up through 30.
   2. Discuss your solutions with another pair.

2. Experiment with spirals.

   1. Build this script and try it out:

      :::{sidenote}
      This design got the nickname "squiral" because it's a **squ**are sp**iral**.
      :::

      ```{image} ../../../../img/looping/squirral-script.png
      :alt: "pen down; for(length)=(1) to (100){move(2Xlength) steps; turn clockwise (90) degrees}"
      :class: indent
      ```

   2. ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner.png) Make sure you can explain why the squiral spirals outward.

   3. Try switching the order of the 100 and the 1 in the `for` block in the squiral script. What is the result?

   4. Try changing the turning angle in the squiral script to other numbers such as 92, 126, etc.

   5. Change the inputs to `turn` and `move` to get as close as you can get to a smooth spiral:

      ```{image} ../../../../img/prog/spiral.png
      :alt: "spiral"
      :class: indent
      ```

3. :::{div}
   :class: saveAs

   <span class="text">"U1L3-Squiral"</span>![Save your work as U1L3-Squiral](../../../../img/icons/save-this-as.png)
   :::

4. Open your U1L3-Pinwheel project, and build a `nest squares` block that uses `for` and your `polygon` block to draw nested squares. Give it an input so that it will draw whatever {var}`number of squares` you specify, with each square larger than the previous:

   ```{image} ../../../../img/1-introduction/nested-squares.png
   :alt: "nested squares"
   :class: indent
   ```
::::

::::{if-time}
5. Build `nest polygons` that accepts the {var}`number of polygons` and the {var}`number of sides` for the polygons.

6. Build a script that draws 12 regular polygons, each with one more side than the previous one, as shown below.

   ```{image} ../../../../img/1-introduction/polygons.png
   :alt: "polygons: triangle through decagon"
   :class: indent
   ```

7. Predict what this script will do before you try it:

   ```{image} ../../../../img/1-introduction/nested-fors.png
   :alt: "for (tens) = (0) to (9){ for (ones) = (0) to (9){ say (join (tens) (ones)) for (0.3) secs}}"
   :class: indent
   ```

8. Build a script that counts down by 10 from 100 to 0 (that is, 100, 90, 80, etc.).

9. Below are two animations that use the `pinwheel` code with inputs. Find out how to create your own artistic animations.

   ```{image} ../../../../img/1-introduction/Blockswith-Inputs_img/pinwheelArray.gif
   :alt: "Array of pinwheels animation"
   :class: indent
   :height: 200px
   ```

   ```{image} ../../../../img/1-introduction/Blockswith-Inputs_img/PinwheelWreathAnimation.gif
   :alt: "Pinwheel wreath animation"
   :height: 200px
   ```

   :::{endnote}
   The following code may give you ideas about how to create animations. The `warp` block allows the drawing of the pinwheel all at once.

   ```{image} ../../../../img/1-introduction/Blockswith-Inputs_img/animationCode.png
   :alt: "forever{for(i)=(0) to (50){clear;warp{pinwheel, branches:(12) size:(50) backup:(i)}}}"
   :class: indent
   ```
   :::

10. ```{image} ../../../../img/1-introduction/mini-Albers-picture.png
    :alt: "mini-Albers-style picture"
    :class: imageRight
    :height: 180px
    ```

    Make sure your other work has been saved, then [![Click here to load a starter project. Then save it.](../../../../img/icons/load-save.png)](snap:prog/1-introduction/U1L3-mini-Albers.xml)\
    Experiment with the script. Could you change the sizes or colors to make it more interesting?
::::

::::::{for-you-to-do}
11. {anchor}`self-check-1`

    :::::{self-check}
    :standard: "AAP-2.J.1"

    Given the program code below, what will the output be?

    ```{image} ../../../../img/1-introduction/1-3-6-mystery-for-loop.png
    :alt: "for (i)=(1) to (4) {repeat (4) {move ((i)*(20)) steps; turn right (90) degrees}}"
    :class: indent
    ```

    ::::{choice}
    ```{image} ../../../../img/1-introduction/1-3-6-three-nested-squares.png
    :alt: "three nested squares"
    :class: noshadow
    ```

    :::{feedback}
    The pattern is not repeated the correct number of times.
    :::
    ::::

    ::::{choice}
    :correct:

    ```{image} ../../../../img/1-introduction/1-3-6-four-nested-squares.png
    :alt: "four nested squares"
    :class: noshadow
    ```

    :::{feedback}
    Correct! The shape correctly shows increasing steps with four iterations and proper turning.
    :::
    ::::

    ::::{choice}
    ```{image} ../../../../img/1-introduction/1-3-6-spiral-of-nested-squares.png
    :alt: "three nested squares, growing in a spiral"
    :class: noshadow
    ```

    :::{feedback}
    The pattern is not repeated the correct number of times.
    :::
    ::::

    ::::{choice}
    ```{image} ../../../../img/1-introduction/1-3-6-three-nested-triangles.png
    :alt: "three nested triangles"
    :class: noshadow
    ```

    :::{feedback}
    The shape does not show the correct turn angle.
    :::
    ::::
    :::::
::::::

:::{div}
:class: takeItTeaser

<img src="../../../../img/1-introduction/bh/Stage (16).png" alt="Albers-style nested squares" width="200">&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; <img src="../../../../img/1-introduction/bh/Stage (22).png" alt="Albers-style nested squares" width="200">&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; <img src="../../../../img/1-introduction/bh/Costume(4).png" alt="Albers-style nested squares" width="200">&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; <img src="../../../../img/1-introduction/bh/Costume(7).png" alt="Albers-style nested squares" width="200">
:::

:::::{take-it-further}
:::{div}
:class: list-upper-alpha

1. Find a way to use `for` to nest squares this way. Build your *block* with two inputs that let you specify how many squares the design will contain and how much bigger each square will be than the previous one.

   ```{image} ../../../../img/icons/tough-stuff.png
   :alt: "Tough Stuff"
   :class: imageRight
   ```

   ```{image} ../../../../img/1-introduction/concentric-squares.png
   :alt: "concentric squares"
   :class: indent
   :width: 219px
   :height: 170px
   ```
:::

```{image} ../../../../img/1-introduction/Josef_Albers's_painting_'Homage_to_the_Square',_1965.jpg
:alt: "painting-by-Josef-Albers"
:class: imageRight
:height: 150px
```

On the right is a painting by Josef Albers. He was interested in experimenting with variations of color within a "family" of similar colors. Snap! will let you make similar experiments.

::::{div}
:class: list-upper-alpha

2. What is the favorite color of the author of this activity?

3. If you didn't do the Take It Further activity based on this Kazimir Malevich picture ![painting-by-Malevich](../../../../img/1-introduction/Malevich-tiny.jpg) then [read it now](1-exploring-motion.md) to learn about Snap! features for *solid rectangles* and *color families*.

4. If you haven't already, do If There Is Time #10, which shows a simple version of this project idea.

5. Okay, now dig in.

   :::{div}
   :class: narrowpurple

   **Randomness:** The four examples above are different from the actual Albers picture in that they include occasional colors that aren't from the same family. This can make the pictures more interesting to someone who doesn't share Albers's interest in subtle differences in color. (Albers himself, in fact, had more color variation in other pictures of this type.) *Too much* randomness, though, can make the picture *less* interesting. Compare the last two examples above; the left one of those two is clearly based on the orange family, with rainbow-neighbors red and yellow, but the right one has violets, greens, oranges, a yellow—too much chaos, maybe. Look back at the Gossip project if you don't remember how to choose something special once out of six times, or once out of 14 times. Other random choices you can make are the number of squares, how much to shrink the size from one square to the next, and how much to move the corner of the next square horizontally and vertically (the picture is more interesting if those two numbers are different, so the smallest square isn't exactly in the center).
   :::

6. ![Tough Stuff](../../../../img/icons/tough-stuff-mini.png) ![Tough Stuff](../../../../img/icons/tough-stuff-mini.png) ![Tough Stuff](../../../../img/icons/tough-stuff-mini.png) This block is like the squiral, but instead of changing the input to `move`, it changes the input to `turn`:

   ```{image} ../../../../img/1-introduction/inspi.png
   :alt: "inspi repeat:(num) size:(size) angle:(angle) : for (i) = (1) to (num) {move (size) steps; turn ((i) * (angle)) degrees}"
   :class: indent
   ```

   1. Try sketching what it will draw with an angle of 2.

   2. Then build it, and try each of these tests:

      :::{sidenote}
      :size: big

      You can stop each test with the stop button (![stop button](../../../../img/1-introduction/stop_button.png)) when you're sure nothing new will happen, but don't decide that too quickly!
      :::

      ```{image} ../../../../img/1-introduction/inspi-tests.png
      :alt: "inspi with (1000,10,80), (1000,5,1), (1000,5,7), (1000,5,13), (1000,10,77)"
      :class: indent
      ```

   3. What's going on? Can you work out a theory to predict anything about the shape it draws for a particular angle input? (Don't click unless you need a big hint.)

      :::{dropdown} (Don't click unless you need a big hint.)
      Hint: Think about divisibility.
      :::
::::
:::::
