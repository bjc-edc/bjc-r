# Accessing Your Data

:::{learn}
In this activity, you'll build blocks to help you access specific data from your table.
:::

As you process the data in your {var}`my survey` table, it will be helpful to be able to separate the questions from the responses.

```{image} ../../../../sparks/img/U1/lab07/my-survey-sports-3-rows-augmented.png
:alt: "a table with four rows and two columns. Row 1 has the values: 'Favorite sport?' and 'Years played?'. Row 1 is circled and labeled 'Questions only,' and the remaining three rows are circled together and labeled 'Responses only.' Row 2 has the values: 'soccer' and '4'. Row 3 has the values 'basketball' and '3'. Row 4 values: 'soccer' and '5'."
:class: indent
```

You already have a <img src="../../../../sparks/img/U1/lab07/questions-only.png" alt="questions only from survey &#x27;list input slot&#x27;" class="nopadtb"> block that takes a survey as input and reports the *first row* (the questions). Click for an example.

:::{dropdown} Click for an example.
```{image} ../../../../sparks/img/U1/lab07/questions-only-reporting.png
:alt: "questions only from survey (my survey) reporting the list {How many years have you been playing music?, How many hours do you listen to music each day?}"
:class: indent
```
:::

The code inside `questions only` uses `item of`, which reports *one item* in a list. Click to see the code inside.

:::{dropdown} Click to see the code inside.
```{image} ../../../../sparks/img/U1/lab07/questions-only-definition.png
:alt: "questions only from survey (survey data) { report (item (1) from (survey data)) }"
:class: indent
```
:::

The <img src="../../../../sparks/img/U1/lab07/responses-only.png" alt="responses only from survey &#x27;list input slot&#x27;" class="nopadtb"> block should report *everything but the first row* (the responses). Click for an example.

:::{dropdown} Click for an example.
```{image} ../../../../sparks/img/U1/lab07/responses-only-reporting.png
:alt: "responses only from survey (my survey) reporting a table with three rows and two columns. Row 1 has the values: 'soccer' and '4'. Row 2 has the values 'basketball' and '3'. Row 3 values: 'soccer' and '5'."
:class: indent
```
:::

To make it work, you can use <img src="../../../../img/blocks/all-but-first.png" alt="all but first of &#x27;list input slot&#x27;" class="nopadtb">, which takes a list as input and reports *everything except the first item*. Click for an example.

:::{dropdown} Click for an example.
```{image} ../../../../sparks/img/U1/lab07/all-but-first-example.png
:alt: "all but first of (list (apple) (banana) (carrot) (daikon)) reporting the list {banana, carrot, daikon}"
:class: indent
```
:::

In Snap!, a table is a list of lists. So for a table, `all but first` will report everything except the first row.

:::{endnote}
Reminder: To get another ![my survey](../../../../sparks/img/U1/lab07/my-survey.png) variable, you can either drag one out of the palette on the left or right-click (or control-click on a Mac) one that you already have and choose "duplicate."
:::

:::::{for-you-to-do}
1. If your project isn't open already, log in to Snap!, and open your "Data Dos" project.

   ::::{sidenote}
   :size: big

   :::{dropdown} Click for a hint.
   The responses are *all but the first* row of the table.
   :::
   ::::

2. Complete the block definition for the <img src="../../../../sparks/img/U1/lab07/responses-only.png" alt="responses only from survey &#x27;list input slot&#x27;" class="nopadtb"> block so that it takes a survey as input and reports the survey responses.

3. Test the `responses only` block with your survey data, and make sure it works as intended.
:::::

You'll also need a way to access a single *column* of data. In Snap!, table data are stored as a list of lists. So, a column is a list of the items at a specific position in every row.

::::::{for-you-to-do}
```{image} ../../../../sparks/img/U1/lab07/my-survey-sports-3-rows.png
:alt: "'my survey' watcher: a table with three rows and two columns. Row 1 column 1 has the text: 'Favorite sport?' and row 1 column 2 has the text: 'Years played?' Row 2 as the values 'soccer' and '4'. Row 3 as the values 'basketball' and '3'. Row 4 as the values 'soccer' and '5'."
:class: imageRight
```

4. Complete the block definition for ![responses to question () from survey data 'list input slot'](../../../../sparks/img/U1/lab07/responses-to-question.png). It takes a {var}`question number` (the position number of one question) and a {var}`survey` as input, and it should report all the responses to that question (but not the question itself).

   ```{image} ../../../../sparks/img/U1/lab07/responses-to-question-reporting.png
   :alt: "responses to question (2) from survey (my survey) reporting the list {4, 3, 5}"
   :class: indent
   ```

   :::::{endnote}
   ::::{dropdown} Click for hints about creating the `responses to question` block.
   ```{image} ../../../../img/icons/talk-with-your-partner.png
   :alt: "Talk with Your Partner"
   :class: imageRight
   ```

   - What function allows you to performs an action to each item in a list?
   - What function will allow you to process all the responses but not the questions? Where does that function need to be used?
   - What function needs to be applied to each item in the list of responses?

   :::{dropdown} Need another hint?
   Review how the `map` block works. You used it on the [previous page](03-collecting-data.md).
   :::
   ::::
   :::::

5. Test the `responses to question` block with your survey data, and make sure it works as intended.

6. ![Now Is a Good Time to Save](../../../../img/icons/save-now.png)
::::::

:::{learn}
In this activity, you created a block to access all but the first row of your survey data (just the responses) and a block to access a single column from your survey data (all the responses to a specific question).
:::
