# Sequential Languages

:::{learn}
**In this lab,** you will learn about other programming languages and how you can learn them by building on your skills with Snap! programming.

**On this page,** you will learn about sequential programming languages and see that you can already kind of read them.
:::

A programming language is characterized by two things: a philosophy of programming and details of notation. Most modern programming languages are *multi-paradigm* but basically *sequential*. This includes Snap<em>!,</em> even though you have learned some composition (nesting) of functions (known as functional programming) and some ideas about sprites as objects (object-oriented programming).

{anchor}`vocab-1`

::::{vocab}
:size: full

:::{sidenote}
You learned about reporters and commands on [Unit 1 Lab 2 Page 4: Making Your Own Block](../../1-introduction/2-gossip-and-greet/4-making-a-new-block.md) and about predicates on [Unit 2 Lab 1 Page 2: Checking the Player's Guess](../../2-complexity/1-variables-games/2-checking-player-guess.md).
:::

**Multi-paradigm** languages take ideas from several different approaches to programming style. Here are a few approaches you have seen in Snap!:

- **Sequential** programming, where operations are performed in order one at a time
- **Functional** programming, where computation is achieved by composing functions (*reporter* and *predicate* blocks) inside each other rather than sequencing (i.e., ordering) *command* blocks
- **Object-Oriented** programming, code is organized around objects (such as sprites), which may contain their own data or code, rather than around functions or sequenced instructions

:::{todo}
It would be nice to add some images showing short examples of each programming type. --MF 12/17/24
:::
::::

Learning another language of the same type is *much* easier than learning your first one. For example, here’s the binary search function from [Lab 1](../1-searching-lists/3-spell-checker.md) of this unit:

```{image} ../../../../img/5-algorithms/binary-search-block-definition.png
:alt: "binary search for (value) in (data) { script variables (low) (high) (current index) (current item) set (low) to (1) set (high) to (length of (data)) repeat until ((low) > (high)) { set (current index) to (average of (low) and (high)) #comment: find the middle word set (current item) to (item (current index) of (data)) if ((current item) = (value)) { report (true) } else { if ((current item) > (value)) #comment: eliminate half the list { set (high) to ((current index) – (1)) } else { set (low) to ((current index) + (1)) } } } report (false) }"
:class: indent
```

:::{for-you-to-do}
1. ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner.png) Review the Snap! binary search algorithm shown above, and discuss how it works so that you can compare it with the same algorithm written in other languages.
:::

## Python

Here's the same procedure written in Python:

```text
def binary_search(value, data):
    low = 0
    high = len(data)-1
    while (low <= high):
        current_index = average(low, high)    # find the middle word
        current_item = data[current_index]
        if (current_item == value):
            return True
        elif (current_item > value):          # eliminate half the list
            high = current_index-1
        else:
            low = current_index+1
    return False
```

:::{for-you-to-do}
2. ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner.png) Read the Python version of the binary search function and compare it to the Snap! code. Discuss the similarities and differences.
:::

:::{div}
:class: pseudop

For the most part, this is line-for-line the same as the Snap! version, apart from tiny details such as `return` instead of <img src="../../../../img/blocks/report.png" alt="report" class="nopadtb">. There are also several more significant differences in notation.
:::

::::::{if-time}
:open:

