# Egyptian Motif

:::{todo}
Need to rebuild images with plain prototype labels. --MF, 9/26/18
:::

:::{todo}
PG: Islamic art is a great candidate for computer drawing, and the samples in TiF B seem like good ones. I'd prefer to have some good /real/ illustrations. I don't see how the top stuff (everything before TiF B) is Egyptian. Feels like another bow to "some culture" without being genuine. But the project is pretty, so can we give it a learning purpose?

BH: The obvious way to draw the picture in the pink box is as a decorated hexagon.

MF: I want to revise this page. Some suggestions added to the page.
:::

:::{learn}
```{image} ../../../../img/2-complexity/EgyptianMotif_img/HexalDesign1.png
:alt: "Hexagonal Design"
:class: indent
:height: 250px
```

```{image} ../../../../img/2-complexity/EgyptianMotif_img/HexaDesign2.png
:alt: "Hexagonal Design in color"
:height: 250px
```

Much Islamic art applies principles of geometry and repeats simple patterns to form complex forms. For example, the Egyptian Motif above has six overlapping rectangles.

**In this project,** you will learn how to extend your `pinwheel` code from Unit 1 to create such intricate patterns.
:::

::::{for-you-to-do}
:::{todo}
Why are we giving them the code for these blocks instead of asking that they build and/or import them? I suggest cutting #1 and #2 and merging the first part of #3 into the pink box (I like the #3 images better than those in the pink box anyway). The work starts halfway through problem #3. **I want to revise this page**, but for now I just moved #10 from a solo FYTD into the ITIT box. --MF, 9/26/18
:::

1. In this project, you will repeatedly use rectangles, so first recall how to create a `rectangle` block.

   ```{image} ../../../../img/2-complexity/EgyptianMotif_img/rectangleCode.png
   :alt: "rectangle, width:(width) length:(length){pen down; repeat(2){move(width) steps; turn clockwise (90) degrees; move(length) steps; turn clockwise (90) degrees};pen up}"
   :class: indent
   ```

   :::{endnote}
   Note the use of `pen down` and `pen up` blocks inside the rectangle definition. We don't normally do this but here this is done to simplify the more complex code coming ahead. This will ensure that once a rectangle is drawn, the pen is up and you don’t need to worry about unintended scribbles as your drawing sprite continues moving to execute the rest of the code.
   :::

2. Also recall the `pinwheel` code you have written in Unit 1.

   ```{image} ../../../../img/2-complexity/EgyptianMotif_img/pinwheelCode.png
   :alt: "pinwheel, branches:(number of branches) size:(size) backup:(backup){repeat(number of branches){move(size) steps; move(-1Xbackup) steps; turn clockwise(360/number of branches) degrees}}"
   :class: indent
   ```

3. In this project, you will replace the ***pinwheel branches*** with ***rectangles*** as shown below. Note use of color is optional and is used here for clarity.

   ```{image} ../../../../img/2-complexity/EgyptianMotif_img/multiColorPinwheel.png
   :alt: "Multicolored pinwheel"
   :class: indent
   :height: 250px
   ```

   ```{image} ../../../../img/2-complexity/EgyptianMotif_img/multiColorPinwheelwithRectangles.png
   :alt: "Multicolored pinwheel with rectangles"
   :height: 250px
   ```

   Now create a `pinwheel with rectangles` block. It will have two more inputs {var}`width` and {var}`length` for the width and length of the rectangles.

   ```{image} ../../../../img/2-complexity/EgyptianMotif_img/pinwheelWithRectanglesCodeHeader.png
   :alt: "pinwheel with rectangles, branches:(number of branches) size:(size) backup:(backup) width:(width) length:(length)"
   :class: indent
   ```

   Its code will be identical to the `pinwheel` code except that it has the `rectangle` block inserted in between the two `move` blocks that created the pinwheel branches.

   ```{image} ../../../../img/2-complexity/EgyptianMotif_img/rectangleInBetween.png
   :alt: "move(size) steps; rectangle, width:(width) length:(length); move(-1Xbackup) steps"
   :class: indent
   :height: 175px
   ```

4. Now, use the “Variables” menu to make variables that will allow you to vary all aspects of the designs you create and do not forget to initialize these variables right after the `when green flag clicked` block

   ```{image} ../../../../img/2-complexity/EgyptianMotif_img/makeVariables.png
   :alt: "Make variables: length, width, backup, size, number of branches"
   :class: indent
   :height: 175px
   ```

   ![Initialize variables](../../../../img/2-complexity/EgyptianMotif_img/initializeVariables.png)

