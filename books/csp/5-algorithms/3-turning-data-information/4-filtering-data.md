# Analyzing Data

:::{learn}
**On this page**, you will ask and answer more demanding questions about your dataset and learn new tools.
:::

{ap-standard}`DAT-2.D.4`

You can ask questions about a specific subset of your data by *filtering* the data using `keep`. Filtering is a powerful technique for finding information and recognizing patterns in data. For example, filtering can help you answer questions like "What is the average city MPG *for just the Subarus* in this dataset?"

```{image} ../../../../img/5-algorithms/average-mpg-of-subarus-reporting.png
:alt: "average of (column (9) of table (keep items (field (14) of record 'empty list input slot' = Subaru) from (data of table (cars))) reporting 19.704..."
:class: indent
```

Column 14 is the "Make" of the vehicle, so we `keep` all the records from {var}`cars` for which the 14{sup}`th` field is "Subaru." Then, we take column 9 of those records (the "City MPG") and find their average.

::::{endnote}
Notice that there are many digits in the answer above. How many digits are given in the table for each car's MPG? An important rule in data science is not to claim more precision in a result than is warranted by the given data, so this answer should be rounded to 19.

You might find expressions with many nested function calls easier to build by using the `pipe` function. What would this look like using `pipe`?

:::{dropdown} What would this look like using `pipe`?
You can use the `pipe` function from the "Bar Charts" library to work through your data analysis one function at at time:

```{image} ../../../../img/5-algorithms/pipe-cars-reporting.png
:alt: "pipe (data of table (cars)) → (keep items (field (14) of record 'list input slot' = Subaru) from 'list input slot') (column (9) of table ()) (average of ()) reporting 19.49..."
:class: indent
```

The `pipe` function sends the `data from table (`{var}`cars``)` through `keep` to filter it for just the Subarus, through `column (9) of table` to get just the "City MPG" for those Subarus, and finally through `average` to get the average of those Subaru MPG values.

Recall that the empty input slots in each function are filled by the output of the previous function (or the starting dataset in the case of the first function): the empty slots in the `keep` function are both filled by `data from table (`{var}`cars``)`; the empty slot in `column (9) of table` is filled by the output of `keep`; and the empty slot in `average` is filled by the output of `column (9) of table`. It's like a pipe of made of pieces connected together; the data goes in one end and works through each function, computing a new value at each step.
:::
::::

:::::{for-you-to-do}
1. Open your U5L3-Data-Processing project if it isn't open already.

2. :::{sidenote}
   You learned about loading libraries and exporting/importing blocks on [Unit 2 Lab 4 Page 2: Making a Mathematical Library](../../2-complexity/4-making-computers-do-math/2-math-predicates.md).
   :::

   Add the tools you will need for this project:

   1. Load the "Bar Charts" library from the "Libraries..." option in the Snap! File menu (<img src="../../../../img/1-introduction/file_button.png" alt="File button" height="1.6em">).
   2. Import the `maximum of list`, `minimum of list`, `sum of list`, and `average of list` blocks from your U2L4-MathTools project.

3. {ap-standard}`DAT-2.D`

   ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner-mini.png) Determine one question you can answer by **looking at a single column of a *portion*** of your data set, and then build code to answer that question. You can nest your function or use `pipe`. (Or try both!)

   ::::{endnote}
   :::{dropdown} Click for example questions to ask about a portion of a single column.
   - What's the average MPG that *Volvos* in this database get in the city? (You'd need `average`.)
   - What's the year of the oldest *Honda* in this dataset? (You'd need `minimum`.)
   - How many *2009* cars in this dataset have manual transmission?

   Notice that the column you use to filter the data (such as year) doesn't have to be the column you are asking about (such as transmission).
   :::
   ::::
:::::

Sometimes, you want to keep a subset of your data (such as "Which cars were made in 2010?"), but other times, you just want one item that matches your requirement, often because what you really want to know is whether *any* items match, and as soon as you find one, the answer is "yes" (such as "Were any electric cars made in 2010?"). Snap! has a higher order function <img src="../../../../img/blocks/find-first.png" alt="find first item () in &#x27;list input slot&#x27;" class="nopadtb"> that works similarly to `keep`, but it reports only the first item that's found, so it can be faster.

::::{endnote}
`Find first` is equivalent to `item (1) of (keep)`. It is a higher order function like `keep`, `map`, and `combine` because it takes a function (a predicate) as input.

:::{todo}
Images need alt/title text. --MF, 6/27/19 and new column numbers -bh
:::

:::{dropdown} Click for an example of `keep` vs. `find first`.
![keep items (field (16) of record = 2010) from (data of table (cars)) reporting a table with 1789 rows of car records](../../../../img/5-algorithms/keep-cars-2010.png) ![find first item (field (16) of record = 2010) in (data of table (cars)) reporting a single record, a list of 18 items for a 2010 BMW X5 M SUV](../../../../img/5-algorithms/find-first-car-2010.png)
:::
::::

{ap-standard}`DAT-2.D.6`

You can access or change data to create new information by using:

- `Map` to transform every element of a data set (such as doubling every element in a list, or extracting the parent’s email from every student record)
- `Keep` or `find first` to filter a data set (such as keeping only the positive numbers from a list, or keeping only students who signed up for band from a database of all students)
- `Combine` to combine or compare data in some way (such as adding up a list of numbers, or finding the student who has the highest GPA)
- Visualization tools to present the data set in a chart, graph, or other visual representation (such as by using `bar chart`, which you will learn on the next page)

:::{for-you-to-do}
4. {ap-standard}`DAT-2.D`

   ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner-mini.png) Ask and answer a question that you can answer by looking at a single column of a portion of your data set and **examining just the first matching item**. Build code to answer your question.

5. ```{image} ../../../../img/icons/save-now.png
   :alt: "Save your work"
   :class: imageRight
   ```

   ![Write out your thoughts.](../../../../img/icons/write-out-thoughts-mini.png)Pick a computing innovation that uses a lot of data. Write about what kinds of data it uses, where those data come from, and how the application transforms the data to extract information.
:::
