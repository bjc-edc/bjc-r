# Planning a Quiz App

:::{learn}
**On this page,** you will begin to develop a quiz app by creating an *abstract data type* to pair the questions with their answers.
:::

:::{for-you-to-do}
1. ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner.png)Decide what type of quiz you would like to build, and write three to five questions and their correct answers.
2. ![Take turns speaking](../../../../img/icons/take-turns-speaking-mini.gif)Read the following section. (Don't build these in Snap!. You'll build your own quiz later on the page.)
:::

{anchor}`vocab-1`

:::{vocab}
\: **Sublist**

A **sublist** is a list used as an item of another list.

(The word sublist is also used to refer to some subset of a list.)
:::

You'll use a list to store your quiz items in a global variable and use a *sublist* for each question/answer pair. Then you can choose just one pair at a time to work with.

```{image} ../../../../img/2-complexity/quiz-questions-list-of-lists.png
:alt: "set (computer science quiz) to (list (list (What is the computer science term for looping or repetition?) (iteration)) (list (What is the name for the abstraction in a program that can hold a value?) (variable)) (list (What kind of variable is available only in the part of the program where it is defined?) (local variable)))"
:class: indent
```

```{image} ../../../../img/2-complexity/item-of-item-of-script.png
:alt: "ask (item(1) of (item (3) of (computer science quiz))) and wait if (item (2) of (item (3) of (computer science quiz)) = answer) { say (That's correct!) for (2) secs }"
:class: indent
```

{ap-standard}`AAP.1.D.2, AAP.1.D.3, AAP.1.D.4`

But code like ![item (1) of (item (3) of (computer science quiz))](../../../../img/2-complexity/item-1-of-item-3-of.png) is hard to read and understand. A better way is to *use abstraction* to organize the quiz items. The abstraction just hides the `list` and `item of` blocks, so it isn't complicated to build, but it can make your code much easier to write, read, and debug.

```{image} ../../../../img/2-complexity/quiz-questions-list-of-adts.png
:alt: "set (computer science quiz) to (list (question: (What is the computer science term for looping or repetition?) answer: (iteration)) (question: (What is the name for the abstraction in a program that can hold a value?) answer: (variable)) (question: (What kind of variable is available only in the part of the program where it is defined?) answer: (local variable)))"
:class: indent
```

```{image} ../../../../img/2-complexity/abstracted-quiz-script.png
:alt: "ask (question of quiz item (item (3) of (computer science quiz))) and wait if (answer = answer from quiz item (item (3) of (computer science quiz))) { say (That's correct!) for (2) secs }"
:class: indent
```

{anchor}`vocab-2`

::::{vocab}
:size: full

\: **Data Type**

- A **data type** is what kind of data something is (number, text string, list, etc.). For example, *number* is the data type for the first input to ![item (1) of ()](../../../../img/blocks/item.png) and *list* is the the data type for its second input.

- {ap-standard}`AAP-1.A.3 second sentence`

  Each programming language provides some **primitive data types** (data types that are built-in). For example, Snap! provides numbers, text (words and sentences), Booleans (true or false), lists, and some you haven't yet used as data (such as sprites and costumes). This menu shows all of Snap!'s primitive types.

  :::{dropdown} This menu shows all of Snap!'s primitive types.
  ```{image} ../../../../img/2-complexity/isa-menu.png
  :alt: "primitive types: number, text, Boolean, list, sprite, command, reporter, predicate"
  :class: indent
  ```
  :::
::::

{anchor}`vocab-3`

::::{vocab}
:size: full

\: **Abstract Data Type (ADT)** and **Data Abstraction**

- {ap-standard}`AAP.1.D.1`

  :::{sidenote}
  :size: big

  The word "abstract" is often used casually to mean something *harder* to understand or more complex, but in computer science, its meaning is almost the opposite. ADTs are things that you, the programmer, create to make your program *easier* for you and others to read, debug, and improve.
  :::

  An **abstract data type (ADT)** is a custom data type that's meaningful to your program. It's not built into the language; you develop it as you code. This is an abstraction because it hides the details inside the constructor and selectors so that the programmer who uses a `quiz item` has to think only about questions and answers, not about list indices.

- The ![quiz item, question: () answer: ()](../../../../img/2-complexity/quiz-item-constructor.png) block is the **constructor**; it *constructs* one example of the data structure. By naming the pieces of the structure, the constructor makes it certain that every time you use it, you build the structure in the right order.

- The ![question from quiz item: ()](../../../../img/2-complexity/question-selector.png) and ![answer from quiz item: ()](../../../../img/2-complexity/answer-selector.png) blocks are the **selectors**; they each *select* one piece of the data structure.

The constructor and selector together implement the `quiz item` *abstract data type*.

- {ap-standard}`DAT-1.A.5`

  **Data abstraction** is the creation and use of abstract data types in a program.
::::

::::{at-work}
:size: full

:::{div}
:class: imageRight

```{image} ../../../../img/atwork/Reshma Saujani.jpeg
:alt: "photo of Reshma Saujani"
:class: noshadow
:height: 200px
```
:::

Reshma Saujani (born 1975) founded the nonprofit organization Girls Who Code in response to the historical decline in the number of women employed in computer science fields. According to their website, in 1995, 37% of computer scientists were women. As of 2023, it’s only 24%. Reshma and Girls Who Code aim to fix this imbalance by running clubs that teach girls CS. In addition to being an activist, Reshma was the first Indian American woman to run for Congress and has served as New York City’s Deputy Public Advocate, where she created innovative partnerships to support DREAMers and promote campaign finance reform, among other initiatives.

