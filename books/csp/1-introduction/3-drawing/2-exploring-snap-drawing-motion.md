# Angles and Turning

:::{learn}
**On this page,** you will learn about sprite turning angles, which are needed for drawing polygons. For starters, you'll draw various asterisks, like these:

```{image} ../../../../img/1-introduction/Three-spokes.png
:alt: "asterisk with three spokes"
:class: indent
```

![asterisk with five spokes](../../../../img/1-introduction/Five-spokes.png) ![asterisk with eight spokes](../../../../img/1-introduction/Eight-spokes.png)
:::

When you were trying to draw an equilateral triangle on the previous page, you might have tried code like this:

```{image} ../../../../img/1-introduction/half-hex-code.png
:alt: "repeat (3) {move (100) steps; turn right (60) degrees}"
:class: indent
```

and seen a result like this: ![three sides of a regular hexagon](../../../../img/1-introduction/half-hex-pic.png)\
It's common to try this if you've learned that the angles in an equilateral triangle are all 60 degrees. However, the angle that the *sprite* needs to turn to make a triangle is actually 120 degrees, and it's important to understand why that is and how to find the correct angle for other polygons (five-sided, eleven-sided, etc.).

:::::{for-you-to-do}
1. [![Click here to load a starter project. Then save it.](../../../../img/icons/load-save.png)](snap:prog/1-introduction/U1L3-AngleExperiments1.xml)

2. Perform the four experiments (A-D), and read the comments attached to each one. As you do, talk with your partner about what you see and why it happens.

3. Then, experiment with the last script (shown right):

   ```{image} ../../../../img/1-introduction/angles-and-turning.png
   :alt: "repeat (2): {move (100) steps, move (-100) steps, turn (180) degrees}"
   :class: imageRight
   ```

   1. Experiment with a *quarter* turn (`turn` 90 degrees instead of 180). Adjust the number of repetitions (the number you give to `repeat`) until you get the sprite to finish facing the same way it started.

      ```{image} ../../../../img/1-introduction/U1ImageVideoAddendum_img/U1L3P2-AngleExperiment-4.gif
      :alt: "animation of drawing an asterisk with four spokes"
      :class: indent
      :height: 150px
      ```

   2. Experiment with a *tenth* of a turn (`turn` 36 degrees). What input must you give to `repeat` to get the sprite to finish facing the same way it started?

   3. *Without trying it on the computer,* figure out what turning angle to use for a five-spoke asterisk. Make sure your partner agrees.

   4. Then, try the experiment.

4. ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner.png) Describe what you've learned about turning angles.

5. At the top of the page you were thinking about triangles. As a step in that direction, make a three-spoke asterisk.

   ::::{endnote}
   :::{dropdown} Click for a hint.
   ```{image} ../../../../img/1-introduction/3-point-asterisk.gif
   :alt: "image of three spoke asterisk being drawn slowly with the sprite tracing out a different color in each third"
   :class: indent
   ```
   :::
   ::::
:::::

:::{take-note}
A 360° turn is a full turn. Half of that (180°) is a half turn. A fourth of 360° ![360-divided-by-4-with-result-90](../../../../img/1-introduction/360-divided-by-4-with-result-90.png) is a quarter turn. You don't have to do the division yourself. Snap! can compute it for you. You can use ![turn-360-divided-by-7-degrees](../../../../img/1-introduction/turn-360-divided-by-7-degrees.png) or ![turn-360-divided-by-3-degrees](../../../../img/1-introduction/turn-360-divided-by-3-degrees.png) to get a seventh of a turn or a third of a turn.
:::

![Pair Programming Swap](../../../../img/icons/pair-programming-swap.png)

At the beginning of this page, you knew that to make a triangle you need 120° turns, but maybe you weren't sure why. Now you know why a *three-spoke asterisk* takes 120° turns, but what does that have to do with triangles?

::::{for-you-to-do}
6. Try different negative input values for the `move` {var}`-100` `steps` block (first -90, then -50, then -10), and do some of the turning experiments (above) with each value. Does this change the values needed for the `repeat` or `turn` blocks? These pictures are called "pinwheels."

