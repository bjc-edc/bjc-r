# Snap! Cheat Sheet

This guide will show you how to match up the procedures in the AP exam language with the blocks in Snap!. If you need a quick introduction to programming in Snap!, check out the [Snap! Crash Course](snap-crash-course.md).

## Assignment, Display, and Input

There are **significant differences** between the language used on the AP exam and Snap! in this section.

:::{div}
:class: bordered-table three-col

**On the AP Exam**

<strong>In Snap!</strong>

**Notes**

`a ← expression`

![set (a) to (expression)](../../img/ref-guide/set-a-to-expression.png)

In Snap!, you must first create a variable before you use assign it a value. You can use the ![Make a variable](../../img/sys/make-a-variable.png) button in the Variables palette to create a global variable or ![script variables (a)](<../../img/blocks/script-variables(a).png>) to create a local (script) variable.

`DISPLAY (expression)`

![say (expression)](../../img/ref-guide/say-expression.png)

Variations on `say`:

![say (Hello!) for (2) secs](../../img/ref-guide/say-hello-for-2-secs.png)

![think (Hmm...)](../../img/ref-guide/think-hmm.png)

![think (I wonder...) for (5) secs](../../img/ref-guide/think-i-wonder-for-5-secs.png)

Another way to display:

![write (Welcome player!) size (12)](../../img/ref-guide/write-welcome-player-size-12.png)

There are several ways to display data to the user in Snap!. One way is in the form of speech balloons that are "spoken" by the sprites on the stage. Here is the behavior that results from running the instruction `say (expression)`:

```{image} ../../img/ref-guide/sprite-saying-expression.jpg
:alt: "arrowhead sprite saying the word 'expression' in a speech balloon"
:class: indent noshadow
```

In Snap!, there are also variations on this block such as:

- `say for ( ) secs`, which will only display the message for a specified number of seconds, and

- `think ( )` and `think ( ) for ( ) secs`, which both display the message as a thought balloon rather than as a speech balloon, like this:

  ```{image} ../../img/ref-guide/sprite-thinking-expression.jpg
  :alt: "arrowhead sprite thinking the word 'expression' in a thought balloon"
  :class: indent noshadow
  ```

The `write` block is very different, but it's still a form of output to the user. It writes the contents of the first input slot on the stage in the font size written in the second input slot.

`INPUT ()`

![ask () and wait](../../img/blocks/ask-empty-full-size.png)

![answer](../../img/blocks/answer-full-size.png)

In Snap!, user input is always prompted by running an `ask` command. The user is asked the question typed into the `ask` input slot, and their response can be accessed by using the `answer` block, which can be placed in an input slot just like a variable.
:::

## Arithmetic Operators and Numeric Procedures

There are **no major differences** between the language used on the AP exam and Snap! in this section.

:::{div}
:class: bordered-table three-col

**On the AP Exam**

<strong>In Snap!</strong>

**Notes**

`a + b`\
`a – b`\
`a * b`\
`a / b`

![(a) + (b)](../../img/ref-guide/a+b.png)

![(a) – (b)](../../img/ref-guide/a-b.png)

![(a) * (b)](../../img/ref-guide/axb.png)

![(a) / (b)](../../img/ref-guide/adivb.png)

These blocks are straightforward. You can put any numeric expressions in the input slots, including numbers or variables. For example: ![(b) / (2)](../../img/ref-guide/b-over-2.png) or ![((5) × (c)) + (3)](../../img/ref-guide/5c+3.png)

`a MOD b`

![(a) mod (b)](../../img/ref-guide/a-mod-b.png)

Same as above: You can use any numeric expressions as input. For example: ![(((5) × (c)) + (3)) mod (7)](../../img/ref-guide/5c+3-mod-7.png)

`RANDOM (a, b)`

![pick random (a) to (b)](../../img/ref-guide/pick-random-a-to-b.png)

Same as above: You can use any numeric expressions as input.
:::

## Relational and Boolean Operators

There is **one difference** between the language used on the AP exam and Snap! in this section: **you will need to create some procedures yourself**.

:::{div}
:class: bordered-table three-col

**On the AP Exam**

<strong>In Snap!</strong>

