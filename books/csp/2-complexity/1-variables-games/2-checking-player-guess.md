# Checking the Player's Guess

:::{todo}
People are getting confused by the On the Exam box and are trying to build the code in there. --MF, 8/1/23
:::

:::{learn}
**On this page,** you'll continue to develop your number guessing game to accept player guesses until the player guesses correctly.
:::

You'll want the computer to ask players to guess again and again until they guess correctly. To do that, you will use the <img src="../../../../img/blocks/repeat-until.png" alt="repeat until" class="nopadtb"> block. `Repeat until` is a *loop* (just like `repeat`, `forever`, and `for`) but also a *conditional* (like `if` and `if else`). It repeats until a certain condition is met. For this program, the code should repeat until the player's answer equals the secret number.

:::{endnote}
You learned about loops on [Unit 1 Lab 3 Page 6: Looping with a Counter](../../1-introduction/3-drawing/6-the-for-block.md).

You've seen conditionals on [Unit 1 Lab 2 Page 5: Adding Variety to `Gossip`](../../1-introduction/2-gossip-and-greet/5-if-else.md) and [Unit 1 Lab 5 Page 2: Sprite Following a Sprite](../../1-introduction/5-follow-the-leader/2-sprite-interaction.md).
:::

::::{for-you-to-do}
```{image} ../../../../img/icons/pair-programming-swap.png
:alt: "Pair Programming Swap"
:class: imageRight
```

1. Use `repeat until` to ask the player (<img src="../../../../img/blocks/ask-empty-full-size.png" alt="ask () and wait" class="nopadtb">) to guess the secret number until their ![answer](../../../../img/blocks/answer-full-size.png) equals the {var}`secret number`.

   :::{endnote}
   - Drag the {var}`secret number` variable out of the `script variables` block to use it.
   - The `ask` and `answer` blocks go together. If you use `ask` to ask a question, the user's answer will be reported by `answer`.
   :::
::::

{anchor}`exam-1`

:::::{ap-exam}
:size: full

::::{div}
:class: pseudop

The code ![ask (Why did the chicken cross the road?) and wait; set (user response) to (answer)](../../../../img/2-complexity/chicken-script.png) would be written as

:::{div}
:class: pre-container

`DISPLAY("Why did the chicken cross the road?") userResponse ← INPUT()`
:::

or ![a white rounded rectangle containing two smaller white rounded rectangles: The first one contains first the word 'DISPLAY' in all caps and then a smaller white rectangle containing the quoted text 'Why did the chicken cross the road?'. The second one contains the text 'userResponse ← INPUT()'](../../../../img/2-complexity/chicken-script-blocktran.png).
::::

{ap-standard}`AAP-3.A.8, AAP-3.A.9`

:::{div}
:class: pseudop

Notice that the procedure `INPUT()` accepts the value from the user and returns that input value, which is then assigned to the variable `userResponse` with the `←` syntax. In Snap!, this is just like how `answer` accepts a value from the user and reports it, and that report is what the computer `set`s the variable {var}`user response` to.
:::

::::{python-preview}
:::{dropdown} What would this look like in Python?
```python
input = prompt("Why did the chicken cross the road?")
userResponse = input
```
:::
::::
:::::

:::{for-you-to-do}
{ap-standard}`AAP-2.B`

2. After the player guesses the secret number, make the computer congratulate the player.
3. **Test and debug.** Take turns playing the game, and fix any problems with the code before moving on.
:::

`Repeat until` makes its decision based on the output of a hexagonal *predicate* block.

{anchor}`vocab-1`

:::::{vocab}
:size: full

\: **Predicate** and **Boolean value**

::::{sidenote}
:size: big

:::{dropdown} ![Read More](../../../../img/icons/read-more-mini.png) Why is Boolean capitalized?
The word Boolean is capitalized because it's named after a person, George Boole, who invented the branch of mathematics dealing with Boolean operations (such as `and`, `or`, and `not`).
:::
::::

A **predicate** is a hexagon-shaped reporter that asks a true/false question such as these examples:

```{image} ../../../../img/2-complexity/8-gt-7-reporting-true.png
:alt: "8 > 7 reporting true"
:class: indent
```

```{image} ../../../../img/2-complexity/6-gt-7-reporting-false.png
:alt: "6 > 7 reporting false"
:class: indent
```

