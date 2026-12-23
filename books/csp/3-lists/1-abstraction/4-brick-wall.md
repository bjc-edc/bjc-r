# Brick Wall

:::{learn}
```{image} ../../../../img/2-complexity/humpty-dumpty-tenniel.png
:alt: "Humpty Dumpty on brick wall"
:class: imageRight
```

**In this project,** you will use abstraction to draw a brick wall.

```{image} ../../../../img/abstraction/new-brickwall/wall.png
:alt: "Sample image of brick wall"
:class: indent
```
:::

## Drawing One Brick

A picture of a brick is just a rectangle with a brick red color. However, there's no `draw rectangle` block in Snap!. One way to draw one is by thinking of a rectangle as a very thick line. Here's the idea:

:::{sidenote}
:size: big

Any good programming language might have many tools for drawing and moving, but it wouldn't make sense to have special tools for drawing bricks because most programs don't involve bricks. That's the sort of tool you make yourself when you need it.
:::

```{image} ../../../../img/2-complexity/U2ImageVideoAddendum_img/simpleBrickCode.png
:alt: "draw brick, length:(length) width:(width){set pen size to(width); move(length) steps}"
:class: indent
```

::::::{for-you-to-do}
1. ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner.png) The code below has more details than the picture above. Review it, and determine what it will do.

   ```{image} ../../../../img/3-lists/drawBrickCode.png
   :alt: "draw brick, length:(length#) width:(width#){set pen color to (red); set flat line ends to (true); set pen size to (width); pen down; move(length) steps; pen up}"
   :class: indent
   ```

   [![Click here to load a starter project. Then save it.](../../../../img/icons/load-save.png)](snap:prog/3-lists/U3L1-brickwall.xml) Run the code. Does it do what you expected?

   :::::{endnote}
   Ordinarily, Snap! draws rounded ends on thick lines: <img src="../../../../img/2-complexity/U2ImageVideoAddendum_img/round-ends.png" alt="line with round ends" class="nopadtb">. That's often the best choice, and you can see why below. But for bricks, we want *flat* line ends: <img src="../../../../img/2-complexity/U2ImageVideoAddendum_img/flat-ends.png" alt="flat line ends" class="nopadtb">, and so we'll use ![set (flat line ends) to 'predicate input slot'](../../../../img/blocks/set-flat-line-ends.png) to turn on flat line ends.

   ::::{div}
   :class: center

   :::{div}
   :class: pseudop center

   ![Square with flat line ends versus square with round line ends](../../../../img/2-complexity/flat-line-ends-why.jpg)

   **flat** vs. **rounded** line ends
   :::

   ![set \[video capture\] to 'predicate input slot' with menu open showing: turbo mode, flat line ends, video capture, mirror video](../../../../img/blocks/set-video-with-menu.png)
   ::::
   :::::
::::::

{anchor}`vocab-1`

:::{vocab}
:size: full

\: **Abstraction**

{ap-standard}`AAP-3.B.1, AAP-3.B.5`

As you learned in [Unit 1 Lab 2 Page 2: Making Programs Talk](../../1-introduction/2-gossip-and-greet/2-gossip.md), **procedural abstraction** is the process of developing a program by breaking up a large problem into smaller sub-problems.

Creating a `draw brick` block lets you think in terms of a procedure with a name related to the problem you are solving. This makes your code easier to read, and once you've coded and debugged the block, you don't need to think about how it works each time you use it. That's the beauty of procedural abstraction.
:::

## Using Modularity

You'd like the "top level" block to be something like this:

```{image} ../../../../img/2-complexity/U2ImageVideoAddendum_img/draw-brick-wall-7.png
:alt: "draw brick wall, rows: (7)"
:class: indent
```

Getting there involves *modularity*.

{anchor}`vocab-2`

:::{vocab}
:size: full

\: **Modularity**

{ap-standard}`AAP-3.B.2, AAP-3.B.3`

**Modularity** is the process of breaking a problem into smaller pieces. Modularity is a form of procedural abstraction.
:::

There are two kinds of rows, so you'll make blocks that specialize in each:

- **Row A**: <img src="../../../../img/abstraction/new-brickwall/row-a.png" alt="Row A" class="noshadow">
- **Row B**: <img src="../../../../img/abstraction/new-brickwall/row-b.png" alt="Row B" class="noshadow">

:::::{for-you-to-do}
2. {ap-standard}`AAP-3.C`

   Use `draw brick` to make blocks ![draw row A](../../../../img/2-complexity/U2ImageVideoAddendum_img/draw-row-A.png) and ![draw row B](../../../../img/2-complexity/U2ImageVideoAddendum_img/draw-row-B.png).

   ::::{endnote}
   ![Read More](../../../../img/icons/read-more-mini.png) Too much abstraction?

   :::{dropdown} Too much abstraction?
   It's possible to go overboard on abstraction and build so many blocks that your program is just as cluttered as it would be without the custom blocks. But it *can* be useful to make a custom block even when its definition is just one built-in block. For example, to draw the mortar between blocks (the white gaps), you can just use `move (4) steps`, but it might make sense to define a `draw mortar` block that uses `move` inside it.

   Why? You might later decide that four steps is the wrong thickness for mortar and you'd rather have five. Or you might want the mortar to be mortar-colored, slightly gray. With many `move (4) steps` instructions scattered through your program, you would have to find and change each one. To make matters worse, your complete project might have `move` blocks that *aren't* about mortar. But with a `draw mortar` block, you can change just its definition, and all the mortar in your picture will be changed.
   :::
   ::::

