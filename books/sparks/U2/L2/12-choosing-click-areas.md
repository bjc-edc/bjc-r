# Choosing Your Click Areas

:::{learn}
In this activity, you will decide which parts of the stage background will respond to user clicks and what will happen when a user clicks them.
:::

There are many reasons to use clicks on specific areas of the stage background to run code. Clicking on part of a virtual poster might show information. Clicking part of a game map could move the player.

Locations on the Snap! stage are described using *x* and *y* coordinates. The *x* coordinate tells you the horizontal position. The *y* coordinate tells you the vertical position. To define a click area, you will need two *x* coordinates (the right and left sides) and two *y* coordinates (the top and bottom). The coordinates of one corner of the yellow rectangular click area is shown in the image below.

```{image} ../../../../sparks/img/U2/lab02/xy-grid-say-positions-and-show-click-area.png
:alt: "Snap! coordinate plane with labels"
:class: indent
```

:::::::{for-you-to-do}
1. ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner.png) Review your project plan. Where on the background would it make sense for the user to click? What will happen when they click there?

2. :::{sidenote}
   Look below for different ways to figure out Snap! coordinates.
   :::

   Determine the coordinates of each click area you want. For each click area, write down the maximum and minimum *x* and the maximum and minimum *y* coordinates. For example:

   ```{image} ../../../../sparks/img/U2/lab02/click-area-chart.jpg
   :alt: "Chart with 5 columns: Click Area, Maximum x, Minimum x, Maximum y, and Minimum y. The Click Area column includes a list of planets, and the other four columns include numbers cooresponding to the maximum and minimum x and the maximum and minimum y coordinates for each click area."
   :class: indent noshadow
   ```

   ::::::{div}
   :class: narrower

   **Ways to Figure Out Snap! Coordinates**

   - Use the "XY Grid" stage background.

     ::::{endnote}
     :::{dropdown} Click for instructions for adding the "XY Grid" stage background to your project.
     ```{image} ../../../../sparks/img/U2/lab02/xy-grid-say-positions.png
     :alt: "Snap! coordinate plane with labels"
     :class: indent noshadow
     ```

     This picture of coordinate axes is a Snap! stage background. You can add it to your project by clicking the "Stage" icon in the lower right corner of the Snap! window, selecting "Backgrounds..." from the Snap! File menu (![File menu button](../../../../img/1-introduction/file_button.png)), and selecting and importing the "XY Grid."
     :::
     ::::

   - Click the checkboxes next to the `mouse x` and `mouse y` reporters in the "Sensing" palette (shown below).

     ::::{endnote}
     :::{dropdown} Click for instructions.
     You can track the location of your mouse by clicking the checkbox next to the `mouse x` and `mouse y` reporters in the "Sensing" palette. Then values of those reporters will appear on the stage.

     ```{image} ../../../../sparks/img/U2/lab02/mouse-checkboxes.png
     :alt: "screenshot of checkboxes next to 'x position' and 'y position' reporters in 'Sensing' palette"
     :class: indent
     ```

     ```{image} ../../../../sparks/img/U2/lab02/mouse-watchers.png
     :alt: "screenshot of 'x position' and 'y position' reporters appearing on Snap! stage"
     :class: indent noshadow
     ```
     :::
     ::::

   - Create a script that makes the sprite say the *x* and *y* mouse positions.

     :::::{endnote}
     ::::{dropdown} Click for a hint.
     The sprite should continuously go to the mouse position and say a list of the *x* and *y* positions. Click for example code.

     :::{dropdown} Click for example code.
     ```{image} ../../../../sparks/img/U2/lab02/forever-say-position.png
     :alt: "forever { go to x: (x position) y: (y position) say (list (mouse x) (mouse y)) }"
     :class: indent
     ```

     You should be able to drag this image directly into your Snap! project window. If that doesn't work, right-click and save/download it, and then find and drag the downloaded file into your Snap! project window.
     :::
     ::::
     :::::

   - Use more than one of these methods at the same time.
   ::::::

3. Decide what will happen when you click each click area.
:::::::

:::{learn}
In this activity, you figured out the maximum and minimum *x* and *y* coordinates for each of the click areas of your interactive project and what will happen when a user clicks there.
:::
