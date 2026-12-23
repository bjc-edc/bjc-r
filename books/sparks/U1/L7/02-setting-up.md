# Setting Up Your Survey

:::{learn}
In this activity, you will begin creating your survey in Snap! by adding your questions.
:::

::::{for-you-to-do}
:::{sidenote}
**What is "Dos"?**

The word "dos" means "two" in Spanish.
:::

1. Open this [Data Dos](snap:sparks/prog/U1/lab07/data-dos.xml) project, and save it to your account. It includes the following script at the top:

   ```{image} ../../../../sparks/img/U1/lab07/initialize-survey.png
   :alt: "if (survey (my survey) is not set up?) { set (my survey) to (make survey with questions ()) }"
   :class: indent
   ```
::::

{anchor}`vocab-1`

:::{vocab}
:size: big

\: **Variable** and **Table**

A **variable** is like a box that can store a value, such as a word, a number, or a list.

In Snap!, a **table** is a list of lists (a list with lists inside it).
:::

This script:

- Uses a variable called <img src="../../../../sparks/img/U1/lab07/my-survey.png" alt="my survey" class="nopadtb"> to store survey questions and responses
- Checks whether {var}`my survey` is already set up so it doesn't erase a survey you've already started
- Sets up a *table* with the questions as the first row if {var}`my survey` is *not* set up

::::{endnote}
:::{dropdown} How does ![survey () is not set up?](../../../../sparks/img/U1/lab07/is-survey-not-set-up.png) work?
```{image} ../../../../sparks/img/U1/lab07/is-survey-not-set-up-definition.png
:alt: "survey () is not set up? { report ((not (is (survey) a ('list')?)) or (is (survey) empty?)) }"
:class: indent
```

The `survey () is not set up?` block takes a list as input and reports true if *either* of the following are true:

- The value stored in {var}`my survey` is *not* a list
- The value stored in {var}`my survey` is an *empty* list
:::

:::{dropdown} How does ![make survey with questions ()](../../../../sparks/img/U1/lab07/make-survey.png) work?
```{image} ../../../../sparks/img/U1/lab07/make-survey-definition.png
:alt: "make survey with questions (questions) { report (list (questions)) }"
:class: indent
```

The `make survey with questions` block takes a set of questions as input and reports a list containing one item: the list of questions. So, it sets up a table for the survey data as a list with one row containing the list of questions.

Like the <img src="../../../../img/blocks/join.png" alt="join () ()" class="nopadtb"> and <img src="../../../../img/blocks/list-full-size.png" alt="list ()" class="nopadtb"> blocks, you can add an input slot to <img src="../../../../sparks/img/U1/lab07/make-survey.png" alt="make survey with questions ()" class="nopadtb"> by clicking the right-facing triangle at the end (▸).
:::
::::

:::::{for-you-to-do}
2. Add your survey questions to the `make survey with questions` block, and run the script to set up your survey.

   ::::{endnote}
   If you want to reset your survey at any point, use the ![reset survey 'list input slot'](../../../../sparks/img/U1/lab07/reset-survey.png). How does `reset survey` work?

   :::{dropdown} How does `reset survey` work?
   ```{image} ../../../../sparks/img/U1/lab07/reset-survey-definition.png
   :alt: "reset survey (survey) { if (ask ('Are you sure?') = 'yes'){ delete ('all') of (survey) } else { say ('Survey not changed.') for (2) secs } }"
   :class: indent
   ```

   The `reset survey` block takes a survey as input. If the response to "Are you sure" is "yes," then everything in the survey is deleted. Otherwise (that is, if there is any other response to the question), the sprite says "Survey not changed."

   You'll need to drag the <img src="../../../../sparks/img/U1/lab07/my-survey.png" alt="my survey" class="nopadtb"> variable out of the palette on the left and into the empty input slot.
   :::
   ::::

3. ![Now Is a Good Time to Save](../../../../img/icons/save-now.png)
:::::

{anchor}`vocab-2`

:::{vocab}
\: **Watcher**

A **watcher** is a window that lets you see what value is stored in a variable.
:::

On the Snap! stage, you will see your questions appear as the first row of a table in a *watcher* for the `my survey` variable. As you add responses to your survey, they will appear as additional rows in the table.

```{image} ../../../../sparks/img/U1/lab07/my-survey-watcher-questions-only.png
:alt: "'my survey' watcher: a table with one row and two columns. Row 1 column 1 has the text: 'How many years have you been playing music?' and row 1 column 2 has the text: 'How many hours do you listen to music each day?'"
:class: indent
```

:::{endnote}
You can expand the "watcher" by clicking and dragging its lower right corner.

```{image} ../../../../sparks/img/U1/lab07/watcher-corner-expand.png
:alt: "my survey watcher with mouse pointer over expansion drag area in lower right corner"
:class: indent
```

You can expand a column by clicking and dragging column headers at the top (the letter will turn into a number that you can drag it to the right).

```{image} ../../../../sparks/img/U1/lab07/watcher-column-expand.png
:alt: "my survey watcher with mouse pointer exactly between two column headers 'A' and 'B' indicating column expansion drag area"
:class: indent
```
:::

:::{learn}
In this activity, you set up a survey to use for data collection.
:::
