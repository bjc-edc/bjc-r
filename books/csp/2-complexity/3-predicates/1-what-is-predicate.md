# What's a Predicate?

:::{learn}
**In this lab,** you will develop tools to help solve word puzzles by searching for words that match specific characteristics.

**On this page**, you will review predicates and build a few that you can use in other projects.
:::

{ap-standard}`AAP-2.H.1`

As you know, predicates are reporter blocks (functions) that always report a *Boolean value* (they report only the values <img src="../../../../img/blocks/true.png" alt="true" class="nopadtb"> or <img src="../../../../img/blocks/false.png" alt="false" class="nopadtb">). In Snap!, predicates are represented by hexagonal blocks. They compute the *condition* used by *conditionals* (such as `if`, `if else`, or `repeat until`) to decide when to do something.

::::{take-note}
So, the *input type* of a conditional is Booleans, and the *output type* of a predicate is also Booleans.

{anchor}`vocab-1`

:::{vocab}
:size: full

\: **Input Type**, **Output Type**, **Domain**, and **Range**

- The **input type** (often called **domain** by programmers) of a function is the type of data that it accepts as input.
- The **output type** (often called **range**) of a function is the type of data that it reports as output.
:::

Along with "abstraction," these two ideas are among the most important in computer science. If you get in the habit of using them in your thinking, you'll have many fewer bugs in your programs, because you'll automatically double-check that the output type of a reporter matches the input type of the block in which you're trying to use it.
::::

Predicates ask a true/false question such as "Is the random number 3?" or "Is this sprite touching the sprite called 'Leader'?"

Every `if else` block has two scripts inside of it, exactly one of which will be run depending on the value that the predicate reports. Then the computer continues with whatever comes after the `if else` block.\
[<img src="../../../../img/2-complexity/more-complicated-who-conditional.png" alt="if (pick random (1) to (4)) = (3) { report (join (who) (&#x27;, who&#x27;) (does what) ( ) (who) (,)) } else { report (who) }" class="indent">](../../1-introduction/2-gossip-and-greet/5-if-else.md) [<img src="../../../../img/1-introduction/move-tiny-no-comment.png" alt="when green flag clicked: repeat until (touching (Leader)?) { point towards (Leader) move (1) steps }" class="indent">](../../1-introduction/5-follow-the-leader/2-sprite-interaction.md)

:::::{for-you-to-do}
1. :::{div}
   :class: newProject

   <span class="text">"U2L3-Predicates"</span>![Create a new project called U2L3-Predicates](../../../../img/icons/new-project-called.png)
   :::

2. In [Unit 1 Lab 5](../../1-introduction/5-follow-the-leader/1-following-sprites.md), you made a script to get the sprite to follow the mouse.

   ```{image} ../../../../img/2-complexity/U2-follow-that-mouse.png
   :alt: "go to (mouse-pointer)"
   :class: indent
   ```

   {ap-standard}`AAP-2.E part a`

   Now use one or more of the following *relational operators* to create a script that lets you use your mouse to write on the stage in two colors depending on the mouse's position on the stage.

   ```{image} ../../../../img/2-complexity/relations.jpg
   :alt: "less than, equal to, and greater than predicate blocks"
   :class: indent
   ```

   ::::{endnote}
   :::{dropdown} Click for an example of writing on the stage in two colors.
   ```{image} ../../../../img/2-complexity/writing-mouse-on-stage.gif
   :alt: "using the mouse to write 'mouse' on the stage"
   :class: indent
   ```
   :::
   ::::
:::::

{anchor}`exam-1`

::::::{ap-exam}
:size: full

{ap-standard}`AAP-2.E.2`

:::::{div}
:class: pseudop

You may see these five relational operators: `=, >, <, ≥, ≤` as well as a sixth: `≠`, which means "not-equal" and reports `false` if the two inputs are equal and otherwise reports `true` (if they are not equal). When you write the ![() not equal ()](../../../../img/2-complexity/not-equal.png) block, it will work like this:

::::{python-preview}
:::{dropdown} What would this look like in Python?
```python
3 != 4
```
:::
::::

