# Selection Sort

:::{todo}
PG: Scrap. Scrap all. Two reasons. (1) While sorting algorithms is an important and traditional CS topic, it's not obvious to me why they have any important role in an attract-them-in course. These are TiF for interested kids. (2) If our reason for this unit is to teach recursion, sorting is a distraction, and harder than we need to be. If anything at all, it's a culmination, not a start. I'd be happier showing kids how to march down a list and act on it. With HoFs or recursion. Power and utility. That's currently in Lab 4. Maybe earlier even than this unit?

BH: Maybe insertion sort? It's more useful.

MF: I said keep, but I find these pages to be almost to much, and I want to review them.
:::

One of the most commonly used sorts is called a **selection sort**. Here's how it works:

- :::{sidenote}
  The earliest item might be the first name in alphabetical order, or the smallest number in a list.
  :::

  **Step 1.** In an unsorted list, find a way to select the item that should come earliest in the sort.

- **Step 2.** Pull the selected item out of the list and place it in the first position.

- **Step 3.** With the remaining items, use a selection sort to put them in order. If there are no remaining items, you're done.

:::{for-you-to-do}
1. Explore the selection sort before writing any code. With your class, stand up and form a line. Then, follow the selection sort process to put everyone in sorted, alphabetical order by first name.
2. How is a selection sort an example of recursion? What is the base case?
:::

:::{todo}
AC suggestion: give opportunity to write sort NOW instead of waiting until after the helper functions are developed. Leaving as is for now.
:::

To write a `selection sort` block in Snap!, you'll need code for a base case, and code that follows the steps of the selection sort.

::::{for-you-to-do}
3. Write the `earliest in` block. For names, this returns the first name alphabetically in a list:

   ```{image} ../../../../img/8-recursive-reporters/unsortednames.png
   :alt: "{Emma, Olivia, Sophia, Isabella, Ava, Mia, Emily, Abigail}"
   :class: indent
   ```

   ```{image} ../../../../img/8-recursive-reporters/earliestin.png
   :alt: "earliest in(list{Emma, Olivia, Sophia, Isabella, Ava, Mia, Emily, Abigail}) reporting Abigail"
   :class: indent
   ```

   :::{todo}
   ST-4/12/18 Tim Matthies [Piazza request](https://piazza.com/class/h8yx482idav52y?cid=2053) for visuals here in #4 and #5.
   :::

4. Write code that finds the *index* of the earliest item. This value is 8 for the list of names above. (You may not need this step, depending on your algorithm. See if you can do the next step without it.)

5. :::{comment}
   Need to correct link after new U5 labs are finished. --MF, 3/29/19
   :::

   :::{sidenote}
   You may find some of your work in [Unit 5 Lab 1 Page 2: Analyzing and Improving Searches](../../5-algorithms/1-searching-lists/old/2-improving-search.md) helpful.
   :::

   Write code that creates a new list with the earliest item deleted. There is more than one way to do this!

6. Build the recursive reporter `selection sort`.

   ```{image} ../../../../img/8-recursive-reporters/selectionresult.png
   :alt: "selection sort(list{Emma, Olivia, Sophia, Isabella, Ava, Mia, Emily, Abigail}) reporting {Abigail, Ava, Emily, Emma, Isabella, Mia, Olivia, Sophia}"
   :class: indent
   ```

7. How many times does `selection sort` call itself?

:::{div}
:class: saveAs

<span class="text">"U8L2-SelSort"</span>![save your work as U7L2-SelSort](../../../../img/icons/save-this-as.png)
:::
::::

:::{take-note}
Like recursive commands, recursive reporters can feel like magic, because part of the code tells the recursive reporter to call itself. Recursive reporters work because each time, the new call gives a *smaller* input to the same reporter, eventually reaching a base case. After the base case is reached, the final result is built up piece by piece as each call reports a value to its caller.
:::

::::{take-it-further}
:::{div}
:class: list-upper-alpha

1. This [2014 Popularity of Baby Names data file](../../../../cur/programming/3-lists/old/5-big-data/yob2014.txt) contains a large list of baby names from 2014. Import the data, then build an algorithm that returns an alphabetical list of all names starting with a given letter:

   ```{image} ../../../../img/8-recursive-reporters/biglistnames.png
   :alt: "names starting with(Z) reporting {....,Zacary, Zaccal, Zaccahaeus, Zaccheus, Zach, ...}"
   :class: indent
   ```
:::

:::{todo}
ST-4/13/18: Tim Matthies at [Piazza](https://piazza.com/class/h8yx482idav52y?cid=2062) noticed that we need to give directions for how to import this data. It turns out that capturing the data from the link given, importing and cleaning it is completely non-trivial and I don't think we have done this before in the curriculum. I recommend we make the following (huge) [starter file](snap:prog/8-recursive-reporters/U8L2p2BabyNamesList.xml) available where the names are isolated and listed in popularity order, devoid of gender and number fields.
:::
::::
