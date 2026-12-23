# Unit 2 Self-Check Questions

## Lab 1: Games

::::{self-check}
:::{div}
:class: additional-info

from [**Lab 1, Page 1**](1-variables-games/1-number-guessing-game.md#self-check-1)
:::

:::{sidenote}
Examples like this one are useful to test your understanding of assignment to variables, but you wouldn't use a sequence of assignments like this in an actual program.
:::

What value will this code display?

```text
a ← 3
b ← a
a ← 4
DISPLAY(b)
```

:::{choice} 3
:correct:

Correct! The variable {var}`b` is assigned the **value** of the variable {var}`a` (which is 3 when `b ← a` is done).
:::

:::{choice} 4
The variable {var}`b` is given the **value** of the variable {var}`a` (which is 3 when `b ← a` is done); {var}`b` doesn't remember that the 3 came from {var}`a` so it doesn't change when {var}`a` is changed.
:::

:::{choice} a
The variable {var}`b` has been set to the **value** of the variable {var}`a`, not the letter "a" itself.
:::

:::{choice} b
The script will display the **value of the variable {var}`b`**, not the letter "b" itself.
:::
::::

::::{self-check}
:::{div}
:class: additional-info

from [**Lab 1, Page 1**](1-variables-games/1-number-guessing-game.md#self-check-2)
:::

What value will this script report?

```{image} ../../../img/2-complexity/variable-assignment-quizlet.png
:alt: "set m to 9, set k to 5, set m to (m + 1), set k to (k - m), report k"
:class: indent
```

:::{choice} -5
:correct:

Correct!
:::

:::{choice} 3
The value of the variable {var}`m` is always greater than the value of the variable {var}`k` in this script, so subtracting {var}`m` from {var}`k` will give a negative number.
:::

:::{choice} -4
The value of the variable {var}`m` is 9 at the beginning, but it has been changed by the time it is subtracted from {var}`k`.
:::

:::{choice} 5
The last `set` command sets the value of the variable {var}`k` to the value {var}`k` – {var}`m`, not {var}`m` – {var}`k`.
:::
::::

::::{self-check}
:::{div}
:class: additional-info

from [**Lab 1, Page 2**](1-variables-games/2-checking-player-guess.md#self-check-1)
:::

:::{todo}
We really shouldn't be encouraging students to mutate a block's inputs. There are really two issues here; one is with the x=x+1 style of programming altogether, and the second is that formal parameters specifically shouldn't generally be mutated; it's better to make a script variable that's initialized to the input value. (If we change this, we need to update the Guided Notes.) --MF, 6/26/21 with BH
:::

```{image} ../../../img/2-complexity/mystery-function.png
:alt: "mystery function (input): if (input < 5) (repeat until (input = 5) ( say (input) for (1) secs, set (input) to (input + 1) ) report (finished)"
:class: imageRight
```

Which inputs to `mystery function` will report "finished"?

:::{choice} Any integer
:correct:

Correct! No matter what the input number is (as long as it's an integer), the report block will eventually run. (This doesn't necessarily happen in every procedure, but here it will.)
:::

:::{choice} Only integers greater than or equal to 5
Write out some examples of what happens when the input is less than 5. For example, if the input is 3, the sprite will say 3, the input will be changed to 4, the sprite will say 4, the input will be changed to 5, the `repeat until` loop will stop, and the function will report "finished."
:::

:::{choice} Only integers less than 5
The `report` command isn't inside the `if`.
:::

:::{choice} Only 5
The `repeat until` block checks the value of {var}`input` every time through the loop, not just its initial value.
:::
::::

:::::{self-check}
:::{div}
:class: additional-info

from [**Lab 1, Page 2**](1-variables-games/2-checking-player-guess.md#self-check-2)
:::

:::{todo}
The feedback is not finished because I realized that BH might object to changing the value of an input variable... --MF, 3/1/19
:::

```{image} ../../../img/2-complexity/mystery-function.png
:alt: "mystery function (input): if (input < 5) (repeat until (input = 5) ( say (input) for (1) secs, set (input) to (input + 1) ) report (finished)"
:class: imageRight
```

**What will the sprite say** if you run the same function with the input 1?

::::{choice}
```{image} ../../../img/2-complexity/say4.png
:alt: "speech bubble saying '4'"
:class: noshadow
:height: 75px
```

:::{feedback}
It does say 4 at the end, but it says other things before that.
:::
::::

::::{choice}
```{image} ../../../img/2-complexity/say5.png
:alt: "speech bubble saying '5'"
:class: noshadow
:height: 75px
```

:::{feedback}
How does `repeat until` work?
:::
::::

::::{choice}
:correct:

```{image} ../../../img/2-complexity/say1234.png
:alt: "four speech bubbles saying '1', '2', '3', and then '4'"
:class: noshadow
:height: 75px
```

:::{feedback}
Correct! The `repeat until` block runs the code in its script slot **until** {var}`input` = 5, then the computer skips down to the next command, `report (`{var}`finished``)`, without the sprite ever saying 5.
:::
::::

::::{choice}
```{image} ../../../img/2-complexity/say12345.png
:alt: "five speech bubbles saying '1', '2', '3', '4', and then '5'"
:class: noshadow
:height: 75px
```

:::{feedback}
The `repeat until` block tests the value of {var}`input` **before** running the code in its script slot.
:::
::::
:::::

::::{self-check}
:::{div}
:class: additional-info

from [**Lab 1, Page 2**](1-variables-games/2-checking-player-guess.md#self-check-3)
:::

:::{todo}
The feedback is not finished because I realized that BH might object to changing the value of an input variable... --MF, 3/1/19
:::

```{image} ../../../img/2-complexity/mystery-function.png
:alt: "mystery function (input): if (input < 5) (repeat until (input = 5) ( say (input) for (1) secs, set (input) to (input + 1) ) report (finished)"
:class: imageRight
```

**What will happen** if you run the same function with the input 9?

:::{choice} The sprite will say 9, and the block will report "finished."
What does the `if` block do when {var}`input` is 9?
:::

:::{choice} The sprite will say 9, 8, 7, 6, and the block will report "finished."
What does the `set` instruction do to the value of {var}`input`?
:::

:::{choice} The sprite will say 9, 10, 11, 12, 13, … and keep counting, and the block will never report "finished."
When {var}`input` is 9, will the code inside the `if` command run?
:::

:::{choice} The sprite will say nothing, and the block will report "finished."
:correct:

Correct! The code inside the `if` command will not run.
:::
::::

::::{self-check}
:standard: "AAP-2.N part b"

:::{div}
:class: additional-info

from [**Lab 1, Page 5**](1-variables-games/5-choosing-avatar.md#self-check-1)
:::

Which of the following blocks will report **a list of length 3**?

Choose **all** that apply.

:::{choice} ![list (pineapple strawberry kiwi)](../../../img/3-lists/check1length3c1.png)
No, this makes a list of one item, even though it has more than a single word.
:::

:::{choice} ![item 3 of {pineapple, strawberry, kiwi}](../../../img/3-lists/check1length3c4.png)
No, item 3 of the list is the word "kiwi" which isn't a list at all.
:::

:::{choice} ![item 2 of {lemon, {pineapple, strawberry, kiwi}}](../../../img/3-lists/check1length3c5.png)
:correct:

This is one of the two correct answers.
:::

:::{choice} ![list () (pineapple) ()](../../../img/3-lists/check1length3c7.png)
:correct:

This is one of the two correct answers.
:::
::::

## Lab 2: Making Lists

::::{self-check}
:::{div}
:class: additional-info

from [**Lab 2, Page 2**](2-data-structures-art/2-quizzes.md#self-check-1)
:::

Imagine you make a variable {var}`capitals` and use `set` to give this list of lists a name:

```{image} ../../../img/3-lists/check1capitals.png
:alt: "set (capitals) to {{Augusta, Maine}, {Boise, Idaho}, {Columbia, South Carolina}, {Des Moines, Iowa}}"
:class: indent
```

Which of the following statements are **true**?

Choose **all** that apply.

:::{choice} ![item (1) of (capitals)](../../../img/3-lists/check1capitalsc1.png) reports a **list** with two items: "Augusta" and "Maine".
:correct:

Correct.
:::

:::{choice} ![item (1) of (item (1) of (capitals))](../../../img/3-lists/check1capitalsc2.png) reports the word "Augusta".
:correct:

Correct.
:::

:::{choice} ![item (last) of (item (2) of (capitals))](../../../img/3-lists/check1capitalsc3.png) reports the word "Iowa".
No. What is item 2 of "capitals"?
:::

:::{choice} ![(length) of (capitals)](../../../img/3-lists/check1capitalsc4.png) reports the number 8.
No. Each of the small lists is a single item in the list "capitals" .
:::

:::{choice} ![all but first of (item (last) of (capitals))](../../../img/3-lists/check1capitalsc5.png) reports a **list** with one item: "Iowa".
:correct:

Correct.
:::

:::{choice} ![item (3) of (capitals)](../../../img/3-lists/check1capitalsc6.png) reports the string "Boise".
The items of {var}`capitals` are lists.
:::

:::{choice} ![item (last) of (all but first of (capitals))](../../../img/3-lists/check1capitalsc7.png) reports the string "Iowa".
The items of `all but first of (capitals)` are lists.
:::

:::{choice} ![(length) of (item (1) of (capitals))](../../../img/3-lists/check1capitalsc8.png) reports the number 2.
:correct:

Correct.
:::
::::

::::{self-check}
:::{div}
:class: additional-info

from [**Lab 2, Page 3**](2-data-structures-art/3-traversing-list.md#self-check-1)
:::

Which of the scripts below will produce the following sprite behavior?

```{image} ../../../img/3-lists/abelincoln.gif
:alt: "sprite saying Abraham then Lincoln"
:class: indent noshadow
```

(When you run the script, though, it actually says Abraham Lincoln *only once*.)

Choose **all** that apply.

:::{choice} ![for each (item) of {Abraham, Lincoln} \[say (item) for (1) secs\]](../../../img/3-lists/check1abec1.png)
:correct:

Correct.
:::

:::{choice} ![say {Abraham, Lincoln} for (2) secs](../../../img/3-lists/check1abec2.png)
No, when a sprite says a list, we see a visual representation of the list.
:::

:::{choice} ![say (item (1) of {Abraham Lincoln, George Washington, Barack Obama}) for (2) secs](../../../img/3-lists/check1abec3.png)
No, this says "Abraham Lincoln" all at once, not in two separate speech balloons.
:::

:::{choice} ![say (item (1) of {Abraham, George, Barack} for (1) secs, then say (item (1) of {Lincoln, Washington, Obama} for (1) secs](../../../img/3-lists/check1abec4.png)
:correct:

Correct.
:::
::::

::::{self-check}
:standard: "AAP-2.O part b"

:::{div}
:class: additional-info

from [**Lab 2, Page 3**](2-data-structures-art/3-traversing-list.md#self-check-2)
:::

```text
inputList ← [3, -1, 2, 10, -5]

FOR EACH item IN inputList
{
  IF(item > 0  AND  item * item > 4)
  {
    DISPLAY(item)
  }
}
```

What will be displayed as a result of running the code segment given?

:::{choice} 9, 1, 4, 100, 25
What does the `IF` instruction test? What does the `DISPLAY` instruction in this code display?
:::

:::{choice} 9, 100
What does the `DISPLAY` instruction in this code display?
:::

:::{choice} 3, 2, 10
Is 2 \* 2 > 4 ?
:::

:::{choice} 3, 10
:correct:

Correct!
:::
::::

::::{self-check}
:::{div}
:class: additional-info

from [**Lab 2, Page 3**](2-data-structures-art/3-traversing-list.md#self-check-3)
:::

```text
PROCEDURE Mystery(numberList, targetNumber)
{
  counter ← 0
  FOR EACH number IN numberList
  {
    IF(number > targetNumber)
    {
      counter ← counter + 1
    }
  }
  RETURN(counter)
}
myMathGrades ← [100, 80, 90, 80, 60, 100, 50, 100]
Mystery(myMathGrades, 60)
```

What will be returned if the code above is run?

:::{choice} \[100, 80, 90, 80, 100, 100\]
What *type* of value does the procedure return?
:::

:::{choice} 7
Is 60 > 60 ?
:::

:::{choice} 6
:correct:

Correct!
:::

:::{choice} 60
What is the procedure doing?
:::
::::

## Lab 3: Making Decisions

::::{self-check}
:standard: "AAP-2.E.4B"

:::{div}
:class: additional-info

from [**Lab 3, Page 1**](3-predicates/1-what-is-predicate.md#self-check-1)
:::

Consider the following code segment.

```{image} ../../../img/2-complexity/2-3-1-password.png
:alt: "set (password) to (secret); ask (What is the password?) and wait; if (answer) ≠ (password) {say (Access denied!)} else {say (Access granted!)}"
:class: indent
```

If a user enters "password123," what will be the output?

:::{choice} Access granted!
"password123" does not match "secret" so the if condition is true.
:::

:::{choice} Access denied!
:correct:

Correct! Since "password123" does not equal "secret," the if condition is true, and "Access denied!" is displayed.
:::

:::{choice} No output; there will be an error message.
This code will run without errors and always produces output.
:::

:::{choice} No output; the code does not provide an output for this situation.
The code handles all inputs and always says either "Access granted!" or "Access denied!"
:::
::::

::::{self-check}
:standard: "AAP-2.L.1D"

:::{div}
:class: additional-info

from [**Lab 3, Page 1**](3-predicates/1-what-is-predicate.md#self-check-2)
:::

Do the following code segments produce the same outcome?

```{image} ../../../img/2-complexity/2-3-1-less-than-100.png
:alt: "if (xposition) < (100) {set pen color to (blue)} else {set pen color to (yellow)}"
:class: indent
```

```{image} ../../../img/2-complexity/2-3-1-greater-than-100.png
:alt: "if (xposition) > (100) {set pen color to (yellow)} else {set pen color to (blue)}"
:class: indent
```

:::{choice} No, wherever one code segment sets the pen color to blue, the other sets the pen color to yellow (and vice versa).
In most cases, the two code segments will set the pen color to the same color. Notice the two code segments have different inequality signs (one is less than, the other is greater than).
:::

:::{choice} No, they have different outcomes when the x position of the sprite is 100.
:correct:

Correct! For "if x position less than 100," the else condition will run when x = 100 (and the pen color will be yellow). Similarly, for "if x position greater than 100," the else condition will run when x = 100 (and the pen color will be blue).
:::

:::{choice} Yes, the outcome for both segments is no change; the pen color will never change.
In both code segments, the pen color will change based on the sprite's x position.
:::

:::{choice} Yes, wherever one code segment sets the pen color to blue, the other does too (and likewise for yellow).
This is true except when the sprite's x position is exactly 100.
:::
::::

::::{self-check}
:::{div}
:class: additional-info

from [**Lab 3, Page 2**](3-predicates/2-combining-predicates.md#self-check-1)
:::

There's no built in ≤ block in Snap!. Suppose we wanted to build one. Which ***two*** of the following Boolean expressions are equivalent to the expression ![num less than or equal to 23 predicate](../../../img/2-complexity/num-le-23.png)?

:::{choice} ![(num < 23) and (num = 23)](../../../img/2-complexity/num-le-23-opt-1.png)
Can {var}`num` be both less than 23 and equal to 23 at the same time?
:::

:::{choice} ![(num < 23) or (num = 23)](../../../img/2-complexity/num-le-23-opt-2.png)
:correct:

Correct! This picture shows an expression that will report `true` if {var}`num` is less than or equal to 23.
:::

:::{choice} ![not (num > 23)](../../../img/2-complexity/num-le-23-opt-3.png)
:correct:

Correct! If {var}`num` is **not** greater than 23, then it is either less than 23 or equal to 23.
:::

:::{choice} ![not (num > 22)](../../../img/2-complexity/num-le-23-opt-4.png)
Imagine that the value of {var}`num` is 22.5. Will this expression and the expression given in the question report the same response?
:::
::::

::::{self-check}
:::{div}
:class: additional-info

from [**Lab 3, Page 2**](3-predicates/2-combining-predicates.md#self-check-2)
:::

Which of the following expressions will report `true`?

:::{div}
:class: list-upper-roman

1. ![(T and F) and (not (T and F))](../../../img/6-computers/boolean-quiz-a.png)
2. ![(not (T or F)) or (T or F)](../../../img/6-computers/boolean-quiz-b.png)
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

::::{self-check}
:standard: "AAP-2.I.4.B"

:::{div}
:class: additional-info

from [**Lab 3, Page 3**](3-predicates/3-combining-conditionals.md#self-check-1)
:::

You are working on a weather application that categorizes outdoor conditions based on temperature (in Fahrenheit) and humidity (as a percentage). The following code is used to determine whether it is "Hot and Humid," "Hot and Dry," "Cool and Humid," or "Cool and Dry."

```{image} ../../../img/2-complexity/2-3-3-temperature.png
:alt: "if (temperature > 70) { if (humidity > 50) {set output to Hot and Humid} else {set output to Hot and Dry}} else { if (humdidity > 50) {set output to Cool and Humid} else {set output to Cool and Dry}}"
:class: indent
```

Suppose your app's sensors detect a temperature of 60°F and a humidity of 40%. What will be the program output?

:::{choice} Hot and Humid
The temperature of 60°F does not satisfy the temperature > 70 condition.
:::

:::{choice} Hot and Dry
The temperature of 60°F does not satisfy the temperature > 70 condition.
:::

:::{choice} Cool and Humid
The temperature ≤ 70 but the humidity is 40%, which does not satisfy the humidity > 50 condition.
:::

:::{choice} Cool and Dry
:correct:

Correct! The temperature ≤ 70 and the humidity ≤ 50.
:::
::::

:::::{self-check}
:standard: "AAP-2.E"

:::{div}
:class: additional-info

from [**Lab 3, Page 5**](3-predicates/5-keeping-list-items.md#self-check-1)
:::

What would you put into the gray ring to find all the items in the list that start with the letter “a”?

```{image} ../../../img/2-complexity/2-3-5-keep-blank-fruits.png
:alt: "keep items ([gray ring]) from (list(apple, banana, orange, grape))"
:class: indent
```

::::{choice}
```{image} ../../../img/2-complexity/2-3-5-letter-1-of-a.png
:alt: "letter (1) of (a)"
:class: noshadow
```

:::{feedback}
This code only checks the first letter of the single character "a" (which is "a"), not the list items.
:::
::::

::::{choice}
:correct:

```{image} ../../../img/2-complexity/2-3-5-letter-1-blank-a.png
:alt: "(letter (1) of ()) = a"
:class: noshadow
```

:::{feedback}
Correct! This code correctly extracts the first letter of each item in the list and checks if it is "a."
:::
::::

::::{choice}
```{image} ../../../img/2-complexity/2-3-5-item-1-blank-a.png
:alt: "(item (1) of ()) = a"
:class: noshadow
```

:::{feedback}
This code gives an error because it tries to compute, e.g., ITEM 1 of (APPLE), but APPLE isn’t a list.
:::
::::

::::{choice}
```{image} ../../../img/2-complexity/2-3-5-letter-1-list-a.png
:alt: "(letter (1) of (list(empty)) = a"
:class: noshadow
```

:::{feedback}
This syntax is invalid for checking the first letter of each list item. This code looks for the first letter of an empty list.
:::
::::
:::::

::::{self-check}
:standard: "AAP-2.E"

:::{div}
:class: additional-info

from [**Lab 3, Page 5**](3-predicates/5-keeping-list-items.md#self-check-2)
:::

Which of the following items, if in {var}`mystery list`, would be in the list reported by this block? Choose all that apply.

```{image} ../../../img/2-complexity/2-3-5-keep-notnumber-length10-mystery.png
:alt: "keep items (not(is () a number?) and (length of text() > 10)) from (mystery list)"
:class: indent
```

:::{choice} A number with more than 10 digits.
The item cannot be a number.
:::

:::{choice} A number with fewer than 10 digits.
The item cannot be a number.
:::

:::{choice} A mix of numbers and letters that is more than 10 characters long.
:correct:

Correct! A mix of numbers of letters is not a number and the length > 10. (Did you find all the correct answers?)
:::

:::{choice} A five-word sentence made of words that are each 2 or 3 letters long.
:correct:

Correct! This is not a number and the length > 10. (Did you find all the correct answers?)
:::

:::{choice} A phrase that is less than 10 characters long.
The item cannot be less than 10 characters.
:::

:::{choice} Any phrase that does not contain any numbers.
The phrase has to be more than 10 characters.
:::

:::{choice} A 16-character password with numbers, letters, and symbols.
:correct:

Correct! This is not a number and the length > 10. (Did you find all the correct answers?)
:::

:::{choice} A long word with more than 10 letters, like "comprehensible."
:correct:

Correct! This is not a number and the length > 10. (Did you find all the correct answers?)
:::
::::

## Lab 4: Making Computers Do Math

::::{self-check}
:standard: "AAP-2.L.2"

:::{div}
:class: additional-info

from [**Lab 4, Page 1**](4-making-computers-do-math/1-mod-operator.md#self-check-1)
:::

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

::::{self-check}
:::{div}
:class: additional-info

from [**Lab 4, Page 1**](4-making-computers-do-math/1-mod-operator.md#self-check-2)
:::

What's the value of ![11 mod (2 + 3)](../../../img/2-complexity/11mod2+3.png)?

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

::::{self-check}
:::{div}
:class: additional-info

from [**Lab 4, Page 3**](4-making-computers-do-math/3-other-math-reporters.md#self-check-1)
:::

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

## Lab 5: Copyrights

::::{self-check}
:standard: "IOC-1.F.2"

:::{div}
:class: additional-info

from [**Lab 5, Page 1**](5-copyrights/1-copyright.md#self-check-1)
:::

Which of the following best describes a situation where intellectual property (IP) laws are violated?

:::{choice} Downloading a free application from the developer's website.
Downloading software legally from a developer’s website does not violate IP laws.
:::

:::{choice} Sharing a movie file you purchased through a file-sharing service.
:correct:

Correct! Sharing copyrighted content without authorization violates intellectual property laws.
:::

:::{choice} Purchasing a song from an online music store.
Legally purchasing content does not violate IP laws.
:::

:::{choice} Creating a backup copy of software you legally own.
Making a backup for personal use is generally legal under fair use or licensing terms.
:::
::::

::::{self-check}
:standard: "IOC-1.F.5"

:::{div}
:class: additional-info

from [**Lab 5, Page 2**](5-copyrights/2-fairuse.md#self-check-1)
:::

Which statement *incorrectly* contrasts open access and open source?

:::{choice} Open access refers to online research output that is free of restrictions on access, while open source refers to software for which people can inspect the code.
This statement accurately defines both concepts.
:::

:::{choice} Open source makes code available which may allow users to see how their data are being used, while open access refers to freely available research publications and data.
This statement accurately defines both concepts.
:::

:::{choice} Open access applies to creative works, while open source applies to academic research.
:correct:

Correct - this is an incorrect statement! Open access is for research, and open source applies to software, not academic research.
:::

:::{choice} Open access is always free to read, while open source may have licensing terms that allow redistribution but restrict commercial use.
This statement accurately defines both concepts.
:::
::::

::::{self-check}
:standard: "IOC-1.F.11"

:::{div}
:class: additional-info

from [**Lab 5, Page 4**](5-copyrights/4-digital.md#self-check-1)
:::

Imagine a new app called "StreamShare" has been developed, allowing users to download and share *any* digital media files, such as movies, music, and e-books. While the app is popular, critics have raised concerns about its impact on content creators and publishers. Which of the following is most likely the basis of their concern associated with apps like "StreamShare"?

:::{choice} The app may increase Internet traffic and the demand on Internet service providers.
While this could happen, it is not the primary legal concern with file-sharing.
:::

:::{choice} The potential for copyright infringement.
:correct:

Correct! File-sharing apps often raise concerns about unauthorized distribution of copyrighted content.
:::

:::{choice} This popular app may compete with their file-sharing apps.
Competition is not the main legal concern.
:::

:::{choice} This app may encourage sharing of inappropriate media content.
This could be a concern, but it is not the primary legal issue.
:::
::::
