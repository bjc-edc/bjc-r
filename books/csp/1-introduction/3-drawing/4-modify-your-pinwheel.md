# Modify Your Pinwheel

:::{learn}
**On this page,** you will modify your existing `pinwheel` block so that you can use it to draw a variety of shapes.

```{image} ../../../../img/1-introduction/assorted-pinwheels.png
:alt: "assortment of pinwheels"
:class: indent
```
:::

## Adding Multiple Inputs

Recall how you first *generalized* your original pinwheel script: you added an input called {var}`number of branches` that controlled the turning angle of the sprite. By adding *more* inputs, you can generalize other aspects of your program.

:::::{for-you-to-do}
1. If it isn't already open, open your U1L3-Pinwheel project.

2. {ap-standard}`AAP-3.A part b`

   Experiment with the input for the *second* `move` block inside your `pinwheel` block as shown below.

   1. ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner.png) First predict. What do you think will happen?

      ```{image} ../../../../img/1-introduction/pinwheel-change-second-move-input.png
      :alt: "pinwheel block definition with comment asking students to experiment with the input for the second move block"
      :class: indent
      ```

   2. Then try several inputs between -100 and 0.

   3. ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner-mini.png) What happened? How does it compare to what you predicted? How does this input value impact the sprite's behavior? How does it impact the resulting image on the stage? What number input number gives an asterisk? What input number gives a polygon?

      ```{image} ../../../../img/1-introduction/Blockswith-Inputs_img/asteriskpolygonCycleBW.gif
      :alt: "Animation cycle from Asterisk to Polygon"
      :class: indent
      :height: 200px
      ```

3. :::{sidenote}
   :size: big

   Review how to add an input at [Unit 1 Lab 3 Page 3: Blocks with Input](3-blocks-with-inputs.md), if needed.
   :::

   Add a *second input* to control the amount of "backing up" that the sprite does before each turn through the full 360°.

   1. Edit your `pinwheel` block, then click the "+" sign at the end to add an input **label** (**choose "Title text"**). Type `backup:` as shown below, and click "OK".

      ::::{endnote}
      :::{dropdown} Watch a video of steps a and b.
      ![a video of editing the 'pinwheel, branches: ()' block, clicking the plus sign on the right end of the hat block, typing 'backup:' as the Title text, clicking 'OK,' clicking the plus sign on the right end of the hat block again, typing 'backup' as the Input name, clicking 'OK,' clicking 'OK' again, and showing the block now appearing as 'pinwheel, branches: () backup: ()'](../../../../img/1-introduction/create-input-name.gif)
      :::
      ::::

   2. Then click the "+" sign at the end *again* to add an input (choose "Input name"), and call it {var}`backup`.

   3. Drag off the new {var}`backup` input, place it where it belongs in the `pinwheel` code, and press "OK" or "Apply."

   4. Check that changing the {var}`backup` input value when running the `pinwheel` block gives the correct result. Debug any problems.

4. :::{sidenote}
   Use an Operator block.
   :::

   Change the `pinwheel` script so that it will accept a positive input value (instead of a negative one) for {var}`backup`, and test it with a variety of inputs.

   ::::{endnote}
   :::{dropdown} Click for example inputs to test.
   ```{image} ../../../../img/1-introduction/pinwheel-branches-6-backup-20.png
   :alt: "pinwheel, branches: (6) backup: (20)"
   :class: indent
   ```

   ```{image} ../../../../img/1-introduction/pinwheel-branches-6-backup-20-result.png
   :alt: "A large hexagon with the clockwise end of each side extended 20 steps beyond the hexagon. The full length of each side is 100 steps."
   :class: indent
   ```

   ```{image} ../../../../img/1-introduction/pinwheel-branches-6-backup-50.png
   :alt: "pinwheel, branches: (6) backup: (50)"
   :class: indent
   ```

   ```{image} ../../../../img/1-introduction/pinwheel-branches-6-backup-50-result.png
   :alt: "A medium hexagon with the clockwise end of each side extended 50 steps beyond the hexagon. The full length of each side is 100 steps."
   :class: indent
   ```

   ```{image} ../../../../img/1-introduction/pinwheel-branches-6-backup-80.png
   :alt: "pinwheel, branches: (6) backup: (80)"
   :class: indent
   ```

   ```{image} ../../../../img/1-introduction/pinwheel-branches-6-backup-80-result.png
   :alt: "A small hexagon with the clockwise end of each side extended 80 steps beyond the hexagon. The full length of each side is 100 steps."
   :class: indent
   ```
   :::
   ::::