**Notes**

`a = b`\
`a ≠ b`\
`a > b`\
`a < b`\
`a ≥ b`\
`a ≤ b`

![(a) = (b)](../../img/ref-guide/a=b.png)

There is no `≠` block.

![(a) > (b)](../../img/ref-guide/a-gt-b.png)

![(a) < (b)](../../img/ref-guide/a-lt-b.png)

There is no `≥` block.\
There is no `≤` block.

The hexagonal block shape indicates that this is a *predicate* block; it only reports (returns) `true` or `false`.

There are no `≠` (not equal), `≥` (greater than or equal), or `≤` (less than or equal) blocks built into Snap!, but they are simple to build as needed: ![not ((a) = (b))](../../img/ref-guide/not-equal.png), ![not ((a) > (b))](../../img/ref-guide/not-less.png), and ![not ((a) < (b))](../../img/ref-guide/not-more.png).

`NOT condition`

![not ()](../../img/blocks/not.png)

Hexagonal input slots indicate that a predicate (`true`/`false`) expression (a condition)is expected as input.

`condition1 AND condition2`

![() and ()](../../img/blocks/and-full-size.png)

Same as above: Hexagonal input slots require predicate inputs.

`condition1 OR condition2`

![() or ()](../../img/blocks/or.png)

Same as above: Hexagonal input slots require predicate inputs.
:::

## Selection

There are **no major differences** between the language used on the AP exam and Snap! in this section.

::::{div}
:class: bordered-table three-col

**On the AP Exam**

<strong>In Snap!</strong>

**Notes**

:::{div}
:class: pre-container

`IF (condition) { <block of statements> }`
:::

![if](../../img/blocks/if-full-size.png)

Here is an example of how the `if` statement could look in Snap! when it has a condition and a sequence of statements:

```{image} ../../img/ref-guide/if-example.png
:alt: "if (player score > 100) { go to x: (0) y: (0) say (You win!) }"
:class: indent
```

:::{div}
:class: pre-container

`IF (condition) { <first block of statements> } ELSE { <second block of statements> }`
:::

![if else](../../img/blocks/if-else-full-size.png)

Here is an example of how the `if else` statement could look in Snap! when it has a condition and two sequences of statements:

```{image} ../../img/ref-guide/if-else-example.png
:alt: "if (player 1 score > player 2 score) { go to x: (100) y: (0) say (Player 1 wins!) } else { go to x: (-100) y: (0) say (Player 2 wins!) }"
:class: indent
```
::::

## Iteration

There are **no major differences** between the language used on the AP exam and Snap! in this section.

::::{div}
:class: bordered-table three-col

**On the AP Exam**

<strong>In Snap!</strong>

**Notes**

:::{div}
:class: pre-container

`REPEAT n TIMES { <block of statements> }`
:::

![repeat](../../img/blocks/repeat.png)

Here is an example of how the `repeat` statement could look in Snap! when it has an input number and a sequence of statements:

```{image} ../../img/ref-guide/repeat-example.png
:alt: "repeat (4) times { move (100) steps turn ↻ (90) degrees }"
:class: indent
```

```{image} ../../img/ref-guide/repeat-example-stage.jpg
:alt: "arrowhead sprite has just drawn a square"
:class: indent noshadow
```

:::{div}
:class: pre-container

`REPEAT UNTIL (condition) { <block of statements> }`
:::

![repeat until](../../img/blocks/repeat-until.png)

Here is an example of how the `repeat until` statement could look in Snap! when it has an input number and a sequence of statements:

```{image} ../../img/ref-guide/repeat-until-example.png
:alt: "set (squiral length) to (100) repeat until (squiral length) < 30 { move (squiral length) steps turn ↻ (90) degrees change (squiral length) by (-5) }"
:class: indent
```

```{image} ../../img/ref-guide/repeat-until-example-stage.jpg
:alt: "arrowhead sprite has just drawn a square spiral but stopped before reaching the center"
:class: indent noshadow
```
::::

## List Operations

There are **only small differences** in wording and structure between the language used on the AP exam and Snap! in this section.

::::{div}
:class: bordered-table three-col

**On the AP Exam**

