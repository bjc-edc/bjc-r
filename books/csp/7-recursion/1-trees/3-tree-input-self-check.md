# Self-Check: `Tree` Inputs

:::{learn}
**On this page,** you will consider how changes to the input arguments for `tree` impact the resulting drawing.
:::

Each of these questions refer to this version of the `tree` block and this script that calls it. Notice the circled blank {var}`level` input slot in the `tree` block in the calling script. Also, inside the `tree` script, the turning angles and size scaling factors have been changed so that the left and right branches are the same, making the pictures of trees easier to understand.

:::{comment}
MARY: Images and alt-text need to be redone. --MF, 6/19/20
:::

```{image} ../../../../img/7-recursion/quiztree.png
:alt: "tree level: (level #) size: (size #){ if (level=1) { move (size) steps move(-1*size) steps} else{ move (size) steps turn counterclockwise (15) degrees tree level: (level-1) size: (size*0.75) turn clockwise(15) degrees turn clockwise(15) degrees tree level: (level-1) size: (size*0.75) turn counterclockwise (15) move(-1*size) steps } }"
:class: indent
```

```{image} ../../../../img/7-recursion/tree-size-100-call.png
:alt: "go to x:(0) y:(-140) clear point in direction(0) pen down tree level: ( ) size: (100) (Note: the 'level' input to the 'tree' block is circled in red.)"
:class: indent
```

:::::{for-you-to-do}
1. {anchor}`self-check-1`

   ::::{self-check}
   ```{image} ../../../../img/7-recursion/tree-level5.jpg
   :alt: "A tree with trunk and four levels of branches"
   :class: imageRight noshadow
   ```

   If this picture is drawn, what number must be in the {var}`level` input slot of the `tree` procedure?

   :::{choice} 6
   How many different sizes of line segment are in the picture?
   :::

   :::{choice} 1
   How many different sizes of line segment are in the picture?
   :::

   :::{choice} 5
   :correct:

   Nice! There are indeed five different levels present in the tree.
   :::

   :::{choice} 4
   How many different sizes of line segment are in the picture?
   :::
   ::::

2. {anchor}`self-check-2`

   ::::{self-check}
   What would happen if you changed the input {var}`size` to be -100? (Don't use Snap!. The point is to think about it.)

   :::{choice} The program will never stop running and a lot of different branches will be drawn.
   The program will stop. Try running walking through the function step-by-step using the given inputs.
   :::

   :::{choice} It will never stop running and only a single branch will be drawn.
   The program will stop. Try running walking through the function step-by-step using the given inputs.
   :::

   :::{choice} It will work just as if the {var}`size` were positive 100.
   Not quite. What happens when we plug in a negative value to the `move` block?
   :::

   :::{choice} The image will be flipped upside down but will otherwise look the same.
   :correct:

   Nice! Inputting negative values to the move block will make the sprite move *backwards*.
   :::

   :::{choice} Nothing will be drawn.
   Something will be drawn. Try running walking through the function step-by-step using the given inputs.
   :::
   ::::

3. {anchor}`self-check-3`

   ::::{self-check}
   What would happen if you changed the input {var}`level` to be -4? (Don't use Snap!. The point is to think about it.)

   :::{choice} The program will never stop running, but it will draw a tree-looking tree with more and more smaller and smaller branches.
   It's true that the program will never stop running. Try walking through the code step-by-step to see exactly what it draws.
   :::

   :::{choice} It will never stop running, and the picture will be a leftward spiral with the sprite spinning around in midair.
   :correct:

   Correct! The function will never hit the `level = 1` case, and will only ever make the left-branch call to itself.
   :::

   :::{choice} It will work just as if the {var}`level` were positive 4.
   Will the recursion ever reach level 1?
   :::

   :::{choice} The image will be flipped upside down but will otherwise look the same.
   Does the {var}`level` input affect the `move` blocks?
   :::

   :::{choice} Nothing will be drawn.
   Something will be drawn.
   :::
   ::::

4. ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner.png)How would you change the definition of `tree` so that it doesn't get stuck in an infinite loop even with a negative input for {var}`level`?
:::::