7. [![Click here to load a starter project. Then save it.](../../../../img/icons/load-save.png)](snap:prog/1-introduction/U1L3-AngleExperiments2.xml)\
   Now, run script (A) in the file and experiment:

   1. Change the inputs in script A to draw an asterisk with:

      :::{div}
      :class: list-lower-roman

      1. 5 branches
      2. 8 branches
      3. 3 branches
      :::

   2. Make a copy of the three-branch script you built (right-click or control-click the script, and choose "duplicate").

      :::{div}
      :class: list-lower-roman

      1. In the copy, remove the `move` {var}`-100` `steps` block.
      2. What does this new script do?
      :::

   3. Make another copy of the three-branch script you built, and then:

      :::{div}
      :class: list-lower-roman

      1. Change it to a four-branch script.
      2. Remove the `move` {var}`-100` `steps` block again.
      3. What does this new script do?
      :::
::::

::::{take-note}
<strong>Debugging with ![say for](../../../../img/2-complexity/Debugging/say-for-secs-block.png)</strong>

You can use `say for` to get information about the state of your program while it's running.

This animation shows how to use `say for` to determine the bug in code that is supposed to draw a rectangle. Notice how `say for` makes the program pause and gives you information to help you identify the source of error.

:::{dropdown} This animation
```{image} ../../../../img/2-complexity/Debugging/say-for-in-rectangle.gif
:alt: "Animation on how to use say for blocks for debugging an erroneous rectangle construction."
:class: indent
```
:::
::::

:::{if-time}
8. Script B in the same file shows how you can make a 60-branch script behave like the second hand of a clock. Try it out.

   - ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner-mini.png)Be sure you are able to explain *how* this script does what it does.

   - Why is the change in pen color and size useful here?

     ```{image} ../../../../img/1-introduction/turning-angle-clock.png
     :alt: "clear;repeat(60){set pen color to (black); set pensize to (1); move (100) steps; wait (1) secs; set pen color to (white); set pensize to (3); move (-100) steps; turn clockwise(360/60) degrees}"
     :class: indent
     ```
:::

::::::{for-you-to-do}
9. {anchor}`self-check-1`

   :::::{self-check}
   What shape would the following script draw?

   ```{image} ../../../../img/1-introduction/pentagon-draw-script.png
   :alt: "clear; pen down; repeat (5) {move (100) steps; turn right (360-divided-by-5) degrees}"
   :class: indent
   ```

   ::::{choice}
   :correct:

   ```{image} ../../../../img/1-introduction/pentagon-with-sprite.png
   :alt: "pentagon"
   :class: noshadow
   ```

   :::{feedback}
   Correct! The turn angles, number of steps, and number of turns needed to make this shape matches the script.
   :::
   ::::

   ::::{choice}
   ```{image} ../../../../img/1-introduction/five-branch-asterisk.png
   :alt: "asterisk with five branches"
   :class: noshadow
   ```

   :::{feedback}
   This shape requires the sprite to move backwards in addition to moving forward.
   :::
   ::::

   ::::{choice}
   ```{image} ../../../../img/1-introduction/five-sides-not-closed.png
   :alt: "figure with five sides, but not a closed polygon"
   :class: noshadow
   ```

   :::{feedback}
   The turn angles needed to make this shape do not match the script.
   :::
   ::::

   ::::{choice}
   ```{image} ../../../../img/1-introduction/circle-with-sprite.png
   :alt: "circle"
   :class: noshadow
   ```

   :::{feedback}
   The number of turns, turn angles, and number of steps moved needed to make this shape does not match the script.
   :::
   ::::
   :::::
::::::

:::{div}
:class: takeItTeaser

![art loosely inspired by Alma Thomas](../../../../img/1-introduction/alphie-small.png)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; <img src="../../../../img/1-introduction/Thomas/Stage (19).png" alt="art loosely inspired by Alma Thomas">&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; <img src="../../../../img/1-introduction/Thomas/Stage (16).png" alt="art loosely inspired by Alma Thomas">&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; ![art loosely inspired by Alma Thomas](../../../../img/1-introduction/painted-small.png)
:::

