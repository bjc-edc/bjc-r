# The `Mod` Operator

:::{learn}
**In this lab,** you will program procedures to carry out mathematical tasks.

**On this page,** you create a predicate to check whether one number is divisible by another.
:::

::::{for-you-to-do}
1. :::{div}
   :class: newProject

   <span class="text">"U2L4-MathLibrary"</span>![Start a New Project called U2L4-MathLibrary](../../../../img/icons/new-project-called.png)
   :::

2. Experiment with the ![() mod ()](../../../../img/blocks/mod.png) block.

   :::{div}
   :class: list-lower-roman

   1. **Try various inputs**.
   2. **Keep the second number constant**, and try various inputs for the first number.
   3. **Form a hypothesis.** What do you notice?
   :::
::::

:::{take-note}
The `mod` block **reports the remainder** when the first input is divided by the second. For example, ![(17) mod (5)](../../../../img/1-introduction/17-mod-5.png) reports 2 because when 17 is divided by 5, the remainder is 2. When one number divides another evenly, the remainder is 0. So for example, ![(15) mod (5)](../../../../img/1-introduction/15-mod-5.png) reports 0.
:::

{anchor}`exam-1`

:::::{ap-exam}
:size: full

::::{div}
:class: pseudop

:::{sidenote}
Different programming languages have different ways of handling negative inputs to the mod function. So you won't see any negative numbers used with mod on the exam.
:::