3. The two kinds of rows should be exactly the same length. Your first try at drawing Row B is probably a little too long. **If so, debug it.**

   ::::{endnote}
   Debug by thinking about what you are trying to accomplish, not about your code. For example...

   :::{dropdown} For example...
   - Should Row B have different-size bricks, different-size gaps, or just different-size bricks on the end?
   - If you're not sure, try all the possibilities and see which looks right in the finished wall.
   - Or think "What would *make the most sense* in a *real* brick wall?"
   :::
   ::::

4. Write and test the <img src="../../../../img/2-complexity/U2ImageVideoAddendum_img/draw-brick-wall-7.png" alt="draw brick wall, rows: (7)" class="nopadtb"> block.

   :::{endnote}
   You might want to use the `odd?` predicate from your U2L4-MathLibrary. You learned about exporting and importing blocks on [Unit 2 Lab 3 Page 1: What's a Predicate?](../../2-complexity/3-predicates/1-what-is-predicate.md)
   :::

   ```{image} ../../../../img/icons/save-now.png
   :alt: "Save your work"
   :class: imageRight
   ```

5. {ap-standard}`AAP-3.B`

   ![Talk with Another Pair](../../../../img/icons/talk-with-another-pair.png) How do you think procedural abstraction manages the complexity of a program?
:::::

::::{if-time}
6. Add more inputs to `draw brick wall` (and as needed to `draw row A` and `draw row B`) for:

   :::{div}
   :class: list-lower-roman

   1. Number of {var}`bricks per row`
   2. {var}`length` and {var}`width` of a brick
   3. Gap {var}`thickness`
   :::

   ```{image} ../../../../img/2-complexity/U2ImageVideoAddendum_img/draw-brick-wall-TIF.png
   :alt: "draw brick wall, rows: (21) bricks per row: (11) brick length: (30) width: (10) gap thickness: (5)"
   :class: indent
   ```

   :::{endnote}
   Add these extra inputs one at a time, not all at once! When you modify the length of a brick, that should also change the length of an end brick for row B. When you modify the gap thickness, that should also change the distance between the rows.
   :::
::::

:::::{for-you-to-do}
7. {anchor}`self-check-1`

   ::::{self-check}
   :standard: "AAP-3.B.1"

   Imagine you are developing a program that calculates the total cost of a shopping cart after applying a discount and taxes. Your team has created a function below that performs one step of this task. Which of the following demonstrates procedural abstraction in this scenario?\
   `PROCEDURE calculate_tax(cart, tax_rate)`

   :::{choice} Using the `calculate_tax` function without knowing the specific math operations inside it.
   :correct:

   Correct! Procedural abstraction allows using a function without needing to understand its implementation. You only need to know what it does, not how it does it.
   :::

   :::{choice} Reading through the function code to determine how it works so you can write your own version.
   Using the version already written by your team would demonstrate procedural abstraction. Procedural abstraction means you can use the function without knowing exactly how it works inside.
   :::

   :::{choice} Declaring `cart` and `tax_rate` variables outside of the function and using those variables when calling the function.
   A variable is a form of abstraction that holds values, but procedural abstraction refers to the benefit of the procedure itself.
   :::

   :::{choice} This is not a good example of procedural abstraction. Your team should not be writing a procedure to perform just one step of the task.
   Breaking larger programs into smaller pieces is a part of procedural abstraction.
   :::
   ::::

8. {anchor}`self-check-2`

   ::::{self-check}
   :standard: "AAP-1.A.2"

   You are reviewing the following two snippets of code written by a classmate:

   :::{div}
   :class: indent

   Code 1:

   ```text
   x ← 5
   y ← 3
   z ← x * y
   DISPLAY(z)
   ```

   Code 2:

   ```text
   length ← 5
   width ← 3
   area ← length * width
   DISPLAY(area)
   ```
   :::

   Which statement best explains why Code 2 is preferable?

   :::{choice} It runs faster than Code 1.
   Variable names do not affect execution speed.
   :::

   :::{choice} It uses meaningful variable names, making it easier to understand.
   :correct:

   Correct! Descriptive names improve readability and comprehension.
   :::

   :::{choice} It uses more variables, making the program more generalizable.
   Both codes use the same number of variables.
   :::

   :::{choice} There is nothing to make Code 2 preferable to Code 1.
   Code 2 is preferable due to better readability.
   :::
   ::::
:::::
