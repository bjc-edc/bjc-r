# Blocks with Inputs

:::{learn}
**On this page,** you will use inputs to allow one block to do many things.
:::

On the previous page you used blocks `asterisk` and `pinwheel` that we wrote for you, each with an input for the number of spokes. Now you're going to learn how to create your own blocks with inputs.

:::{for-you-to-do}
1. [![Click here to load a starter project. Then save it.](../../../../img/icons/load-save.png)](snap:prog/1-introduction/U1L3-Pinwheel.xml)\
   Make 5 copies of the script and modify those copies so that they make pinwheel designs like these with 3, 4, 5, 6, and 12 branches.\
   <img src="../../../../img/1-introduction/Blockswith-Inputs_img/3.png" alt="pinwheel with 3 branches" class="noshadow" height="120"> <img src="../../../../img/1-introduction/Blockswith-Inputs_img/4.png" alt="pinwheel with 4 branches" class="noshadow" height="120"> <img src="../../../../img/1-introduction/Blockswith-Inputs_img/5.png" alt="pinwheel with 5 branches" class="noshadow" height="120"> <img src="../../../../img/1-introduction/Blockswith-Inputs_img/6.png" alt="pinwheel with 6 branches" class="noshadow" height="120"> <img src="../../../../img/1-introduction/Blockswith-Inputs_img/12.png" alt="pinwheel with 12 branches" class="noshadow" height="120">

2. Look at two of your scripts, and write down all of the differences between them.
:::

{ap-standard}`CRD-2.B.3 (white text)`

The scripts are essentially all the same; only some of the *input values* change. Instead of having many separate scripts, you can make one general block ![pinwheel, branches:()](../../../../img/1-introduction/pinwheel-block.png) that will draw *all* such designs. The block has to work for a variety of inputs.

:::::::{for-you-to-do}
```{image} ../../../../img/icons/pair-programming-swap.png
:alt: "Pair Programming Swap"
:class: imageRight
```

3. Create a `pinwheel` block with an input for the {var}`number of branches`. Instructions are below and you can also watch the process in the video that follows the instructions.

   ::::::{div}
   :class: narrower

   **Making a Block with an Input**

   :::::{div}
   :class: list-lower-alpha

   1. **Create a new block, type the block name and the label for your input, and click OK.** For this project, type `pinwheel, branches:`.

      ::::{endnote}
      :::{dropdown} Click for an image of naming the new block.
      ```{image} ../../../../img/1-introduction/Blockswith-Inputs_img/category.png
      :alt: "Make a block"
      :class: indent
      :height: 300px
      ```

      This block is about *moving* your sprite, so you might choose the blue Motion palette.

      Using a comma and a colon are not requirements; they are here to help with clarity.
      :::
      ::::

   2. **Click the + (plus sign) after "`branches:`", type the name of the input, and click OK** to add the input slot. For this project, click the + after "`branches:`" and type {var}`number of branches` as the name of your input.

      ::::{endnote}
      :::{dropdown} Click for images of naming the input.
      ```{image} ../../../../img/1-introduction/Blockswith-Inputs_img/plusSign.png
      :alt: "Plus sign"
      :class: indent
      :height: 75px
      ```

      ```{image} ../../../../img/1-introduction/Blockswith-Inputs_img/inputName.png
      :alt: "Create input name"
      :class: indent
      :height: 175px
      ```
      :::
      ::::

      :::{endnote}
      ```{image} ../../../../img/1-introduction/prototype.png
      :alt: "Snap! hat block: pinwheel, branches: (number of branches)"
      :class: indent
      ```

      The picture of a blue `pinwheel` block inside the hat block is called the *prototype* of the block. As you add inputs and maybe title text to the prototype, it looks exactly like what the finished block will look like to the user, except that where the input slots go, there are orange ovals containing the *names* of the inputs.
      :::

   3. **Drag in the blocks you need, and use the new input.**

      - In this project, drag one of your pinwheel scripts into the Block Editor and snap it to the `pinwheel` hat block.
      - Then, drag the new input {var}`number of branches` in to replace the values that change to allow for more general use of the script.

      ::::{endnote}
      :::{dropdown} Click for an image of setting up the code inside the Block Editor.
      ```{image} ../../../../img/1-introduction/Blockswith-Inputs_img/blockwith21.png
      :alt: "pinwheel, branches:(number of branches) {repeat(21){move(100) steps; move(-70) steps; turn clockwise(360/21) degrees}}"
      :class: indent
      ```

      ```{image} ../../../../img/1-introduction/Blockswith-Inputs_img/numberofbranches.png
      :alt: "pinwheel, branches:(number of branches){repeat(number of branches){move(100) steps; wait(0.1) secs; move(-70) steps; wait(0.1) secs; turn clockwise(360/number of branches) degrees}}"
      :class: indent
      ```
      :::
      ::::
   :::::
   ::::::

   ::::{endnote}
   :::{dropdown} Click for a video of of the whole process of building the `pinwheel` block.
   ```{image} ../../../../img/1-introduction/Blockswith-Inputs_img/blocks-with-inputs.gif
   :alt: "Animation summarizing how to create a block with input."
   :class: indent
   ```
   :::
   ::::
