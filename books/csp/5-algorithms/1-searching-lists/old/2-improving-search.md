# Analyzing and Improving Searches

:::{todo}
- **EK 4.1.2A** Languages for algorithms include natural language, pseudocode, and visual and textual programming languages.
- **EK 4.1.2B** Natural language and pseudocode describe algorithms so that humans can understand them.
- **EK 4.2.4E** Sometimes, more efficient algorithms are more complex.
- **EK 4.2.4H** Linear search can be used when searching for an item in any list; binary search can be used only when the list is sorted.
:::

:::{todo}
Brian wants to rename this page "Searching a List." --MF, 2/19/18
:::

:::{learn}
**On this page**, you will see how the characteristics of a list can affect the algorithm for searching in it.
:::

:::{todo}
Do we need this commented out text? --MF, 6/17/20
:::

## Searching in Unsorted Data

When searching for an item in *unsorted* data, you have to check every item until you find the value you are looking for.

```{image} ../../../../../img/5-algorithms/unsorted-list.png
:alt: "unsorted list {20, 12, 3, 100, 50, 12}"
:class: imageRight
```

:::{for-you-to-do}
1. Build a `position of number in unsorted list` block that reports the earliest location of a number in an unsorted list or reports "Not In List" (or NIL, if you like) if the number is not in the list.

   ```{image} ../../../../../img/5-algorithms/position-of-number-12-in-unsorted-list-reporting-2.png
   :alt: "position of number (12) in unsorted list(list{20,12,3,100,50,12}) reporting 2"
   :class: indent
   ```
:::

:::{endnote}
Searching unsorted data can become slow if we're dealing with a lot of data, but it is quick when working with short lists.
:::

## Searching in Sorted Data

If you are searching for a number in a *sorted* list, you have more information. Suppose you have a sorted list and you want to locate the position of a number.

:::{todo}
Double-check this refernce with BH after U8 settles down. --MF, 6/17/20
:::

:::{endnote}
Typically, sorted lists are from lowest to highest. You'll create a block that sorts a list of numbers in Unit 8, [Sorting a List](https://bjc.edc.org/bjc-r/cur/programming/8-recursive-reporters/optional-project-sorting/1-sorting-a-list.html?topic=nyc_bjc%2F7-recursive-reporters.topic&course=bjc4nyc.html&novideo&noassignment).
:::

::::{dialogue}
<strong>Morgan:</strong> If the list is sorted, we could look at the middle element of the list and see if our number is in the first or last half of the list. That would save time.

<strong>Jasmine:</strong> This feels a lot like the guessing game we built—I pick a number and the computer tries to guess it by splitting the list in half with each guess.

:::{comment}
Brian wants us to scrub the list name "awful list" from the curriculum, and Mary agrees. --MF, 2/22/18
:::

```{image} ../../../../../img/5-algorithms/awful-list-indexed.png
:alt: "awful-list {1:1, 1:7, 3:8, 4:9, 5:11, 6:12, 7:21, 8:22, 9:23, 10:24, 11:73, 12:73, 13:96, 14:99}"
:class: imageRight
:height: 350px
```

<strong>Morgan:</strong> But in that one, the computer guessed a number that we picked. Now we want it to find a number in a list and report its position. It should work like this:

```{image} ../../../../../img/5-algorithms/position-of-number-11-in-sorted-list-awful-list.png
:alt: "position of number (11) in sorted list (awful list) reporting 5"
:class: indent
```

<strong>Jasmine:</strong> Yes, but it still *feels* the same. It should have the same guts as the guessing game.
::::

:::{take-note}
Jasmine's last remark is a version of **abstraction**. Jasmine noticed that `position in sorted list` and the [number guesser algorithm](../1-sorted-lists.md) should have the same overall *structure*.
:::

::::{for-you-to-do}
2. Using the strategy of your guessing game project from the previous page, write a block that says:

   - the *position* of an item in an ordered list, and,

   - the *number of guesses* it takes to find the number

   - ```{image} ../../../../../img/5-algorithms/5.1.2-saypositionofnumber.png
     :alt: "say position of number (11) in sorted list (awful list)"
     :class: indent
     :height: 50px
     ```

   - ```{image} ../../../../../img/5-algorithms/5.1.2-SpriteSays.png
     :alt: "sprite saying 'Position is 5, found in 4 guesses'"
     :class: indent
     :height: 150px
     ```

   :::{endnote}
   If the number is in the list more than once, any one that you find is ok.
   :::

3. Then, build a `position of number in sorted list` block that returns the position of a number in a list sorted from lowest to highest or zero if the number is not in the list. (Note: This task is identical to the previous one except that instead of the block "saying" the position it will need to "report" the position.)

   ```{image} ../../../../../img/5-algorithms/position-of-number-11-in-sorted-list-awful-list.png
   :alt: "position of number (11) in sorted list (awful list) reporting 5"
   :class: indent
   ```

   ```{image} ../../../../../img/5-algorithms/position-of-number-2-in-sorted-list-awful-list.png
   :alt: "position of number (2) in sorted list (awful list) reporting 0"
   :class: indent
   ```

4. Compare `position in sorted list` with `position in unsorted list`:

   1. Which runs faster for large inputs?
   2. Which has more blocks in its code?
::::

::::{if-time}
5. Make a table that tracks the number of guesses it takes to find a number in a sorted list depending on the length of the list if that number turns out to be the last item.

   :::{div}
   :class: bjc-table bordered center

   | Length of List | Number of Guesses |
   | --- | --- |
   | 3 |   |
   | 7 | 3 |
   | 15 |   |
   | 63 |   |
   | 127 |   |
   :::
::::