3. Read more about some of the differences when using Python.

   - **Python makes all variables local automatically.** In Python, there's nothing like the `script variables` block. Variables are automatically local (usable only within their procedures) and will only be global (usable anywhere in the program) if you use a `global` or `nonlocal` statement. Why does Python do this?

     :::{dropdown} Why does Python do this?
     Automatically making variables all local encourages programmers to use global variables only when really necessary. You learned why global variables are sometimes necessary but otherwise best avoided on page [Unit 2 Lab 1 Page 4: Keeping Score with Global Variables](../../2-complexity/1-variables-games/4-keeping-score.md). (If you need a review, you learned about the `script variables` block and local variables on [Unit 2 Lab 1 Page 1: Starting a Number Guessing Game](../../2-complexity/1-variables-games/1-number-guessing-game.md).)
     :::

   - ```{image} ../../../../img/blocks/repeat.png
     :alt: "repeat () { }"
     :class: imageRight
     ```

     **Python uses indentation to organize code structure.** Snap! uses *C-shaped blocks* (like the `repeat` block shown right) to control which instructions are part of a loop or conditional; Python uses indentation instead. See a comparison.

     :::{dropdown} See a comparison.
     Snap! gives a visual indicator of which instructions are and aren't part of a loop or conditional. The *C-shaped blocks* vividly clarifies the extent of the loop or conditional:

     ```{image} ../../../../img/5-algorithms/snap-python-indent.png
     :alt: "if (current_item > value): high = current_index-1"
     :class: indent
     ```

     Python uses indentation (how many spaces at the beginning of each line) for the same purpose:

     ```text
     if (current_item > value):
         high = current_index-1
     ```

     The vertical left edge of Snap!'s C-shaped block is visually similar to the indentation, but Python doesn't have a visual equivalent to the bottom edge of the C-shaped block; you know the extent of the loop or conditional has ended only because the indentation of the text decreases. Python is unique among popular languages in making the amount of spacing significant in this way.
     :::

   - **Python list numbering starts at 0, not 1.** In Python, as in many text-based languages, the first item of a list is item number 0, not item 1. So for example, item 5 is actually the sixth item. Why?

     :::{dropdown} Why?
     "Zero-origin" indexing is an example of anti-abstraction in programming language design. Think of the computer's memory as a row of boxes, each of which has an "address," a number, like house numbers on a street. If an array is a collection of neighboring boxes, and if the name of the array represents the address of the first of those boxes, then array+1 is the address of the second item, and so on. (This is a simplification but essentially true.) Using index number 0 for the first item means that the address of `array[n]` is array+n. This slightly simplifies the translation of a program to machine language, at the cost of confusing the human programmer, who has to stop and think about whether the 23rd item of an array is `array[22]` or `array[24]`. Abstracting away the question of how lists are stored in memory, we think the 23rd item should be `item 23 of` the list to match the expectation of the human programmer.
     :::

   - **Python uses parentheses instead of visually nested reporters.** Snap! lets you nest blocks inside each other to tell the computer the order in which you want to perform operations. In text-based languages like Python, you must use parentheses if your expression doesn't follow order of operations. See an example.

     :::{dropdown} See an example.
     - The expression ![(3*4)+5](../../../../img/5-algorithms/times-first.png) could be written as `3*4+5` because of order of operations.
     - But ![3*(4+5)](../../../../img/5-algorithms/plus-first.png) would need to be written as `3*(4+5)` in Python.
     :::

   - **Python doesn't allow spaces in variable names.** So you can't have a variable like ![current item](../../../../img/5-algorithms/current-item.png). Instead, Python programmers often use underscore characters ( \_ ) inside variable names (such as in `current_item`).

   - **Python uses one equals sign to set a variable and two equals signs as a predicate.** Like many text-based languages, in Python:

     - A single equals sign sets the value of a variable, such as `x = 3` instead of <img src="../../../../img/blocks/set-empty.png" alt="set () to ()" class="nopadtb">.
     - Two equals signs checks for equality: `x == 3` instead of <img src="../../../../img/5-algorithms/x-is-3.png" alt="(x) = (3)" class="nopad">.

     :::::{dropdown} Why does Snap! do it differently?
     The notation of using an equals sign to set a variable is the cause of many bugs, even among experienced programmers. Consider trying to read code that says `x = x+1` instead of <img src="../../../../img/5-algorithms/set-x-to-x+1.png" alt="set (x) to (x + 1)" class="nopadtb"> or <img src="../../../../img/5-algorithms/change-x-by-1.png" alt="change (x) by (1)" class="nopadtb">.

     ::::{endnote}
     **Why does Python use = like this?**\
     This design choice is inherited indirectly from Fortran, a programming language invented back in the 1950s when computers could display only 64 different characters, so there were fewer options available.

     :::{div}
     :class: pseudop

     **How can I make this easier for myself?**\
     If you find yourself programming in a language that uses `=` for assigning to a variable, you can train yourself to pronounce `=` as "gets" or "becomes" as in "*x* gets 3" or "*x* becomes 3" rather than as "*x* equals 3." But you should still pronounce `==` as "equal equal," so you never say a single "equals" by itself, which would be ambiguous.
     :::
     ::::
     :::::
::::::

