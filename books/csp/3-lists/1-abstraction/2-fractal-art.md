# Fractal Art

:::{learn}
**In this project,** you will nest `repeat` blocks inside `repeat` blocks to generate complex pictures.

```{image} ../../../../img/2-complexity/U2ImageVideoAddendum_img/three-color-sierpinski.png
:alt: "Red triangle with blue children and green grandchildren"
:class: indent
:height: 300px
```
:::

:::::{for-you-to-do}
1. :::{div}
   :class: newProject

   <span class="text">"U3L1-FractalArt"</span>![Create a new project called U3L1-FractalArt](../../../../img/icons/new-project-called.png)
   :::

2. Build a script that draws a red triangle, duplicate it twice, modify one copy to draw a blue triangle half the size of the red, and modify the other copy to draw a green one half the size of the blue.

   - To duplicate a script, right-click (or control-click) on the first block of the script (in this case, the `repeat` block) and choose "duplicate".
   - Then change the inputs.

   ::::{endnote}
   :::{dropdown} Click for a video.
   ```{image} ../../../../img/1-introduction/duplicating-a-script.gif
   :alt: "duplicating a script"
   :class: indent
   ```
   :::
   ::::

3. Try each script by itself to be certain what it does. Then clear the stage.

4. ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner.png) Predict what will happen when you insert the entire script for the blue triangle between the `move` and `turn` blocks of the code for the red triangle:

   ```{image} ../../../../img/1-introduction/two-color-sierpinski-code.png
   :alt: "repeat (3) {set pen color to (red); move (100) steps; repeat (3) {set pen color to (blue); move (100) steps; turn clockwise (120) degrees}; turn right (120) degrees}"
   :class: indent
   ```

5. ```{image} ../../../../img/icons/pair-programming-swap.png
   :alt: "Pair Programming Swap"
   :class: imageRight
   ```

   Then build it to see what it does.

6. ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner.png)How many times does the `move 50 steps` instruction run and why?

7. Using the scripts you have, find a way to make this picture. Use Visible Stepping to help you work out any bugs.

   ```{image} ../../../../img/2-complexity/U2ImageVideoAddendum_img/three-color-sierpinski.png
   :alt: "Red triangle with blue children and green grandchildren"
   :class: indent noshadow
   :height: 300px
   ```

   ::::{endnote}
   :::{dropdown} Click for a reminder video about Visible Stepping.
   ```{image} ../../../../img/2-complexity/VisualSteppinginFractal.gif
   :alt: "Animation that shows how to use Visible stepping in Snap!"
   :class: indent
   ```
   :::
   ::::

   ```{image} ../../../../img/icons/save-mini.png
   :alt: "Save Your Work"
   :class: imageRight
   ```
:::::

:::{if-time}
8. If you like, embed one more triangle, half the size of the last one, in the same way.

9. Examine this code without running it:

   ```{image} ../../../../img/2-complexity/blue-square-embedded-in-red-square.png
   :alt: "repeat{set pen color to (red); move(100) steps; repeat(4){set pen color to (blue); move (50) steps; turn clockwise(90) degrees}; turn clockwise(90) degrees}"
   :class: indent
   ```

   1. Predict how many blue shapes it will draw.
   2. Try to sketch what it will produce.
   3. If one more copy of the basic script were embedded inside the blue, how many copies of *that* shape would be drawn?
:::
