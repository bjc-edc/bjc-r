# Op Art

:::{todo}
BH: Only the last TIF is TIFfy, and I really think it should be a regular FYTD. Coloring the picture by hand is weird.

MF: BH has reviewing to do (see TG)
:::

::::{learn}
In this project, you will create tools to explore op art—a form of visual art using optical illusions.

:::{comment}
I find the little circle confusing amidst all the shapes. Anyone else? --MF, 9/10/18
:::

```{image} ../../../../img/3-lists/OpArt_img/OpArtAnimation.gif
:alt: "Animation of the user drawing a collection of overlapping rectangles and then coloring each region black and white in such a way that no two adjacent regions have the same color."
:class: indent
:height: 300px
```
::::

Initially, the mouse is used to draw rectangles. Then when the user presses the space bar, the drawing phase ends and the mouse click becomes a paint bucket that fills bounded regions with paint. Here are two examples of phase 1 (drawing rectangles) and phase 2 (filling regions):

:::{div}
:class: indent

Example 1: <img src="../../../../img/3-lists/OpArt_img/OpArt2Phase1.png" alt="Op Art 1 Phase 1" height="175"> <img src="../../../../img/3-lists/OpArt_img/OpArt2Phase2.png" alt="Op Art 1 Phase 2" height="175">
:::

:::{div}
:class: indent

Example 2: <img src="../../../../img/3-lists/OpArt_img/OpArt3Phase1.png" alt="Op Art 2 Phase 1" height="175"> <img src="../../../../img/3-lists/OpArt_img/OpArt3Phase2.png" alt="Op Art 2 Phase 2" height="175">
:::

::::{for-you-to-do}
1. :::{div}
   :class: newProject

   <span class="text">"U3-OpArt"</span>![Create a new project called U3-OpArt](../../../../img/icons/new-project-called.png)
   :::

