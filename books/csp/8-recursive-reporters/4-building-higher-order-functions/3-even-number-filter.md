# Even Numbers and `Keep`

:::{todo}
PG: "We want a block that…." Why? I would SO hope that we have the time to write lessons like this (speaking rather loosely) where we actually DO "want a block that…" Earlier in the curriculum. FYTD 1, for example, could sensibly be applied much earlier. We can flat-out SHOW kids how to do it in one example, and let them modify (ahem, use, modify, create) it to do a different task, and then let them create their own. The FYTDs here are a bit like that, and are really good. Setting them in context would be great. Maybe before getting KEEP?

BH: Move ITIT 5 to FYTD 4, old FYTD 4 to 5, so we can /end/ with the climactic orange box!

MF: The pedagogy here is killing me. Here draw a square with recursion or functionally. WHY?!?!? Don't torture students. Give them a problem where this technique really matters.
:::

:::{learn}
**On this page,** you will build two other higher order functions you've learned in this course: `keep` and `combine`.
:::

We want a block that takes a list of numbers as input, and reports a list of just the **even** numbers from the input.

You already know how to write this block using the `keep` higher-order function, but here's what it looks like using recursion:

:::{todo}
Can we please come up with CS exercises that aren't "do this pointless thing to learn something that seemingly has no point"? There must be some reason we want to teach this--some context in which it would be useful; Let's show that. --MF, 9/26/18
:::

:::{comment}
This image needs to be rebuilt. --MF, 4/22/22
:::

```{image} ../../../../img/8-recursive-reporters/evens.png
:alt: "evens (numbers){if(empty? (numbers)){return(empty list)} else{if((item(1) of (numbers)) mod (2)=0){report(item(1) of (numbers) in front of (evens (all but first of (numbers))))} else{report(evens(all but first of (numbers)))}}}"
:class: indent
```

Here there are *three* possible cases to consider, not just the usual base case and recursive case. There's still a base case, namely an empty input list, in which case we report an empty list. But there are *two* recursive cases, depending on whether or not the first item of the list is even. (There has to be a first item, if we're not in the base case.) The green Operators blocks above take the remainder on dividing the first number by 2, and see if that remainder is 0, in which case the number is even.

If the first number is even, then we want to include that number in the result. So we report that number `in front of` the recursive call on the rest of the numbers. If the first number isn't even, then we *don't* want to include it in the result, so we simply report the value reported by the recursive call.

:::{take-note}
Like `plurals`, the `evens` code is an example of a **pattern** of code. There's nothing special about even numbers here. The same pattern could be used to make a list of odd numbers, or numbers that end in 7, or names that start with a Z.
:::

::::{for-you-to-do}
:::{todo}
**Fundamental Concern:** The pedagogy here is killing me. Here draw a square with recursion or functionally. WHY?!?!? Don't torture students. Give them a problem where this technique really matters. --MF, 9/26/18
:::

**Do the following exercises using recursion, not higher order functions.**

1. :::{sidenote}
   Try modifying the code from `evens`.
   :::

   Write a block `ends-e` that takes a list of words as input, and reports a list of those words from the input whose last letter is e.

   ```{image} ../../../../img/8-recursive-reporters/endse-ex.png
   :alt: "ends-e(list{the, rain, in, Spain, is, in, Europe}), reporting {the, Europe}"
   :class: indent
   ```

2. Write a block `numbers` that takes a list of mixed words and numbers as input, and reports a list of just the numbers from the input list.

   ```{image} ../../../../img/8-recursive-reporters/numbers-ex.png
   :alt: "numbers(list{the, 1, after, 909}), reporting {1, 909}"
   :class: indent
   ```

3. Generalize the pattern to make a `keep` block.

4. Write the `combine` block. **Note:** The base case will be a list with one item, not an empty list.
::::

:::{take-note}
Building `map`, `keep`, and `combine` is a major accomplishment. You've built a real gem of abstraction: higher-order functions, which treat a list as a single value. Some people don't even learn to *use* higher-order functions in college, let alone build them. 🎉 Congratulations! 👏 You've finished BJC! 🏆
:::

::::{take-it-further}
:::{div}
:class: list-upper-alpha

1. Do the [Unit 8 Optional Project: Sorting](https://bjc.edc.org/bjc-r/cur/programming/8-recursive-reporters/optional-project-sorting/1-sorting-a-list.html?topic=nyc_bjc%2F8-recursive-reporters.topic&course=bjc4nyc.html&novideo&noassignment).

2. Modify any of the sorting algorithms you built in the Optional Project to take a comparison predicate as an input, so you can say

   ```{image} ../../../../img/8-recursive-reporters/sortusing.png
   :alt: "sort(some-values) using (()>()) to compare"
   :class: indent
   ```

   to sort with the *largest* item coming first.
:::
::::
