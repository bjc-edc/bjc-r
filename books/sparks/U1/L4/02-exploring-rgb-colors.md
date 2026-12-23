# Exploring RGB Colors

:::{learn}
In this activity, you'll explore how RGB color values create colors.
:::

::::::{for-you-to-do}
1. If your project isn't open already, open your "Pixel Display" project by choosing "Open" from the Snap! File menu.

2. {anchor}`vocab-1`

   :::::{vocab}
   :size: big

   \: **List**

   A **list** is an ordered sequence of items.

   ::::{endnote}
   :::{dropdown} Where have you seen a list before?
   You've seen a list before when you selected random items from lists in the Super Short Story project:

   ![random job: {report (item (random) of (list (artist) (computer programmer) (cashier) (musician) (landscaper) (nurse) (plumber)))}](../../../../sparks/img/U1/lab02/random-job-block-editor.png)

   The output of `random job` was a random item from the list of jobs.

   The output of `RGB pixel` is a list of three values: the amount of red, green, and blue for one pixel.
   :::
   ::::
   :::::

   Find the ![RGB pixel, red: (85) green: (170) blue: (255)](../../../../sparks/img/U1/lab04/rgb-pixel.png) block in the palette, drag it into the scripting area, and click the block to run it. The `RGB pixel` block takes three numbers as input and reports a *list* with the those three color values.

3. The ![draw pixel 'list input slot'](../../../../sparks/img/U1/lab04/draw-pixel.png) block takes a list of RGB values as input and draws a pixel with those values on the stage. Find the `draw pixel` block in the palette, drag it into the scripting area, snap the `RGB pixel` block into the open input slot, and run the script to draw a pixel with those color values.

   ```{image} ../../../../sparks/img/U1/lab04/draw-pixel-rgb-85-170-255.png
   :alt: "draw pixel (RGB pixel, red: (85) green: (170) blue: (255))"
   :class: indent
   ```

4. RGB pixels have integer color values from 0 to 255. Experiment with the input values to the `RGB pixel` block inside `draw pixel`, and see how it changes the pixel drawn on the stage.

   :::{sidenote}
   Click the image for an animation.
   :::

   ```{image} ../../../../sparks/img/U1/lab04/pixel-animation.gif
   :alt: "animation of a square made up of three horizontal rectangles each of a solid color: red, green, and blue. As the animation progresses, the three rectangles vary in darkness but each one remains a shade of its original color."
   :class: indent
   ```

5. The `paint color from pixel` block takes two inputs, a list of RGB color values and a resolution, and it paints a grid of pixels on the stage with those color values at that resolution. Find the `paint color from pixel` block, and build and run this script.

   ```{image} ../../../../sparks/img/U1/lab04/paint-color-from-pixel-rgb-pixel.png
   :alt: "paint color from pixel (RGB pixel, red: (85) green: (170) blue: (255))"
   :class: indent
   ```

6. Keep increasing the resolution and clicking the script. At what resolution do you start seeing a single color?

7. :::{sidenote}
   Reminder: RGB pixels have integer color values from 0 to 255.
   :::

   Experiment with the input values to the `RGB pixel` block inside `paint color from pixel`.

   1. Try to get a purple color.
   2. What RGB color values give you black?
   3. How can you get a turquoise (blue-green) color?
::::::

::::{endnote}
:::{todo}
One day in the future, it would be nice to have Venn diagram color wheels here. --MF, 9/12/21
:::

:::{dropdown} Why can't you mix white or other light colors with the `paint color from pixel` block ?
These aren't really pixels but are instead *models* of pixels made to show how pixels blend to make colors. They are only a third as bright as real pixels because the real pixels that display these model pixels on your screen each include only a third of their total possible brightness. (Real white pixels have 100% red, 100% green, 100% blue not just 100% red but no green or blue near a pixel with 100% green but no red or blue and a pixel with 100% blue but no red or green.)

This project also includes a ![paint color, red: () green: () blue ()](../../../../sparks/img/U1/lab04/paint-color.png) block that doesn't use model pixels at all and instead paints with the real RGB colors. Try it out. How can you make white or another light color?
:::
::::

:::{if-time}
:open:

8. Try to get other familiar colors like yellow, orange, gray, and brown.
:::

::::{endnote}
:::{dropdown} Why do RGB colors mix differently than paint?
You might be familiar with *subtractive* color mixing where the primary colors are red, yellow, and blue and you can get secondary colors by mixing red and yellow to make orange, yellow and blue to make green, and red and blue to make purple. Mixing paints is subtractive color mixing, but mixing light (like the images on a screen) is *additive* color mixing. In additive color mixing, the primaries are red, green, and blue, and the secondary colors that you get by mixing equal parts of the primaries are yellow, cyan, and magenta.

Additive color mixing (like on a screen) is called *additive* because you start with no light and *add* light to get colors. Subtractive color mixing (like with paint) is called *subtractive* because you start with white light (which includes all the colors), and the paint *absorbs* (takes away) all the colors except the one reflected back to your eye. (For example, when white light hits red paint, all colors are absorbed except red.)

More optional reading: [What Is the Difference Between Additive and Subtractive Color Mixing?](https://www.color-meanings.com/additive-subtractive-color-mixing/)
:::
::::

:::{learn}
In this activity, you used RGB color values to represent colors, used the list reported by the `RGB pixel` block as the input to the `draw pixel` block, and experimented with RGB color mixing.
:::