:::::

{anchor}`exam-1`

::::::{ap-exam}
:size: full

{ap-standard}`AAP-3.C.1, AAP-2.K.2`

:::::{div}
:class: pseudop

::::{python-preview}
:::{dropdown} What would this look like in Python?
```python
def pinwheel(number_of_branches):
    for i in range(0, number_of_branches):
        move(100)
        move(37)
        turn_clockwise(360 / number_of_branches)

```
:::
::::

The procedure definition for the custom `pinwheel` command

```{image} ../../../../img/1-introduction/pinwheel-definition.png
:alt: "pinwheel, branches: (number of branches) { repeat(number of branches) { move (100) steps move (-37) steps turn clockwise (360 / number of branches) degrees } }"
:class: indent
```

would be written as

:::{div}
:class: pre-container indent

```text
PROCEDURE pinwheel(numberOfBranches)
{
    REPEAT numberOfBranches TIMES
    {
        move(100)
        move(-37)
        turn_clockwise(360 / numberOfBranches)
    }
}
```
:::

or ![PROCEDURE pinwheel(numberOfBranches) { REPEAT numberOfBranches TIMES { move (100) move (-37) turn_clockwise (360 / numberOfBranches) } }](../../../../img/1-introduction/pinwheel-blocktran-definition.png)
:::::

:::::{endnote}
:::{div}
:class: pseudop

The procedures `move()` and `turn_clockwise()` aren't built in to the AP's language so they are written in lower case like other programmer-defined procedures.
:::

::::{python-preview}
:::{dropdown} What would this look like in Python?
```python
def pinwheel(number_of_branches):
```
:::
::::

:::{div}
:class: pseudop

Notice that the hat block, <img src="../../../../img/1-introduction/pinwheel-hat-block.png" alt="pinwheel, branches: (number of branches)" class="nopadtb">, would be written as `PROCEDURE pinwheel(numberOfBranches)`. The word `PROCEDURE` tells you that that line of the code is like a hat block; the variable name in the parentheses on that line is the input that the procedure takes.
:::
:::::
::::::

:::::{for-you-to-do}
```{image} ../../../../img/icons/pair-programming-swap.png
:alt: "Pair Programming Swap"
:class: imageRight
```

5. ::::{python-preview}
   :::{dropdown} What would this look like in Python?
   ```python
   pinwheel(number_of_branches, size, backup)
   ```
   :::
   ::::

   Add another input called {var}`size` to control the input to the *first* `move` block.

   ```{image} ../../../../img/1-introduction/U1ImageVideoAddendum_img/U1L3-PinwheelwithInputs.png
   :alt: "pinwheel, branches: (number of branches) size: (size) backup: (backup) hat block"
   :class: indent
   :width: 700px
   ```