<strong>In Snap!</strong>

**Notes**

`list[i]`

![item (i) of (list)](../../img/ref-guide/item-i-of-list.png)

For example,

```{image} ../../img/ref-guide/hello-goodbye.png
:alt: "list (hello) (goodbye) reporting the list [hello, goodbye]"
:class: indent
```

```{image} ../../img/ref-guide/goodbye.png
:alt: "item (2) of (list (hello) (goodbye)) reporting 'goodbye'"
:class: indent
```

You can tell what kind of input is expected in each input slot of a block in Snap! by its shape. For example, ![item () of 'list input slot'](../../img/blocks/item.png) takes a number as its first input (indicated by the round input slot) and a list as its second input (indicated by the small picture of a list):

```{image} ../../img/2-complexity/listpic.png
:alt: "picture of 2-item list"
:class: indent
```

In addition, there is a drop-down menu for the first input slot allowing you to select the first, the last, or a random item from the list instead of typing a number or dragging and dropping a variable in.

`list[i] ← list[j]`

![replace item (i) of (list) with (item (j) of (list))](../../img/ref-guide/replace-item-i-of-list-with-item-j-of-list.png)

At first glance, this looks a little different on the exam than in Snap!, but if you read the Snap! out loud, it is clear what it does: It replaces the item at position number {var}`i` in the list with the item at position number {var}`j` in the list.

Here's an example:

```{image} ../../img/ref-guide/replace-example.png
:alt: "replace item (2) of (shopping list) with (rye bread)"
:class: indent
```

`list ← [value1, value2, value3]`

![set (list) to (list (value1) (value2) (value3))](../../img/ref-guide/set-list-to-list-value1-value2-value3.png)

In Snap!, it's recommended not to name any variable {var}`list` because there is a block called `list` that creates new lists. Here are some examples of better list names (really, anything but "list" is fine; that variable name is only shown at left to match the AP Exam reference sheet): ![set (shopping list) to (list (apples) (bananas) (oranges) (carrots) (bread) (rice))](../../img/ref-guide/set-list-example-1.png) ![set (artist names) to (list (list (Ariana) (Grande)) (list (Bruno) (Mars)) (list (Selena) (Gomez)) )](../../img/ref-guide/set-list-example-2.png)

:::{div}
:class: pre-container

`FOR EACH item IN list { <block of statements> }`
:::

![for each (item) in (list)](../../img/ref-guide/for-each-item-in-list.png)

You can change the name of the first variable by clicking it.

Here is an example of how the `for each` statement could look in Snap! when it has a real list name and a statement inside:

![for each (grocery item) in (shopping list) { say (grocery item) for (2) secs }](../../img/ref-guide/for-each-example.png)

`INSERT (list, i, value)`

![insert (value) at (i) of (list)](../../img/ref-guide/insert-value-at-i-of-list.png)

:::{div}
:class: pseudop

The `insert` command in Snap! works the same as the `INSERT` procedure in the language on the AP exam; only the order of the inputs is different.
:::

`APPEND (list, value)`

![add (value) to (list)](../../img/ref-guide/add-value-to-list.png)

:::{div}
:class: pseudop

The Snap! `add` command works like the `APPEND` procedure; only the order of inputs is different.
:::

`REMOVE (list, i)`

![delete (i) of (list)](../../img/ref-guide/delete-i-of-list.png)

:::{div}
:class: pseudop

The Snap! `delete` command works like the `REMOVE` procedure; only the order of inputs is different.
:::

`LENGTH (list)`

![length of (list)](../../img/ref-guide/length-of-list.png)

Note that Snap! has two `length` blocks:

- a "List" `length` block for measuring lists: ![length of 'list input slot'](../../img/blocks/length-list.png) and
- an "Operators" `length` block for measuring strings: ![length of 'text input slot'](../../img/blocks/length-of-blank-operator.png)

You can tell them apart by the palette they are in (Variables or Operators), their color, and the shape of their input slot (a tiny picture of a list or a white typing slot for words).
::::

## Procedures

::::{div}
:class: bordered-table three-col

**On the AP Exam**

<strong>In Snap!</strong>

**Notes**

:::{div}
:class: pre-container

