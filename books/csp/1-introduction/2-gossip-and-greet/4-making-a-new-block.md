# Making Your Own Block

:::{learn}
**On this page,** you will create a new![gossip response](../../../../img/1-introduction/gossip-response.png) block to make the program feel more like a conversation.

```{image} ../../../../img/1-introduction/gossip2-reporting.png
:alt: "gossip2 reporting 'Guess what. Gabrielle helped Señora'"
:class: indent
```
:::

:::::{for-you-to-do}
1. If it isn't open already, open your U1L2-Gossip project.
2. Create the ![gossip response](../../../../img/1-introduction/gossip-response.png) block:

::::{div}
:class: narrower

**Making a New Block**

```{image} ../../../../img/1-introduction/make-a-block-labeled.png
:alt: "image of 'Make a block' dialog box with 10 palette menus (Motion, Looks, Pen, Sound, Lists, Control, Sensing, Operation, Variables, Other) labeled 'Choose a color (a palette)'; a text box labeled 'Type a title for your block.'; three block shape options (puzzle-shaped/'Command', oval/'Reporter', and hexagonal/'Predicate') labeled 'Select a shape.'; two radio boxes (for all sprites, which is checked, and for this sprite only, which is not checked) with no label; and two buttons ('OK' and 'Cancel') labeled 'Click OK.'"
:class: indent noshadow
```

:::{div}
:class: list-lower-alpha

1. Create a new block by either clicking ![make a block button](../../../../img/1-introduction/make-a-block.png) near the end of the palette, clicking the **+** sign in the top right corner of the palette (shown below), or right-clicking (or control-clicking on a Mac) in an empty spot in the scripting area and choosing "make a block..." (shown below).

   ```{image} ../../../../img/1-introduction/plus-sign.png
   :alt: "plus sign atop palette"
   :class: indent
   ```

   ```{image} ../../../../img/1-introduction/make-a-block.jpg
   :alt: "make a block option"
   :class: indent
   ```

2. **Choose the color**, in this case red for Lists.

3. **Type the title** for your block: `gossip response`.

4. **Select the shape and click OK.** For this block, choose the oval *reporter* shape because you want it to *report* a value (the chosen response) to another block.
:::

:::{endnote}
Because you chose the reporter shape, the block editor opens with a <img src="../../../../img/blocks/report.png" alt="report" class="nopadtb"> block already attached to the hat block. Whatever input you give to `report` will become the value reported by your new block.
:::

**Coding the Block's Script**

:::{div}
:class: list-lower-alpha

5. **Drag in the blocks you need.** For your new block, use ![the list block](../../../../img/blocks/list-full-size.png) and ![item(1) of ()](../../../../img/1-introduction/item.png). Use the value reported by `list` as an input to `item`.

6. **Snap the blocks together.** The code's *structure* will be just like the code inside `who`, `does what`, and `who 2`.

7. **Fill all the inputs**.

   - For this project, click the down-arrow in `item` to change "1" to "random".
   - Then fill `list` with phrases like "Guess what," "I heard," or "Who cares!"

8. **Click OK** when you're satisfied.
:::
::::
:::::

{anchor}`vocab-1`

:::{vocab}
:size: full

\: **Procedures**, **Reporters**, and **Commands**

{ap-standard}`AAP-3.A.1, AAP-3.A.2`

A **procedure** is a named sequence of instructions that may take inputs and may report a value. Some languages call procedures *methods* or *functions*. Here are two types of procedures you have seen in Snap!:

- **Reporters** have an oval shape. They *report a value*.

  ```{image} ../../../../img/blocks/pick-random-empty-full-size.png
  :alt: "pick random () to ()"
  :class: indent
  ```

  ```{image} ../../../../img/blocks/list-full-size.png
  :alt: "list ()"
  :class: indent
  ```

  ```{image} ../../../../img/1-introduction/plus.png
  :alt: "() + ()"
  :class: indent
  ```

- **Commands** have a jigsaw puzzle shape. They *tell the computer to do something* without reporting a value.

  ```{image} ../../../../img/blocks/broadcast.png
  :alt: "broadcast ()"
  :class: indent
  ```

  ```{image} ../../../../img/blocks/point-in-direction-blank.png
  :alt: "point in direction ()"
  :class: indent
  ```

  ```{image} ../../../../img/blocks/say-empty-full-size.png
  :alt: "say ()"
  :class: indent
  ```
:::

{anchor}`exam-1`

:::::{ap-exam}
:size: full

::::{python-preview}
:::{dropdown} What would this look like in Python?
```python
def double(number):
    return 2 * number

```
:::
::::

{ap-standard}`AAP-3.A.7, AAP-3.C.2`

- The procedure ![PROCEDURE double (x) { RETURN (2 * x) }](../../../../img/1-introduction/double-block-definition.png) would be written as

  :::{div}
  :class: pre-container

  `PROCEDURE double(x) { RETURN(2 * x) }`
  :::

  or ![PROCEDURE double(x) { RETURN(2 * x) }](../../../../img/1-introduction/double-blocktran.png).

  Many languages (and the AP CS Principles Exam) use `return` instead of `report` as the name of the command to give a value back at the end of a function call.

- The exam uses "value of a procedure" to mean the value the procedure returns when called. For example, "the value of `double(5)`" means 10.

  {ap-standard}`AAP-3.A.9`
:::::

## Debugging

:::::{for-you-to-do}
```{image} ../../../../img/icons/pair-programming-swap.png
:alt: "Pair Programming Swap"
:class: imageRight
```

3. Test your custom `gossip response` block by clicking it several times. It should behave like the `who`, `does what`, and `who 2` blocks. Debug any problems before moving on.

   :::{sidenote}
   Review how to edit a block in [Unit 1 Lab 2 Page 2: Customizing and Debugging](3-customizing.md), if needed.
   :::

4. Use your new block: Edit `gossip 2`, and insert `gossip response` in place of the text "Oh, but...."

   ```{image} ../../../../img/1-introduction/gossip2-definition.png
   :alt: "gossip 2 { report (join (gossip response) ( ) (who 2) ( ) (does what) ( ) (who) ) }"
   :class: indent
   ```

   ::::{endnote}
   :::{dropdown} Why do I see plus signs around `gossip 2` in Snap! but they're not in this picture?
   Normally, when you are using the Block Editor, you see plus signs because you have to click on them to add inputs to your blocks. But to show you the finished code here, it looks cleaner without the plus signs.
   :::
   ::::

5. Test and debug `gossip 2` also.

6. Then test the whole program by clicking script D several times, and fix any bugs. <img src="../../../../img/icons/save-mini.png" alt="Save your work" class="nopadtb">
:::::