6. Try out a variety of inputs to your `pinwheel` program.

   ::::{endnote}
   :::{dropdown} Click for example inputs to test.
   ```{image} ../../../../img/1-introduction/pinwheel-branches-3-size-100-backup-20.png
   :alt: "pinwheel, branches: (3) size: (100) backup: (20)"
   :class: indent
   ```

   ```{image} ../../../../img/1-introduction/pinwheel-branches-3-size-100-backup-20-result.png
   :alt: "A large triangle with the clockwise end of each side extended 20 steps beyond the triangle. The full length of each side is 100 steps."
   :class: indent
   ```

   ```{image} ../../../../img/1-introduction/pinwheel-branches-3-size-65-backup-20.png
   :alt: "pinwheel, branches: (3) size: (65) backup: (20)"
   :class: indent
   ```

   ```{image} ../../../../img/1-introduction/pinwheel-branches-3-size-65-backup-20-result.png
   :alt: "A medium triangle with the clockwise end of each side extended 20 steps beyond the triangle. The full length of each side is 65 steps."
   :class: indent
   ```

   ```{image} ../../../../img/1-introduction/pinwheel-branches-3-size-30-backup-20.png
   :alt: "pinwheel, branches: (3) size: (30) backup: (20)"
   :class: indent
   ```

   ```{image} ../../../../img/1-introduction/pinwheel-branches-3-size-30-backup-20-result.png
   :alt: "A small triangle with the clockwise end of each side extended 20 steps beyond the triangle. The full length of each side is 30 steps."
   :class: indent
   ```
   :::
   ::::

7. :::{todo}
   Spanish page doesn't match here and result images from snap stage are still in english. --MF, 5/6/25
   :::

   ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner.png) Discuss what input values will give you a polygon or an asterisk. ![Save your work](../../../../img/icons/save-mini.png)

   ```{image} ../../../../img/1-introduction/polygon-result.png
   :alt: "polygon"
   :class: indent noshadow
   ```

   ```{image} ../../../../img/1-introduction/asterisk-result.png
   :alt: "asterisk"
   :class: indent noshadow
   ```
:::::

::::{take-note}
**Debugging Tip: Organizing Your Code**

One way to avoid having bugs in your program in the first place is to keep your code organized by deleting any unused scripts. You can use the **clean up** option by right-clicking (or control-clicking on a Mac) in the scripting area to organize your blocks. You can **remove a block or script** either by dragging it out of the scripting area and back to the palettes on the left or by choosing the "delete" option from the drop-down menu. Click here for a video. (Note that this is different from the "delete block definition" option which will permanently delete a custom block and all its instances from your entire project.)

:::{dropdown} Click here for a video
```{image} ../../../../img/2-complexity/Debugging/cleanup-deleting.gif
:alt: "Animation about deleting blocks by dragging them off to the palette or by choosing the delete option by right-clicking."
:class: indent
:height: 500px
```
:::
::::

:::{for-you-to-do}
8. Tidy up the code in your project, if necessary.
:::

{anchor}`exam-2`

:::::{ap-exam}
:size: full

::::{python-preview}
:::{dropdown} What would this look like in Python?
```python
pinwheel(6, 80, 20)
```
:::
::::

{ap-standard}`AAP-3.A.5`

:::{div}
:class: pseudop

This instruction <img src="../../../../img/1-introduction/U1ImageVideoAddendum_img/U1L3-PinwheelwithInputs1.png" alt="setup; pinwheel, branches: (6) size: (80) backup: (20)" height="50"> would be written as `Pinwheel(6, 80, 20)` or <img src="../../../../img/1-introduction/pinwheel-blocktran.png" alt="a white rounded rectangle containing first the word &#x27;PINWHEEL&#x27; in all caps and then a smaller white rectangle containing the inputs &#x27;6, 80, 20&#x27;" class="nopadtb">.
:::

You may hear people use the term "pseudocode" to refer to this pseudo-language used on the AP CS Principles exam, but it's *not* pseudocode. Pseudocode isn't a programming language at all, it's the use of normal human language to describe an algorithm.
:::::

:::{if-time}
9. Find inputs to `pinwheel` that make the result look like a circle.
:::