:::{todo}
Can we please offer them a super quick taste of Python programming in a [little windowlet](https://www.w3schools.com/python/trypython.asp?filename=demo_oper) as a FTYD? Then maybe also we could recommend a easy-to-setup compiler as an ITIT or TIF for those kids who want to explore further. Same comment for [JS](https://www.w3schools.com/js/tryit.asp?filename=tryjs_oper). Any other FYTD exercises you can think of for this lab would be great for breaking up the page and increasing engagement. Maybe something like "read this python and answer a multiple choice question about it" (a.k.a., "Look! You really can read some python/JS already!"). --MF, 12/20/21

Umm sure go for it. -bh 2/18/22
:::

::::{endnote}
:::{todo}
This needs updating, and Mary and Michael need to fix the python CSS. --MF 09/02/25
:::

You've seen Python code throughout this course. Click for some examples.

:::{dropdown} Click for some examples.
- [Unit 1 Lab 2 Page 2: Making Programs Talk](../../1-introduction/2-gossip-and-greet/2-gossip.md)
- [Unit 1 Lab 2 Page 4: Making Your Own Block](../../1-introduction/2-gossip-and-greet/4-making-a-new-block.md)
- [Unit 1 Lab 2 Page 5: Adding Variety to `Gossip`](../../1-introduction/2-gossip-and-greet/5-if-else.md)
- [Unit 1 Lab 3 Page 4: Modify Your Pinwheel](../../1-introduction/3-drawing/4-modify-your-pinwheel.md)
- [Unit 2 Lab 1 Page 1: Starting a Number Guessing Game](../../2-complexity/1-variables-games/1-number-guessing-game.md)
- [Unit 2 Lab 1 Page 2: Checking the Player's Guess](../../2-complexity/1-variables-games/2-checking-player-guess.md)
- [Unit 2 Lab 1 Page 4: Keeping Score with Global Variables](../../2-complexity/1-variables-games/4-keeping-score.md)
- [Unit 2 Lab 1 Page 5: Choosing a Costume](../../2-complexity/1-variables-games/5-choosing-avatar.md)
- [Unit 2 Lab 2 Page 1: Shopping List App](../../2-complexity/2-data-structures-art/1-shopping-list-app.md)
- [Unit 2 Lab 2 Page 3: Checking Each Quiz Answer](../../2-complexity/2-data-structures-art/3-traversing-list.md)
- [Unit 2 Lab 3 Page 1: What's a Predicate?](../../2-complexity/3-predicates/1-what-is-predicate.md)
- [Unit 2 Lab 4 Page 1: The `Mod` Operator](../../2-complexity/4-making-computers-do-math/1-mod-operator.md)
- [Unit 2 Lab 4 Page 3: More Mathematical Reporters](../../2-complexity/4-making-computers-do-math/3-other-math-reporters.md)
:::
::::

## JavaScript

Here's the same binary search procedure written in JavaScript:

```text
function binarySearch(value, data) {
    var low, high, currentIndex, currentItem;
    low = 0;
    high = len(data)-1;
    while (low <= high) {
        currentIndex = average(low, high);    // find the middle word
        currentItem = data[currentIndex];
        if (currentItem == value) {
            return true;
        } else if (currentItem > value) {     // eliminate half the list
            high = currentIndex-1;
        } else {
            low = currentIndex+1;
        }
    }
    return false;
}
```

This doesn't look so different from the Python version, but there are a few significant differences.

:::{for-you-to-do}
4. ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner-mini.png) Read the JavaScript version of the binary search function can compare it to the Python code and the Snap! code. Discuss the similarities and differences.
:::

::::{if-time}
:open:

5. Read more about some of the differences when using JavaScript.

   - **JavaScript creates local variables differently.** Inside a procedure, JavaScript's `var` statement is equivalent to <img src="../../../../img/blocks/script-variables(a).png" alt="script variables (a)" class="nopadtb">. There are better ways to create local variables in JavaScript, but they look different from Snap!.

   - **JavaScript uses braces to organize code structure.** Braces `{ }` mark the extent of what would be a C-shaped block in Snap!. (Although JavaScript programmers do generally indent code more or less the same way Python programmers do, in JavaScript the indenting doesn't matter to the computer but is just to make it more readable to people.)

     :::{todo}
     I cut all of this because it's confusing. There are semicolons at the end of every line above. --MF 9/2/25

     Within the braces, statements are separated by semicolons (`;`). (In JavaScript, semicolons go *between* statements: `{statement; statement; statement}`, but in the C programming language, which is otherwise quite similar, the semicolons go *after* statements: `{statement; statement; statement;}`.

     CUT FROM BEFORE:\
     This is the sort of thing that drives students of text languages crazy. It's one of the advantages of block-based languages such as Snap!.
     :::

   - **JavaScript calls everything functions (commands and reporters).** JavaScript uses the name "function" to describe *all* procedures, including what Snap! calls "commands," the ones that don't report a value.

   - **JavaScript also doesn't allow spaces in variable names.** Just as in Python, you can't have a space inside a variable name in JavaScript. Instead, JavaScript programmers often use "camel case," so called because the capital letters in the middle of a variable name are supposed to look like the humps of a camel. For example, `currentItem` instead of <img src="../../../../img/5-algorithms/current-item.png" alt="current item" class="nopadtb">.

   - **JavaScript also uses one equals sign to set a variable and two *or three* equals signs as a predicate.** JavaScript, like Python, uses the `=` notation instead of <img src="../../../../img/blocks/set-empty.png" alt="set () to ()" class="nopadtb">. But instead of using `==` to test whether two values are equal, JavaScript has *two* ways to do that: `==`, which is like <img src="../../../../img/5-algorithms/x-is-3.png" alt="(x) = (3)" class="nopadtb">, and `===`, which is like <img src="../../../../img/5-algorithms/is-x-identical-to-3.png" alt="is (x) identical to (3)?" class="nopadtb">.
::::

## Learning Another Sequential Language

There are things to learn about notation (*syntax,* which is the text-language equivalent of block colors and shapes). But you will be able to learn the details of one of these other languages *much* more quickly now because you've learned Snap!. You already know how to program in a sequential language!

{anchor}`vocab-2`

::::{vocab}
:size: full

The **syntax** of a language is the notation it uses (punctuation, words reserved for specific purposes, etc.). Human languages have syntax, too: nouns vs. verbs, commas vs. semicolons, and so on.

:::{todo}
The **semantics** of a language refers to the meaning or purpose of each piece of syntax.

I'm not sure why this was on the page. Semantics is not mentioned anywhere else and an irrelevant vocab term feels like an odd way to wrap up. --MF, 12/20/21
:::
::::

:::{learn}
**On this page,** you learned about sequential programming languages and saw how you can already somewhat read two other sequential programming languages (Python and JavaScript) even though you haven't learned their syntax.
:::
