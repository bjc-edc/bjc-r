# More Mathematical Reporters

:::{learn}
**In this project**, you will create mathematical blocks that combine several numbers, such as a `sum` block, which combines two numbers using addition:

```{image} ../../../../img/3-lists/sum-from-4-to-6-reporting.png
:alt: "sum from (4) to (6) reporting 15"
:class: indent
```
:::

:::{for-you-to-do}
1. Open your U2L4-MathLibrary project if it isn't open already.

2. Build blocks for `maximum` (reporting the larger of two input numbers) and `minimum` (reporting the smaller of two input numbers):

   ```{image} ../../../../img/2-complexity/max-of-6-and-4-reporting.png
   :alt: "max of (6) and (4) reporting 6"
   :class: indent
   ```

   ```{image} ../../../../img/2-complexity/min-of-3-and-4-reporting.png
   :alt: "max of (3) and (-4) reporting -4"
   :class: indent
   ```
:::

The ![combine 'list input slot' using 'reporter input slot'](../../../../img/blocks/combine.png) block takes two inputs: a list and an operation *with two inputs*, and it reports the result of combining all the elements in the input list using the input operation. For example, the expression below reports: 0 + 1 + 2.

```{image} ../../../../img/3-lists/combine-simple-example.png
:alt: "combine (list {0, 1, 2}) with (()+()) reporting 3"
:class: indent
```

:::{take-note}
**You choose the operation, and `combine` performs that operation by *combining* all the items in the input list and then reports the result.**

Notice that the function used to *combine* the list items always has two blank input slots. The `keep` block only needs one blank in its input function, but with `combine`, two are required.
:::

:::::{endnote}
`Combine` is a *higher-order function*; it is a function that takes a function as input. You've seen another higher-order function already: `keep` (in [Unit 2 Lab 3](../3-predicates/5-keeping-list-items.md)).

Unlike `keep`, the `combine` function is only used with a few input functions. Which functions?

::::{dropdown} Which functions?
`Combine` is mostly used with *only these functions*:

```{image} ../../../../img/3-lists/plus.png
:alt: "+"
:class: indent
```

![×](../../../../img/3-lists/times.png)

```{image} ../../../../img/3-lists/and-block.png
:alt: "and"
:class: indent
```

![or](../../../../img/3-lists/or-block.png)

```{image} ../../../../img/3-lists/join.png
:alt: "join"
:class: indent
```

![join words](../../../../img/3-lists/join-words.png)

and the ![maximum of () ()](../../../../img/3-lists/maximum.png) and ![minimum of () ()](../../../../img/3-lists/minimum.png) blocks you've just written yourself.

:::{dropdown} Why so few?
The function has to be *associative*, meaning that it can't matter what order you group the items in. For example, addition is associative: (7 + 8) + 1 is the same as 7 + (8 + 1) (work it out yourself), but subtraction is not: (7 − 8) − 1 is different from 7 − (8 − 1). So expressions like ![combine with (-) items of (list 7 8 1)](../../../../img/3-lists/combine-minus.png) would be ambiguous.
:::
::::
:::::

:::::{for-you-to-do}
3. Use `combine` to build `maximum of list` and `minimum of list`.

   ```{image} ../../../../img/3-lists/max-of-list-reporting.png
   :alt: "maximum of list {1, 22, 3, -4} reporting 22"
   :class: indent
   ```

   ```{image} ../../../../img/3-lists/min-of-list-reporting.png
   :alt: "minimum of list {1, 22, 3, -4} reporting -4"
   :class: indent
   ```

4. Create a `sum of list` block that reports the sum of the items of a list.

   ```{image} ../../../../img/3-lists/sum-of-list-reporting.png
   :alt: "sum of list {1, 2, 3, 10} reporting 16"
   :class: indent
   ```

5. Create an `average of list` block that calculates the average of the items in a list:

   ```{image} ../../../../img/3-lists/average-of-list-reporting.png
   :alt: "average of list {1, 2, 3, 4} reporting 2.5"
   :class: indent
   ```

   ::::{endnote}
   :::{dropdown} Hint about `average of list`
   First think: how do you calculate an average? Then think: what blocks could help you do that in Snap!?
   :::
   ::::
:::::

{ap-standard}`AAP-2.M.2, AAP-2.O.4`

`Average of list` and `sum of list` are procedures that you'll need repeatedly, so after a while, you just know how to write them, or you'll put them in a library, and you won't have to reinvent them each time. Finding the maximum or minimum value in a list and checking for divisibility are also commonly needed algorithms.

{anchor}`exam-1`

::::::{ap-exam}
:size: full

{ap-standard}`AAP-3.C.2`

:::{sidenote}
You saw the procedure definition for a command in [Unit 1 Lab 3 Page 4: Modify Your Pinwheel](../../1-introduction/3-drawing/4-modify-your-pinwheel.md).
:::

:::::{div}
:class: pseudop

The definition for a reporter looks much like the definition for a command except that it includes a `RETURN` (like `report`). For example, this definition

:::{sidenote}
In many languages (including Snap!) variables must be *declared* in some way (in Snap!, you can click the "Make a variable" button or use the `script variables` block). But the AP's language doesn't include variable declarations, so you won't see them on the exam.
:::

