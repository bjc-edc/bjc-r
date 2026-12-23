# Combining Predicates

:::{learn}
On this page, you will combine predicates using Boolean functions to write on the stage in three colors.
:::

## Boolean Functions

At the very lowest level, computer circuitry is made of wires, and each wire is either on or off. So the only operations that can be performed at that lowest level are those that *operate on single-bit values* (just ones and zeros, that is, just ons and offs). These are called *logical (or Boolean) functions*. (They're predicates, because their range is Booleans, but these are special in that their *domain* is also Booleans.) There are three Boolean functions in the Operators palette:

```{image} ../../../../img/prog/Booleans.png
:alt: "and, or, not blocks"
:class: indent
```

{ap-standard}`AAP-2.F.5, AAP-2.F.1`

Notice that both the blocks themselves and the input slots in the blocks are hexagonal. Boolean functions take Boolean values (`True` or `False`) as inputs and report a new Boolean value as output. When you use Boolean functions in a program, though, the inputs will usually be expressions such as ![variable = 3](../../../../img/2-complexity/var=3.png).

::::{for-you-to-do}
1. Experiment with different input values in all three blocks, and take notes about the results you get.

   :::{endnote}
   Instead of dragging a `true` or `false` block into the input slot of an `and`, `or`, or `not` block, you can click the empty input slot to control a `true`/`false` toggle: ![(true) and (false)](../../../../img/2-complexity/true-and-false.png)
   :::
::::

The `and` and `not` blocks work exactly the way you'd expect from the meanings of those words in English:

- {ap-standard}`AAP-2.F.3`

  ![(true) and (true)](../../../../img/2-complexity/true-and-true.png) reports `true`, and any other combination of inputs reports `false`.

- {ap-standard}`AAP-2.F.2`

  ![not ()](../../../../img/blocks/not.png) reports the opposite of whichever input value you use.

{ap-standard}`AAP-2.F.4`

But `or` is a little different in computer science. In English, the word "or" has two different meanings:

- **Either but not both:** such as "Let's check whether it will be rainy or sunny tomorrow." In computer science, this is called *exclusive or* because one option excludes the other.
- **Either or both:** such as "Ask your teacher if you have any questions or if you need help." This is called *inclusive or* because it's possible for both options to be included.

:::{for-you-to-do}
2. Experiment. Does the ![() or ()](../../../../img/blocks/or.png) block implement *exclusive* or *inclusive* `or`?
:::

{anchor}`exam-1`

::::{ap-exam}
:size: full

{ap-standard}`AAP-2.F.1`

:::{div}
:class: pseudop

The ![() and ()](../../../../img/blocks/and-full-size.png), ![() or ()](../../../../img/blocks/or.png), and ![not ()](../../../../img/blocks/not.png) blocks will appear as `AND`, `OR`, and `NOT` and will work exactly the same way as they do in Snap!.
:::
::::

:::::{for-you-to-do}
3. Make the blocks ![less than or equal](../../../../img/blocks/less-than-or-equal.png), ![greater than or equal](../../../../img/blocks/greater-than-or-equal.png), and ![() not equal ()](../../../../img/2-complexity/not-equal.png). (You can copy the characters ≤, ≥, and ≠ from this page and paste them into the Snap! Make-a-block window.)

4. Build a predicate that tells whether an input is between two other inputs, and test it with several different cases.

   :::{sidenote}
   You can decide whether `between?` will include the two boundary inputs or not.
   :::

   ```{image} ../../../../img/2-complexity/number-between-two-others(with-result-false).png
   :alt: "is (3.8) between (3.9) and (4.7) ? reporting false"
   :class: indent
   ```

   ```{image} ../../../../img/2-complexity/word-between-two-others(with-result-true).png
   :alt: "is (apples) between (alphabet) and (azure) ? reporting true"
   :class: indent
   ```

   :::{div}
   :class: narrower

   **Making a Predicate**

   - Choose the hexagonal *predicate* shape.

     ```{image} ../../../../img/2-complexity/make-predicate.png
     :alt: "Make a block dialog highlighting the predicate button"
     :class: indent
     ```

   - You must use the <img src="../../../../img/blocks/report.png" alt="report()" class="nopadtb"> block to report the result of reporters (including predicates).
   :::

5. Use `between?` to create a script that lets you write on the stage in three colors (depending on the height on the stage), using your mouse.

   ::::{endnote}
   :::{dropdown} Click for an example of writing on the stage in three colors.
   ```{image} ../../../../img/2-complexity/U2ImageVideoAddendum_img/tri-color-bjc.gif
   :alt: "using the mouse to write in three colors on the stage"
   :class: indent
   ```
   :::
   ::::

6. {ap-standard}`AAP-2.E part b`

   {anchor}`self-check-1`

   ::::{self-check}
   There's no built in ≤ block in Snap!. Suppose we wanted to build one. Which ***two*** of the following Boolean expressions are equivalent to the expression ![num less than or equal to 23 predicate](../../../../img/2-complexity/num-le-23.png)?

   :::{choice} ![(num < 23) and (num = 23)](../../../../img/2-complexity/num-le-23-opt-1.png)
   Can {var}`num` be both less than 23 and equal to 23 at the same time?
   :::

   :::{choice} ![(num < 23) or (num = 23)](../../../../img/2-complexity/num-le-23-opt-2.png)
   :correct:

   Correct! This picture shows an expression that will report `true` if {var}`num` is less than or equal to 23.
   :::

   :::{choice} ![not (num > 23)](../../../../img/2-complexity/num-le-23-opt-3.png)
   :correct:

   Correct! If {var}`num` is **not** greater than 23, then it is either less than 23 or equal to 23.
   :::

   :::{choice} ![not (num > 22)](../../../../img/2-complexity/num-le-23-opt-4.png)
   Imagine that the value of {var}`num` is 22.5. Will this expression and the expression given in the question report the same response?
   :::
   ::::

7. {ap-standard}`AAP-2.F part b`

   {anchor}`self-check-2`

   ::::{self-check}
   Which of the following expressions will report `true`?

   :::{div}
   :class: list-upper-roman

   1. ![(T and F) and (not (T and F))](../../../../img/6-computers/boolean-quiz-a.png)
   2. ![(not (T or F)) or (T or F)](../../../../img/6-computers/boolean-quiz-b.png)
   :::

   :::{choice} I only
   :::

   :::{choice} II only
   :correct:
   :::

   :::{choice} I and II
   :::

   :::{choice} Neither I nor II
   :::
   ::::
:::::

:::::::{take-it-further}
::::::{div}
:class: list-upper-alpha

1. Because there are only two Boolean values (`true` and `false`), there are only four combinations of inputs for a two-input Boolean operator. Here are the four combinations shown with the `or` operator:

   ```{image} ../../../../img/2-complexity/or-t-t.png
   :alt: "or (true) (true)"
   :class: indent
   ```

   ```{image} ../../../../img/2-complexity/or-t-f.png
   :alt: "or (true) (false)"
   :class: indent
   ```

   ```{image} ../../../../img/2-complexity/or-f-t.png
   :alt: "or (false) (true)"
   :class: indent
   ```

   ```{image} ../../../../img/2-complexity/or-f-f.png
   :alt: "or (false) (false)"
   :class: indent
   ```

   :::::{div}
   :class: list-lower-roman

   1. With `or`, the four combinations report `true`, `true`, `true`, and `false` in that order. (Check for yourself that this is true.) So, you can represent the `or` function as TTTF (using T and F as abbreviations for `true` and `false`). What are the four letters for the `and` function? (Assume the same ordering of the inputs: TT, TF, FT, and FF as shown above with `or`.)

   2. Make up another set of four letters (such as TFTF), and build a predicate function with that behavior. Describe how the function behaves.

      ::::{endnote}
      :::{dropdown} Click to see an example showing and describing the behavior of TFTF.
      ```{image} ../../../../img/2-complexity/TFTF-TT-reporting.png
      :alt: "(true) TFTF (true) reporting true"
      :class: indent
      ```

      ```{image} ../../../../img/2-complexity/TFTF-TF-reporting.png
      :alt: "(true) TFTF (false) reporting true"
      :class: indent
      ```

      ```{image} ../../../../img/2-complexity/TFTF-FT-reporting.png
      :alt: "(false) TFTF (true) reporting true"
      :class: indent
      ```

      ```{image} ../../../../img/2-complexity/TFTF-FF-reporting.png
      :alt: "(false) TFTF (false) reporting false"
      :class: indent
      ```

      The TFTF function reports true whenever the second input is true no matter what the first input is. It's not a useful function because you could just use the second input as the predicate instead of building this predicate function.
      :::
      ::::

   3. Do the same thing with another set of four letters.

   4. How many possible two-input Boolean operators are there?

   5. ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner.png)Obviously, TTTF (the `or` function) is useful, but TTTT is not useful (why not?). Which of the possible two-input Boolean operators do you think would be useful? Discuss why.

   6. How many <em>three-</em>input Boolean operators are there?
   :::::
::::::
:::::::
