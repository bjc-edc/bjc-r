# Visualizing Data

:::{todo}
When we revisit, I suggest renaming `sort data` to `sort counted data` (for example) as that's the only input it seems to accept. Also, we should update our block names to newer format (so the resulting expressions are sentence readable) and without all the colons. --MF, 12/10/21
:::

:::{todo}
I changed every "we" on this page to "you." This is probably an issue on all the other pages, too, but this is where it really hit me hard, in "We don't need to type..." after 1.3.2.2. --bh
:::

:::{todo}
Consider splitting into two pages. --MF 7/22/24
:::

:::{learn}
In this activity, you'll input your cleaned research data in Snap! and create a visualization of the results.
:::

So far, you've defined your research question, collected data, and cleaned up the data. Before you can analyze your data, you'll need to import the data into Snap!.

```{image} ../../../../sparks/img/U1/lab03/research-process.png
:alt: "Define the question → Collect the data → Clean the data → Analyze the data → Visualize and share findings"
:class: indent
```

:::{todo}
Maybe change the background color of the first three boxes of that flowchart to indicate where we're up to? -bh 2/6/22
:::

## Digitizing Your Data

:::{for-you-to-do}
1. Open this [Visualizing Data](snap:sparks/prog/U1/lab03/visualizing-data.xml) project, and save it to your account. (You'll need to log in if you aren't logged in already.)
:::

The `split lines` block

```{image} ../../../../sparks/img/U1/lab03/split-lines.png
:alt: "split lines ()"
:class: indent
```

:::{sidenote}
Your inputs to `split lines` will be different based on the data your collect.
:::

turns multiple lines of text into a list. You could just type directly into a list block, but this makes typing lots of data easier. For example, here's how you could type in a bunch of ice cream flavor choices:

```{image} ../../../../sparks/img/U1/lab03/split-lines-ice-cream-reporting.png
:alt: "split lines (Mint Chip Vanilla Orange Mint Chip Vanilla Vanilla Vanilla Mint Chip) reporting a list containing {Mint Chip, Vanilla, Orange, Mint Chip, Vanilla, Vanilla, Vanilla, Mint Chip}"
:class: indent
```

:::{for-you-to-do}
2. Type your cleaned responses to your research question into the block, making sure to hit the ENTER key after each response but the last.
:::

You don't need to type names of the classmates in the list, since their name doesn't matter for this analysis, just their response. (Why did you collect the names in the first place? You wanted to make sure that each classmate only responded once.)

:::{todo}
Nowhere on the previous page does it say to collect students' names along with their answers. -bh 2/6/22; followup from PG Yes, and why not make this a discussion question rather than an instruction followed by a question that you then answer? Like: Why don't you need to type the names of the classmates, too? And why would you collect those names if you're not using them here? --pg
:::

:::{for-you-to-do}
3. Once you've typed all the responses, click the block. You should see the list of responses, numbered in the order entered, plus the total number of responses (the "length" of the list) as in the picture above.

4. ```{image} ../../../../img/icons/talk-with-your-partner.png
   :alt: "Talk with Your Partner"
   :class: imageRight
   ```

   Does the length match the number of students you surveyed? Does everything else look okay?
:::

## Analyzing Your Data

The ![count data 'list input slot'](../../../../sparks/img/U1/lab03/count-data.png) block counts the number of times each category shows up in the survey results. There input slot is not a blank you can type into, but contains an striped icon

:::{todo}
put image here
:::

that indicates that it takes a list as input.

:::{todo}
I've removed "the first block you'll use" and "the next block" etc. Briefer, less directive, and obvious anyway.
:::

::::{for-you-to-do}
5. :::{sidenote}
   Your inputs and results will be different.
   :::

   Drag the list you just created into the list input slot to get something like this:

   ```{image} ../../../../sparks/img/U1/lab03/count-data-split-lines.png
   :alt: "count data (split lines (Mint Chip Vanilla Orange Mint Chip Vanilla Vanilla Vanilla Mint Chip))"
   :class: indent
   ```

6. Now click on the block to see the analysis! You should see a list of category counts showing each category and a quantity next to each category.

   ```{image} ../../../../sparks/img/U1/lab03/count-data-split-lines-reporting.png
   :alt: "count data (split lines (Mint Chip Vanilla Orange Mint Chip Vanilla Vanilla Vanilla Mint Chip)) reporting a table with three rows and two columns. Row one contains: Mint Chip; 3. Row two contains: Vanilla: 4. Row three contains: Orange; 1."
   :class: indent
   ```
