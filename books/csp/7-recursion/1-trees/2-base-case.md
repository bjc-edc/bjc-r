# The Base Case

:::{learn}
**On this page,** you will learn how to stop recursion from going on forever.
:::

It seemed to make sense to replace all the look-alike numbered tree scripts with a single recursive script with the same structure:

```{image} ../../../../img/7-recursion/tree-2-script.png
:alt: "tree 2, size: (size #) { move (size) steps turn counterclockwise (25) degrees tree 1, size: (size ✕ 0.65) turn clockwise (25) degrees turn clockwise(35) degrees tree 1 size: (size ✕ 0.85) turn counterclockwise (35) degrees move(-1 ✕ size) steps }"
:class: indent
:height: 230px
```

<img src="../../../../img/7-recursion/tree-3-script.png" alt="tree 3, size: (size #) { move (size) steps turn counterclockwise (25) degrees tree 2, size: (size ✕ 0.65) turn clockwise (25) degrees turn clockwise(35) degrees tree 2 size: (size ✕ 0.85) turn counterclockwise (35) degrees move(-1 ✕ size) steps }" height="230"> <span style="padding-right: 1em; padding-left: 1em; font-size: 36px;">→</span> <img src="../../../../img/7-recursion/tree-nobase.png" alt="tree, level: (level #) size: (size #){ move (size) steps turn counterclockwise (25) degrees tree, level: (level - 1) size: (size ✕ 0.65) turn clockwise (25) degrees turn clockwise (35) degrees tree, level: (level - 1) size: (size ✕ 0.85) turn counterclockwise (35) degrees move(-1 ✕ size) steps }" height="230">

But it didn't work:

```{image} ../../../../img/7-recursion/treebug.gif
:alt: "Tree drawing never terminates, stuck at a single branch"
:class: indent noshadow
```

::::{dialogue}
<strong>Jasmine:</strong> I ran `tree, level 9 size 50`, but look what happened. What's going wrong?

<strong>Morgan:</strong> It never stops!

<strong>Omar:</strong> After it turns to the left, it should make a smaller tree, but then it's *supposed* to finish and turn to the right and do a tree there too.

<strong>Jasmine:</strong> Yeah! It's not making it to the right side at all.

<strong>Omar:</strong> Hmmm, in each recursive call to `tree`, the sprite draws smaller and smaller left branches until it seems to be just spinning around in one place. It never turns right to finish the tree it's working on.

<strong>Morgan:</strong> Hey look! The `tree 1` block is different from the others; it just draws a line, *no branches*, and it puts the sprite back where it started.

:::{div}
:class: stagedir

*Morgan points to the `tree 1` code and to the figure it draws.*

```{image} ../../../../img/7-recursion/tree1.png
:alt: "tree 1 size:(size#){move(size) steps; move(-1*size) steps}"
:class: indent
```

```{image} ../../../../img/7-recursion/tree-level1.png
:alt: "tree1 result: Trunk of tree drawn"
:class: indent noshadow
```
:::

<strong>Jasmine:</strong> So our recursive `tree` block has to do something *different* at the lowest level!

<strong>Omar:</strong> Yup! It has to draw just a line without adding another branch.
::::

{anchor}`vocab-1`

:::{vocab}
:size: full

\: **Base Case**

This different version for the lowest level of a recursive script is called the **base case**.
:::

::::::{for-you-to-do}
1. Correct the recursive `tree` block from the bottom of the previous page so that it includes a base case to stop the script from calling itself forever.

   :::::{endnote}
   ::::{dropdown} Click for a hint.
   On [Unit 3 Lab 1 Page 3: Using Abstraction to Nest Triangles](../../3-lists/1-abstraction/3-fractal-art-recursive.md), you only drew the `nested` triangle if {var}`size` > 9. That is one way to stop the recursion from going on forever. Click here if you need a bigger hint.

   :::{dropdown} Click here if you need a bigger hint.
   Here are two ways you could correct the recursive `tree` block. There are more. Use whatever makes most sense to you.

   ```{image} ../../../../img/7-recursion/logic-inside-recursive-tree-v1.png
   :alt: "if(level=1){move(size) steps; move(-1*size) steps}else{...Build more branches...}"
   :class: indent
   :width: 405px
   :height: 363px
   ```

   ```{image} ../../../../img/7-recursion/logic-inside-recursive-tree-v2.png
   :alt: "move(size) steps; if(level>1){...Build more branches...}; move(-1*size) steps"
   :class: indent
   :width: 405px
   :height: 339px
   ```
   :::
   ::::
   :::::

2. Test your code: Run `tree, level: 9 size: 50`. If it is working properly, you should get a result like this.

   ```{image} ../../../../img/7-recursion/tree-level9.jpg
   :alt: "Tree with trunk and 8 levels of branches"
   :class: indent noshadow
   ```
::::::

:::{take-note}
```{image} ../../../../img/icons/take-turns-speaking-mini.gif
:alt: "Take turns speaking"
:class: imageRight
```

*Recursive* blocks call themselves. In order for them to finish, there must be some special case in which they *don't* call themselves. That is the *base case*, a simpler version of the block's script that doesn't call the block itself.

There is usually a conditional with two cases: a *base case* for the lowest level that stops the recursion from going on forever and a *recursive case* that calls the block itself at lower levels until it reaches the base case.

If a block keeps recursively calling itself forever (as when the sprite was just spinning around in one place), that's a bug, and we say the program is stuck in an *infinite loop*.
:::

::::{for-you-to-do}
3. ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner.png)Look at your corrected recursive `tree` script. Identify the *base case* and the *recursive case*, and discuss how recursion works in this script.

4. Does `tree` run in reasonable or unreasonable time? You could think this out, you could try timing the script for levels 8 through 12, or you could create a global {var}`count` variable and add one to it first thing in the `tree` block in order to record the number of times that the procedure is called for trees of different levels.

   :::{endnote}
   You learned about reasonable and unreasonable time in [Unit 5 Lab 3: Classifying Algorithms](../../5-algorithms/old/3-timing-experiments/3-classifying-algorithms.md).
   :::
::::
