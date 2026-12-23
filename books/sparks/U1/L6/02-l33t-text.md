# L33t Text

:::{todo}
If this splits into three pages, any reason not to make it into it's own lab? (That would make it different than the SIGCSE paper though...) --MF, 1/10/23
:::

:::{learn}
In this activity, you’ll make your own text processing block by using a new block that tells the program to report specific things in specific cases:

```{image} ../../../../img/blocks/reporter-if.png
:alt: "if 'predicate input slot' then () else ()"
:class: indent
```
:::

## What is L33t?

In the 1980s, the Internet was mostly text-based. Similarly to how today we use emojis 🦊 🚲 and abbreviations (like LMK or LOL) to embellish messages, early Internet users (and some gamers today) used a modified spelling called *leet* (meaning, "elite") where certain letters are replaced with numbers that look similar (such as replacing "s" with "5" or "e" with "3").

For example, can you read this text?

```text
1 w4nt t0 g0 t0 5ch001 34rly t0d4y.
```

You're going to build a `l33t` block that converts just one specific letter to a number (such as just changing "e" to "3").

```{image} ../../../../sparks/img/U1/lab06/l33t-change-e-to-3-reporting.png
:alt: "l33t (I have dance class at eight on Tuesday.) reporting 'I hav3 danc3 class at 3ight on Tu3sday.'"
:class: indent
```

Your block will need to need to:

- Split the input text into a list of letters by using ![split () by (letter)](../../../../img/blocks/split-by-letter.png).
- Apply a letter-changing function to every matching letter by using ![map 'reporter input slot' over 'list input slot'](../../../../img/blocks/map.png).
- Join the modified list of letters back into a single text string by using ![join () ()](../../../../img/blocks/join.png).

You've already learned how to use `map` to apply a function to every item in a list, and how to use `join` to join elements of a list into a single text string. The missing ingredient is a letter-changing function.

::::{todo}
:::{div}
:class: h1

Consider Page Break Here
:::

And add "Write out a sentence in L33T (on paper)" and then "See id you can read someone elses." exercises to the end of the first page above.
::::

## Creating a Letter-Changing Function

::::::{for-you-to-do}
1. Open your "Texting Time" project, if it isn't open already.

2. Decide which letter of the alphabet you want to change into a number, and create a new `change for letter` block that takes one input called {var}`letter`. This block will decide whether to change one letter at a time. For example, if you were changing "e" to "3", your new block would look like this:

   ```{image} ../../../../sparks/img/U1/lab06/change-e-to-3-starter.png
   :alt: "change e to 3 for letter (letter) hat block with report () attached"
   :class: indent
   ```

   :::::{endnote}
   ::::{dropdown} Click for a reminder about how to create a new block.
   :::{div}
   :class: list-lower-roman

   1. Right-click (or control-click on a Mac) in an empty spot in the Scripts area and choose "make a block..."
   2. Choose the color for your block.
   3. Type the title text for your block (for example, "change e to 3 for letter").
   4. Select the shape for your block.
   5. Click "OK."
   :::
   ::::

   ::::{dropdown} Click for a reminder about how make a block take an input.
   :::{div}
   :class: list-lower-roman

   1. Hold your mouse pointer at the point in the text text of the hat block in the block editor where you want the input slot to appear, and click the plus sign that appears.
   2. Type the name of the variable you want to add (such as `letter`), and press "OK."
   3. To use this new local variable in your code, drag off a copy from the hat block, drop it into your code.
   :::
   ::::
   :::::
::::::

You can use the <img src="../../../../img/blocks/reporter-if.png" alt="if &#x27;predicate input slot&#x27; then () else ()" class="nopadtb"> block to decide which thing to report. The `if then else` block takes three inputs:

- A *predicate* (a hexagon-shaped testing function that reports either true or false). For example: <img src="../../../../sparks/img/U1/lab06/letter=e.png" alt="(letter) = (e)" class="nopadtb">
- An output to report if the predicate is true.
- An output to report if the predicate is false.

{anchor}`vocab-1`

:::{vocab}
:size: full

\: **Predicate** and **Conditional**

A **predicate** is a hexagon-shaped reporter that asks a true/false question such as these examples:

```{image} ../../../../img/2-complexity/8-gt-7-reporting-true.png
:alt: "8 > 7 reporting true"
:class: indent
```

```{image} ../../../../img/2-complexity/6-gt-7-reporting-false.png
:alt: "6 > 7 reporting false"
:class: indent
```

A **conditional** is a block that controls the code based on a true/false condition (the predicate). The <img src="../../../../img/blocks/reporter-if.png" alt="if &#x27;predicate input slot&#x27; then () else ()" class="nopadtb"> block is an example of a conditional.
:::

:::{for-you-to-do}
3. Use `if then else` to write code for your `change for letter` block that will test whether the input letter matches the letter you want to change into a number, and if it does, reports the number, and if it doesn't, reports the input letter without changing it.

4. Test your `change for letter` block with your chosen letter and with other letters.

   ```{image} ../../../../sparks/img/U1/lab06/change-e-to-3-(l)-reporting.png
   :alt: "change e to 3 (l) reporting 'l'"
   :class: indent
   ```

   ```{image} ../../../../sparks/img/U1/lab06/change-e-to-3-(e)-reporting.png
   :alt: "change e to 3 (e) reporting '3'"
   :class: indent
   ```

   ```{image} ../../../../sparks/img/U1/lab06/change-e-to-3-(t)-reporting.png
   :alt: "change e to 3 (t) reporting 't'"
   :class: indent
   ```
