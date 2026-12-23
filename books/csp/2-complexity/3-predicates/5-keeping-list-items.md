# `Keep`ing Items from a List

:::{learn}
**On this page**, you will use predicates with the `keep` block to keep items in a list that have specific characteristics.
:::

As you know, predicates can be used with conditionals to decide *when* to *do* something; they can also be used with `keep` to decide *which* things to keep. The ![keep items 'predicate input slot' from 'list input slot'](../../../../img/blocks/keep.png) block takes a list and a predicate as input, and it reports a new list keeping only the items from the input list that make the condition described by the predicate true.

For example, the following expression will find words from the {var}`words list` whose first letter is v. The *blank input slot* is where each item of the list goes to decide if it will be kept.

```{image} ../../../../img/2-complexity/keep-example-6.png
:alt: "keep items ((letter(1) of ( )) = (v)) from (words list)"
:class: indent
```

{anchor}`vocab-1`

:::{vocab}
:size: full

\: **String** and **Index**

- {ap-standard}`AAP-1.C.4`

  A **string** is an ordered sequence of characters.

- {ap-standard}`AAP-1.C.3 (strings)`

  [You've already learned](../2-data-structures-art/2-quizzes.md) the word **index** for the position of an element in a list. The same word is used for the position of a character in a string (for example, a letter in a word). So the first input to `letter` is the index.
:::

::::{take-note}
**You write the predicate that does the checking, and `keep` applies the predicate to each item in the input list and then reports the list of items that make your predicate `true`**.

Note that the blank input slot in the predicate is *required*; this is where each item from the list goes as it is checked by the predicate.

:::{endnote}
The `letter` block in the palette looks like ![letter (1) of (world)](../../../../img/blocks/letter-1-of-world.png). You have to delete the "world" so that there is a blank slot where you need it to be.
:::
::::

::::{for-you-to-do}
1. [![Click here to load a starter project. Then save it.](../../../../img/icons/load-save.png)](snap:prog/2-complexity/U2L3-KeepingData.xml)

   :::{endnote}
   This project contains two example `keep` expressions and an `initialize list` procedure (you can look inside it to see what it does).
   :::

2. ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner.png) Experiment with these examples of `keep`. Discuss and then explain *in writing* what these expressions are doing.

   ```{image} ../../../../img/2-complexity/keep-example-4.png
   :alt: "keep items ((length of ( )) = (5)) from {apple, banana, orange, grape, kiwi, mango, watermelon} reporting {apple, grape, mango}"
   :class: indent
   ```

   ```{image} ../../../../img/2-complexity/keep-example-7.png
   :alt: "keep items (not(is () a (number)?)) from {5, :), six, 7, elephant, 3} reporting {5,7,3}"
   :class: indent
   ```
::::

The first example keeps inputs of a certain *length*; every word in the list is asked whether its length is 5, and only those with five letters are reported. The second example keeps inputs that are *not numbers*; every item in this list is asked "Is this item *not* a number?" and only the elements that are not numbers are reported.

There are two `length` blocks in Snap!. One (![length ()](../../../../img/blocks/length-of-blank-operator.png)) is designed for strings, and the other (![length ()](../../../../img/blocks/length-list.png)) is designed for lists.

::::::{for-you-to-do}
3. If you don't see a list of words on the stage, run `initialize list`. Then use `keep` to answer these questions:

   1. How many 12-letter words are in {var}`words list`?
   2. How many 15-letter words are in {var}`words list`?
   3. How many 17-letter words are in {var}`words list`?

4. {anchor}`self-check-1`

   :::::{self-check}
   :standard: "AAP-2.E"

   What would you put into the gray ring to find all the items in the list that start with the letter “a”?

   ```{image} ../../../../img/2-complexity/2-3-5-keep-blank-fruits.png
   :alt: "keep items ([gray ring]) from (list(apple, banana, orange, grape))"
   :class: indent
   ```

   ::::{choice}
   ```{image} ../../../../img/2-complexity/2-3-5-letter-1-of-a.png
   :alt: "letter (1) of (a)"
   :class: noshadow
   ```

   :::{feedback}
   This code only checks the first letter of the single character "a" (which is "a"), not the list items.
   :::
   ::::

   ::::{choice}
   :correct:

   ```{image} ../../../../img/2-complexity/2-3-5-letter-1-blank-a.png
   :alt: "(letter (1) of ()) = a"
   :class: noshadow
   ```

   :::{feedback}
   Correct! This code correctly extracts the first letter of each item in the list and checks if it is "a."
   :::
   ::::

   ::::{choice}
   ```{image} ../../../../img/2-complexity/2-3-5-item-1-blank-a.png
   :alt: "(item (1) of ()) = a"
   :class: noshadow
   ```

   :::{feedback}
   This code gives an error because it tries to compute, e.g., ITEM 1 of (APPLE), but APPLE isn’t a list.
   :::
   ::::

   ::::{choice}
   ```{image} ../../../../img/2-complexity/2-3-5-letter-1-list-a.png
   :alt: "(letter (1) of (list(empty)) = a"
   :class: noshadow
   ```

   :::{feedback}
   This syntax is invalid for checking the first letter of each list item. This code looks for the first letter of an empty list.
   :::
   ::::
   :::::

5. {anchor}`self-check-2`

   ::::{self-check}
   :standard: "AAP-2.E"

   Which of the following items, if in {var}`mystery list`, would be in the list reported by this block? Choose all that apply.

   ```{image} ../../../../img/2-complexity/2-3-5-keep-notnumber-length10-mystery.png
   :alt: "keep items (not(is () a number?) and (length of text() > 10)) from (mystery list)"
   :class: indent
   ```

   :::{choice} A number with more than 10 digits.
   The item cannot be a number.
   :::

   :::{choice} A number with fewer than 10 digits.
   The item cannot be a number.
   :::

   :::{choice} A mix of numbers and letters that is more than 10 characters long.
   :correct:

   Correct! A mix of numbers of letters is not a number and the length > 10. (Did you find all the correct answers?)
   :::

   :::{choice} A five-word sentence made of words that are each 2 or 3 letters long.
   :correct:

   Correct! This is not a number and the length > 10. (Did you find all the correct answers?)
   :::

   :::{choice} A phrase that is less than 10 characters long.
   The item cannot be less than 10 characters.
   :::

   :::{choice} Any phrase that does not contain any numbers.
   The phrase has to be more than 10 characters.
   :::

   :::{choice} A 16-character password with numbers, letters, and symbols.
   :correct:

   Correct! This is not a number and the length > 10. (Did you find all the correct answers?)
   :::

   :::{choice} A long word with more than 10 letters, like "comprehensible."
   :correct:

   Correct! This is not a number and the length > 10. (Did you find all the correct answers?)
   :::
   ::::
::::::
