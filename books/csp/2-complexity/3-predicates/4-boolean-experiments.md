# Boolean Expression Experiments

:::{learn}
**On this page,** you will match Boolean expressions with the pictures they help create.
:::

::::{for-you-to-do}
1. ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner-mini.png) Read this script carefully, discuss it with your partner, and make sure you understand why it produces this picture on the stage:

   ```{image} ../../../../img/2-complexity/dotscript.png
   :alt: "clear pen up forever { go to (random position) if (x position < y position) { set pen color to purple } else { set pen color to orange } make a point }"
   :class: indent
   ```

   ```{image} ../../../../img/2-complexity/y-gtr-x.png
   :alt: "Imagine a 45-degree line sloping upward toward the right, through the center of the stage. The area up and to the left of this line is purple; the area below and to the right is orange."
   :class: indent
   ```

2. Changing the Boolean expression in the `if` block changes the picture. Discuss why the expression ![(x position > 0) and (distance to apple > 100)](../../../../img/2-complexity/apple-script.png) generates this picture:

   ```{image} ../../../../img/2-complexity/apple.png
   :alt: "There's an apple in the center. The entire left half of the stage is orange; so is a circle around the apple. What's left is purple."
   :class: indent
   ```

3. {ap-standard}`AAP-2.E part b, AAP.-2.C`

   Match the Boolean expressions with the pictures. There are more expressions than pictures.

   :::{div}
   :class: list-upper-alpha

   1. ![x position < -100](../../../../img/2-complexity/x-lt--100-script.png)
   2. ![x position < 100](../../../../img/2-complexity/x-lt-100-script.png)
   3. ![x position + y position < 100](../../../../img/2-complexity/x+y-lt-100-script.png)
   4. ![y position > -100](../../../../img/2-complexity/y-gt--100-script.png)
   5. ![y position < (-100 - x position)](../../../../img/2-complexity/x+y-lt--100-script.png)
   6. ![y position < -100](../../../../img/2-complexity/y-lt--100-script.png)
   7. ![distance to apple > 100](../../../../img/2-complexity/dist-gt-100-script.png)
   8. ![x position > -100](../../../../img/2-complexity/x-gt--100-script.png)
   9. ![y position > (100 - x position)](../../../../img/2-complexity/x+y-gt-100-script.png)
   10. ![(x position * y position) > 0](../../../../img/2-complexity/xy-gt-0-script.png)
   11. ![(x position + y position) > -100](../../../../img/2-complexity/x+y-gt--100-script.png)
   12. ![(x position * y position) < 0](../../../../img/2-complexity/xy-lt-0-script.png)
   13. ![y position > ((x position ^ 2) / 100)](../../../../img/2-complexity/quadratic.png)
   14. ![y position > -x position OR x position > 0](../../../../img/2-complexity/y-minus-x-or-x-gt-0.png)
   15. ![y position < 100](../../../../img/2-complexity/y-lt-100-script.png)
   16. ![y position > 100](../../../../img/2-complexity/y-gt-100-script.png)
   :::

   :::{div}
   :class: horizontal

   1. ![Stage divided in fourths by its x and y axes. Top left and bottom right are orange, top right and bottom left are purple.](../../../../img/2-complexity/xy-gt-0.png)
   2. ![Narrow vertical purple bar at left side of stage, rest of stage orange.](../../../../img/2-complexity/x-lt--100.png)
   3. ![Apple at center of stage, orange circle around it, and purple everywhere else on stage.](../../../../img/2-complexity/dist-gt-100.png)
   4. ![Narrow vertical orange bar at left side of stage, rest of stage purple.](../../../../img/2-complexity/x-gt-100.png)
   5. ![Stage divided in fourths by its x and y axes. Top left and bottom right are purple, top right and bottom left are orange.](../../../../img/2-complexity/xy-lt-0.png)
   6. ![Narrow horizontal orange bar at top of stage, rest of stage purple.](../../../../img/2-complexity/y-lt-100.png)
   7. ![Apple at center of stage. The area around the apple on the left side between south (downward) and northwest (up and to the left) is orange. The area between south and northwest but on the right is purple.](../../../../img/2-complexity/dir-to-apple-gt-135.png)
   8. ![Narrow horizontal orange bar at bottom of stage, rest of stage purple.](../../../../img/2-complexity/y-gt--100.png)
   9. ![The inside of a parabola that is touching the center of the stage and opening upward is purple. The area below the parabola is orange.](../../../../img/2-complexity/parabola.png)
   10. ![Imagine a 45-degree line sloping downward left to right. The line hits the left edge of the stage, not quite at the top corner; it hits the bottom edge of the stage about 2/3 of the way from the left. The area below and to the left of this line is purple; the area above and to the right is orange.](../../../../img/2-complexity/x+y-lt--100.png)
   11. ![Narrow horizontal purple bar at top of stage, rest of stage orange.](../../../../img/2-complexity/y-gt-100.png)
   :::

4. Compare answers with another pair and resolve any disagreements.

5. On paper, sketch the pictures for the expressions you didn't match with pictures in the previous problem (without using Snap!).

6. [![Click here to load a starter project. Then save it.](../../../../img/icons/load-save.png)](snap:prog/2-complexity/U2L3-Dots.xml)

7. {ap-standard}`AAP-2.F part a`

   Invent Boolean expressions you can plug into the dot-picture script to generate these pictures:

   :::{div}
   :class: horizontal

   1. ![The stage is mostly purple, except for a tall orange rectangle at the right edge, going not quite to the top (so there's purple above it).](../../../../img/2-complexity/x-lt-100-or-y-gt-100.png)
   2. ![The stage is mostly orange, except for a wide purple rectangle in the top left corner, extending about 2/3 of the way to the right.](../../../../img/2-complexity/x-lt-100-and-y-gt-100.png)
   3. ![Imagine a 45-degree line sloping upward left to right. The line hits the left edge of the stage almost at the bottom and hits the top edge about 2/3 of the way from left to right. The area above and to the left of this line is purple; the area below and to the right is orange.](../../../../img/2-complexity/x-y-lt--100.png)
   :::
::::