:::::::

:::{take-note}
{ap-standard}`DAT-1.A.1`

<strong>What kind of data can be an input?</strong>

All kinds of data. In this example, the input is supposed to be a number, but *any* kind of value can be used as an input. For instance, you've seen the `list` block called with text as inputs. In Snap!, any kind of data can be used as an input, can be reported by a block, or can be put in a list.
:::

{anchor}`vocab-1`

:::{vocab}
:size: full

\: What's an input? **Parameter** vs. **Argument**

{ap-standard}`AAP-3.A.3`

- A **parameter** (or *formal parameter*) is the input *name,* such as {var}`number of branches`. The input name is set in the block definition. It never changes.

  ```{image} ../../../../img/1-introduction/example-parameter.png
  :alt: "image of complete pinwheel, branches:(number of branches) block definition with parameter label pointing to number of branches"
  :class: indent
  ```

- An **argument** (or *actual argument*) is the input *value,* such as 6 for a hexagonal pinwheel. The input value is given each time the block is run; it can be a different value each time.

  ```{image} ../../../../img/1-introduction/example-argument.png
  :alt: "pinwheel, branches: (6) with argument label pointing to the input 6"
  :class: indent
  ```

We use the word "input" both for parameters (input names) and for arguments (input values).
:::

:::{take-note}
{ap-standard}`AAP-3.B.5`

Here is another kind of *abstraction*: input parameters like {var}`number of branches` allow you to *generalize* your blocks; the same code can be reused with different input values to get different results.
:::

{ap-standard}`AAP-3.B.4`

Originally, you made five copies of the pinwheel script to create five slightly different pinwheels. Now, you've made a single procedure that includes the shared features of these five scripts and uses a parameter to handle the differences.

:::::{for-you-to-do}
{ap-standard}`CRD-2.G`

```{image} ../../../../img/icons/save-mini.png
:alt: "Save Your Work"
:class: imageRight
```

