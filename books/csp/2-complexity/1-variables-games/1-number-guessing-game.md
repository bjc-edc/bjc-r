# Starting a Number Guessing Game

:::{todo}
June said page was hard to follow in PD. (Too much interjection.) Folks have to attach SET to SCRIPT VARIABLES in order to get SECRET NUMBER to show up in SET. --MF, 8/1/23
:::

:::{learn}
**In this lab,** you will use local and global *variables* to store information.

**On this page,** you will begin to develop a number guessing game that uses a *local variable* to keep track of a secret number.
:::

::::{for-you-to-do}
1. :::{div}
   :class: newProject

   <span class="text">"U2L1-NumberGuessing"</span>![Create a new project called U2L1-NumberGuessing](../../../../img/icons/new-project-called.png)
   :::

2. Start building a new command block called `number guessing game` that will contain the code for the game. Leave the Block Editor open.
::::

In a number-guessing game, the player tries to guess the computer's secret number. The computer needs a way to store the secret number in a *variable* so that it can compare it to the player's guesses.

```{image} ../../../../img/2-complexity/script-variables-secret-number.png
:alt: "script variables (secret number)"
:class: indent
```

{anchor}`vocab-1`

::::{vocab}
:size: full

\: **Variable**

{ap-standard}`AAP-1.A.1`

A **variable** is like a labeled box that can hold one value at a time, such as one word, one costume, or one list (which can contain many things). You can look at what's inside as many times as you want.

:::{endnote}
On [Unit 1 Lab 2 Page 2: Making Programs Talk](../../1-introduction/2-gossip-and-greet/2-gossip.md), you learned about *procedural abstraction:* giving scripts names by putting them in new blocks. Here, we are starting to look at *data abstraction*, giving names to numbers, text, lists, etc. When you give something a name, you can refer to it without knowing exactly what the value is.
:::
::::

:::::{for-you-to-do}
3. Create a script variable called {var}`secret number` to store the number that the player will try to guess (instructions below).

   ::::{div}
   :class: narrower

   **Making a Script Variable**

   :::{div}
   :class: list-lower-alpha

   1. **Move a `script variables` block into the Scripting Area.** You can find it in the Variables palette.

      ```{image} ../../../../img/prog/scriptvar.png
      :alt: "script variables"
      :class: indent
      ```

   2. **Name the variable** by clicking on the orange {var}`a` at the end and typing the name you want. Here, it should be called {var}`secret number`.
   :::

   **Later, you will use the script variable** by dragging it out of the `script variables` block (the way you drag an input) and placing it where you need it in your code.
   ::::

4. {ap-standard}`AAP-1.A, AAP-3.E`

   Use <img src="../../../../img/blocks/set-empty.png" alt="set () to ()" class="nopadtb"> to set the initial value of {var}`secret number` to a random number from 1 to 10. The `set` menu lets you select which variable to set.

   :::{sidenote}
   :size: big

   The variable {var}`secret number` is available in the `set` block only when you snap it somewhere after the `script variables` block.
   :::

   ```{image} ../../../../img/2-complexity/set-secret-number-menu.jpg
   :alt: "set block menu selecting secret number"
   :class: indent
   ```
:::::

{anchor}`exam-1`

:::::{ap-exam}
:size: full

::::{python-preview}
:::{dropdown} What would this look like in Python?
```python
secretNumber = 7
```

(Python uses one equals sign to set the value of a variable.)
:::
::::

{ap-standard}`AAP-1.B.2`

:::{div}
:class: pseudop

![set (secret number) to (7)](../../../../img/2-complexity/set-secret-number-to-7.png) would be written as `secretNumber ← 7` or <img src="../../../../img/2-complexity/secret-number-assignment-blocktran.png" alt="a white rounded rectangle containing the text &#x27;secretNumber ← 7&#x27;" class="nopadtb">.
:::
:::::

Script variables are a kind of *local variable*; they work only within the script where they're created. If you drag one into a different script, it won't work. You've seen two kinds of local variables before: inputs to blocks and `for` counters.

::::{endnote}
:::{dropdown} Examples you've seen before.
You have created variables as inputs to blocks that you made:

```{image} ../../../../img/2-complexity/input-variable-for-pinwheelbranches-commented.png
:alt: "block definition for pinwheel and setting 'number of branches' input variable for pinwheel"
:class: indent noshadow
```

You have used the counter variable that the `for` block gave you:

```{image} ../../../../img/2-complexity/local-variable-created-by-for-block-commented.png
:alt: "local variable created by for block"
:class: indent noshadow
```
:::
::::

{anchor}`vocab-2`

:::{vocab}
:size: full

\: **Local Variable**

A **local variable** can be set or used only in the environment in which it is defined. This term includes inputs to procedures and variables created by the `for` or `script variables` block.
:::

:::{endnote}
In algebra, a variable is sometimes used for something whose value you don't know yet, and the goal is to find out its value. In programming *you decide* the values of variables.
:::

{ap-standard}`AAP-1.A.1`

:::{sidenote}
You learned about input variables on [Unit 1 Lab 3 Page 3: Blocks with Inputs](../../1-introduction/3-drawing/3-blocks-with-inputs.md).
:::

:::{div}
:class: pseudop

When you assign a value to a variable, the variable holds that value, not where it came from. For example, if {var}`apples` = 2 and you ![set (bananas) to (apples)](../../../../img/2-complexity/set-bananas-to-apples.png), then {var}`bananas` will hold the value 2 and have no memory of it having come from {var}`apples`. This is why `a ← a * 2` means something. (Suppose {var}`a` = 8. First compute the value of `a * 2`, namely 16, and then replace the old value of {var}`a` with 16). Up to now, the only variables you've used are input variables, and you never assign a value to an input because the value is given by the code that calls it. But a script variable won't have a value until you give it one with `set`.
:::

:::::{for-you-to-do}
{ap-standard}`AAP-1.B, AAP-1.B.3`

5. {anchor}`self-check-1`

   ::::{self-check}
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

6. {anchor}`self-check-2`

   ::::{self-check}
   What value will this script report?

   ```{image} ../../../../img/2-complexity/variable-assignment-quizlet.png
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
:::::
