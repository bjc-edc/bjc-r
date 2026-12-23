# Self-Check: `Tree` Variations

:::{learn}
**On this page,** you will determine what changes to the `tree` code would produce specific changes to the resulting image.
:::

All of the images in the Self-Check Questions below are based on variations of this recursive `tree` procedure.

:::{comment}
MARY: Images and alt-text need to be redone. --MF, 6/19/20
:::

```{image} ../../../../img/7-recursion/quiztree.png
:alt: "tree level: (level #) size: (size #){ if (level=1) { move (size) steps move(-1*size) steps} else{ move (size) steps turn counterclockwise (15) degrees tree level: (level-1) size: (size*0.75) turn clockwise(15) degrees turn clockwise(15) degrees tree level: (level-1) size: (size*0.75) turn counterclockwise (15) move(-1*size) steps } }"
:class: indent
```

```{image} ../../../../img/7-recursion/tree-level5.jpg
:alt: "output of 'tree level: (5) size: (100)' Upwards facing tree with trunk and four levels of branches"
:class: indent noshadow
```

:::::{for-you-to-do}
1. {anchor}`self-check-1`

   ::::{self-check}
   ```{image} ../../../../img/7-recursion/tree-variation-slanted.jpg
   :alt: "Tree with trunk and four levels of branches swaying to the left"
   :class: imageRight noshadow
   ```

   What was changed in the code?

   :::{choice} The turn amount between branches
   :correct:

   Correct!
   :::

   :::{choice} The scaling factor (how much the length decreases each time)
   Notice how the branches are now tilted differently from those in the original image.
   :::

   :::{choice} Additional recursive calls to the function and additional `turn` blocks
   There are still the same number of branches at each stage.
   :::
   ::::

2. {anchor}`self-check-2`

   ::::{self-check}
   ```{image} ../../../../img/7-recursion/tree-variation-extra-branches.jpg
   :alt: "Tree with four branches instead of two splitting at each level"
   :class: imageRight noshadow
   ```

   What was changed in the code?

   :::{choice} The turn amount between branches
   We did change angles here, but those are not the only changes we made. Where did those extra branches come from?
   :::

   :::{choice} The scaling factor (how much the length decreases each time)
   The branch lengths look pretty similar to the original.
   :::

   :::{choice} Additional recursive calls to the function and additional `turn` blocks
   :correct:

   Correct! There are now five recursive calls (branches).
   :::
   ::::

3. {anchor}`self-check-3`

   ::::{self-check}
   ```{image} ../../../../img/7-recursion/tree-variation-longer-and-longer-branches.jpg
   :alt: "Tree with longer and longer branches"
   :class: imageRight noshadow
   ```

   What was changed in the code?

   :::{choice} The turn amount between branches
   The angles look pretty similar to the original.
   :::

   :::{choice} The scaling factor (how much the length decreases each time)
   :correct:

   Right! At each stage, the branches are getting longer.
   :::

   :::{choice} Additional recursive calls to the function and additional `turn` blocks
   There are the same number of branches, and the angles haven't changed.
   :::
   ::::

4. {anchor}`self-check-4`

   ::::{self-check}
   ```{image} ../../../../img/7-recursion/tree-variation-same-size-branches.jpg
   :alt: "Tree with same-size branches"
   :class: imageRight noshadow
   ```

   What was changed in the code?

   :::{choice} The turn amount between branches
   The angles look pretty similar to the original.
   :::

   :::{choice} The scaling factor (how much the length decreases each time)
   :correct:

   Right! At each stage, the branches are staying the same length, rather than shrinking.
   :::

   :::{choice} Additional recursive calls to the function and additional `turn` blocks
   There are the same number of branches, and the angles haven't changed.
   :::
   ::::

5. {anchor}`self-check-5`

   ::::{self-check}
   ```{image} ../../../../img/7-recursion/tree-variation-right-angle-branches.jpg
   :alt: "Tree with right angle branches"
   :class: imageRight noshadow
   ```

   What was changed in the code?

   :::{choice} The turn amount between branches
   :correct:

   Correct! The turning angles are 90 degrees in this case.
   :::

   :::{choice} The scaling factor (how much the length decreases each time)
   It's a bit hard to tell, but the scale factor is the same as the original.
   :::

   :::{choice} Additional recursive calls to the function and additional `turn` blocks
   There are the same number of branches in this tree.
   :::
   ::::
:::::