::::

## Visualizing Your Results

There are multiple ways you could visualize this data, like a bar chart, column chart, or row chart.

:::{todo}
This just invites the teacher to give a lesson on vocabulary. I'd just write "There are many ways to display data. Today you'll make..." An advantage of the pictograph is the learning how to use the pictures, but a disadvantage is that it is back to the very first elementary school forms they've seen. Yes, they're now learning to do it with a computer, but.... --PG
:::

Today you'll make a pictograph, a very eye-catching way to present this sort of data.

:::{todo}
"bar chart, column chart, or row chart." Are "column chart" and "row chart" technical terms that mean something other than their obvious meanings? Because a bar chart can have vertical or horizontal bars, and so can a pictogram. So I don't see the quoted three choices as mutually exclusive. I would be inclined just to leave that out: "There are various ways you could visualize this data. Today you'll make..." especially because I also don't like that "like" where it should say "such as." --bh 2/6/22; As I say, just vocabulary and, right, these are not technical terms!! School is already too full of school-only vocabulary. --PG
:::

A [pictograph](https://www.khanacademy.org/math/statistics-probability/analyzing-categorical-data/one-categorical-variable/a/picture-graphs-review) is a type of chart that displays quantities for different categories. Here's an example that shows the favorite ice cream flavors from the example data above:

:::{comment}
The emoji between 'soup' and 'plate with fork and knife' does not show up for me. --MF, 8/12/21
:::

```{image} ../../../../sparks/img/U1/lab03/pictograph.png
:alt: "pictograph with ice cream cones; the vertical axis is labeled 'Number of students' and the categories along on the horizontal axis are 'MintChip' showing three ice cream cones, 'Vanilla' showing four ice cream cones, and 'Orange' showing one ice cream cone"
:class: indent noshadow
:height: 200px
```

The `draw pictograph` block is responsible for that output:

```{image} ../../../../sparks/img/U1/lab03/draw-pictograph.png
:alt: "draw pictograph with emoji: () title: () counts: ()"
:class: indent
```

- The first input is an emoji that will be the picture in the pictograph. You can select an emoji from the dropdown, or find emoji using a website like [https://emojifinder.com/](https://emojifinder.com/) or [https://emojipedia.org/](https://emojipedia.org/) and paste it in.

  :::{todo}
  Do they know the word "dropdown"? --bh 2/6/22
  :::

- The second input is a title that describes the graph, like "Number of students".

- The third input to the pictograph block is the data you just computed (the list of category counts), so you can drag the entire `count data` expression into that slot.

The script should look something like this:

```{image} ../../../../sparks/img/U1/lab03/draw-pictograph-with-inputs.png
:alt: "draw pictograph with emoji: ('ice cream cone emoji') title: (Number of students) counts: (count data (split lines (Mint Chip Vanilla Orange Mint Chip Vanilla Vanilla Vanilla Mint Chip)))"
:class: indent
```

:::{for-you-to-do}
7. Click on the block to see your pictograph. It should show up on the stage instead of in a bubble, since this is a command block. A command block changes something about the environment, like drawing on the stage, but doesn't directly report a value.
8. ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner.png) How does it look? Is your data as clean as you hoped? You can still clean up data now, if the graph has made some messy data more obvious than before.
:::

:::{if-time}
:open:

9. If you want to customize your graph, you can use the `sort data` block to order the data so that the categories are ordered by largest to smallest values, smallest to largest values, or alphabetically.

   ```{image} ../../../../sparks/img/U1/lab03/sort-data.png
   :alt: "sort data: 'list input slot' by: ('largest to smallest')"
   :class: indent
   ```

   Just drag the count data block out of its slot, drag it into sort data, then drag them both into the original slot in draw pictograph. Choose whatever ordering works best for your graph. The whole command block would look something like:

   ```{image} ../../../../sparks/img/U1/lab03/draw-pictograph-sort-data.png
   :alt: "draw pictograph with emoji: ('ice cream cone emoji') title: (Number of students) counts: (sort data (count data (split lines (Mint Chip Vanilla Orange Mint Chip Vanilla Vanilla Vanilla Mint Chip)))"
   :class: indent
   ```
:::

:::{for-you-to-do}
10. ![Save your work](../../../../img/icons/save-now.png)
11. Now show off your work and check out your classmate's pictographs!
:::

:::{learn}
In this activity, you imported your data into Snap!, set up a table to count it, and created a pictograph to visualize the results.
:::
