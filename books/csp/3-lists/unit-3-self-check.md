# Lab 1: Dealing with Complexity

::::{self-check}
:standard: "AAP-3.B.5"

:::{div}
:class: additional-info

from [**Lab 1, Page 3**](1-abstraction/3-fractal-art-recursive.md#self-check-1)
:::

Imagine you are using a procedure `calculate_area(length, width)` to find the area of rectangles. Which action demonstrates the benefit of using parameters in this procedure?

:::{choice} You can use the same procedure with different length and width values to calculate the area of various rectangles.
:correct:

Correct! Parameters allow reuse of the function with different inputs.
:::

:::{choice} The parameters {var}`length` and {var}`width` can now be used as variable names everywhere in your program.
Parameters are local to the procedure. They are only defined within the procedure.
:::

:::{choice} You can allow the user to change the name of the variables {var}`length` and {var}`width`.
Variable names don’t change how the program works.
:::

:::{choice} You can use the same length and width values for every rectangle in the program.
This contradicts the purpose of using parameters - you don’t need to make these values parameters if the arguments are always the same.
:::
::::

::::{self-check}
:standard: "AAP-3.B.1"

:::{div}
:class: additional-info

from [**Lab 1, Page 4**](1-abstraction/4-brick-wall.md#self-check-1)
:::

Imagine you are developing a program that calculates the total cost of a shopping cart after applying a discount and taxes. Your team has created a function below that performs one step of this task. Which of the following demonstrates procedural abstraction in this scenario?\
`PROCEDURE calculate_tax(cart, tax_rate)`

:::{choice} Using the `calculate_tax` function without knowing the specific math operations inside it.
:correct:

Correct! Procedural abstraction allows using a function without needing to understand its implementation. You only need to know what it does, not how it does it.
:::

:::{choice} Reading through the function code to determine how it works so you can write your own version.
Using the version already written by your team would demonstrate procedural abstraction. Procedural abstraction means you can use the function without knowing exactly how it works inside.
:::

:::{choice} Declaring `cart` and `tax_rate` variables outside of the function and using those variables when calling the function.
A variable is a form of abstraction that holds values, but procedural abstraction refers to the benefit of the procedure itself.
:::

:::{choice} This is not a good example of procedural abstraction. Your team should not be writing a procedure to perform just one step of the task.
Breaking larger programs into smaller pieces is a part of procedural abstraction.
:::
::::

::::{self-check}
:standard: "AAP-1.A.2"

:::{div}
:class: additional-info

from [**Lab 1, Page 4**](1-abstraction/4-brick-wall.md#self-check-2)
:::

You are reviewing the following two snippets of code written by a classmate:

:::{div}
:class: indent

Code 1:

```text
x ← 5
y ← 3
z ← x * y
DISPLAY(z)
```

Code 2:

```text
length ← 5
width ← 3
area ← length * width
DISPLAY(area)
```
:::

Which statement best explains why Code 2 is preferable?

:::{choice} It runs faster than Code 1.
Variable names do not affect execution speed.
:::

:::{choice} It uses meaningful variable names, making it easier to understand.
:correct:

Correct! Descriptive names improve readability and comprehension.
:::

:::{choice} It uses more variables, making the program more generalizable.
Both codes use the same number of variables.
:::

:::{choice} There is nothing to make Code 2 preferable to Code 1.
Code 2 is preferable due to better readability.
:::
::::

## Lab 2: Contact List

::::{self-check}
:standard: "AAP-1.D.3.C"

:::{div}
:class: additional-info

from [**Lab 2, Page 1**](2-contact-list/1-build-the-list.md#self-check-1)
:::

Why are abstract data types (ADTs) used in programming? Choose all that apply.

:::{choice} To make the code run faster.
Abstract data types improve organization and abstraction, not speed.
:::

:::{choice} To hide complexity and provide a custom interface for managing data.
:correct:

Correct! Abstract data types simplify data handling and can help hide implementation details.
:::

:::{choice} To eliminate the need for conditional statements.
Abstract data types do not remove the need for conditionals.
:::

:::{choice} To eliminate the need for debugging.
Abstract data types do not prevent all bugs.
:::
::::

::::{self-check}
:standard: "CRD-2.C.3.A, CRD-2.D.3.A"

:::{div}
:class: additional-info

from [**Lab 2, Page 2**](2-contact-list/2-adding-contact.md#self-check-1)
:::

This question is about identifying inputs and outputs.\
Imagine you are working on a program for a smart home thermostat. The thermostat uses a temperature sensor to monitor the current room temperature and sends a message to a heating system to adjust the temperature. Below is a flow diagram of the logic of the program code that controls the thermostat.\
![start -> read current_temp -> read desired_temp -> current_temp < desired_temp? {true -> report turn heating system ON} {false -> report turn heating system OFF}](../../../img/3-lists/3-2-2-flowchart.png) Based on the thermostat program described in the flowchart, determine whether the following statements are true or false.

1. The current room temperature is an input to the program.
2. The desired temperature set by the user is an output from the program.
3. A message sent to the heating system to turn ON or turn OFF is an output of the program.
4. The room temperature increasing or decreasing is an output of the program.

:::{choice} True, True, True, False
The desired temperature set by the user is an input, not an output.
:::

:::{choice} True, False, True, False
:correct:

Correct! The program reads the current temperature from a sensor and outputs a control signal to the heating system.
:::

:::{choice} True, False, False, True
The output of this program is the message sent to the heating system to turn ON or OFF, not the change in temperature.
:::

:::{choice} False, False, True, False
Both the current room temperature and the desired temperature are inputs to the program.
:::
::::

::::{self-check}
:::{div}
:class: additional-info

from [**Lab 2, Page 5**](2-contact-list/5-mapping-over-list.md#self-check-1)
:::

Which of the following statements are true about this list?

```{image} ../../../img/3-lists/words_numbers.png
:alt: "set (words and numbers) to {rabbit, 5, benefit, is, 34, kite, 2, 305, the, 61}"
:class: indent
```

:::{choice} ![map (letter (1) of ()) over (words and numbers)](../../../img/3-lists/check2mapc1.png) reports the list {r, 5, b, i, 3, k, 2, 3, t, 6}.
:correct:

Correct.
:::

:::{choice} ![map (item (1) of ()) over (words and numbers)](../../../img/3-lists/check2mapc2.png) reports the list {rabbit}.
The blank space in `item of` expects a list as its input, but `map` puts a single item from {var}`words and numbers` into that slot.
:::

:::{choice} Both of the above.
The input list ({var}`words and numbers`) contains text strings (not lists) so the blank space in the input function should expect a text string (not a list).
:::

:::{choice} None of the above.
`Map` performs the input function over each item in the input list.
:::
::::

:::::{self-check}
:::{div}
:class: additional-info

from [**Lab 2, Page 5**](2-contact-list/5-mapping-over-list.md#self-check-2)
:::

Which of the following statements are true about this list?

```{image} ../../../img/3-lists/check1capitals.png
:alt: "set (capitals) to {{Augusta, Maine}, {Boise, Idaho}, {Columbia, South Carolina}, {Des Moines, Iowa}}"
:class: indent
```

Choose **all** that apply.

::::{endnote}
:::{dropdown} Why not use an ADT?
The list inside a list shown above makes it clearest to you now as you answer this self-check item what the structure is, but you're right, in an actual program it would be better to use an abstract data type:

```{image} ../../../img/3-lists/capitals-adt-reporting.png
:alt: "state: (Augusta) capital: (Maine)"
:class: indent
```
:::
::::

:::{choice} ![map (item (1) of ()) over (capitals)](../../../img/3-lists/check2mapc3.png) reports the list {Augusta, Boise, Columbia, Des Moines}.
:correct:

Correct.
:::

:::{choice} ![map (item (1) of ()) over (capitals)](../../../img/3-lists/check2mapc3.png) reports the list {Augusta, Maine}.
No. `Map` performs the input function on *each item of the list*—not on the whole list. The expression `item (1) of (capitals)` (without using `map` at all) would report the list {Augusta, Maine}.
:::

:::{choice} ![map (letter (1) of ()) over (capitals)](../../../img/3-lists/check2mapc4.png) reports the list {A, B, C, D}.
No. You can find the first letter of a word, but not the first letter of a list. The expression `map (letter (1) of (item (1) of ( ))) over (capitals)` would report the list {A, B, C, D}.
:::

:::{choice} ![map (all but first of ()) over (capitals)](../../../img/3-lists/check2mapc5.png) reports the list {Maine, Idaho, South Carolina, Iowa}.
No. This is a tricky one. What gets reported is actually a list of one-item lists: {{Maine}, {Idaho}, {South Carolina}, {Iowa}}. You might want to try it in Snap!. The expression `map (item (2) of ()) over (capitals)` would report the list {Maine, Idaho, South Carolina, Iowa}.
:::

:::{choice} ![map (all but first of ()) over (capitals)](../../../img/3-lists/check2mapc5.png) reports the list {{Boise, Idaho}, {Columbia, South Carolina}, {Des Moines, Iowa}}.
No. `Map` performs the input function on *each item of the list*—not on the whole list. The expression `all but first of (capitals)` (without using `map` at all) would report the list of lists {{Boise, Idaho}, {Columbia, South Carolina}, {Des Moines, Iowa}}.
:::
:::::

::::{self-check}
:::{div}
:class: additional-info

from [**Lab 2, Page 5**](2-contact-list/5-mapping-over-list.md#self-check-3)
:::

Consider this list of squares:

```{image} ../../../img/3-lists/squares.png
:alt: "set (squares) to {1, 4, 9, 16, 25, 36, 49, 64, 81, 100, 121, 144, 169, 196, 225}"
:class: indent
```

Which of the following expressions will report a list? Choose all that apply.

:::{choice} ![map (sqrt of()) over (squares)](../../../img/3-lists/check2squares1c1.png)
:correct:

Correct.
:::

:::{choice} ![keep items (()mod(2)=0) from (squares)](../../../img/3-lists/check2squares1c2.png)
:correct:

Correct.
:::

:::{choice} ![combine (squares) using (()+())](../../../img/3-lists/check2squares1c3.png)
No, + reports a number, so in this case `combine` will report a number.
:::

:::{choice} ![keep items (letter (length of ()) of () = 1) from (squares)](../../../img/3-lists/check2squares1c4.png)
:correct:

Correct.
:::

:::{choice} ![combine (squares) using (join ()()) items of](../../../img/3-lists/check2squares1c6.png)
No. `join`(1,4) will report 14.
:::

:::{choice} ![map ((0)-()) over (squares)](../../../img/3-lists/check2squares1c7.png)
:correct:

Correct.
:::
::::
