# Row of Houses

:::{learn}
**In this project,** you'll use abstractions inside of abstractions to build a row of houses.

```{image} ../../../../img/1-introduction/row-of-houses-size-100.png
:alt: "a drawing of a row of houses"
:class: indent noshadow
:height: 119px
```
:::

:::::{for-you-to-do}
1. :::{div}
   :class: newProject

   <span class="text">"U1-Row-of-Houses"</span>![Create a new project called U1-Row-of-Houses](../../../../img/icons/new-project-called.png)
   :::

2. Create a `draw square` block that takes a {var}`size` as input. Be sure to test it with different inputs.

   :::{sidenote}
   You learned how to create a block with an input on [Lab 3 Page 3: Blocks with Inputs](../3-drawing/3-blocks-with-inputs.md).
   :::

   ```{image} ../../../../img/1-introduction/draw-square-size.png
   :alt: "draw square, size: ()"
   :class: indent
   ```

   ```{image} ../../../../img/1-introduction/square-size-100.png
   :alt: "a drawing of a square"
   :class: indent noshadow
   ```

   ::::{endnote}
   :::{dropdown} Click to see one way to build `draw square` *without* an input.
   ```{image} ../../../../img/1-introduction/draw-square-def-repeat-4(move-50-turn-right-90).png
   :alt: "repeat-4(move-50-turn-clockwise-90)"
   :class: indent
   ```
   :::
   ::::

3. Using `draw` square as an example of where to start, create and test a `draw triangle` block that takes a {var}`size` as input and draws an equilateral triangle.

   :::{sidenote}
   You learned about turning angles on [Lab 3 Page 2: Angles and Turning](../3-drawing/2-exploring-snap-drawing-motion.md).
   :::

   ```{image} ../../../../img/1-introduction/draw-triangle-size.png
   :alt: "draw triangle, size: ()"
   :class: indent
   ```

   ```{image} ../../../../img/1-introduction/triangle-size-100.png
   :alt: "a drawing of a triangle"
   :class: indent noshadow
   ```

4. Now, use `draw square` and `draw triangle` together to create a `draw house` blocks that takes a {var}`size` as input and draws a house shape: a square with a triangular shaped roof sitting on top.

   :::{sidenote}
   You might have to do some debugging to get the two shapes to connect properly.
   :::

   ```{image} ../../../../img/1-introduction/draw-house-size.png
   :alt: "draw house, size: ()"
   :class: indent
   ```

   ```{image} ../../../../img/1-introduction/house-size-100.png
   :alt: "a drawing of a house, that is a square with a triangle above it"
   :class: indent noshadow
   ```
:::::

:::{take-note}
Using a block inside another block is a form of *abstraction*.
:::

:::{for-you-to-do}
5. Finally, use your `draw house` block together with `repeat until` to create a `draw row of houses` block that draws a row of attached houses with each new one to the right of the previous. Your program should keep drawing houses until the sprite moves too close to the right edge of the screen. For that, you will need `repeat until`.

   ```{image} ../../../../img/1-introduction/draw-row-of-houses-size.png
   :alt: "draw row of houses, size: ()"
   :class: indent
   ```

   ```{image} ../../../../img/1-introduction/row-of-houses-size-100.png
   :alt: "a drawing of a row of houses"
   :class: indent noshadow
   ```

   ```{image} ../../../../img/1-introduction/repeat-until-(x-position+size-greater-than-240).png
   :alt: "repeat until (((x position) + (size)) > 240)"
   :class: indent
   ```

6. ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner.png)The *x* positions on the Snap! stage go from -240 to 240. How does the `repeat until` code keep the sprite from drawing too close to the edge of the screen? ![Now Is a Good Time to Save](../../../../img/icons/save-mini.png)
:::

:::::{take-it-further}
::::{div}
:class: list-upper-alpha

1. Use your `draw square` block to create a `draw flower with square petals` block that will draw a flower with square petals with any specified number of petals of the specified size.

   ```{image} ../../../../img/1-introduction/draw-flower-with-6-petals-of-size-50.png
   :alt: "draw flower with (6) square petals of size (50)"
   :class: indent
   ```

   ```{image} ../../../../img/1-introduction/flower-with-6-square-petals.png
   :alt: "a drawing of a flower with 6 square petals"
   :class: indent
   ```

   :::{endnote}
   ![Talk with Another Pair](../../../../img/icons/talk-with-another-pair-mini.png)After you've worked on this for a bit, take a moment to look at what others have done. If you see something you like, think how you could use that idea in your program.
   :::

2. Now, draw a field of flowers and give each flower a different size, number of petals, and position.

   :::{sidenote}
   You will need to use ![pen up](../../../../img/blocks/pen-up-full-size.png).
   :::

   ```{image} ../../../../img/1-introduction/field-of-flowers.png
   :alt: "a drawing of a field of flowers each with a random number of square petals"
   :class: indent noshadow
   ```
::::
:::::
