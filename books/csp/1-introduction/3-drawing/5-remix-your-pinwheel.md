# Using `Pinwheel` to Make `Polygon`

:::{learn}
**On this page,** you will use your existing `pinwheel` block to make `asterisk` and `polygon` blocks.

```{image} ../../../../img/1-introduction/Blockswith-Inputs_img/asteriskpolygonCycle.gif
:alt: "Animation cycle from Asterisk to Polygon"
:class: indent
:height: 250px
```
:::

You can use your *general*-purpose pinwheel procedure to create other, simpler *special*-purpose procedures that each do a particular job.

:::{for-you-to-do}
```{image} ../../../../img/1-introduction/asterisk-new.png
:alt: "Asterisk with 12 branches"
:class: imageRight
:height: 250px
```

1. If it isn't open already, open your U1L3-Pinwheel project from the previous page.

2. Use your `pinwheel` block to create a more specialized `asterisk` block.

   1. First, make a new block called `asterisk` with two inputs: one for the {var}`number of branches` and one for the {var}`length` of each branch. You may wish to review how to make a new block at [Unit 1 Lab 2 Page 4: Making Your Own Block](../2-gossip-and-greet/4-making-a-new-block.md). ![asterisk, branches:(branches) branch length:(length){pinwheel, branches: ( ) size:( ) backup:( )}](../../../../img/1-introduction/asterisk-using-pinwheel.png)
   2. Now fill in the three inputs to `pinwheel` so that it correctly draws an asterisk.

   ![Pair Programming Swap](../../../../img/icons/pair-programming-swap.png)

3. Similarly, write a `polygon` block that uses `pinwheel` with appropriate inputs to draw a polygon with a given number of sides and side length.
:::

:::{take-note}
<strong>Debugging with ![pause all](../../../../img/2-complexity/Debugging/pause-all-block.png)</strong>

You can use `pause all` to place breaks in your code so you can see what's happening along the way. When you run code with `pause all` in it, you can click the yellow Run/Pause button next to the Green Flag (![play button](../../../../img/sys/play-button.png)/![pause button](../../../../img/1-introduction/pause_button.png)) to move through the code up until a `pause all` block is reached again. The `pause all` block will pause *every* script that is running until the yellow Run/Pause button is clicked.
:::

::::{for-you-to-do}
4. If you look inside of `pinwheel` and see how you're using it in `polygon`, you'll see that there are steps that you don't really need for the case of a polygon. Write another version of `polygon` built directly out of primitive blocks (`move`, `turn` and so on). How simple can you make it?

   :::{take-note}
   {ap-standard}`AAP-3.B.7`

   As long as your `polygon` block draws the right picture, it doesn't matter to the rest of the project what's inside it.
   :::

   ![Save your work](../../../../img/icons/save-now.png)
::::

:::{if-time}
5. Use your `pinwheel` block code one last time to create a `circle` block that accepts one input for the size.

6. Use the `random` block together with `set pen color` and `set pen size` to draw a variety of shapes.

   ```{image} ../../../../img/1-introduction/assorted-pinwheels.png
   :alt: "assortment of pinwheels"
   :class: indent
   ```
:::

:::::{for-you-to-do}
7. {anchor}`self-check-1`

   ::::{self-check}
   :standard: "AAP-3.B.5"

   Which statement best illustrates the importance of using parameters in programming procedures (such as {var}`number of branches` in the `pinwheel` code)?

   :::{choice} Parameters restrict the flexibility of procedures, making them applicable to only specific input values.
   Parameters increase flexibility by allowing different input values.
   :::

   :::{choice} Parameters make procedures harder to understand for beginners and should be avoided whenever possible.
   Parameters can enhance understanding by making procedures adaptable.
   :::

   :::{choice} Parameters enable procedures to be generalized, allowing them to be reused with various input values (arguments).
   :correct:

   Correct! Parameters generalize procedures, enabling reuse with different inputs.
   :::

   :::{choice} Parameters can be omitted without affecting the functionality of a procedure.
   Parameters broaden the functionality of procedures.
   :::
   ::::
:::::

::::{take-it-further}
:::{div}
:class: list-upper-alpha

1. **Challenge:** Create a script that draws a blue square of size 100 and then draws a red circle that fits perfectly inside it.

   ```{image} ../../../../img/1-introduction/red-circle-in-blue-square.png
   :alt: "red circle in blue square"
   :class: indent
   ```
:::
::::
