# Representing Whole Numbers

:::{todo}
BH: Keep... But with my original wording in TIF A.

MF: lightly clean up to make the text more concise; do we really need to teach width and word??
:::

:::{learn}
**On this page,** you'll learn how computers store nonnegative integers.
:::

As you know, numbers show up everywhere in computer algorithms—even if numbers aren't the topic. For example, the user may be interested in a picture, but that picture is an abstraction over numbers. Numbers are also used to find a specific item in a list. Over the next several pages, you'll look more closely at numbers inside the computer.

::::{for-you-to-do}
1. :::{todo}
   They have now built factorial in 2.4.1, so this page should either give them a project with ONLY big nums and ask them to import `!` or it should ask them to open their U2 Math project and then download and import bignums. --MF, 6/13/19
   :::

   :::{sidenote}
   If you look at the code, you'll see that it's a recursive reporter. How does it work? You first saw recursion on [Unit 3 Lab 1 Page 2: Fractal Art](../../3-lists/1-abstraction/2-fractal-art.md).
   :::

   The *factorial* of a positive integer *n* (written "*n*!") is the product of all the integers from 1 to *n*. For example:

   :::{comment}
   Mary, you reduced this katex with a style tag (not proper CSS) because you couldn't figure out how to make it work with CSS. Fix this later. --MF, 12/6/17
   :::

   $5! = 1 \times 2 \times 3 \times 4 \times 5 = 120$

   :::{todo}
   Project file needs updated Unit and Lab numbers. -MF
   :::

   [![Click here to load a starter project. Then save it.](../../../../img/icons/load-save.png)](snap:prog/4-internet/U4L4-BigNumbers.xml) Try out these inputs:

   :::{sidenote}
   You might see different results depending on your computer's processor.
   :::

   1. ![(5)! reporting 120](../../../../img/4-internet/bang5.png)

   2. ![(10)! reporting 3628800](../../../../img/4-internet/bang10.png)

   3. ![(20)! reporting 2432902008176640000](../../../../img/4-internet/bang20.png)

   4. ![(30)! reporting 2.6525285981219103e+32](../../../../img/4-internet/bang30.png)

      :::{todo}
      This yellowbox had been a stray single line of white text after the FYTD and before the next heading. I think this is better. --MF, 5/31/20
      :::

      :::{endnote}
      The "e+" means "times ten to the power of" so this notation means 2.6525285981219103 × 10{sup}`32` = 265,252,859,812,191,030,000,000,000,000,000.
      :::
::::

## Fixed Width Computer Hardware

{anchor}`vocab-1`

:::{vocab}
:size: big

\: **Width** and **Word**

**width**: the number of bits that a CPU processes at a time

**word**: a binary sequence of that many bits
:::

So why did Snap! display 20! in ordinary whole number representation but 30! in scientific notation? Every computer model is designed with a certain **width**, the number of bits that the processor reads from memory or writes into memory at a time. That number of bits is called a **word**. As of 2016, most new computers are 64 bits wide. The first microcomputer, sold in 1971, was four bits wide!

:::{endnote}
If you got an answer in scientific notation for 20!, you're using a 32-bit computer.
:::

{ap-standard}`DAT-1.B.1`

A 64-bit word represents 2{sup}`64` different values. We use half for negative numbers, one for zero, and the rest for positives. Half of 2{sup}`64` (which is 2{sup}`63` = 9,223,372,036,854,775,808) is about 9 × 10{sup}`18`. That means that the 19 digits of 20! just barely fit in a 64-bit word. But the 33 digits of 30! don't. So the computer hardware reports an *overflow* error, and Snap! computes an approximation.

::::{endnote}
:::{dropdown} Are processor widths always powers of two?
Processor widths don't have to be a power of two. Some old computers—the kind you see in old movies that filled a large room—used 12-bit, 36-bit, and 60-bit words. But modern personal computers started at 8 bits and the widths have been doubling with each new generation.
:::
::::

:::{for-you-to-do}
2. Experiment in Snap!. What's the *first* integer whose factorial doesn't fit in a word?
:::

## Bignums

:::{sidenote}
A multiple-word integer is called a **bignum**.
:::

{ap-standard}`DAT-1.B.2`

Why can't programming languages just use more than one word to represent an integer? They can. It's just that a single machine language instruction can only add one-word numbers. A programming language must work a little harder to make addition work with multiple-word values. Not all languages do this, but the highest-level languages do.

::::{take-it-further}
```{image} ../../../../img/icons/tough-stuff-mini.png
:alt: "Tough Stuff"
:class: imageRight
```

:::{div}
:class: list-upper-alpha

1. A great example of a high-level programming language is [Scheme](http://groups.csail.mit.edu/mac/projects/scheme/index.html). You can learn it from the free, online book [Structure and Interpretation of Computer Programs](https://mitpress.mit.edu/sites/default/files/sicp/full-text/book/book.html).
:::
::::

:::{take-note}
The design of a programming language isn't just a question of taste; it can be a matter of life and death. Between 1985 and 1987, a therapeutic X-ray machine killed four patients and seriously injured two more because of several bugs in its software; one of the bugs was that a counter that was kept in an eight-bit-wide variable would reach its maximum value of 127 and then *overflow* to zero instead of 128. When the variable was zero, an important safety check was not performed. This would not have happened if the software had been written in a better programming language.
:::

:::::{for-you-to-do}
3. ::::{sidenote}
   :size: big

   You can use bignums in any Snap! project by importing the "Bignums, exact rationals, complex #s" library.

   :::{todo}
   You learned to import libraries on the [Libraries](../../6-computers/1-abstraction/04-software-libraries.md) page.

   They did not. --MF, 6/13/19
   :::
   ::::

   Click on this block in the scripting area:

   ```{image} ../../../../img/4-internet/bignums-true.png
   :alt: "USE BIGNUMS (true)"
   :class: indent
   ```

4. Now try `30!` again.

   ```{image} ../../../../img/4-internet/bang30-bignum.png
   :alt: "30! reporting 265252859812191058636308480000000"
   :class: indent
   ```

   :::{endnote}
   This (exactly correct) value is different from the (rounded off) **floating point** value above. (More about floating point in a moment.)
   :::

5. Try `200!`. The reported result won't fit on your screen, but you can see it this way:

   :::{div}
   :class: list-lower-alpha

   1. Hold down the control key and click the ![() !](../../../../img/4-internet/200-factorial.png) block.
   2. In the menu that appears, choose "result pic."
   3. An image will download onto your computer or open in a new tab. You should be able to zoom in on it to read the digits.
   :::

   :::{todo}
   Please remind me again why this is worth doing. It feels clunky after a whole page of super abstract and ungrounded (i.e., "I can forget this as soon as the test is over") stuff that I only need to learn "because the teacher said so." --MF, 5/31/20\
   It's much less clunky now. And the point is to demonstrate that there's no good excuse for any programming language to give approximate results to integer computations. -bh
   :::

6. How many digits are there in `200!`? (Don't count by hand; you have a computer.)
:::::