4. Comment your code.

   ::::{take-note}
   **Debugging Tip: Commenting Your Code**

   {ap-standard}`CRD-2.G.2`

   Adding comments to your code may help you remember what your code does, helps other people reading your code to understand it, and can help you avoid bugs by increasing the clarity of your program. But it won't do any of those things if you comment every line of code, so each comment just says how a block inside your script works. You can add comments to your Snap! code by right-clicking (or control-clicking) in the Scripts area and choosing "add comment." Click for an animation that shows how.

   :::{dropdown} Click for an animation that shows how.
   ```{image} ../../../../img/2-complexity/Debugging/commenting.gif
   :alt: "Animation on how to add a comment to a block and how a comment added to a hat block becomes that custom block's help message."
   :class: indent
   ```
   :::

   You can attach a comment *to the hat block* in the Block Editor to create a help message for your block. This is the *best* way to comment, because people can find out what your block does without having to look inside, just like the help messages for primitive blocks.

   :::{div}
   :class: borderless-table

   **Bad commenting:**

   ```{image} ../../../../img/1-introduction/bad-comments.png
   :alt: "an example of bad commenting: block definition for a square-drawing block called 'square' with a comment attached to the repeat (4) block that says, 'a square has four sides' a comment attached to the move (size) steps block that says, 'the move says how big to make it', and a comment attached to the turn right (90) degrees block that says, 'You have to turn (90) degrees'"
   :class: indent
   ```
   :::

   :::{div}
   :class: borderless-table

   **Good commenting:**

   ```{image} ../../../../img/1-introduction/good-comments.png
   :alt: "an example of good commenting: block definition for a square-drawing block called 'square' with a comment attached to the hat block that says, 'This block draws a square. The input says how big to make the sides of the square.'"
   :class: indent
   ```

   ```{image} ../../../../img/1-introduction/askhelp.png
   :alt: "the 'square' block with the right-click menu open and the 'help...' option selected"
   :class: indent
   ```

   ```{image} ../../../../img/1-introduction/squarehelp.png
   :alt: "a Help window with a picture of the 'square' block followed by the text 'This block draws a square. The input says how big to make the sides of the square.' and then an 'OK' button"
   :class: indent
   ```
   :::

   Part of the reason some people emphasize the importance of detailed comments is that they are programming in text languages, which discourage long variable and procedure names. (Typically, you can't include spaces in the names, and you have to type the entire name every time you use that variable or procedure.) So you see names like `substLcUc` instead of `substitute lower case letters for upper case letters in string`. If a program is full of drastically abbreviated names for procedures and variables, it's no surprise if the code needs documentation. In Snap<em>!,</em> the names in the program can be self-documenting.
   ::::
:::::

## More About Program Documentation

{ap-standard}`CRD-2.G.1, CRD-2.G.5`

Commenting is only one form of documentation. It's not the *best* form, because attaching a comment to a particular place in the program documents only that one procedure or code segment, and doesn't explain how different sections of the program interact. But commenting is an easy way to document small details.

Documentation can be *external* (written for users of the program) or *internal* (written for yourself or other developers of the program). Both kinds are important, if it's a program people other than the author are going to use. Usually they should be separate documents—another reason why comments aren't the best form of documentation.

{ap-standard}`CRD-2.G.4`

If you're writing a program by yourself, internal documentation may seem silly. "I know how my own program works." But if the program will still be in use a year later, it will probably need maintenance, and you may well have forgotten the details of its implementation. In a programming class like this one, most of the programs you write are very small, and you can understand them at a glance. But real programs are generally much bigger than lab exercises designed to take less than an hour of work.

{ap-standard}`CRD-2.G.3`

It's best if the first attempt at documentation is made even before starting to code. The documentation will specify the desired program behavior (external) and the intended program structure (internal). These documents can be used in testing the code to ensure that it behaves as planned.

:::{for-you-to-do}
{ap-standard}`AAP-3.A part a`

5. Create a script that draws two pinwheels on the stage, with different numbers of spokes.
:::

{ap-standard}`AAP-3.A.4`

When you embed a command procedure (such as `pinwheel`) within a script, the procedure is completed before continuing the script that called it.

:::::{for-you-to-do}
6. {anchor}`self-check-1`

   ::::{self-check}
   :standard: "CRD-2.G.2"

   Consider these two scripts, and check all that are true.

   ```{image} ../../../../img/1-introduction/1-3-3-compare-script-1.png
   :alt: "pen down; repeat (10) {move (10) steps; turn right (15) degrees}"
   :class: indent
   ```

   ![pen down (with comment: set pen color to green); repeat (10) {move (10) steps; turn right (15) degrees}](../../../../img/1-introduction/1-3-3-compare-script-2.png)

   :::{choice} Both scripts have the same behavior.
   :correct:

   Correct! One script has a comment, but it doesn’t change how the program runs.
   :::

   :::{choice} One script has a comment, but it doesn’t change how the program runs.
   :correct:

   Correct! Adding a comment does not change the script.
   :::

   :::{choice} In one script, the pen color will be green.
   Adding a comment will not change the behavior of the script.
   :::

   :::{choice} The script with the comment will not run.
   A script will run exactly the same way with or without a comment.
   :::
   ::::
:::::

::::{take-it-further}
:::{div}
:class: list-upper-alpha

1. These images were created with the `pinwheel` block and `set pen color`. Create your own art.

   ```{image} ../../../../img/1-introduction/Blockswith-Inputs_img/Wreath1.png
   :alt: "wreath of rainbow colored pinwheels"
   :class: indent
   :height: 200px
   ```

   ```{image} ../../../../img/1-introduction/Blockswith-Inputs_img/Wreath2.png
   :alt: "wreath of rainbow colored pinwheels"
   :class: indent
   :height: 200px
   ```

2. Make an animation.

   ```{image} ../../../../img/1-introduction/Blockswith-Inputs_img/branchesCycle.gif
   :alt: "Branch Cycle Animation"
   :class: indent
   :height: 200px
   ```
:::
::::