2. In the drawing phase (phase 1), you will be drawing many rectangles by clicking and dragging from corner to opposite corner, so it will be helpful to have an abstract data type (ADT) to manage the corner points.

   :::{comment}
   ## POINT is being optionalized in U2.

   The `corner` ADT will work just like the `point` ADT that you created in [Unit 2](https://bjc.edc.org/bjc-r/cur/programming/2-complexity/optional-projects/future/2-data-types.html?topic=nyc_bjc%2F2-conditionals-abstraction.topic&course=bjc4nyc.html&novideo&noassignment).
   :::

   ```{image} ../../../../img/3-lists/OpArt_img/corner12.png
   :alt: "Opposite corners of a rectangle"
   :class: indent
   :height: 150px
   ```

   1. Create a constructor `corner` that will report a list of *x* and *y* coordinates of one corner.

      ```{image} ../../../../img/3-lists/corner-reporting.png
      :alt: "corner x:(mouse x) y:(mouse y) reporting {-1177, -34}"
      :class: indent
      ```

   2. Create two selectors `x of corner` and `y of corner` that will report either the *x* or *y* values for an input {var}`corner`.

      ```{image} ../../../../img/3-lists/x-of-corner-reporting.png
      :alt: "x of corner: (corner) reporting -239"
      :class: indent
      ```

      ```{image} ../../../../img/3-lists/y-of-corner-reporting.png
      :alt: "y of corner: (corner) reporting 38"
      :class: indent
      ```

3. Create two global variables to temporarily store the two points of each rectangle as it is drawn:

   - {var}`current corner 1`: to store the coordinates where the mouse is first clicked
   - {var}`current corner 2`: to store the coordinates where the mouse is moved as the rectangle is drawn (when the mouse is released, this value will be the final position of the second corner)

4. Now create a `rectangle` ADT for storing the two opposite corners of a single rectangle.

   ```{image} ../../../../img/3-lists/rectangle-reporting.png
   :alt: "rectangle, corner 1: (current corner 1) corner 2: (current corner 2) reporting {{-239, 38}, {41, -7}}"
   :class: indent
   ```

   ```{image} ../../../../img/3-lists/corner-1-of-rectangle-reporting.png
   :alt: "corner 1 of rectangle reporting {-239, 38}"
   :class: indent
   ```

   ```{image} ../../../../img/3-lists/corner-2-of-rectangle-reporting.png
   :alt: "corner 2 of rectangle reporting {41, -7}"
   :class: indent
   ```
::::

Like in the Animation Studio project on the previous page, the stage will have to be cleared and redrawn many times so that the user can see each new rectangle changing in size as it drawn. The program needs a way to store all of the rectangles that have already been drawn so that they can be redrawn along with the current rectangle after each stage clear.

:::::::{for-you-to-do}
5. Create a global variable {var}`rectangle list` to store the all the rectangles that have been drawn.

6. Your program needs a way to know whether the user is finished drawing. Create a global variable {var}`drawing done?` that will store a Boolean value (either `true` or `false`) to keep track of the phase of the program (drawing or painting).

   :::{todo}
   I don't think we need this. --MF, 9/10/18\
   It is initially `false` but when the space bar is pressed—which concludes the drawing phase—it is set to `true`.
   :::

7. The program also needs a way to draw a rectangle given its two defining corners. Create a `draw rectangle` block, and test that it correctly draws a rectangle with the input corners.

   ```{image} ../../../../img/3-lists/draw-rectangle-with-stage.jpg
   :alt: "stage showing a rectangle drawn and scripting area showing the script: clear, draw rectangle corner 1: (corner, x:(-139) y:(38)) corner 2: (corner, x:(41) y:(-7))"
   :class: indent
   ```

8. Use the seven blocks and four variables you have created to create a program that:

   - repeatedly collects rectangles until the user is finished phase 1 (drawing) by:

     - collecting the coordinates of the first corner when the user starts to draw a rectangle
     - repeatedly collecting the coordinates of the second corner and redrawing that rectangle and all previous rectangles until the user releases the mouse to finish the rectangle
     - storing the final coordinates for each rectangle so they can be drawn again

   - uses a keystroke (like space) to tell the computer to switch to phase 2 (painting) and then fills the clicked areas

   ::::::{endnote}
   :::::{dropdown} Click for hints on creating this program.
   ```{image} ../../../../img/icons/talk-with-your-partner.png
   :alt: "Talk with Your Partner"
   :class: imageRight
   ```

   ::::{div}
   :class: list-square

   - Which variables need to be initialized? Why?

   - How can you detect the state of the mouse? How can you location the state of the mouse?

     :::{comment}
     **Brian**, how do you like this characterization of warp. I think it's only been in TIFs so far in the course. --MF, 9/10/18
     :::

   - You might want to use ![warp block](../../../../img/blocks/warp.png) and ![hide block](../../../../img/blocks/hide.png) to improve the efficiency and appearance of your program. The `warp` block allows the drawing to happen quickly, and `hide` hides the sprite.
   ::::
   :::::
   ::::::

   :::{todo}
   I thought about keeping some version of this, but I think it is not needed given the above. --MF, 9/9/18

   It is recommended that you first write down the algorithm detailing the sequence of events in the program and what should happen at each case before you build the actual code.
   :::
:::::::

::::{take-it-further}
:::{div}
:class: list-upper-alpha

1. Create a version of your Op Art program that uses polygons.\
   <img src="../../../../img/3-lists/OpArt_img/PolyOpArt1.png" alt="Polygonal Op Art example 1" height="200"> <img src="../../../../img/3-lists/OpArt_img/PolyOpArt2.png" alt="Polygonal Op Art example 2" height="200"> <img src="../../../../img/3-lists/OpArt_img/PolyOpArt3.png" alt="Polygonal Op Art example 3" height="200">

2. Create a version of your Op Art program that uses circles.\
   <img src="../../../../img/3-lists/OpArt_img/CircleOpArt2.png" alt="Circle Op Art example 1" height="200"> <img src="../../../../img/3-lists/OpArt_img/CircleOpArt.png" alt="Circle Op Art example 2" height="200"> <img src="../../../../img/3-lists/OpArt_img/CircleOpArt3.png" alt="Circle Op Art example 3" height="200">

3. Study the works of legendary Op Artists such as [Victor Vasarely](https://www.google.com/search?q=Victor+Vasarely&tbm=isch) and [Bridget Riley](https://www.google.com/search?q=Bridget+Riley&tbm=isch) to get a feel for what is possible in this art form.\
   <img src="../../../../img/3-lists/OpArt_img/Vasarely1.png" alt="Vasarely Op Art #1" height="150"> <img src="../../../../img/3-lists/OpArt_img/Vasarely2.png" alt="Vasarely Op Art #2" height="150"> <img src="../../../../img/3-lists/OpArt_img/Riley1.jpeg" alt="Riley Op Art #1" height="150"> <img src="../../../../img/3-lists/OpArt_img/Riley2.png" alt="Riley Op Art #2" height="150"> <img src="../../../../img/3-lists/OpArt_img/Riley3.jpg" alt="Riley Op Art #3" height="150">

4. It is possible to fully automate the painting phase by using the following algorithm:

   - for every pixel on the screen find out inside how many rectangles it is inside
   - color each pixel black if the number is odd and white if the number is even (or vice versa)

   To understand why this algorithm works, use paper and pencil to apply it to simple cases with few overlapping rectangles.\
   <img src="../../../../img/3-lists/OpArt_img/autoOpArt1.png" alt="Overlapping rectangles" height="200"><img src="../../../../img/3-lists/OpArt_img/autoOpArt2.png" alt="Overlapping counted" height="200"><img src="../../../../img/3-lists/OpArt_img/autoOpArt3.png" alt="Overlapping regions colored" height="200">
:::
::::