{ap-standard}`AAP-2.E.1`

Predicates report a **Boolean value** (either ![true](../../../../img/blocks/true.png) or ![false](../../../../img/blocks/false.png)).
:::::

Predicates fit into a hexagonal input slots of conditionals, such as in ![if block](../../../../img/blocks/if-full-size.png) and ![repeat until](../../../../img/blocks/repeat-until.png). Predicates help conditionals *decide when to do something*.

{anchor}`vocab-2`

:::::{vocab}
:size: full

\: **Conditions** and **Conditionals**

The `if` and `if-else` blocks are called **conditionals** because they control the code based on a true-or-false **condition**.

:::{todo}
redo pic in yellowbox with plain prototype labels --MF, 2/6/25
:::

::::{endnote}
:::{dropdown} Click for examples of predicates being used inside conditionals.
[<img src="../../../../img/1-introduction/more-complicated-who-script.png" alt="more complicated who { if (pick random (1) to (4)) = (3) { report (join (who) (&#x27;, who&#x27;) (does what) ( ) (who) (,)) } else { report (who) } }" class="indent">](../../1-introduction/2-gossip-and-greet/5-if-else.md) [<img src="../../../../img/1-introduction/move-tiny-no-comment.png" alt="when green flag clicked: repeat until (touching (Leader)?) { point towards (Leader) move (1) steps }" class="indent">](../../1-introduction/5-follow-the-leader/2-sprite-interaction.md)
:::
::::
:::::

::::::{for-you-to-do}
4. {anchor}`self-check-1`

   ::::{self-check}
   :::{todo}
   We really shouldn't be encouraging students to mutate a block's inputs. There are really two issues here; one is with the x=x+1 style of programming altogether, and the second is that formal parameters specifically shouldn't generally be mutated; it's better to make a script variable that's initialized to the input value. (If we change this, we need to update the Guided Notes.) --MF, 6/26/21 with BH
   :::

   ```{image} ../../../../img/2-complexity/mystery-function.png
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

5. {anchor}`self-check-2`

   :::::{self-check}
   :::{todo}
   The feedback is not finished because I realized that BH might object to changing the value of an input variable... --MF, 3/1/19
   :::

   ```{image} ../../../../img/2-complexity/mystery-function.png
   :alt: "mystery function (input): if (input < 5) (repeat until (input = 5) ( say (input) for (1) secs, set (input) to (input + 1) ) report (finished)"
   :class: imageRight
   ```

   **What will the sprite say** if you run the same function with the input 1?

   ::::{choice}
   ```{image} ../../../../img/2-complexity/say4.png
   :alt: "speech bubble saying '4'"
   :class: noshadow
   :height: 75px
   ```

   :::{feedback}
   It does say 4 at the end, but it says other things before that.
   :::
   ::::

   ::::{choice}
   ```{image} ../../../../img/2-complexity/say5.png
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

   ```{image} ../../../../img/2-complexity/say1234.png
   :alt: "four speech bubbles saying '1', '2', '3', and then '4'"
   :class: noshadow
   :height: 75px
   ```

   :::{feedback}
   Correct! The `repeat until` block runs the code in its script slot **until** {var}`input` = 5, then the computer skips down to the next command, `report (`{var}`finished``)`, without the sprite ever saying 5.
   :::
   ::::

   ::::{choice}
   ```{image} ../../../../img/2-complexity/say12345.png
   :alt: "five speech bubbles saying '1', '2', '3', '4', and then '5'"
   :class: noshadow
   :height: 75px
   ```

   :::{feedback}
   The `repeat until` block tests the value of {var}`input` **before** running the code in its script slot.
   :::
   ::::
   :::::

6. {anchor}`self-check-3`

   ::::{self-check}
   :::{todo}
   The feedback is not finished because I realized that BH might object to changing the value of an input variable... --MF, 3/1/19
   :::

   ```{image} ../../../../img/2-complexity/mystery-function.png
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
::::::

::::{if-time}
7. When the computer congratulates the player for guessing correctly, have the computer say the number. For example, it might say, "You guessed it! My secret number was 7."

   :::{endnote}
   Use `join` to merge the text "You guessed it! My secret number was" with the value of the {var}`secret number` variable.
   :::
::::