[Video: Teach girls bravery, not perfection](https://www.ted.com/talks/reshma_saujani_teach_girls_bravery_not_perfection?language=en)
::::

::::::{for-you-to-do}
3. :::{div}
   :class: newProject

   <span class="text">"U2L2-Quiz"</span>![Start a New Project called U2L2-Quiz](../../../../img/icons/new-project-called.png){anchor}`input-type`
   :::

4. {ap-standard}`AAP-1.D`

   Build the custom `quiz item` abstract data type (both the constructor and the two selectors).

   ::::{div}
   :class: narrower

   **Specifying an Input Type**

   Your selectors expect a quiz item, i.e., a list, as input. You can make your blocks *show* what type of data they expect. It's not necessary in Snap! but, like assigning a color to a block, it can be a helpful reminder of what the block does and what type of input it expects. You've already seen input slots of several shapes, indicating different expected data types.

   In the Block Editor while creating a selector, click on a plus sign to enter an input name. Then...

   :::{div}
   :class: list-lower-alpha

   1. Click on the arrow to the right of the input name:

      ```{image} ../../../../img/2-complexity/create-input-name-right_arrow.png
      :alt: "create input name right arrow"
      :class: indent
      :height: 125px
      ```

   2. Choose the data type you want for that input. (For this project, you'll use the "text" and "list" input types.)

   3. Click "OK."
   :::
   ::::

5. Create a global variable to store your quiz items and initialize it as a list of items, using your constructor where appropriate.

   :::::{div}
   :class: narrower

   Snap! has two different views for lists within lists. You can switch which view you see by right-clicking (or control-clicking) on the {var}`quiz` watcher (or whatever you called the variable) on the stage.

   :::{endnote}
   If you don't see the watcher on the stage, make sure the checkbox beside the {var}`quiz` variable in the Variables palette is checked. ![quiz watcher checked](../../../../img/2-complexity/quiz-watcher.png)
   :::

   - **Table View** for {var}`computer science quiz` Watcher (your quiz will be different):

     ```{image} ../../../../img/2-complexity/csquiz-big.png
     :alt: "cs quiz watcher with first column expanded"
     :class: indent
     ```

     ::::{endnote}
     :::{dropdown} My watcher is too narrow.
     At first the watcher will look like this:

     ```{image} ../../../../img/2-complexity/csquiz-small.png
     :alt: "cs quiz watcher at initial size"
     :class: indent
     ```

     Drag out the resize handle at the lower right to get this:

     ```{image} ../../../../img/2-complexity/csquiz-med.png
     :alt: "cs quiz watcher resized"
     :class: indent
     ```

     Then hover your mouse over the letter A near the top. It will turn into a digit 1. Grab it and drag it to the right:

     ```{image} ../../../../img/2-complexity/csquiz-big.png
     :alt: "cs quiz watcher with first column expanded"
     :class: indent
     ```
     :::
     ::::

   - **List View** for {var}`computer science quiz` Watcher:

     ```{image} ../../../../img/2-complexity/csquiz-list.png
     :alt: "cs quiz watcher, list view"
     :class: indent
     ```
   :::::

   {anchor}`vocab-4`

   :::{vocab}
   :size: full

   \: **Table**

   A **table** is a two-dimensional data structure with rows and columns. If you've used a *spreadsheet* program, what it displays is a table.

   In Snap!, a table is implemented as a list of lists, in which each sublist is one row of the table.
   :::

6. ```{image} ../../../../img/icons/save-now.png
   :alt: "Save your work"
   :class: imageRight
   ```

   Test both the selectors for different items in your list of quiz items, and debug any problems.

7. {anchor}`self-check-1`

   ::::{self-check}
   Imagine you make a variable {var}`capitals` and use `set` to give this list of lists a name:

   ```{image} ../../../../img/3-lists/check1capitals.png
   :alt: "set (capitals) to {{Augusta, Maine}, {Boise, Idaho}, {Columbia, South Carolina}, {Des Moines, Iowa}}"
   :class: indent
   ```

   Which of the following statements are **true**?

   Choose **all** that apply.

   :::{choice} ![item (1) of (capitals)](../../../../img/3-lists/check1capitalsc1.png) reports a **list** with two items: "Augusta" and "Maine".
   :correct:

   Correct.
   :::

   :::{choice} ![item (1) of (item (1) of (capitals))](../../../../img/3-lists/check1capitalsc2.png) reports the word "Augusta".
   :correct:

   Correct.
   :::

   :::{choice} ![item (last) of (item (2) of (capitals))](../../../../img/3-lists/check1capitalsc3.png) reports the word "Iowa".
   No. What is item 2 of "capitals"?
   :::

   :::{choice} ![(length) of (capitals)](../../../../img/3-lists/check1capitalsc4.png) reports the number 8.
   No. Each of the small lists is a single item in the list "capitals" .
   :::

   :::{choice} ![all but first of (item (last) of (capitals))](../../../../img/3-lists/check1capitalsc5.png) reports a **list** with one item: "Iowa".
   :correct:

   Correct.
   :::

   :::{choice} ![item (3) of (capitals)](../../../../img/3-lists/check1capitalsc6.png) reports the string "Boise".
   The items of {var}`capitals` are lists.
   :::

   :::{choice} ![item (last) of (all but first of (capitals))](../../../../img/3-lists/check1capitalsc7.png) reports the string "Iowa".
   The items of `all but first of (capitals)` are lists.
   :::

   :::{choice} ![(length) of (item (1) of (capitals))](../../../../img/3-lists/check1capitalsc8.png) reports the number 2.
   :correct:

   Correct.
   :::
   ::::
::::::