5. You can turn these variables to alterable sliders by right-clicking on the variable icon that is shown on stage and choosing the “slider” option. And then you can set the minimum and maximum values of a slider as shown.\
   <img src="../../../../img/2-complexity/EgyptianMotif_img/turnToSlider.png" alt="Turn variables to sliders" height="150"><img src="../../../../img/2-complexity/EgyptianMotif_img/sliderMax.png" alt="Slider maximum" height="150"><img src="../../../../img/2-complexity/EgyptianMotif_img/setSliderMax.png" alt="Setting slider maximum" height="150">\
   The following should be reasonable values for the minimum and maximum of each variable:

   :::{sidenote}
   You can change these minimum and maximum values as you generate and explore new designs.
   :::

   :::{div}
   :class: bjc-table indent bordered

   | Variable | Minimum | Maximum |
   | --- | --- | --- |
   | {var}`number of branches` | 3 | 36 |
   | {var}`size` | 0 | 100 |
   | {var}`backup` | 0 | 100 |
   | {var}`width` | 0 | 150 |
   | {var}`length` | 0 | 150 |
   :::

6. Click on the animation below to see an example of how you can use the slider functionality in Snap! to generate and explore a vast number of variations of your designs.

   ```{image} ../../../../img/2-complexity/EgyptianMotif_img/sliderAnimationDemo.gif
   :alt: "Slider Animation Demo"
   :class: indent
   :height: 400px
   ```

7. Your code needs to make sure that the computer is always on the watch in case any of the variables are changed by the user via the sliders. You can do so with a `forever` block.

   ```{image} ../../../../img/2-complexity/EgyptianMotif_img/foreverLoop2.png
   :alt: "forever{warp{clear; pinwheel with rectangles, branches:(number of branches) size:(size) backup:(backup) width:(width) length:(length) }}"
   :class: indent
   ```

   :::{endnote}
   The `warp` block makes sure that the `pinwheel with rectangles` is drawn all at once rather than step by step.
   :::

8. Once the code is written check to make sure everything works as intended. You may need to position your drawing spite appropriately to make best use of the stage you have. Now move each of your sliders to generate and explore a vast variety of designs inspired by Islamic art.

   :::{endnote}
   Use these buttons to maximize your stage to give enough room for your sliders.

   ```{image} ../../../../img/2-complexity/EgyptianMotif_img/stagemaximize.png
   :alt: "Stage maximizing buttons"
   :class: indent
   :height: 50px
   ```
   :::
::::

::::{if-time}
9. Add color to your rectangles by inserting ![set pen color to (red)](../../../../img/2-complexity/EgyptianMotif_img/setColor.png) into the start of the `warp` block in the forever loop and inserting![change pen color by (10)](../../../../img/2-complexity/EgyptianMotif_img/changeColor.png) into the `pinwheel with rectangles` code.

10. Take screenshots of your creations and share with the class. Put them on a class web page if you have one. Below are some examples of the types of variations you can generate.

    :::{sidenote}
    You may want to ![hide](../../../../img/2-complexity/EgyptianMotif_img/hide.png) the drawing Sprite (Arrow) before taking the screenshots of your designs.
    :::

    <img src="../../../../img/2-complexity/EgyptianMotif_img/multiColorDesignA.png" alt="Multi-Color Design A" height="175"> <img src="../../../../img/2-complexity/EgyptianMotif_img/multiColorDesignB.png" alt="Multi-Color Design B" height="175"><img src="../../../../img/2-complexity/EgyptianMotif_img/multiColorDesignC.png" alt="Multi-Color Design C" height="175">\
    <img src="../../../../img/2-complexity/EgyptianMotif_img/multiColorDesignD.png" alt="Multi-Color Design D" height="175"><img src="../../../../img/2-complexity/EgyptianMotif_img/multiColorDesignE.png" alt="Multi-Color Design E" height="175"><img src="../../../../img/2-complexity/EgyptianMotif_img/multiColorDesignF.png" alt="Multi-Color Design F" height="175">
::::

::::{take-it-further}
:::{div}
:class: list-upper-alpha

1. Repeat all the steps of this project but, instead of using rectangles, use other polygons.\
   <img src="../../../../img/2-complexity/EgyptianMotif_img/TrianglePinwheel.png" alt="Triangle Pinwheel" height="200"> <img src="../../../../img/2-complexity/EgyptianMotif_img/HexagonPinwheel.png" alt="Hexagonal Pinwheel" height="200"><img src="../../../../img/2-complexity/EgyptianMotif_img/DodecaPinwheel.png" alt="Dodecagonal Pinwheel" height="200">

2. Read more about Islamic art and find other patterns that would lend themselves to explorations by programming.\
   <img src="../../../../img/2-complexity/EgyptianMotif_img/islamicpattern1.jpg" alt="Islamic pattern 1" height="300"> <img src="../../../../img/2-complexity/EgyptianMotif_img/islamicpattern2.png" alt="Islamic pattern 2" height="300">
:::
::::
