# `Keep`ing Specific Data

:::{learn}
In this activity, you'll select only responses that meet specific criteria and count them.
:::

Snap! has two built-in blocks that may be useful to your data analysis:

- The <img src="../../../../img/blocks/length-list.png" alt="length of &#x27;list input slot&#x27;" class="nopadtb"> block takes a list as input and reports the length of that list.
- The ![keep items 'predicate input slot' from 'list input slot'](../../../../img/blocks/keep.png) block filters a list, reporting back only the items that met certain criteria.

::::{endnote}
The `keep` block is like the `find first` block you used in the [Emojify](../L6/03-emojify.md) project. The difference is that `keep` reports *all* matching results but `find first` only reports the *first* result found.

:::{todo}
We could add two images here showing each block reporting given the same inputs.
:::
::::

:::{for-you-to-do}
1. Open your "Data Dos" project if it isn't open already.
2. Test the `length` block by using it to count the number of responses to your survey.
:::

You can use `keep` to select specific responses. For example, you could keep just the "soccer" responses to question 1:

```{image} ../../../../sparks/img/U1/lab07/my-survey-sports-3-rows.png
:alt: "'my survey' watcher: a table with three rows and two columns. Row 1 column 1 has the text: 'Favorite sport?' and row 1 column 2 has the text: 'Years played?' Row 2 has the values 'soccer' and '4'. Row 3 has the values 'basketball' and '3'. Row 4 has the values 'soccer' and '5'."
:class: imageRight
```

```{image} ../../../../sparks/img/U1/lab07/keep-soccer-from-responses.png
:alt: "keep items (( ) = ('soccer')) from (responses to question (1) from survey (my survey)) reporting the list {'soccer', 'soccer'}"
:class: indent
```

Or as another example, you could keep just the responses to question 2 that were greater than 3:

```{image} ../../../../sparks/img/U1/lab07/keep-gt3-from-responses.png
:alt: "keep items (( ) > (3)) from (responses to question (2) from survey (my survey)) reporting the list {4, 5}"
:class: indent
```

:::{endnote}
As with `map`, the empty slot in the first input to the `keep` function (that is, in <img src="../../../../sparks/img/U1/lab07/equals-soccer.png" alt="( ) = (soccer)" class="nopadtb"> or <img src="../../../../sparks/img/U1/lab07/greater-than-3.png" alt="( ) &gt; (3)" class="nopadtb">) is where each item from the list (e.g., each response to a specific survey question) goes every time the input function (<img src="../../../../sparks/img/U1/lab07/equals-soccer.png" alt="( ) = (soccer)" class="nopadtb"> or <img src="../../../../sparks/img/U1/lab07/greater-than-3.png" alt="( ) &gt; (3)" class="nopadtb">) is applied.
:::

:::{for-you-to-do}
3. Try using `keep` to filter your data at least two times. Filter the data for two different questions using two different criteria.
:::

You can use `length` together with `keep` to learn specific things about your data. For example, if you wanted to know how many people that you surveyed named soccer as their favorite sport, you could do:

```{image} ../../../../sparks/img/U1/lab07/length-keep-soccer.png
:alt: "('length') of (keep items (( ) = ('soccer')) from (responses to question (1) from survey (my survey))) reporting '2'"
:class: indent
```

And if you wanted to know how many people said that they've played their favorite sport for more than 3 years, you could do:

```{image} ../../../../sparks/img/U1/lab07/length-keep-gt3.png
:alt: "('length') of (keep items (( ) > (3)) from (responses to question (2) from survey (my survey))) reporting '2'"
:class: indent
```

:::::{for-you-to-do}
4. Use `length` together with `keep` to discover one or more things about your data.

   ::::{endnote}
   There are additional functions hidden behind the `<`, `=`, and `>` functions. To access them, right click the block, select "relabel...", and choose the function you want. Click for a demonstration.

   :::{dropdown} Click for a demonstration.
   ```{image} ../../../../sparks/img/U1/lab07/relabel-demo.gif
   :alt: "animation showing the > block, its right-click menu open with 'relabel...' selected, then another menu open showing additional predicate blocks with ≥ selected, and finally just the ≥ block in place of the > block. The animation cycles through selecting a variety of different predicate blocks."
   :class: indent
   ```
   :::
   ::::

5. ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner.png) Describe what your code does.

   :::{endnote}
   For example: This code tells us that 2 survey respondents said "soccer" was their favorite sport on question 1.

   ```{image} ../../../../sparks/img/U1/lab07/length-keep-soccer.png
   :alt: "('length') of (keep items (( ) = ('soccer')) from (responses to question (1) from survey (my survey))) reporting '2'"
   :class: indent
   ```
   :::

6. ![Now Is a Good Time to Save](../../../../img/icons/save-now.png)
:::::

:::{learn}
In this activity, you used `length` together with `keep` to begin analyzing your data.
:::
