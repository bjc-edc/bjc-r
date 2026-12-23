# Triangle Fractal

:::{learn}
**In this lab,** you will create several recursive, fractal-drawing procedures.
:::

:::{sidenote}
This shape is called a "[Sierpinski (sher-PIN-ski) gasket](https://duckduckgo.com/?q=Sierpinski+gasket&iax=1&ia=images)."
:::

```{image} ../../../../img/7-recursion/triangle-fractal.gif
:alt: "triangle fractal animation levels 1 to 8"
:class: indent noshadow
```

:::::{for-you-to-do}
1. Open your project "U3L1-FractalArt"; save it as "U7L2-TriangleFractal".

   ::::{endnote}
   You created the `nested triangle` block in [Unit 3 Lab 1 Page 3: Using Abstraction to Nest Triangles](../../3-lists/1-abstraction/3-fractal-art-recursive.md).

   :::{dropdown} See a reminder of how it's built.
   ```{image} ../../../../img/7-recursion/nested-triangle-script.png
   :alt: "nested triangle, (size) { if (size > 9) { repeat (3) { move (size) steps nested triangle, (size / 2) turn (120) degrees } } }"
   :class: indent
   ```
   :::
   ::::

2. Run <img src="../../../../img/7-recursion/old-nested-triangle.png" alt="nested triangle, size: (175)" class="noshadow">. Then look inside the block and remind yourself and your partner how it works.

3. **Predict** how the shape will change if you change the 9 in <img src="../../../../img/7-recursion/size-gt-9.png" alt="(size)&gt;(9)" class="noshadow"> to 2 and run the instruction again. Then try it and see if it does what you expect.

   :::{endnote}
   The `warp` block (in the yellow Control palette) makes the script inside it run faster by not letting any other scripts run or updating the display until it's finished.

   ```{image} ../../../../img/7-recursion/warped-175.png
   :alt: "warp{nested triangle, size:(175)}"
   :class: indent
   ```
   :::

4. Then set the value from 2 back to 9.
:::::

The expression <img src="../../../../img/7-recursion/size-gt-9.png" alt="(size)&gt;(9)" class="noshadow"> sets the *base case* of the recursion in the `nested triangle` block. But using the {var}`size` input to control the depth of the recursion isn't very satisfactory. For example, when you tried <img src="../../../../img/7-recursion/old-nested-triangle.png" alt="nested triangle, size: (175)" class="noshadow"> you may have thought, "That's an interesting picture, but it's too big to fit on the stage. Let me try size 100 instead." If you actually tried it, were you disappointed in the result?

:::{for-you-to-do}
5. If you didn't try it then, try it now.
:::

You already know a better way to control the recursion: have another input, {var}`level`, to control the depth of the recursion separately from the overall size of the picture. That's what you did in the tree fractal.

:::{for-you-to-do}
6. Make a block <img src="../../../../img/7-recursion/tri-fract-block.png" alt="triangle fractal, level: ( ) size: ()" class="noshadow">. You can use the code of your existing `nested triangle` block as a starting point.

7. Try several `triangle fractal` drawings, all with {var}`size` 100, but with values of {var}`level` from 1 up to 10. Make sure they do what you expected.

8. Generalize your procedure by adding an input:

   ```{image} ../../../../img/7-recursion/poly-fract.png
   :alt: "polygon fractal, level: ( ) number of sides: ( ) size: ()"
   :class: indent
   ```

   .
:::