`PROCEDURE name (parameter1, parameter2, ...) { <instructions> }`
:::

Empty *command* block definition![name (parameter1) (parameter2) {}](../../img/ref-guide/command-def.png)

In Snap!, procedures that *do* something are called *commands*. Command blocks have a rectangular, puzzle-piece shape because they are instructions to the computer designed to be snapped together one after another.

When you make a block, you choose the name of the block, the input parameters, and the palette it should appear in (the color). Then you design the instructions that will run when the block is clicked. Here is an example of what a real command block definition might look like in Snap!:

```{image} ../../img/ref-guide/draw-square-def.png
:alt: "draw square, size: (size) { pen down repeat (4) { move (size) steps turn ↻ (90) degrees } }"
:class: indent
```

You can learn more about making block and adding inputs on the Snap! Cheat Sheet.

:::{div}
:class: pre-container

`PROCEDURE name (parameter1, parameter2, ...) { <instructions> RETURN expression }`
:::

Empty *reporter* block definition![name (parameter1) (parameter2) {report ()}](../../img/ref-guide/reporter-def.png)

In Snap!, procedures that *report* (return) a value are called *reporters*. Reporter blocks have a rounded shape and they can either be clicked to report a value to the programmer or they can be dropped into an empty input slot of another block to be used as input.

When you make a reporter block, the block definition automatically includes a `report` block. The value of the expression in the input slot of this `report` block is the value that is returned when the reporter is run.

Here is an example of what a real reporter block definition might look like in Snap!:

```{image} ../../img/1-introduction/double-block-definition.png
:alt: "PROCEDURE double (x) { RETURN (2 * x) }"
:class: indent
```
::::

## Robot

These blocks **do not exist** in Snap!, but Snap! has something similar: sprite motion. The big difference is that the robot blocks in the AP language work on a grid, so the robot can move only vertically or horizontally. In Snap!, sprites move much more flexibility, but you can use Snap! blocks to simulate robot motion.

::::{div}
:class: bordered-table two-col

**On the AP Exam**

<strong>Notes on Recreating in Snap!</strong>

`MOVE_FORWARD ()`

In Snap!, you can use the ![move ( ) steps](../../img/blocks/move-empty-full-size.png) block to move the sprite forward any number of steps.

:::{div}
:class: pseudop

On the exam, you can't give `MOVE_FORWARD ()` an input, so if you want to move more than one grid square, you have to call the procedure repeatedly.
:::

:::{div}
:class: pseudop

You can use the `move` block in Snap! to simulate the AP `MOVE_FORWARD ()` procedure: Just use an input that is exactly the same size as the side length of the squares in your grid.
:::

`ROTATE_LEFT ()`\
`ROTATE_RIGHT ()`

In Snap!, you can use the ![turn ↺ (90) degrees](../../img/blocks/turn-left-90-full-size.png) and ![turn ↻ (90) degrees](../../img/blocks/turn-right-90-full-size.png) blocks to turn the sprite any number of degrees.

:::{div}
:class: pseudop

On the exam, you can't give `ROTATE_LEFT ()` or `ROTATE_RIGHT ()` an input; these AP procedures always turn exactly 90 degrees since they are used only to move a robot in a grid.
:::

:::{div}
:class: pseudop

You can use the `turn ↺` or `turn ↻` blocks in Snap! to simulate the AP `ROTATE_LEFT ()` or `ROTATE_RIGHT ()` procedures: Just use 90 degrees as the input.
:::

`CAN_MOVE (direction)`

:::{div}
:class: pseudop

In Snap!, there are several ways to detect what is around the sprite, but since there is no robot, there is nothing quite like `CAN_MOVE (direction)`, which returns true or false depending on whether or not the robot can move in that direction without running into a wall or walking off of the maze.
:::

In Snap!, you can use these blocks to help your sprites determine how to move: ![touching 'color input slot'?](../../img/blocks/touching-color.png), ![color 'color input slot' is touching 'color input slot'?](../../img/blocks/color-is-touching-color.png), and

![touching () ? block with menu open showing three options: mouse-pointer, edge, and pen trails](../../img/blocks/touching-menu-open.png)
::::
