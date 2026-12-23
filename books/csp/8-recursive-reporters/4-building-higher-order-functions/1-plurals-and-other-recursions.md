# Walking Down a List

:::{todo}
**Fundamental Concern:** The idea seems important for this unit, but I don't buy the "you should build this some other way that isn't as efficient because we said so" approach. Find some reasonable examples of where this is useful or don't teach it. `Map` is the obvious choice for #1. I haven't decided how I feel about #2, but we give them most of the answer here at the end of the year, so what's the point? --MF, 9/26/18

- Mary, just make it explicit. --MF, 6/17/20

This project should invite students to import their plurals operator block from U2 optional projects (if they have one). --MF, 6/17/20

I don’t think the references to plural block are accurate anymore and should be re-examined. --Michelle via MF, 4/22/22
:::

:::{learn}
**In this lab,** you will use your skills with recursion to build some advanced functions.

**On this page,** you will investigate a common code pattern.
:::

:::{sidenote}
It's a big simplification to say that adding "s" always forms the plural. If you did the optional project on Plurals and you like, you can use your work from the `plural` block you made in [Unit 2](https://bjc.edc.org/bjc-r/cur/programming/2-complexity/optional-projects/5-plurals2.html).
:::

Here's the `plurals` block from Lab 1. It takes a *list of words* as input, and reports a list of the plurals of those words. Although there is a way to build this block using `map`, bear with us: there is a good reason to investigate this recursive version.

```{image} ../../../../img/8-recursive-reporters/plurals.png
:alt: "plurals (words){if(empty?(words)){report(list{})}else{report(join(item(1) of (words) (s) in front of (plurals(all but first of(words))))}}"
:class: indent
```

:::{take-note}
The big idea here is that you can divide a list into its first item and all the rest of the items, form the plural of the first one, and make a recursive call for the rest. The `in front of` block may look strange at first, with its asymmetrical inputs (one item, one list), but it puts the plural of the first word and the plurals of the rest of the words back together.

This pattern of code can be used to build many useful recursive reporters that have a simple base case and a simple recursive call.
:::

::::{for-you-to-do}
**Do the following exercises using recursion, not higher-order functions.**

1. :::{sidenote}
   Try modifying the code from `plurals`.
   :::

   Make a `squares` block that takes a list of numbers as input, and reports a list of the squares of the numbers.

   ```{image} ../../../../img/8-recursive-reporters/squares-ex.png
   :alt: "squares(list{7,8,1}) reporting {49,64,1}"
   :class: indent
   ```

2. :::{todo}
   Need to have them download "Words and Sentences" library and update the image. --MF, 6/17/20
   :::

   Make an `exaggerate` block that takes a sentence as input, and reports a sentence in which every number in the input is doubled, "good" is replaced by "great," "bad" is replaced by "terrible," "like" is replaced by "love," and "dislike" is replaced by "hate."

   ```{image} ../../../../img/8-recursive-reporters/ex-ex.png
   :alt: "exaggerate(I ate 6 really good potstickers), reporting I ate 12 really great potstickers"
   :class: indent
   ```

   To do this, first import the "Words, sentences" library. Then use a "wrapper" function that transforms the sentence into a list of words and back again:

   ```{image} ../../../../img/8-recursive-reporters/exaggerate.png
   :alt: "exaggerate(sentence){report(list->sentence(exaggerate wordlist(sentence->list(sentence))))}"
   :class: indent
   ```

   :::{sidenote}
   What should the helper function do with the other words?
   :::

   It's the `exaggerate wordlist` block that will be recursive.

   You'll also want a helper function `exaggerate word` that works on a single word, looking for specific words and types to exaggerate.

3. :::{div}
   :class: saveAs

   <span class="text">"U8L4-Building-HOFs"</span>![Save your work as U8L4-Building-HOFs](../../../../img/icons/save-this-as.png)
   :::
::::

:::{todo}
AC suggestion: include both iterative and recursive solutions in this lab.

instead, be explicit that they exist and why we aren't using them. --MF, 6/17/20
:::