```{image} ../../../../img/2-complexity/square-roots-definition.png
:alt: "square roots of (number) {script variables (positive root), set (positive root) to ((sqrt) of (number))), report (list (positive root) ((-1) × positive root))"
:class: indent
```

would be written as

:::{div}
:class: pre-container

`PROCEDURE squareRoots(number) { positiveRoot ← sqrt(number) RETURN([positiveRoot, -1 * positiveRoot]) }`
:::

or ![square roots of (number) {script variables (positive root), set (positive root) to ((sqrt) of (number))), report (list (positive root) (() - positive root))](../../../../img/2-complexity/square-roots-definition-blocktran.png)

{ap-standard}`AAP-3.A.7`

:::{div}
:class: pseudop

As with `report` in Snap!, when a `RETURN` statement is executed, the flow of control returns to the place in your code where the procedure was called, and the procedure returns the value of the expression inside the `RETURN` command or `report` block.
:::

::::{endnote}
:::{div}
:class: pseudop

Also, the procedure `sqrt` isn't built in to the AP's language so it is written in lower case like other programmer-defined procedures.
:::
::::
:::::

::::{python-preview}
:::{dropdown} What would this look like in Python?
```python
def squareRoots(number):
    positiveRoot = sqrt(number)
    report [positiveRoot, -1 * positiveRoot]

```

(Note that in Python, there's nothing like the `script variables` block. The first time you set a variable, it is automatically created.)
:::
::::
::::::

{anchor}`exam-2`

:::::{ap-exam}
:size: full

{ap-standard}`AAP-2.H.3`

::::{div}
:class: pseudop

The conditional expression ![if (a > b) { report true } else { report (a = b) }](../../../../img/2-complexity/ge-ifelse-no-hat.png) would be written as

:::{div}
:class: pre-container

`IF(a > b) { RETURN(true) } ELSE { RETURN(a = b) }`
:::

or ![IF(a > b) { RETURN(true) } ELSE { RETURN(a = b) }](../../../../img/2-complexity/if-else-blocktran.png)
::::

:::{div}
:class: pseudop

As in Snap!, if the condition `a > b` is true, the code in first block of statements runs; if it is false, the code in second block of statements runs.
:::

::::{python-preview}
:::{dropdown} What would this look like in Python?
```python
if a > b:
    report True
else:
    report a == b

```

(Notice that Python uses two equals signs to check for equality.)
:::
::::
:::::

:::::{for-you-to-do}
6. {anchor}`self-check-1`

   ::::{self-check}
   When will "Error. Invalid entry." be displayed?

   :::{div}
   :class: pre-container indent

   `PROCEDURE greaterThanOrEqualTo(a, b) IF(a > b) { RETURN(true) } ELSE { RETURN(a = b) } DISPLAY("Error. Invalid entry.") }`
   :::

   :::{choice} When `a > b` is true.
   Think about what `RETURN` does. Like `report` in Snap!, `RETURN` ends the procedure. Once it is run, no other code in that procedure is run, and the flow of control returns to the place where the procedure was called.
   :::

   :::{choice} When `a > b` is false.
   Think about what `RETURN` does. Like `report` in Snap!, `RETURN` ends the procedure. Once it is run, no other code in that procedure is run, and the flow of control returns to the place where the procedure was called.
   :::

   :::{choice} Always
   It looks like that because that's the last line of procedure code, but think about what `RETURN` does. Like `report` in Snap!, `RETURN` ends the procedure. Once it is run, no other code in that procedure is run, and the flow of control returns to the place where the procedure was called.
   :::

   :::{choice} Never
   :correct:

   Correct!
   :::
   ::::
:::::

:::{todo}
I have a lot of edits to make in this TIF based on the paper I'm writing and the NCTM presentation I'm giving. --MF, 8/12/19
:::

:::::::{take-it-further}
::::::{div}
:class: list-upper-alpha

1. :::{sidenote}
   The **greatest common divisor** of two integers is the largest positive integer that is a divisor (a factor) of both integers.
   :::

   Develop a `greatest common divisor` block. (Use your ![divisors of ()](../../../../img/2-complexity/divisors.png) block.)

   ```{image} ../../../../img/3-lists/gcd-20-50-reporting.png
   :alt: "greatest common divisor of (20) and (50) reporting 10"
   :class: indent
   ```

   ```{image} ../../../../img/3-lists/gcd-36-40-reporting.png
   :alt: "greatest common divisor of (36) and (40) reporting 4"
   :class: indent
   ```

   :::::{endnote}
   ::::{dropdown} Hint about building `greatest common divisor`
   You may find it useful to use `maximum of list` as well as `divisors` and also to build an `intersection` block that takes two lists as input and reports all of the items that are on both lists.

   ```{image} ../../../../img/3-lists/intersection-reporting.png
   :alt: "intersection of {apples, potatoes, carrots, pears} and {acorns, apples, pears, pine cones} reporting {apples, pears}"
   :class: indent
   ```

   :::{dropdown} More detailed hints about `greatest common divisor`
   In order to find the greatest common divisor of two numbers you will need to find:

   1. The *divisors of each* input number
   2. The numbers that are *divisors of both* input numbers
   3. The *greatest* number that is a divisor of both input numbers
   :::
   ::::
   :::::
::::::
:::::::
