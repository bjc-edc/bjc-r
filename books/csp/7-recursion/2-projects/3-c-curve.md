# Lévy C-Curve Fractal

:::{learn}
**On this page,** you will use recursion to draw the Lévy C-curve.
:::

:::{sidenote}
Lévy is pronounced lay-VEE.
:::

As in the snowflake algorithm, the base case for the Lévy C-curve is a single line segment:

```{image} ../../../../img/7-recursion/c-curve-level01.jpg
:alt: "Lévy C-Curve Level 1: just a straight line segment"
:class: indent noshadow
```

```{image} ../../../../img/7-recursion/c-curve-level01-block.png
:alt: "C-curve, level: (1) size: (150)"
:class: indent
```

At each next level, the algorithm draws two copies of the previous level, some percentage of the length of the previous level, and arranged in a right angle as shown below. (As before, the red shows a smaller version of the previous level.) You'll have to figure out how much smaller the {var}`size` input should be in the recursive calls.

```{image} ../../../../img/7-recursion/c-curve-level02.jpg
:alt: "Lévy C-Curve Level 2: segment broken into two segments that meet at a right angle in the middle"
:class: indent noshadow
```

```{image} ../../../../img/7-recursion/c-curve-level02-block.png
:alt: "C-curve, level: (2) size: (150)"
:class: indent
```

::::::{for-you-to-do}
1. ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner.png) The original line is replaced by two other lines. Together, the three would form a right triangle with the original line as the hypotenuse. Given that, what are the lengths of the legs (the two lines shown)?

   :::::{endnote}
   ::::{dropdown} Click for a hint.
   If the hypotenuse (the base case length) is {var}`size`, what length must be given to the recursive call? Need another hint?

   :::{dropdown} Need another hint?
   Use the Pythagorean formula: $a^2 + b^2 = c^2$.
   :::
   ::::
   :::::
::::::

In the third level, the sprite again replaces each straight line with a pair of lines for a total of four smaller lines. Notice that the second and third lines form one long line. The red color here makes that visible. Your version should be all one color for now.

```{image} ../../../../img/7-recursion/c-curve-level03.jpg
:alt: "Lévy C-Curve Level 3: two short sides and one long side of a rectangle formed"
:class: indent noshadow
```

```{image} ../../../../img/7-recursion/c-curve-level03-block.png
:alt: "C-curve, level: (3) size: (150)"
:class: indent
```

This simple algorithm builds up a complicated design at higher levels:

```{image} ../../../../img/7-recursion/c-curve-level04.jpg
:alt: "Lévy C-Curve Level 4"
:class: indent noshadow
```

```{image} ../../../../img/7-recursion/c-curve-level04-block.png
:alt: "C-curve, level: (4) size: (150)"
:class: indent
```

::::::{for-you-to-do}
2. Develop a program that draws a Lévy C-Curve, and save it as "U7L2-LevyCCurve".

   :::::{endnote}
   ::::{dropdown} Need a hint?
   Look at the difference between the level 2 curve and the level 3 curve. Need another hint?

   :::{dropdown} Need another hint?
   To make the level 3 curve, you must turn left (how much?), recursively draw a smaller level 2 curve (how much smaller?), turn again (which way? how much?), recursively draw another smaller level 2 curve, and then turn left.
   :::
   ::::

   :::{dropdown} What should your curve look like?
   At level 12, the Levy C-curve shape will look like this:

   ```{image} ../../../../img/7-recursion/c-curve-level12-bw.jpg
   :alt: "level 12 Lévy C-Curve drawing"
   :class: indent
   ```
   :::
   :::::
::::::

:::{if-time}
3. Changing the angles lets you create interesting variations on the Lévy C-Curve. Try some ideas of your own.

   ```{image} ../../../../img/7-recursion/c-curve-variation1.jpg
   :alt: "Lévy C-Curve-like drawing"
   :class: indent noshadow
   ```
:::