**The `mod` operator:** The expression <img src="../../../../img/1-introduction/17-mod-5.png" alt="(17) mod (5)" class="nopadtb"> would be written as `17 MOD 5` on the exam. If you see an expression with variables as input to `mod`, such as `a MOD b`, you can assume that {var}`a` is zero or positive, and {var}`b` is strictly positive (because you can't divide by 0).
::::

{ap-standard}`AAP-2.B.5, AAP-2.C.1, AAP-2.C.2, AAP-2.C.3, AAP-2.C.4`

:::{div}
:class: pseudop

On the exam, you may see these four arithmetic operators: `+`, `-`, `*`, `/` (plus, minus, times, divide) as well as `MOD`. Arithmetic operators are part of most programming languages. (Most text languages use `*` rather than `×` for multiplication because `×` isn't on most keyboards, and because it looks too much like the letter x.)
:::

::::{python-preview}
:::{dropdown} What would this look like in Python?
```python
17 mod 5
```
:::
::::

{ap-standard}`AAP-2.L.2`

:::{div}
:class: pseudop

**Order of operations:** In a block language, the nesting of blocks determines the order of operations. For example, in <img src="../../../../img/6-computers/3-times(5+4).png" alt="3 × (5 + 4)" class="nopadtb"> you can *see* that the `+` block is an input to the `×` block, so the expression means 3×(5+4). Similarly, <img src="../../../../img/6-computers/(3-times-5)+4.png" alt="(3 × 5) + 4" class="nopadtb"> means (3×5)+4. In Snap!, it's as if there are parentheses around *every* operation. But in text languages, you can write `3 * 4 + 5` without parentheses, so they need the rules you learn in math class (multiplication before addition, and so on). The `mod` operator is like multiplication and division; it happens *before* addition and subtraction. So for example, `7 + 5 MOD 2 - 6` means `7 + 1 - 6`, which is, of course, 2.
:::

::::{python-preview}
:::{dropdown} What would this look like in Python?
```python
3 * (5 + 4)
(3 * 5) + 4

```
:::
::::
:::::

::::{for-you-to-do}
3. :::{sidenote}
   In a later lab, you can use your `even?` block to draw a [brick wall](../../3-lists/1-abstraction/4-brick-wall.md) because the even and odd numbered rows are different.

   ![Sample image of brick wall](../../../../img/abstraction/new-brickwall/wall.png)
   :::

   Use `mod` to build a <img src="../../../../img/2-complexity/divisible-by.png" alt="is () divisible by () ?" class="nopadtb"> predicate that tests for divisibility.

   ```{image} ../../../../img/2-complexity/15-divisible-by-3-reporting-true.png
   :alt: "is (15) divisible by (3) ? reporting true"
   :class: indent
   ```

   ```{image} ../../../../img/2-complexity/15-divisible-by-6-reporting-false.png
   :alt: "is (15) divisible by (6) ? reporting false"
   :class: indent
   ```

4. Use this `divisible by?` predicate to build a predicate that tests whether its input is even (divisible by 2).

   ```{image} ../../../../img/2-complexity/even--22-reporting-true.png
   :alt: "even? (-22) reporting true"
   :class: indent
   ```

   ```{image} ../../../../img/2-complexity/even-7-reporting-false.png
   :alt: "even? (7) reporting false"
   :class: indent
   ```

5. ![Save your work](../../../../img/icons/save-now.png)
::::

:::{at-work}
:size: full

```{image} ../../../../img/atwork/Katherine_Johnson.jpg
:alt: "photo of Katherine Johnson"
:class: noshadow imageRight
:height: 200px
```

Katherine Johnson (1918–2020) was an aerospace technologist with a Ph.D. in mathematics who worked for NASA calculating the motion of spacecraft. Johnson, originally hired as a human computer, verified the calculations of digital computers, helped calculate the trajectory of Apollo 11 (the first time humans walked on the Moon), worked on plans for a mission to Mars, and encouraged students to pursue careers in science, technology, engineering, and mathematics.

[NASA's memorial video: "Katherine Johnson: An American Hero"](https://www.youtube.com/watch?v=nKxgieXQ82w)
:::

{anchor}`exam-2`

:::::{ap-exam}
:size: full

{ap-standard}`AAP-2.H.2`

::::{sidenote}
:::{div}
:class: pseudop

The procedures `move()` and `turn_clockwise()` aren't built in to the AP's language so they are written in lower case like other programmer-defined procedures.
:::
::::

::::{div}
:class: pseudop

The conditional expression ![if (size > 15) {repeat (4) {move (size) steps, turn clockwise (90) degrees}}](../../../../img/2-complexity/if-example-preview-fractal-art.png) would be written as

:::{div}
:class: pre-container

`IF(size > 15) { REPEAT 4 TIMES { move(size) turn_clockwise(90) } }`
:::

or ![IF(size > 15) { REPEAT 4 TIMES { move(size) turn clockwise(90) } }](../../../../img/2-complexity/if-blocktran.png)
::::

As in Snap!, if the condition `(`{var}`size``) > 15` is `true`, the code inside the `if` statement runs; if the condition is `false`, the code does not run.

::::{python-preview}
:::{dropdown} What would this look like in Python?
```python
if size > 15:
    for i in range(0, 4):
        move(size)
        turn_clockwise(90)

```
:::
::::
:::::

:::::{for-you-to-do}
6. {anchor}`self-check-1`

   ::::{self-check}
   :standard: "AAP-2.L.2"

   Algorithms that look the same may have different results. The following incomplete code fragment was designed to test if `number` is odd:

   ```text
   IF (MISSING CONDITION)
   {
     DISPLAY "It is odd."
   }
   ```

   Which of the following can be used in place of the MISSING CONDITION?

   :::{choice} `number MOD 1 = 0`
   `MOD` returns the remainder when the first input is divided by the second. Whether a number is odd or even depends on divisibility by 2.
   :::

   :::{choice} `number MOD 1 = 1`
   `MOD` returns the remainder when the first input is divided by the second. Whether a number is odd or even depends on divisibility by 2.
   :::

   :::{choice} `number MOD 2 = 0`
   `number MOD 2` returns the remainder when `number` is divided by 2. If that remainder is zero, is the number odd or even?
   :::

   :::{choice} `number MOD 2 = 1`
   :correct:

   Correct! `number MOD 2` returns the remainder when `number` is divided by 2. If `number MOD 2` is 1, then the number is odd.
   :::
   ::::

7. {anchor}`self-check-2`

   ::::{self-check}
   What's the value of ![11 mod (2 + 3)](../../../../img/2-complexity/11mod2+3.png)?

   :::{choice} 1
   :correct:

   Correct!
   :::

   :::{choice} 0.2
   Remainders are always whole numbers.
   :::

   :::{choice} 2
   `Mod` gives you the remainder, not the quotient.
   :::

   :::{choice} 2.2
   It's true that division and mod have some similarities, but mod gives you just the remainder.
   :::
   ::::

8. ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner.png) Is it true that (12 MOD 2) > (11 MOD 2)? Explain your reasoning.
:::::

:::{if-time}
9. Build a predicate that tests whether its input is an integer. You may find ![round ()](../../../../img/blocks/round-a-number.png) useful.

   ```{image} ../../../../img/2-complexity/integer-4(with-result-true).png
   :alt: "integer? (4) reporting true"
   :class: indent
   ```

   ```{image} ../../../../img/2-complexity/integer-4-point-1(with-result-false).png
   :alt: "integer? (4.1) reporting false"
   :class: indent
   ```
:::

::::::{take-it-further}
Open your **U2L3-Dots** project, and save it again as **U2L4-DotsTIF**. Remind yourself about how the pictures are determined by the Boolean expression used.

:::::{div}
:class: list-upper-alpha

1. Invent Boolean expressions for these pictures:

   :::{div}
   :class: horizontal

   1. ![The stage is almost entirely orange, except for five thin vertical purple stripes evenly spaced.](../../../../img/2-complexity/x-div-100-mod-10.png)
   2. ![A checkerboard pattern or purple and orange. Around the x axis are five squares, with purple at the left and right edges and at the center. Around the y axis, there are three full squares and two partial squares at the edges; the partial squares and the center square are purple, and the remaining two squares are orange. The two colors alternate over the entire area like a checkerboard.](../../../../img/2-complexity/div-100-mod-2-x=y.png)
   3. ![A checkerboard like ii, except that in each row the squares alternate two orange, one purple. So the top (partial) row is orange, purple, orange, orange, purple. The second row is purple, orange, orange, purple, orange. The middle row is orange, orange, purple, orange, orange. The fourth row is orange, purple, orange, orange, purple. And the bottom partial row is purple, orange, orange, purple, orange.](../../../../img/2-complexity/div-100-mod-3-x=y.png)
   4. ![There's an apple at the center. Radiating out from the center are 18 wedges, alternating orange and purple in color.](../../../../img/2-complexity/dir-div-20-mod-2.png)
   5. ![There's an apple at the center. Behind the apple is a small orange circle. Then comes a small purple circular band around the orange circle. Then a small orange circular band, and so on working outward.](../../../../img/2-complexity/dist-div-20-mod-2.png)
   6. ![Tough Stuff](../../../../img/icons/tough-stuff-mini.png)![Imagine a line going straight down from an apple in the center of the stage. Also imagine a spiral that starts at the origin and spirals outward clockwise, through a little bit of the third quadrant, then the second quadrant, and finally hitting the right edge of the stage in the first quadrant. The area above and to the left of the line and spiral is purple; the area below and to the right is orange.](../../../../img/2-complexity/dist-gt-dir.png)
   :::

   ::::{endnote}
   :::{dropdown} Click for a hint.
   Some of these include expressions of the form ![((round (() / 20)) mod 2)](../../../../img/2-complexity/hint-script.png) with something like ![x position](../../../../img/blocks/x-position.png) in the empty input slot, and maybe different numbers in place of 20 and 2.
   :::
   ::::
:::::
::::::
