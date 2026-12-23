# Generalizing the `Map` Pattern

:::{todo}
PG: "Some Simple Ones"?!!!

MF: I want to review/revise.

I fixed some images on this page, but some of the images still need to be rebuilt. --MF, 4/22/22
:::

:::{learn}
**On this page,** you will generalize the code pattern you've been exploring and get to know some other problems where this code pattern can be used.
:::

Here's a version of the code for each block from the previous page.

:::{comment}
Images need to be redone with plain prototype labels and matching sizing. --MF, 9/26/18
:::

```{image} ../../../../img/8-recursive-reporters/plurals_script.png
:alt: "plurals (words){if(empty?(words)){report(list{})}else{report(join(item(1) of (words) (s) in front of (plurals(all but first of(words))))}}"
:class: indent
```

:::{sidenote}
Your `exaggerate word` block might look a lot different, but here is one version:

![exaggerate word (word){if(is (word) a (number)?){report(2*word)}; if(word=good){report(great)}; if(word=bad){report(terrible)}; if(word=like){report(love)}; if(word=dislike){report(hate)}; report(word)}](../../../../img/8-recursive-reporters/exaggerate-word_script.png)
:::

```{image} ../../../../img/8-recursive-reporters/squares_script.png
:alt: "squares(numbers){if(empty?(numbers)){report(list{})}else{(item(1)of(numbers)*item(1)of(numbers)) in front of(squares(all but first of(numbers))))}}"
:class: indent
```

```{image} ../../../../img/8-recursive-reporters/exaggerate-wordlist_script.png
:alt: "exaggerate wordlist(words){if(empty? (words)){report(empty list)}else{report((exaggerate word(item(1) of (words))) in front of (exaggerate wordlist(all but first of (words))))}}"
:class: indent
```

`Plurals`, `squares`, and `exaggerate wordlist` look almost identical. The only difference is the particular function that's applied to `item 1 of` the input list. Here's a generalization of the pattern:

```{image} ../../../../img/8-recursive-reporters/map-start.png
:alt: "map definition without function call: map (function) over (data){if (empty? (data)){report(empty list)} else{report(() in front of (map(function) over(all but first of (data))))}}"
:class: indent
```

But what do we put in the first input slot of `in front of`?

There are two little details you have to learn to finish this definition. The first is that the `function` input has to be a reporter. You already know how to set an input to be of a specific type. Setting this as a reporter is no different:

```{image} ../../../../img/8-recursive-reporters/reporter-type.png
:alt: "reporter type declaration"
:class: indent
```

The Greek letter λ that appears in the Block Editor next to the word `function` in the orange oval is a type reminder, just like the︙for lists.

Now you have to know how to apply the function to `item 1 of data`. Find the `call` block in the Control palette and click on its right arrowhead to give it a second input slot. Then fill it in like this:

```{image} ../../../../img/8-recursive-reporters/map.png
:alt: "map definition: map (function lambda) over (data){if (empty? (data)){report(empty list)} else{report((call(function) with inputs (item(1) of (data))) in front of (map(function) over(all but first of (data))))}}"
:class: indent
```

That's it! You've written `map`, a higher-order function.

The `call` block finds empty input slots in its function input and fills them in with the given input values.

:::{todo}
BH: move this orange box to the end of the last page. BK: there is another version of this type of text there already, but we can make a grand statement there!
:::

:::{take-note}
Higher-order functions aren't difficult, once you understand recursion and how to generalize a procedure by adding an input. They're no big deal to write! And they are very powerful to use.
:::

:::{todo}
BK: Again, just leaving this mostly as is, but #1 could probably be replaced with a more "do it" kind of problem? What other examples could we have them build here to show they know the map pattern?
:::

::::{for-you-to-do}
1. Rebuild the `exaggerate` block using a call to `map`. What happens to the helper function?

2. Occasionally a problem comes up that doesn't *exactly* match the `map` pattern, but comes close. In that case, you can't use `map`, but your understanding of the pattern still helps. Here's an example:

   ```{image} ../../../../img/8-recursive-reporters/odds.png
   :alt: "odd numbered items of (data){if(empty? (data)){report(empty list)} else{if(empty? (all but first of (data))){report(data)} else{report((item(1) of (data)) in front of (odd numbered items of(all but first of (all but first of (data)))))}}}"
   :class: indent
   ```

   Fill in the blanks: This script is just like the map pattern except for \_\_\_\_\_\_ (base case) and \_\_\_\_\_ (in the recursive case).

   :::{todo}
   Shouldn't `pairup` come before `odd numbered`? --MF, 9/26/18

   BH:that's ok, but take ALL the text from #2 and move it here with this. --MF, 6/17/20

   The fill in the blank is not something we’ve seen before in the curriculum. Seems out of place. --Michelle via MF, 4/22/22

   - I don't really agree, but I'm open to discuss. --MF, 4/22/22
   :::

3. Build the `pairup` block:

   ```{image} ../../../../img/8-recursive-reporters/pairup.png
   :alt: "pairup(list{now, here, after, math}), reporting {nowhere, hereafter, aftermath}"
   :class: indent
   ```
::::