```{image} ../../../../img/2-complexity/not-equal-reporting-true.png
:alt: "(3) not equal (4) reporting true"
:class: indent
```

```{image} ../../../../img/2-complexity/not-equal-reporting-false.png
:alt: "(3) not equal (3) reporting false"
:class: indent
```
:::::

These six relational operators all report a Boolean value (`true` or `false`).
::::::

::::{for-you-to-do}
3. ```{image} ../../../../img/2-complexity/draggable-check-box.png
   :alt: "draggable box checked"
   :class: imageRight
   ```

   Make the sprite draw only if the mouse button is down, so that you can draw disconnected shapes. You'll need to uncheck the "draggable" box above the scripting area (shown right) before you try this (so that Snap! doesn't think you are trying to drag the sprite when you click).

   :::{sidenote}
   You'll probably want to use the ![mouse down? predicate block](../../../../img/blocks/mouse-down.png) block, which you can find in the Sensing palette.
   :::

   ```{image} ../../../../img/2-complexity/bicolor-hello.png
   :alt: "bicolor printed hello"
   :class: indent
   :height: 200px
   ```
::::

{anchor}`vocab-2`

:::{vocab}
:size: full

\: **Sequencing**, **Selection**, and **Iteration**

{ap-standard}`Selection: AAP-2.G.1; sequencing, selection, iteration: AAP-2.A.4`

**Selection** means deciding (selecting) which part of an algorithm to run based on whether a condition is true or false.

Every algorithm can be constructed using **sequencing** (following steps in order), **selection** (deciding), and **iteration** (repeating).
:::

:::::{for-you-to-do}
4. {anchor}`self-check-1`

   ::::{self-check}
   :standard: "AAP-2.E.4B"

   Consider the following code segment.

   ```{image} ../../../../img/2-complexity/2-3-1-password.png
   :alt: "set (password) to (secret); ask (What is the password?) and wait; if (answer) ≠ (password) {say (Access denied!)} else {say (Access granted!)}"
   :class: indent
   ```

   If a user enters "password123," what will be the output?

   :::{choice} Access granted!
   "password123" does not match "secret" so the if condition is true.
   :::

   :::{choice} Access denied!
   :correct:

   Correct! Since "password123" does not equal "secret," the if condition is true, and "Access denied!" is displayed.
   :::

   :::{choice} No output; there will be an error message.
   This code will run without errors and always produces output.
   :::

   :::{choice} No output; the code does not provide an output for this situation.
   The code handles all inputs and always says either "Access granted!" or "Access denied!"
   :::
   ::::

5. {anchor}`self-check-2`

   ::::{self-check}
   :standard: "AAP-2.L.1D"

   Do the following code segments produce the same outcome?

   ```{image} ../../../../img/2-complexity/2-3-1-less-than-100.png
   :alt: "if (xposition) < (100) {set pen color to (blue)} else {set pen color to (yellow)}"
   :class: indent
   ```

   ```{image} ../../../../img/2-complexity/2-3-1-greater-than-100.png
   :alt: "if (xposition) > (100) {set pen color to (yellow)} else {set pen color to (blue)}"
   :class: indent
   ```

   :::{choice} No, wherever one code segment sets the pen color to blue, the other sets the pen color to yellow (and vice versa).
   In most cases, the two code segments will set the pen color to the same color. Notice the two code segments have different inequality signs (one is less than, the other is greater than).
   :::

   :::{choice} No, they have different outcomes when the x position of the sprite is 100.
   :correct:

   Correct! For "if x position less than 100," the else condition will run when x = 100 (and the pen color will be yellow). Similarly, for "if x position greater than 100," the else condition will run when x = 100 (and the pen color will be blue).
   :::

   :::{choice} Yes, the outcome for both segments is no change; the pen color will never change.
   In both code segments, the pen color will change based on the sprite's x position.
   :::

   :::{choice} Yes, wherever one code segment sets the pen color to blue, the other does too (and likewise for yellow).
   This is true except when the sprite's x position is exactly 100.
   :::
   ::::
:::::