:::::{take-it-further}
```{image} ../../../../img/1-introduction/GraphicArt_img/alma-big.jpg
:alt: "Alma Thomas painting"
:class: imageRight
:height: 200px
```

::::{div}
:class: list-upper-alpha

1. At the right is a painting by Alma Thomas. See what it inspires you to do.\
   **It's your art. Take liberties.**

   :::{dialogue}
   <strong>Omar:</strong> It looks like a map. Houses on the left, the town center on the right, with City Hall and the fire station and the mall.

   <strong>Jasmine:</strong> Maybe. To me the part on the left looks a little like a fingerprint, and the part on the right is clearly a person facing right, with her nose up against the right edge, halfway down.

   <strong>Morgan:</strong> Never mind what it looks like. How are *we* going to make something that looks *like it?*

   <strong>Jasmine:</strong> Parts of it look like curved, thick dotted lines. We could do something like this:

   ```{image} ../../../../img/1-introduction/betty-code.png
   :alt: "set color to (brown square); set pen size to (10); set (flat line ends) to (True); repeat (10) {pen down; move (15) steps; pen up; move (5) steps; turn right (5) degrees}"
   :class: indent
   ```

   ![sprite draws curved thick dotted line](../../../../img/1-introduction/betty-line.png)

   But I'm not sure how to get a bunch of those to fit together.

   <strong>Morgan:</strong> Randomness is your friend. Let's make a bunch of your lines, all different, and just point them in different directions.

   ```{image} ../../../../img/1-introduction/alphie-dotted.png
   :alt: "dotted line definition: set pen color to (brown square); set pen size to (10); set (flat line ends) to (True); repeat (pick random (8) to (20)): {pen down; move (pick random (10) to (20)) steps; pen up; move (pick random (1) to (8)) steps; turn right (pick random (-10) to (20)) degrees}"
   :class: indent
   ```

   ```{image} ../../../../img/1-introduction/alphie-lines.png
   :alt: "repeat (10): {dotted line; point towards (center); turn right (pick random (-90) to (90) degrees}"
   :class: indent
   ```

   ```{image} ../../../../img/1-introduction/alphie-pic.png
   :alt: "picture of several connected irregular dotted lines"
   :class: indent
   ```

   <strong>Jasmine:</strong> Wow! That's very cool.

   <strong>Morgan:</strong> Nothing like what it's supposed to look like, though.

   <strong>Jasmine:</strong> What do you mean, "supposed"? Go read the boldface line up above this blue box again.

   <strong>Morgan:</strong> Yeah, I know, but "take liberties" doesn't mean "take whatever happens on your first try." I have another idea. We've been thinking of Thomas's picture as brown boxes on a white background, but it's actually more brown than white. What if we start with a brown background and draw white lines on it?

   <strong>Omar:</strong> What about that town center on the right?

   <strong>Jasmine:</strong> It's not a map. But to make you happy, when drawing white lines over toward the right, we can make them thicker, so the right part will have more white space than the left part.

   <strong>Morgan:</strong> Uh oh... If you look carefully at the original picture, the brown boxes aren't all the same shade of brown.

   <strong>Jasmine:</strong> Morgan, you worry too much. But to make *you* happy, once we have the space divided into brown regions, we can ![fill](../../../../img/1-introduction/fill.png) some of them in different colors.

   <strong>Omar:</strong> Hey! Gang! Remember we imported that crayon library? Guess what! There's a "World Map" library, too! And it makes "watercolor" maps like this:

   ```{image} ../../../../img/1-introduction/water.png
   :alt: "vague map of a town"
   :class: indent
   ```

   And then I went over every dot on the stage using ![(brightness) at (myself)](../../../../img/1-introduction/my-brightness.png) and ![(hue) at (myself)](../../../../img/1-introduction/my-hue.png) to decide whether to make each dot white or brown:

   ```{image} ../../../../img/1-introduction/painted.png
   :alt: "same vague map of a town but now in brown and white"
   :class: indent
   ```
   :::

2. What did Alma Thomas intend by her painting: a map, a fingerprint, or something else? Do some research.
::::
:::::