:::

::::{todo}
:::{div}
:class: h1

Consider Page Break Here
:::
::::

## `Map`ping the Letter-Changing Function Over All the Letters

::::::{for-you-to-do}
5. ```{image} ../../../../sparks/img/U1/lab06/l33t-text-starter.png
   :alt: "l33t (text) hat block with report () attached"
   :class: imageRight
   ```

   Now, create another new block called `l33t` that takes one input called {var}`text`, splits that input text into a list of letters, applies your letter-changing function to every item in the list, and joins the letters back together.

   :::::{endnote}
   Click below for support with:

   - ::::{dropdown} Splitting the input text into a list of letters.
     The ![split () by ()](../../../../img/blocks/split-by.png) block takes two inputs: a string of text and a character by which to split up the text into a list. For example:

     :::{div}
     :class: borderless-table two-col

     ```{image} ../../../../sparks/img/U1/lab06/split-hello-world-by-letter-reporting.png
     :alt: "split ('Hello world!') by (letter) reporting the list {H, e, l, l, o, , w, o, r, l, d, !}"
     :class: indent
     ```

     ```{image} ../../../../sparks/img/U1/lab06/split-hello-world-by-word-reporting.png
     :alt: "split ('Hello world!') by (word) reporting the list {Hello, world!}"
     :class: indent
     ```

     ```{image} ../../../../sparks/img/U1/lab06/split-hello-world-by-o-reporting.png
     :alt: "split ('Hello world!') by ('o') reporting the list {Hell, w, rld!}"
     :class: indent
     ```
     :::
     ::::

   - ::::{dropdown} Applying a function to every item in a list.
     You learned to use ![map 'reporter input slot' over 'list input slot'](../../../../img/blocks/map.png) to apply any block that works on one list item to every list item in [Unit 1 Lab 4 Activity 4: Transforming Every Pixel](../L4/04-pixel-mapper.md#map).

     Recall that `map` takes two inputs: a function with an empty input slot where each item from the list goes every time the function is applied, and a list of items to apply that function to.

     :::{todo}
     Maybe add an example image from the 1.4.4 page (once it has examples). --MF, 10/15/21
     :::
     ::::

   - :::{dropdown} Joining items in a list into a single text string.
     You learned to use <img src="../../../../img/blocks/join.png" alt="join () ()" class="nopadtb"> in [Unit 1 Lab 2 Activity 3: Creating and Editing Blocks](https://bjc.edc.org/bjc-r/sparks/student-pages/U1/L2/03-creating-editing-blocks.html?topic=sparks%2F1-functions-data.topic&course=middle-school-teacher.html&novideo&noassignment). It merges two or more strings of text into one (without a space). As you saw in [Unit 1 Lab 5 Activity 5: Programming a Caesar Cipher](../L5/05-caesar-cipher.md), `join` can accept a single list as input.
     :::
   :::::

6. Test your `l33t` block for different words and phrases. It should report the exact same word or phrase as the input except that the one letter you choose should be replaced by the number you chose to replace it.

   ```{image} ../../../../sparks/img/U1/lab06/l33t-change-e-to-3-reporting.png
   :alt: "l33t (I have dance class at eight on Tuesday.) reporting 'I hav3 danc3 class at 3ight on Tu3sday.'"
   :class: indent
   ```
::::::

::::{if-time}
:open:

7. Create additional letter-changing functions and try them in your `l33t` block. For example:

   ```{image} ../../../../sparks/img/U1/lab06/change-s-to-5.png
   :alt: "change s to 5 for letter ()"
   :class: indent
   ```

   <span style="font-size:1.5em;">→</span>

   ```{image} ../../../../sparks/img/U1/lab06/l33t-change-s-to-5-reporting.png
   :alt: "l33t (I have dance class at eight on Tuesday.) reporting 'I have dance cla55 at eight on Tue5day.'"
   :class: indent
   ```

   :::{endnote}
   **Duplicating a Block**

   To easily make a new block that is similar to your letter-changing function (such as `change e to 3 for letter`), you don't need to start all over again. Instead, just right-click on the block name *in the palette on the left* and select "duplicate".

   That will create a new block (such as `change e to 3 for letter (2)`) and open it for you in the block editor. You can click the text in the hat block to change the name. Then create the code for your new block.
   :::

8. Here are some other ideas for ways to extend your project:

   - Replace a letter with an emoji.

   - Replace a letter with multiple letters. For example:

     ```{image} ../../../../sparks/img/U1/lab06/change-x-to-ks.png
     :alt: "change x to ks for letter ()"
     :class: indent
     ```

     <span style="font-size:1.5em;">→</span>

     ```{image} ../../../../sparks/img/U1/lab06/l33t-change-x-to-ks-reporting.png
     :alt: "l33t (The fox is in the box.) reporting 'The foks is in the boks.'"
     :class: indent
     ```

   - Replace multiple letters at once by *nesting* multiple letter-changing functions.
::::

:::{learn}
In this activity, you learned how to use the conditional `if then else` together with a predicate and the `map` block to test each item in a list.
:::