:::::{for-you-to-do}
10. {anchor}`self-check-1`

    ::::{self-check}
    :standard: "AAP-3.B.4"

    If you were trying to make the image below, what correctly describes the choice of whether or not to use a procedure to draw the pinwheels?

    ```{image} ../../../../img/1-introduction/assorted-pinwheels.png
    :alt: "assortment of pinwheels"
    :class: indent
    ```

    :::{choice} A procedure should not be used in this case because the pinwheels are too different from each other.
    Procedures can handle variations by using parameters.
    :::

    :::{choice} A procedure could improve the efficiency of drawing pinwheels, resulting in faster drawing of the image on the screen.
    While procedures can improve efficiency, it will not change the drawing time for this project.
    :::

    :::{choice} A procedure would allow for random placement of pinwheels, adding artistic variation to the image.
    Using a procedure does not change whether or not new pinwheels are placed randomly.
    :::

    :::{choice} A procedure would facilitate code reuse, enabling easy replication of pinwheel designs with different input parameters.
    :correct:

    Correct! Using procedures promotes code reuse and adaptability for different pinwheel designs.
    :::
    ::::
:::::

:::{div}
:class: takeItTeaser

<img src="../../../../img/1-introduction/Kandinsky/Stage (1).png" alt="Snap! drawing in the style of Kandinsky: overlapping circles of various colors on a black background; some circles are filled in with a solid color, some are filled in with a translucent color, others are just the outline of a circle with various outline thickness">&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; <img src="../../../../img/1-introduction/Kandinsky/Stage (2).png" alt="another Snap! drawing in the style of Kandinsky">&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; <img src="../../../../img/1-introduction/Kandinsky/Stage (3).png" alt="another Snap! drawing in the style of Kandinsky">&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; <img src="../../../../img/1-introduction/Kandinsky/Stage (7).png" alt="another Snap! drawing in the style of Kandinsky">
:::

:::::{take-it-further}
```{image} ../../../../img/1-introduction/kandinsky-several-circles.jpg
:alt: "Painting by Kandinsky: overlapping circles of various colors on a black background; some circles are filled in with a solid color, some are filled in with a translucent color, others are just the outline of a circle with various outline thickness, some filled circles have a border of a different color; the black background has some variations in darkness"
:class: imageRight
:width: 300px
```

::::{div}
:class: list-upper-alpha

1. On the right is a painting by Vassily Kandinsky. The four pictures above were inspired by it, but the sizes and placement of the circles in the original were carefully chosen, whereas the ones above are random. Also, Kandinsky's solid circles aren't quite uniform in color. For example, the green circle near the top right of the picture has a light green outer border, a somewhat darker green inside, a blue-green inner border, and black inside that.

   :::{div}
   :class: narrowpurple

   When two solid circles overlap, you can see both colors, or rather, a color in between the two. To achieve that effect in Snap!, before drawing the second circle, use the ![set pen (transparency) to ()](../../../../img/1-introduction/set-transparency.png) block. A transparency of 0 means you see only the new color; a transparency of 100 means you see only the old color. In-between values determine which color is stronger in the overlapping area.
   :::

   Most of Kandinsky's circles are solid, but a few aren't. most notably the large white "halo" near the middle of the painting. His hollow circles don't have a constant width; if you want yours to look like his, change the pen size a little as you're drawing. But of course you don't have to make your art look exactly like his, nor exactly like the examples above. Use them for inspiration, but you're the artist.

2. Make a picture that looks more like a real pinwheel:

   ```{image} ../../../../img/1-introduction/pinwheel.png
   :alt: "Photograph of a real pinwheel with four spokes. The pinwheel is red with a green stem and has a silver tack in the middle attaching the pinwheel to the stem."
   :class: indent
   :height: 210px
   ```

   <span class="small">Copyright 2010 [Victoria Hudgins](http://asubtlerevelry.com/a-pinwheel-tutorial-the-easiest-ever/). Used by permission.</span>

   (Save your project first; you'll need the `pinwheel` block you already have later.)

   It doesn't have to look exactly like the photo. But each arm of a pinwheel is essentially two triangles. You may find the ![fill block](../../../../img/1-introduction/fill.png) block helpful.
::::
:::::
