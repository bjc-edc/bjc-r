# Unit 2: Abstraction

## Lab 1: Games

{anchor}`vocab-1`

::::{vocab}
[**Lab 1, Page 1**](1-variables-games/1-number-guessing-game.md#vocab-1): **Variable**

{ap-standard}`AAP-1.A.1`

A **variable** is like a labeled box that can hold one value at a time, such as one word, one costume, or one list (which can contain many things). You can look at what's inside as many times as you want.

:::{endnote}
On [Unit 1 Lab 2 Page 2: Making Programs Talk](../1-introduction/2-gossip-and-greet/2-gossip.md), you learned about *procedural abstraction:* giving scripts names by putting them in new blocks. Here, we are starting to look at *data abstraction*, giving names to numbers, text, lists, etc. When you give something a name, you can refer to it without knowing exactly what the value is.
:::
::::

{anchor}`vocab-2`

:::{vocab}
[**Lab 1, Page 1**](1-variables-games/1-number-guessing-game.md#vocab-2): **Local Variable**

A **local variable** can be set or used only in the environment in which it is defined. This term includes inputs to procedures and variables created by the `for` or `script variables` block.
:::

{anchor}`vocab-3`

:::::{vocab}
[**Lab 1, Page 2**](1-variables-games/2-checking-player-guess.md#vocab-1): **Predicate** and **Boolean value**

::::{sidenote}
:size: big

:::{dropdown} ![Read More](../../../img/icons/read-more-mini.png) Why is Boolean capitalized?
The word Boolean is capitalized because it's named after a person, George Boole, who invented the branch of mathematics dealing with Boolean operations (such as `and`, `or`, and `not`).
:::
::::

A **predicate** is a hexagon-shaped reporter that asks a true/false question such as these examples:

```{image} ../../../img/2-complexity/8-gt-7-reporting-true.png
:alt: "8 > 7 reporting true"
:class: indent
```

```{image} ../../../img/2-complexity/6-gt-7-reporting-false.png
:alt: "6 > 7 reporting false"
:class: indent
```

{ap-standard}`AAP-2.E.1`

Predicates report a **Boolean value** (either ![true](../../../img/blocks/true.png) or ![false](../../../img/blocks/false.png)).
:::::

{anchor}`vocab-4`

:::::{vocab}
[**Lab 1, Page 2**](1-variables-games/2-checking-player-guess.md#vocab-2): **Conditions** and **Conditionals**

The `if` and `if-else` blocks are called **conditionals** because they control the code based on a true-or-false **condition**.

:::{todo}
redo pic in yellowbox with plain prototype labels --MF, 2/6/25
:::

::::{endnote}
:::{dropdown} Click for examples of predicates being used inside conditionals.
[<img src="../../../img/1-introduction/more-complicated-who-script.png" alt="more complicated who { if (pick random (1) to (4)) = (3) { report (join (who) (&#x27;, who&#x27;) (does what) ( ) (who) (,)) } else { report (who) } }" class="indent">](../1-introduction/2-gossip-and-greet/5-if-else.md) [<img src="../../../img/1-introduction/move-tiny-no-comment.png" alt="when green flag clicked: repeat until (touching (Leader)?) { point towards (Leader) move (1) steps }" class="indent">](../1-introduction/5-follow-the-leader/2-sprite-interaction.md)
:::
::::
:::::

{anchor}`vocab-5`

:::{vocab}
[**Lab 1, Page 4**](1-variables-games/4-keeping-score.md#vocab-1): **Global Variable**

A **global variable** is a variable that is usable by all scripts in the program.
:::

{anchor}`vocab-6`

:::{vocab}
[**Lab 1, Page 4**](1-variables-games/4-keeping-score.md#vocab-2): **Initialization**

Setting the starting value of a variable is known as **initializing**the variable.
:::

{anchor}`vocab-7`

:::{vocab}
[**Lab 1, Page 5**](1-variables-games/5-choosing-avatar.md#vocab-1): **Index**

The position number is called the **index** of the item in the list.

```{image} ../../../img/3-lists/item-2-of-list-reporting.png
:alt: "item (2) of (list (apple) (cantaloupe) (banana)) reporting 'cantaloupe'"
:class: indent
```

In this list, 1 is the index of the item "apple," 2 is the index of the item "cantaloupe," and so on.

{ap-standard}`AAP-1.D.8`

In Snap! and on the AP exam, the index is always a whole number (1, 2, 3, 4, etc.). It is an error to use an index less than 1 or greater than the length of the list.
:::

## Lab 2: Making Lists

{anchor}`vocab-8`

::::{vocab}
[**Lab 2, Page 1**](2-data-structures-art/1-shopping-list-app.md#vocab-1): **Element**

:::{comment}
AAP-1.C.2
:::

An **element** is another name for an item in a list. (If the same value is in the list twice, that counts as two different elements.) Each element has a unique *index* (position) in the list.
::::

{anchor}`vocab-9`

:::{vocab}
[**Lab 2, Page 2**](2-data-structures-art/2-quizzes.md#vocab-1): **Sublist**

A **sublist** is a list used as an item of another list.

(The word sublist is also used to refer to some subset of a list.)
:::

{anchor}`vocab-10`

::::{vocab}
[**Lab 2, Page 2**](2-data-structures-art/2-quizzes.md#vocab-2): **Data Type**

- A **data type** is what kind of data something is (number, text string, list, etc.). For example, *number* is the data type for the first input to ![item (1) of ()](../../../img/blocks/item.png) and *list* is the the data type for its second input.

- {ap-standard}`AAP-1.A.3 second sentence`

  Each programming language provides some **primitive data types** (data types that are built-in). For example, Snap! provides numbers, text (words and sentences), Booleans (true or false), lists, and some you haven't yet used as data (such as sprites and costumes). This menu shows all of Snap!'s primitive types.

  :::{dropdown} This menu shows all of Snap!'s primitive types.
  ```{image} ../../../img/2-complexity/isa-menu.png
  :alt: "primitive types: number, text, Boolean, list, sprite, command, reporter, predicate"
  :class: indent
  ```
  :::
::::

{anchor}`vocab-11`

::::{vocab}
[**Lab 2, Page 2**](2-data-structures-art/2-quizzes.md#vocab-3): **Abstract Data Type (ADT)** and **Data Abstraction**

- {ap-standard}`AAP.1.D.1`

  :::{sidenote}
  :size: big

  The word "abstract" is often used casually to mean something *harder* to understand or more complex, but in computer science, its meaning is almost the opposite. ADTs are things that you, the programmer, create to make your program *easier* for you and others to read, debug, and improve.
  :::

  An **abstract data type (ADT)** is a custom data type that's meaningful to your program. It's not built into the language; you develop it as you code. This is an abstraction because it hides the details inside the constructor and selectors so that the programmer who uses a `quiz item` has to think only about questions and answers, not about list indices.

- The ![quiz item, question: () answer: ()](../../../img/2-complexity/quiz-item-constructor.png) block is the **constructor**; it *constructs* one example of the data structure. By naming the pieces of the structure, the constructor makes it certain that every time you use it, you build the structure in the right order.

- The ![question from quiz item: ()](../../../img/2-complexity/question-selector.png) and ![answer from quiz item: ()](../../../img/2-complexity/answer-selector.png) blocks are the **selectors**; they each *select* one piece of the data structure.

The constructor and selector together implement the `quiz item` *abstract data type*.

- {ap-standard}`DAT-1.A.5`

  **Data abstraction** is the creation and use of abstract data types in a program.
::::

{anchor}`vocab-12`

:::{vocab}
[**Lab 2, Page 2**](2-data-structures-art/2-quizzes.md#vocab-4): **Table**

A **table** is a two-dimensional data structure with rows and columns. If you've used a *spreadsheet* program, what it displays is a table.

In Snap!, a table is implemented as a list of lists, in which each sublist is one row of the table.
:::

{anchor}`vocab-13`

:::{vocab}
[**Lab 2, Page 3**](2-data-structures-art/3-traversing-list.md#vocab-1): **Function Composition**

Using the result from `item` as the input to `address from contact` is called **composition** of functions.
:::

{anchor}`vocab-14`

:::{vocab}
[**Lab 2, Page 3**](2-data-structures-art/3-traversing-list.md#vocab-2): **Traversing a List**

{ap-standard}`AAP-2.O.2`

**Traversing** a list means looking at each item of the list. `For each` is iterative. That is, it's repetitive, like `for`, which can also traverse a list. But unlike `for`, `for each` traverses the list *without using index numbers*.
:::

## Lab 3: Making Decisions

{anchor}`vocab-15`

:::{vocab}
[**Lab 3, Page 1**](3-predicates/1-what-is-predicate.md#vocab-1): **Input Type**, **Output Type**, **Domain**, and **Range**

- The **input type** (often called **domain** by programmers) of a function is the type of data that it accepts as input.
- The **output type** (often called **range**) of a function is the type of data that it reports as output.
:::

{anchor}`vocab-16`

:::{vocab}
[**Lab 3, Page 1**](3-predicates/1-what-is-predicate.md#vocab-2): **Sequencing**, **Selection**, and **Iteration**

{ap-standard}`Selection: AAP-2.G.1; sequencing, selection, iteration: AAP-2.A.4`

**Selection** means deciding (selecting) which part of an algorithm to run based on whether a condition is true or false.

Every algorithm can be constructed using **sequencing** (following steps in order), **selection** (deciding), and **iteration** (repeating).
:::

{anchor}`vocab-17`

:::{vocab}
[**Lab 3, Page 3**](3-predicates/3-combining-conditionals.md#vocab-1): **Nested Conditional**

{ap-standard}`AAP-2.I.1`

A **nested conditional statement** is an `if` or `if else` statement inside another `if else` statement.
:::

{anchor}`vocab-18`

:::{vocab}
[**Lab 3, Page 5**](3-predicates/5-keeping-list-items.md#vocab-1): **String** and **Index**

- {ap-standard}`AAP-1.C.4`

  A **string** is an ordered sequence of characters.

- {ap-standard}`AAP-1.C.3 (strings)`

  [You've already learned](2-data-structures-art/2-quizzes.md) the word **index** for the position of an element in a list. The same word is used for the position of a character in a string (for example, a letter in a word). So the first input to `letter` is the index.
:::

## Lab 4: Making Computers Do Math

{anchor}`vocab-19`

::::{vocab}
[**Lab 4, Page 2**](4-making-computers-do-math/2-math-predicates.md#vocab-1): **Software Library**

:::{comment}
AAP-3.D.1
:::

A **software library** is a collection of procedures that can be used in programs.
::::

{anchor}`vocab-20`

::::::{vocab}
[**Lab 4, Page 2**](4-making-computers-do-math/2-math-predicates.md#vocab-2): **Application Program Interface (API)**

{ap-standard}`AAP-3.D.4, AAP-3.D.5`

An **application program interface (API)** documents what a programmer needs to know about using a library: it's a description of each procedure's purpose, inputs, and outputs (but not its algorithms).

:::::{endnote}
::::{dropdown} What is a Web API?
A common kind of API is a *web API* in which the library exists on someone else's computer. For example, the [Google Maps API](https://developers.google.com/maps/documentation/embed/start) describes how to embed a Google Map on your own website.

:::{todo}
I'm actually inclined to cut all the rest of this yellow box. --MF, 1/15/20
:::

A web API is just a call to a procedure on another machine. For example, these are three different notations for the same procedure call, which looks up the number of searches for "BJC" in the US:

- [https://trends.google.com/trends/explore?q=BJC&geo=US](https://trends.google.com/trends/explore?q=BJC&geo=US)
- `EXPLORE (q = BJC, geo = US)`
- ![explore, query: (BJC) geographical location: (US)](../../../img/6-computers/explore-api-example.png)

The only difference is that the URL shows where on the Internet to find the procedure.
::::
:::::
::::::

## Lab 5: Copyrights

{anchor}`vocab-21`

:::{vocab}
[**Lab 5, Page 2**](5-copyrights/2-fairuse.md#vocab-1): **Creative Commons**

{ap-standard}`IOC-1.F.5`

- **Creative Commons** is a specific family of copyright licenses that allow others to use, share, maybe sell, and maybe revise your work.
:::

{anchor}`vocab-22`

:::::{vocab}
[**Lab 5, Page 2**](5-copyrights/2-fairuse.md#vocab-2): **Free Software**, **Open Source**, and **Open Access**

{ap-standard}`IOC-1.F.5`

Ideas similar to Creative Commons are used for particular kinds of material:

- **Free software** means software that anyone can copy, use, modify, and redistribute, including commercially, provided that any modifications must be under the same license.

  ::::{endnote}
  ![Read More](../../../img/icons/read-more.png) Doesn't the “provided that” make it unfree?

  :::{dropdown} Doesn't the “provided that” make it unfree?
  The reason for that restriction is to prevent other people from turning a modified version of the software into non-free software with restrictive licensing. That's the only thing you're not allowed to do: make it unfree.
  :::
  ::::

- **Open source** software is a more general term that means that you make the program's source (human-readable) code available to anyone. You may still restrict how people can use the program.

  ::::{endnote}
  ![Read More](../../../img/icons/read-more.png) What's the point of making it available if people aren't allowed to use it?

  :::{dropdown} What's the point of making it available if people aren't allowed to use it?
  One reason is for security software, so that people can check that the software isn't leaking your password or other data, and will therefore trust you. (One reason many people don't trust computerized voting machines is that their manufacturers keep their code secret.) Another reason for open source is that you're hoping other people will contribute improvements to your proprietary software.
  :::
  ::::

- **Open access** scholarly research reports are available for free download, rather than requiring the permission of a journal publisher.
:::::
