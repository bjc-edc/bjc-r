# Is "Seperate" Spelled Correctly?

:::{todo}
## TG and solutions need to be checked. --MF, 12/19/18
:::

:::{learn}
**On this page**, you will use a *binary search* algorithm to search efficiently in a *sorted* list.
:::

Answering this question is simple in Snap! because you can just ask a dictionary: <img src="../../../../img/5-algorithms/100000-words-contains-seperate.png" alt="100000-words-contains-seperate.png" class="nopadtb">. But *"simple" doesn't mean fast*. The `contains` block still has to look at each item in the list until it finds the one you are looking for (and says `true`) or reaches the end of the list (and says `false`). It is still a linear search.

When you are only looking for *one* thing in a list (for example, checking whether a particular word is spelled correctly) rather than finding *all* the words with some characteristic (for example, looking for all five-letter words), you can use the strategy from [Page 1: Guess My Number](1-sorted-lists.md) to make your algorithm faster. The best strategy for that problem is a *binary search* algorithm: always guess the *middle* value and then adjust your guess based on whether it was too high or too low. That way, you eliminate half the possibilities with each guess. We can use a similar strategy to look for a word in a word list.

:::{endnote}
You could have written a simpler number guessing program: the computer could guess the number 1, then 2, then 3, and so on until it finds the number. That would be a *linear search* algorithm; it's easier to code, but it takes longer to run because every time it makes a wrong guess, it eliminates only that guess. With binary search, every wrong guess eliminates *half* the possibilities at once.
:::

{anchor}`vocab-1`

::::{vocab}
:size: full

\: **Binary Search**

{ap-standard}`AAP-2.P.1, AAP-2.P.2`

A **binary search** algorithm starts in the middle of a *sorted* list and repeatedly eliminates half the list until either the desired value is found or all elements have been eliminated.

{ap-standard}`AAP-2.O.1`

:::{sidenote}
:size: big

You learned about traversing a list on [Unit 2 Lab 2 Page 3: Checking Each Quiz Answer](../../2-complexity/2-data-structures-art/3-traversing-list.md).
:::

Linear search does a *complete* traversal of the list. Binary search saves time by doing a *partial* traversal of the list.
::::

:::{endnote}
The one thing that almost everyone knows about computers is that they use binary: ones and zeros. Binary search has nothing to do with that. The word "binary" just means "two," whether it's two digits or two halves.
:::

::::{for-you-to-do}
1. ![Write Out Your Thoughts](../../../../img/icons/write-out-thoughts.png) Compare this `binary search` block with your code from [Page 1: Guess My Number](1-sorted-lists.md). What parts are the same? What parts are different?

   ```{image} ../../../../img/5-algorithms/binary-search-block-definition.png
   :alt: "binary search for (value) in (data) { script variables (low) (high) (current index) (current item) set (low) to (1) set (high) to (length of (data)) repeat until ((low) > (high)) { set (current index) to (average of (low) and (high)) #comment: find the middle word set (current item) to (item (current index) of (data)) if ((current item) = (value)) { report (true) } else { if ((current item) > (value)) #comment: eliminate half the list { set (high) to ((current index) – (1)) } else { set (low) to ((current index) + (1)) } } } report (false) }"
   :class: indent
   ```

   :::{endnote}
   The `>` block (as well as the `<` and `=` blocks) compares words alphabetically:

   ```{image} ../../../../img/5-algorithms/carrot-gt-banana-reporting.png
   :alt: "(carrot) > (banana) reporting true"
   :class: indent
   ```

   ```{image} ../../../../img/5-algorithms/apple-gt-banana-reporting.png
   :alt: "(apple) > (banana) reporting false"
   :class: indent
   ```
   :::

2. Check whether "seperate" is spelled correctly by using `binary search` to look for the word in the sorted list ![100,000 words (sorted)](<../../../../img/5-algorithms/100000-words-(sorted).png>).

3. Try `binary search` with some words that you know are spelled correctly and some that you know are incorrect.

   :::{todo}
   Maybe change it to "Practice using `binary search`: Try it with some words that you know are spelled correctly and some that you know are incorrect." --MF, 7/13/20
   :::

4. Now use `binary search` to search for the same words in the unsorted {var}`100,000 words`.

5. {ap-standard}`AAP-2.P.2`

   ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner.png) Why does binary searching work on one list but not the other? Consider how the binary search algorithm works.
::::

The `contains` block can't make any assumptions about the ordering in list you are searching, but if you are looking for one thing in a *sorted*, list you can use binary search.

::::{take-note}
{ap-standard}`AAP-2.P.2`

Two things affect whether you can use a binary search algorithm to make your program more efficient:

- What question you are trying to answer? Are you searching for *one* thing in a list or are you finding *all* the things in the list with some characteristic?
- What is the condition of your data? Are they sorted or unsorted?

:::{div}
:class: bjc-table bordered center standard

<table>
<tr><td></td><th scope="col">find one value</th><th scope="col">find many values</th></tr>
<tr><th scope="row">sorted data</th><td>can use binary search</td><td>must use linear search</td></tr>
<tr><th scope="row">unsorted data</th><td>must use linear search</td><td>must use linear search</td></tr>
</table>
:::
::::

:::{endnote}
If you are working with short lists, it's not so important which algorithm you use. It's when you are dealing with a lot of data that you have to think carefully about the algorithm.
:::

:::::{for-you-to-do}
6. {anchor}`self-check-1`

   ::::{self-check}
   :standard: "AAP-2.P part b, AAP-2.P.2"

   In order to use a binary search, the data must be...

   :::{choice} binary
   All data in a computer are represented using binary (ones and zeros), but that has nothing to do with binary searches, which compare against the middle value to choose which of two halves to eliminate.
   :::

   :::{choice} sorted
   :correct:

   Correct! If the data are sorted, then comparing to the middle value will give you good information about which half of the data to keep.
   :::

   :::{choice} unsorted
   If the data are unsorted, you can't be sure that everything before or everything after the middle value can be eliminated.
   :::

   :::{choice} linear
   "Linear" is the name of another search algorithm, not a property of the data.
   :::
   ::::

   {anchor}`self-check-2`

   ::::{self-check}
   Which of the following questions can be answered with a binary search, assuming the data are sorted? Check all that apply:

   :::{choice} What is my friend Rasheed's phone number?
   :correct:

   Correct! You are searching for **one** phone number in the list.
   :::

   :::{choice} Give me a list of all the Beyoncé songs.
   We have to find **all** the Beyoncé songs, not just one.
   :::

   :::{choice} Tell me if bread is on my shopping list.
   :correct:

   Correct! You are searching for **one** item in the list.
   :::

   :::{choice} Who in my contact list lives on Grand Avenue?
   Your contact list is probably **sorted by name**, not by address. Also, there may be **more than one** person who lives on Grand Avenue.
   :::
   ::::
:::::

::::{if-time}
7. Build a spell-checker.

   :::{endnote}
   Use ![split () by (whitespace)](../../../../img/blocks/split-by-whitespace.png) to convert the input text into a list.
   :::

8. ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner.png)Should your spell-checker look through the dictionary for each word of the text or look through the text for each word of the dictionary?
::::
