# Unit 1: Functions and Data

## Lab 1: Introduction to Snap!

{anchor}`vocab-1`

:::{vocab}
[**Lab 1, Page 1**](L1/01-say-hello-to-snap.md#vocab-1): **Block**

A **block** is a piece of code. If you click a block, the computer will run the code.
:::

{anchor}`vocab-2`

:::{vocab}
[**Lab 1, Page 1**](L1/01-say-hello-to-snap.md#vocab-2): **Reporters** and **Inputs**

- There are several kinds of blocks in Snap!. The `say hello` block is a **reporter** block. (You can tell because it is rounded on the ends.) Reporters do a computation and then "report" the result, such as the reporter block below that is reporting the text "olá Ana."

  ```{image} ../../../sparks/img/U1/lab01/say-hello-with-inputs-reporting.png
  :alt: "say hello to ('Ana') in ('Portuguese') reporting 'olá Ana'"
  :class: indent
  ```

- Many blocks, like `say hello`, accept an **input** that will customize what they do. Inputs appear as spaces you can edit. The `say hello` block accepts two inputs: a name and a language. As you've seen, changing the inputs to a reporter can change the output it reports.
:::

## Lab 2: Super Short Stories

{anchor}`vocab-3`

:::{vocab}
[**Lab 2, Page 6**](L2/06-adding-an-input.md#vocab-1): **Hat blocks**

**Hat blocks** tell you when a piece of code should be run and what (if any) inputs it takes.

```{image} ../../../sparks/img/U1/lab02/plural-hat.png
:alt: "'plural of (word)' inside a hat-shaped block"
:class: indent
```

This code will run whenever the `plural` block is called, and takes one input called {var}`word`.
:::

{anchor}`vocab-4`

::::{vocab}
[**Lab 2, Page 6**](L2/06-adding-an-input.md#vocab-2): **Abstraction**

:::{todo}
Will they be watching a video on abstraction here? Or does Dan mention it in welcome? It feels so..abstract..here that I wonder what students will take from it. If I wasn't bound to use the term abstraction, I'd probably emphasize the benefit of reuse "When we realize we've developed a useful piece of functionality that we might want to use in other places, we can turn it into its own block." Anyway just musings from your local "abstraction" skeptic, feel free to delete. -- PF 8/20/21

I added your text at the beginning and am open to a Dan video and/or more discussion about teaching abstraction. :) --MF, 8/20/21
:::

When you've developed a useful piece of code that you want to use in other places, you can turn it into its own block. This is a form of *abstraction*. **Abstraction** is an important idea in computer science. One kind of abstraction is breaking up a large problem into smaller sub-problems.

:::{endnote}
For example, instead of putting <img src="../../../sparks/img/U1/lab02/join-random-animal-s.png" alt="join (random animal) (s)" class="inline-block"> into an input slot of `super short story`, you can create a <img src="../../../sparks/img/U1/lab02/plural-of.png" alt="plural of ()" class="inline-block"> block and put `random animal` in its input slot.
:::

This makes your code easier to read, you can use the new block again in other places, and once the block is working, you don't need to think about *how* it works each time you use it.
::::

{anchor}`vocab-5`

::::{vocab}
[**Lab 2, Page 7**](L2/07-creating-editing-blocks.md#vocab-1): **Variables**

:::{todo}
Revisit how to do this better for the middle school level. --MF, 7/23/23
:::

Block inputs (such as {var}`job`, {var}`action`, {var}`number`, and {var}`plural animal`) are a type of **variable** because the value that they provide to the `join` block *varies* based on what is typed into the input slots of the `super short story` block.

:::{todo}
Should this mention that block/script local is different from sprite local? -bh 2/6/22
:::
::::

## Lab 4: Image Manipulation

{anchor}`vocab-6`

:::{vocab}
[**Lab 4, Page 1**](L4/01-picture-of-a-pixel.md#vocab-1): **Pixel**

A **pixel** (short for <span style="font-weight: bold">pic</span>ture <span style="font-weight: bold">el</span>ement) is the smallest programmable unit of color on a screen.
:::

{anchor}`vocab-7`

:::{vocab}
[**Lab 4, Page 1**](L4/01-picture-of-a-pixel.md#vocab-2): **Resolution**

**Resolution** is the level of detail in an image.
:::

{anchor}`vocab-8`

:::::{vocab}
[**Lab 4, Page 2**](L4/02-exploring-rgb-colors.md#vocab-1): **List**

A **list** is an ordered sequence of items.

::::{endnote}
:::{dropdown} Where have you seen a list before?
You've seen a list before when you selected random items from lists in the Super Short Story project:

![random job: {report (item (random) of (list (artist) (computer programmer) (cashier) (musician) (landscaper) (nurse) (plumber)))}](../../../sparks/img/U1/lab02/random-job-block-editor.png)

The output of `random job` was a random item from the list of jobs.

The output of `RGB pixel` is a list of three values: the amount of red, green, and blue for one pixel.
:::
::::
:::::

{anchor}`vocab-9`

:::::{vocab}
[**Lab 4, Page 3**](L4/03-investigating-and-storing-images.md#vocab-1): **Sprites** and **Costumes**

A **sprite** is an object that has scripts and a costume and can even move around on the stage.

::::{endnote}
:::{todo}
Mary, this image still needs an update. --MF, 9/13/21
:::

This project has two sprites: the Image sprite (in the center of the stage), and the PixelGrid sprite (in the top left). The Image sprite has the code you'll be playing with, and the PixelGrid sprite has the code that makes the grid of pixels.

:::{dropdown} Click for an image of the stage and the sprites.
```{image} ../../../sparks/img/U1/lab04/image-manipulation-stage-sprites.jpg
:alt: "image of Snap! stage with two sprites: the parrot photo and the grid of pixels. Below the stage is a row of several buttons (new sprite, edit sprite, new sprite from webcam, and delete sprite), and below that are two sprite buttons: 'Image', which has a small picture of the parrots; and 'PixelGrid', which shows no image."
:class: indent
```
:::
::::

A **costume** is picture that can be "worn" by a sprite.

:::{endnote}
Each sprite has a current costume and perhaps other possible costumes. The `use costume` block switches the Image sprite's current costume to the costume selected in the dropdown menu.
:::
:::::

{anchor}`vocab-10`

:::::{vocab}
[**Lab 4, Page 3**](L4/03-investigating-and-storing-images.md#vocab-2): **Table**

A list is an ordered sequence of items, and a **table** is an ordered sequence of lists. So, *a table is a list of lists*. Each row in a table is another smaller list.

::::{endnote}
The output of the `pixels of my costume` block is a table with three columns. Each row is one pixel from the image (each with red, green, and blue values), so the three columns in the table are the amount of red, green, and blue in each pixel of the image.

:::{todo}
Once day, a picture might be nice inside this hint. --MF, 9/13/21
:::

:::{dropdown} Click for instructions for viewing a table as a list of lists.
Click the `pixels of my costume` block, and then right-click the table that appears and select "list view...". You will see the exact same data displayed as a list of lists. (You can right-click the over-arching list and select "table view..." to see the data as a table again.)
:::
::::
:::::

{anchor}`vocab-11`

:::{vocab}
[**Lab 4, Page 4**](L4/04-pixel-mapper.md#vocab-1): **Abstraction**

Hiding the details of *how* `color from pixel` selects the correct RGB value from a pixel (so you don't have to see the extra `item of` block) is a form of **abstraction**.
:::

{anchor}`vocab-12`

:::::{vocab}
[**Lab 4, Page 4**](L4/04-pixel-mapper.md#vocab-2): **Higher-Order Function**

`Map` is a **higher-order function**. That just means that it's a function that takes a function (in this case, `color from pixel`) as input.

::::{endnote}
This `map` expression

```{image} ../../../sparks/img/U1/lab04/image-manipulation-map-expression.png
:alt: "map (color ('red') from pixel 'list input slot') over (pixels of my costume))"
:class: indent
```

takes two inputs:

1. The *function* `color from pixel`: ![color (red) from pixel 'list input slot'](../../../sparks/img/U1/lab04/color-red-from-pixel.png)

2. The *list* that is the output of the function ![pixels of my costume](../../../sparks/img/U1/lab04/pixels-of-costume.png) (Click for a reminder of the output.)

   :::{dropdown} (Click for a reminder of the output.)
   ```{image} ../../../sparks/img/U1/lab04/pixels-of-costume-reporting.png
   :alt: "'pixels of my costume' reporting a table with 3 columns and 5 visible rows. (There is a row count of 15,552 in the upper left corner; not all rows are visible). The first column includes values ranging from 111-118; the second column includes values ranging from 111-117; the third column includes values ranging from 112-122."
   :class: indent
   ```
   :::

You can tell the difference between the second input slot to ![map 'reporter input slot' over 'list input slot'](../../../img/blocks/map.png), which takes the *output* of a function (like most inputs do), and the first input slot, which takes a *whole function itself* (not its output), because the first input slot has a gray ring around it. The gray ring tells you that the `map` function is expecting a function (not the output of a function) as input.

```{image} ../../../sparks/img/U1/lab04/gray-ring.png
:alt: "gray ring"
:class: indent
```

`Map` takes a function as input so it can apply that function to each item in the list. The empty input slot in the function (in this case, the pixel) is where each item from the list (in this case, the list of pixels) goes every time the function is applied.
::::
:::::

## Lab 5: Storing and Securing Data

{anchor}`vocab-13`

::::::{vocab}
[**Lab 5, Page 1**](L5/01-numbers-computers.md#vocab-1): **Decimal Numerals**

A **decimal numeral** is part of the base 10 system, the system we learn by counting on ten fingers.

In base 10, there are ten digits (0-9), and each place is worth ten times as much as the place to its right.

:::::{endnote}
::::{dropdown} For example, consider the number 239...
:::{div}
:class: indent bordered-table three-col

2

3

9

100s place

10s place

1s place
:::

The number 239 is equal to (2 × 100) + (3 × 10) + (9 × 1). You could write it in Snap! like this:

```{image} ../../../sparks/img/U1/lab05/239-decimal-reporting.png
:alt: "((2 × 100) + (3 × 10)) + (9 × 1) reporting 239"
:class: indent
```
::::
:::::
::::::

{anchor}`vocab-14`

::::::{vocab}
[**Lab 5, Page 1**](L5/01-numbers-computers.md#vocab-2): **Binary Numerals**

A **binary numeral** is part of the base 2 system.

In base 2, there are two digits (0-1), and each place is worth twice times as much as the place to its right.

:::::{endnote}
::::{dropdown} For example, consider the binary numeral 1010...
:::{div}
:class: indent bordered-table four-col

1

0

1

0

8s place

4s place

2s place

1s place
:::

We can figure out the decimal equivalent by adding up all the places that have a one (that is, 8 + 2 = 10). You could write it in Snap! like this:

```{image} ../../../sparks/img/U1/lab05/1010-binary-reporting.png
:alt: "(((1 × 8) + (0 × 4)) + (1 × 2)) + (0 × 1) reporting 1010"
:class: indent
```
::::
:::::
::::::

:::{vocab}
[**Lab 5, Page 2**](L5/02-bits-electricity.md#vocab-1): **Bit**

The word "bit" is an abbreviation for ***bi**nary digi**t**.*
:::

{anchor}`vocab-16`

::::{vocab}
[**Lab 5, Page 2**](L5/02-bits-electricity.md#vocab-2): **Capacitors**

**Capacitors** store energy in an electric field (such as between two metal plates). Here are some capacitors of varying sizes:

:::{comment}
Wikipedia claims image is in public domain: https://commons.wikimedia.org/wiki/File:Electronic-Component-Elec-Capacitors.jpg
:::

```{image} ../../../sparks/img/U1/lab05/capacitors.png
:alt: "three images of different-sized capacitors, which look like little cylinders with text and numbers on them and two wires coming out of one base"
:class: indent noshadow
```
::::

{anchor}`vocab-17`

::::::{vocab}
[**Lab 5, Page 3**](L5/03-hex-rgb-colors.md#vocab-1): **Hexadecimal Numerals**

::::{sidenote}
:size: big

The letters A-F are used for the values 10-15:

:::{div}
:class: bjc-table byte indent

| 10 | 11 | 12 | 13 | 14 | 15 |
| --- | --- | --- | --- | --- | --- |
| A | B | C | D | E | F |
:::
::::

A **hexadecimal numeral** is part of the base 16 system.

In base 16, there are sixteen digits (0-9 and A-F), and each place is worth sixteen times as much as the place to its right.

:::::{endnote}
::::{dropdown} For example, consider the hexadecimal numeral 2D9...
:::{div}
:class: indent bordered-table three-col

2

D

9

256s place

16s place

1s place
:::

We can figure out the decimal equivalent by adding up the 2 two-hundred-fifty-sixes, the D (that is, 13) sixteens, and the 9 ones: (2 × 256) + (13 × 16) + (9 × 1) = 729. You could write it in Snap! like this:

```{image} ../../../sparks/img/U1/lab05/729-hex-reporting.png
:alt: "(((2 × 256) + (13 × 16)) + (9 × 1) reporting 729"
:class: indent
```
::::
:::::
::::::

{anchor}`vocab-18`

:::{vocab}
[**Lab 5, Page 4**](L5/04-secret-messages.md#vocab-1): **Encryption** and **Decryption**

- **Encryption** is the process of encoding data to prevent unauthorized access.
- **Decryption** is the process of decoding encrypted data.
:::

## Lab 6: Texting Tricks

{anchor}`vocab-19`

:::{vocab}
[**Lab 6, Page 2**](L6/02-l33t-text.md#vocab-1): **Predicate** and **Conditional**

A **predicate** is a hexagon-shaped reporter that asks a true/false question such as these examples:

```{image} ../../../img/2-complexity/8-gt-7-reporting-true.png
:alt: "8 > 7 reporting true"
:class: indent
```

```{image} ../../../img/2-complexity/6-gt-7-reporting-false.png
:alt: "6 > 7 reporting false"
:class: indent
```

A **conditional** is a block that controls the code based on a true/false condition (the predicate). The <img src="../../../img/blocks/reporter-if.png" alt="if &#x27;predicate input slot&#x27; then () else ()" class="nopadtb"> block is an example of a conditional.
:::

{anchor}`vocab-20`

:::{vocab}
[**Lab 6, Page 3**](L6/03-emojify.md#vocab-1): **Higher-Order Function**

Like `map`, the `find first` block is a **higher-order function** because it takes a function (the predicate) as input.
:::

## Lab 7: Dealing with Data Dos

{anchor}`vocab-21`

:::{vocab}
[**Lab 7, Page 2**](L7/02-setting-up.md#vocab-1): **Variable** and **Table**

A **variable** is like a box that can store a value, such as a word, a number, or a list.

In Snap!, a **table** is a list of lists (a list with lists inside it).
:::

{anchor}`vocab-22`

:::{vocab}
[**Lab 7, Page 2**](L7/02-setting-up.md#vocab-2): **Watcher**

A **watcher** is a window that lets you see what value is stored in a variable.
:::
