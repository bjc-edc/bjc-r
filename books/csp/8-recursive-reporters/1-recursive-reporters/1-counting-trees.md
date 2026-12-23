# Counting Trees

:::{todo}
PG: Generic editing: Beta doesn't have a consistent name. Sometimes Betty, sometimes Jasmine. General comment: I don't feel like we've settled on a goal and really crafted a sequence to reach it. I think we're showing off all sorts of things that can be done with recursion, rather than thinking about how to /teach/ recursion and structuring this so that the student really becomes the master. This page: I basically like this, but I feel it is less focused on helping a kid write a recursive reporter than on the mathematics. Morgan's solution and the first four lines of the TOL are clever but, for our purposes, irrelevant. Worse, if we want to build a power of 2 block, we should teach how to do /that/ recursively. The method here (last two lines of TOL) does, sort of, do that, but because the focus is elsewhere (and we never draw it back), it is likely to be special purpose. We don't see the right abstraction, Morgan's "one less than a power of 2."

BH to sort out this feedback from Tim Matthies : [Post2](https://piazza.com/class/h8yx482idav52y?cid=2024) --MF, 6/17/20

Mary to consider: [Post1](https://piazza.com/class/h8yx482idav52y?cid=2025)
:::

:::{learn}
**In this lab,** you will develop recursive reporters.

**On this page,** you will explore a procedure for counting the segments in a fractal tree, and re-build it recursively.
:::

In Unit 7, you built [recursive trees](../../7-recursion/1-trees/1-recursive-tree.md). Each tree is made up of line segments.

::::{for-you-to-do}
```{image} ../../../../img/7-recursion/tree-level9.jpg
:alt: "picture of fractal tree"
:class: imageRight noshadow
```

1. Open your "U7L1-Tree" project. How many line segments are in a tree of each level? Complete this table. (You can count by eye or have Snap! count for you.)

   :::{div}
   :class: bjc-table center bordered

   | {var}`level` | {var}`segment count` |
   | --- | --- |
   | 1 | 1 |
   | 2 | 3 |
   | 3 | &nbsp; |
   | 4 | &nbsp; |
   | 5 | &nbsp; |
   | 6 | &nbsp; |
   :::

2. ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner.png) How does the number of segments in one level compare to the number of segments in the previous level?

3. Build a block whose input is a tree number and whose output is the number of segments in that level:

   ```{image} ../../../../img/8-recursive-reporters/treecounter.png
   :alt: "segments in tree (7) reporting 127"
   :class: indent
   ```
::::

::::{dialogue}
:::{div}
:class: stagedir

Morgan and Jasmine discuss the code they created.
:::

<strong>Morgan:</strong> I noticed a pattern in the table. Each number of segments is one less than a power of 2.

<strong>Jasmine:</strong> What does your code look like?

<strong>Morgan:</strong> I used a `for` loop to build the power of 2, then I subtracted 1 at the end:

:::{div}
:class: stagedir

![segments in tree(n){script variables(answer); set(answer) to (1); for (i=1 to n){set(answer) to (answer*2)} report(answer-1)}](../../../../img/8-recursive-reporters/alphiecode.png)
:::

<strong>Morgan:</strong> At the end, the `report` block sends the final value. I put the last math operation there.

<strong>Jasmine:</strong> Wow. Mine looks a lot different! I made the code look like the code for `tree`.

<strong>Morgan:</strong> Interesting... but I don't get it.

<strong>Jasmine:</strong> Look back at the code for `tree`. We used *recursion*. We built a segment, turned, called `tree` to build a smaller tree, turned again, and then called `tree` again to build another, smaller tree.

<strong>Morgan:</strong> Cool! We can think about how that algorithm works to write the `segments in tree` reporter recursively. But we can ignore all the moving and turning parts, right? Let me give this a shot.

<strong>Jasmine:</strong> Right! And don't forget: *base cases are important!*
::::

You've built and worked with recursive *command* blocks. Recursion can also be used in *reporters*.

::::{for-you-to-do}
4. If you haven't yet, build a **recursive reporter** that reports the number of segments in a tree of level {var}`n`.

   :::{endnote}
   Remember that you need to click "Apply" before you can use your block recursively in the Block Editor.
   :::
::::

:::{todo}
The following is all from a second page and needs to be properly integrated by Mary. --MF, 6/17/20
:::

:::{todo}
PG: Drastic change, based on whatever we do with "counting branches" (not trees—there's only one tree), this should change. The reporter is so special-purpose, whereas a n^m block is both /less/ complex (more straightforward) and /more/ generally useful, e.g., for counting the triangle's children.

- I had written n^m into [U2 Math Tools](../../2-complexity/4-making-computers-do-math/2-math-predicates.md), but it's now a primitive. --MF, 4/5/19
:::

Here's Jasmine's code for the `segments in tree` function:

```{image} ../../../../img/8-recursive-reporters/bettycode.png
:alt: "segments in tree(n){if(n=1){report(1)}else{report(1+2*segments in tree(n-1))}}"
:class: indent
```

:::{take-note}
The `report` block only connects to the blocks *above* it. That's because `report` returns the result of its input slot, immediately, as the output of the `segments in tree` reporter block. No further code is executed in a reporter after a `report` block.
:::

::::{for-you-to-do}
5. ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner-mini.png) What is the base case condition? What does the program do in that case? Why is the base case necessary?

6. The `tree` command had two recursive calls, but this code has only one. Why?

7. :::{sidenote}
   :size: big

   Re-read the code for the triangle fractal, and use it to help you build this recursive reporter.
   :::

   [In Unit 7](../../7-recursion/2-projects/1-triangle-fractal.md), you built a `triangle fractal` block. Build a block that reports the *total number of triangles* formed in a level {var}`n` triangle fractal:

   ```{image} ../../../../img/8-recursive-reporters/trianglecounter.png
   :alt: "triangles in level (5) fractal reporting 121"
   :class: indent
   ```

8. :::{div}
   :class: saveAs

   <span class="text">"U8L1-Recursive-Reporters"</span>![Save your work as U8L1-Recursive-Reporters](../../../../img/icons/save-this-as.png)
   :::
::::

:::{todo}
Do we need this commented out content? --MF, 6/22/20
:::
