# Lab 1: Computer Abstraction Hierarchy

::::{self-check}
:::{div}
:class: additional-info

from [**Lab 1, Page 3**](1-abstraction/03-software-languages.md#self-check-1)
:::

This code is similar to a higher-order procedure that you have learned. ![Talk with Your Partner](../../../img/icons/talk-with-your-partner.png) Identify the procedure that this code imitates:

```{image} ../../../img/6-computers/hard-way.png
:alt: "script variables (result) (index); set result to (list); set index to (0); repeat (length of (words)){ change index by (1); add (join (item (index) of (words)) s) to (result)}; report (result)"
:class: indent
```

:::{endnote}
- You learned about `for each` in [Unit 2 Lab 2: Checking Each Quiz Answer](../2-complexity/2-data-structures-art/3-traversing-list.md).
- You learned about `keep` in [Unit 2 Lab 3: `Keep`ing Items from a List](../2-complexity/3-predicates/5-keeping-list-items.md).
- You learned about `map` in [Unit 3 Lab 2: Transforming Every List Item](../3-lists/2-contact-list/5-mapping-over-list.md).
- You learned about `combine` in [Unit 2 Lab 4: Other Mathematical Reporters](../2-complexity/4-making-computers-do-math/3-other-math-reporters.md).
:::

:::{choice} ![for each (word) of (words) {report ((join (word) (s)))}](../../../img/6-computers/for-each-s.png)
Does the original script report a list of words or does it report each word separately? Which would this do?
:::

:::{choice} ![report (keep items such that (join () (s)) from (words))](../../../img/6-computers/keep-s.png)
`Keep` takes a predicate (a question) as input and reports a list of the items that make that predicate true.
:::

:::{choice} ![report (map (join () (s)) over (words))](../../../img/6-computers/map-s.png)
Correct!
:::

:::{choice} ![report (combine with (join () (s)) items of (words))](../../../img/6-computers/combine-s.png)
:correct:

`Combine` takes a predicate with two blanks (like ![() + ()](../../../img/3-lists/plus.png) or ![join () ()](../../../img/3-lists/join.png)) as input and reports the result of combining all the list items using that function (for example, adding them all together or joining them all into one text string).
:::
::::

::::{self-check}
:::{div}
:class: additional-info

from [**Lab 1, Page 3**](1-abstraction/03-software-languages.md#self-check-2)
:::

Which of the following statements are correct about a low-level programming language compared with a high-level programming language?

:::{div}
:class: list-upper-roman

1. Low-level language programs are generally harder for people to understand than programs written in a high-level language.
2. A low-level language provides programmers with more abstractions than a high-level language.
3. Low-level language programs are generally harder to debug than programs written in a high-level language.
:::

:::{choice} I only.
I is true but is it the only true statement?
:::

:::{choice} I and III only.
:correct:

Correct. Both statements are correct and opposite of II is true as high-level languages are more expressive and able in creating abstractions.
:::

:::{choice} II and III only.
Opposite of II is true as high-level languages are more expressive and able in creating abstractions.
:::

:::{choice} I, II, and III.
Opposite of II is true as high-level languages are more expressive and able in creating abstractions.
:::
::::

::::{self-check}
:::{div}
:class: additional-info

from [**Lab 1, Page 3**](1-abstraction/03-software-languages.md#self-check-3)
:::

A program is written in a high-level programming language. Identify the correct statement about the program?

:::{choice} The program can also be written in machine language using binary code, but then it will be less easily understood by people.
:correct:

Correct. Binary code is very hard to read for humans.
:::

:::{choice} The program can also be written in machine language using binary code, which will decrease the possibility of mistakes.
Mistakes will likely increase as it is harder for humans to make sense of binary code.
:::

:::{choice} The program cannot be written in binary code as only data can be represented by using binary notation.
Entire program can be converted to binary code. Such a code is actually the only code a machine can understand.
:::

:::{choice} Simple parts of the program can be written in binary code, but control elements such as conditionals, loops must be expressed in a high-level programming language.
Entire program can be converted to binary code. Such a code is actually the only code a machine can understand.
:::
::::

::::{self-check}
:::{div}
:class: additional-info

from [**Lab 1, Page 9**](1-abstraction/09-digital-logic-gates.md#self-check-1)
:::

Which of the following expressions will report `true`?

:::{div}
:class: list-upper-roman

1. ![(T and F) and (not (T and F))](../../../img/6-computers/boolean-quiz-a.png)
2. ![(not (T or F)) or (T or F)](../../../img/6-computers/boolean-quiz-b.png)
:::

:::{choice} I only
Evaluate each part separately first, and then determine what the outermost block in each expression will report. In expression I: What does `(true) and (false)` report? What does `not((true) and (false))` report? In expression II: What does `(true) or (false)` report? What does `not((true) or (false))` report?
:::

:::{choice} II only
:correct:

Correct!
:::

:::{choice} I and II
Take another look at expression I. What does `not((true) and (false))` (on the right) report to the outermost `and` block?
:::

:::{choice} Neither I nor II
Take another look at expression II. What does `(true) and (false)` (on the right) report to the outermost `or` block?
:::
::::

::::{self-check}
:::{div}
:class: additional-info

from [**Lab 1, Page 9**](1-abstraction/09-digital-logic-gates.md#self-check-2)
:::

Which of the following logic circuits will report `true`? (T stands for `true`, and F stands for `false`.)

:::{sidenote}
This problem is probably *harder* than something you'll see on the exam, so if you can get this one, you are doing great!
:::

:::{div}
:class: bjc-table

<table>
<tr><td><ol start="1"> <li><img src="../../../img/6-computers/logic-gates-quiz-b.png" alt="logic gate diagram of (not ((T and F)) or (T and F))" class="noshadow"></li> </ol></td><td><ol start="2"> <li><img src="../../../img/6-computers/logic-gates-quiz-a.png" alt="logic gate diagram of ((T or F) and (not (T or F)))" class="noshadow"></li> </ol></td></tr>
</table>
:::

:::{choice} I only
:correct:

Correct!
:::

:::{choice} II only
Try building both diagrams in Snap! similarly to the images in Question 1 above.
:::

:::{choice} I and II
Take another look at diagram II. What signal does the right side send to the AND gate?
:::

:::{choice} Neither I nor II
Take another look at diagram I. What signal does the left side send to the OR gate?
:::
::::

## Lab 2: History of Computers

::::{self-check}
:::{div}
:class: additional-info

from [**Lab 2, Page 2**](2-history-impact/2-moore.md#self-check-1)
:::

As Gordon Moore observed in 1965, data show that computer processing speeds roughly double every two years. Technology companies use this observation, now known as "Moore’s Law,’ in their planning. From the following, identify which one best describes how technology companies can use Moore’s Law in planning.

:::{choice} They can expect to double their profits every two years.
No such thing is possible to predict using Moore’s Law.
:::

:::{choice} They can anticipate the precise dates when the latest computing advancements will be available and therefore accurately plan their products in advance.
No such thing is possible to predict using Moore’s Law.
:::

:::{choice} They can base their R&D (Research and Development) targets on expected future processing speeds.
:correct:

Correct.
:::

:::{choice} They can expect their costs to double with each increase in processor speed.
No such thing is possible to predict using Moore’s Law.
:::
::::
