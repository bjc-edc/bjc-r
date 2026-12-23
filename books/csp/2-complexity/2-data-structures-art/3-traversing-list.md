# Checking Each Quiz Answer

:::{learn}
**On this page,** you will complete your quiz app by using a new block that loops through a list:

```{image} ../../../../img/2-complexity/for-each-(item)-of().png
:alt: "for-each-(item)-of(){}"
:class: indent
```
:::

:::{todo}
This should be an FYTD. Is is everywhere else. --MF, 5/30/20
:::

If it's not already open, open your project U2L2-Quiz.

::::{dialogue}
:::{div}
:class: stagedir

The students are considering how to use their abstract data type as they develop the code for their project.
:::

<strong>Morgan:</strong> We can use our ![question from quiz item: ()](../../../../img/2-complexity/question-selector.png) and ![answer from quiz item: ()](../../../../img/2-complexity/answer-selector.png) selectors to get the question and answer for quiz item in our list. But how do we get the quiz item *out* of the list in the first place?

<strong>Omar:</strong> Maybe we can use `item of` inside a `for` loop and use the index from the `for` loop as the first input to `item of`, like this:

```{image} ../../../../img/2-complexity/for-with-item-of.png
:alt: "for (i) = (1) to (4) { ask (question from (item (i) of (computer science quiz))) and wait }"
:class: indent
```

{anchor}`vocab-1`

:::{vocab}
:size: full

\: **Function Composition**

Using the result from `item` as the input to `address from contact` is called **composition** of functions.
:::

<strong>Jasmine:</strong> Yeah, we could, but that's a little hard to read with that index variable, {var}`i`, to keep track of. And if we add more questions, we'll have to update that number 4 that tells us when to end the loop. I bet we can use `for each` to *traverse* the list.

:::{div}
:class: stagedir

Jasmine drags `for each` into the scripting area.

![for each (item) of 'list input slot' {}](<../../../../img/2-complexity/for-each-(item)-of().png>)
:::

<strong>Omar:</strong> We could even rename {var}`item` something logical like {var}`quiz item`. Then the code inside will run once for each quiz item in our list.
::::

{anchor}`vocab-2`

:::{vocab}
:size: full

\: **Traversing a List**

{ap-standard}`AAP-2.O.2`

**Traversing** a list means looking at each item of the list. `For each` is iterative. That is, it's repetitive, like `for`, which can also traverse a list. But unlike `for`, `for each` traverses the list *without using index numbers*.
:::

:::{for-you-to-do}
1. {ap-standard}`AAP-2.K part a, AAP-2.O part a`

   Use `for each` to *traverse* your list, asking each quiz question, checking each answer, and letting the user know if they are right or wrong on each item.

2. Take your quiz a few times as a user would, and work out any problems with the code. Then, give your quiz to a friend.
:::

:::{if-time}
3. If the user is wrong, don't just let them know, but tell them the right answer too.
4. Use a script variable to keep track of the player's score and report it at the end of the quiz.
:::

:::::{for-you-to-do}
5. {ap-standard}`AAP-2.K part b`

   {anchor}`self-check-1`

   ::::{self-check}
   Which of the scripts below will produce the following sprite behavior?

   ```{image} ../../../../img/3-lists/abelincoln.gif
   :alt: "sprite saying Abraham then Lincoln"
   :class: indent noshadow
   ```

   (When you run the script, though, it actually says Abraham Lincoln *only once*.)

   Choose **all** that apply.

   :::{choice} ![for each (item) of {Abraham, Lincoln} \[say (item) for (1) secs\]](../../../../img/3-lists/check1abec1.png)
   :correct:

   Correct.
   :::

   :::{choice} ![say {Abraham, Lincoln} for (2) secs](../../../../img/3-lists/check1abec2.png)
   No, when a sprite says a list, we see a visual representation of the list.
   :::

   :::{choice} ![say (item (1) of {Abraham Lincoln, George Washington, Barack Obama}) for (2) secs](../../../../img/3-lists/check1abec3.png)
   No, this says "Abraham Lincoln" all at once, not in two separate speech balloons.
   :::

   :::{choice} ![say (item (1) of {Abraham, George, Barack} for (1) secs, then say (item (1) of {Lincoln, Washington, Obama} for (1) secs](../../../../img/3-lists/check1abec4.png)
   :correct:

   Correct.
   :::
   ::::
:::::

{anchor}`exam-1`

:::::{ap-exam}
:size: full
:class: AP-only

{ap-standard}`AAP-2.O.3`

::::{div}
:class: pseudop

:::{sidenote}
The procedure `goto()` isn't built in to the AP's language so it is written in lower case like other programmer-defined procedures.
:::

The script ![for each (point) of (my drawing) (go to (point))](../../../../img/2-complexity/example-for-each-point.png) would be written as

:::{div}
:class: pre-container

`FOR EACH point IN myDrawing { goto(point) }`
:::

or ![FOR EACH point IN myDrawing { goto(point) }](../../../../img/2-complexity/for-each-blocktran.png).
::::

::::{python-preview}
:::{todo}
Should we discuss that the `goto` procedure had to have been defined (as we do with the college board stuff just above and to the right?? --MF, 2/20/25
:::

:::{dropdown} What would this look like in Python?
```python
for each point in myDrawing:
    goto(point)

```
:::
::::
:::::

:::::{for-you-to-do}
These questions are similar to those you will see on the AP CSP exam.

6. {anchor}`self-check-2`

   ::::{self-check}
   :standard: "AAP-2.O part b"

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

7. {anchor}`self-check-3`

   ::::{self-check}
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
:::::

::::{take-it-further}
:::{div}
:class: list-upper-alpha

1. Before telling the user the right answer, give them three tries to get it right.
2. Users might give answers that are close enough but not exactly the answer you expected. For example, someone might answer "What kind of variable is available only in the part of the program where it is defined?" with "a local variable," "local variable," or just "local," or the same possibilities for "script variable." So your `question answer` ADT could take a *list* of keywords in the second slot and accept any answer that includes any of the keywords (so in this case, the list would be {local, script} and would accept "a local one"). Use !['list input slot' contains ()](../../../../img/blocks/contains-empty.png) to adapt your code.
:::
::::
