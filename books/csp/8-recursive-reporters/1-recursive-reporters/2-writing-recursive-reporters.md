# Writing Recursive Reporters

:::{todo}
PG: The controversy in the notes on the page is about good examples. We have an earlier controversy to deal with. Why are we teaching recursion at all?! /MY/ answer to that would be that it is a powerful IDEA, intellectually interesting, and related to some natural ways of thinking but more formalized (that is, making those already natural ways explicit). I emphasized IDEA, to distinguish from TECHNIQUE. Virtually everything, including letter count, can be done with more abbreviated code, if we build the appropriate tools first. LENGTH OF (LIST TO SENTENCE (list)) This does get to one of my total confusions about controversies about Snap, itself. Why are MAP, KEEP, and COMBINE in a library as opposed to in the language? Just to illustrate that it's possible to create them in Snap? Seems like the wrong way to advertise Snap's power. This feels like the same issue we're facing in our discussion of when/how to teach recursion. If we have to defend WHY to teach recursion only on its suitability as a technique for a particular problem, I think we're done in. The problems it is needed for are either already solved or too hard for our kids. Let's start with small problems that make great sense to think of recursively, even if someone else has already written the tool that saves us from having to do that. LETTER COUNT is fine. So is n^m. Factorial is also fine but less familiar than n^m. (Typically n^m is sixth or seventh grade; factorial is high school.) Looking through a list for an item (yes, exactly what CONTAINS does), UNIQUING a list.... An advantage is that these are all different applications with very similar structures, so kids are /learning how to do it/ rather than getting lots of different lessons and not learning anything well.

MF: Need to adjust for changes throughout curriculum

Also, images on this page need to be redone with plain prototype labels. --MF, 4/5/19

Brian and Mary agree that this page needs some restructuring to make clear the message about the need for combiners for recursive reporters. --MF, 6/17/20

1. Brian is going to reintegrate the commented out content and update the images. --MF, 6/4/19
2. Mary to rewrite page focusing on core idea, walking them through several examples (e.g., factorial, my join words, and plurals), and then having them build letter count with a disclaimer that it will help them think about the problem. --MF, 6/17/20

Some of the images on this page still need to be rebuilt. --MF, 4/22/22
:::

::::{learn}
**On this page,** you'll build a recursive factorial block and several recursive blocks that handle strings.

:::{todo}
This page clearly needs attention, but that's currently what they do here. --MF
:::
::::

::::{for-you-to-do}
:::{sidenote}
Say 9! as "nine factorial", not *NINE!*
:::

The factorial function, *n*!, is defined to be the product of the integers from 1 to *n*.

1. The value of 9! is 362,880. Find the value of 10!.

   :::{sidenote}
   :size: big

   Don't forget Betty's advice: *base cases are important!*
   :::

2. Describe the relationship between 37! and 36!.

3. Use these ideas to build a `factorial` block using a recursive reporter.
::::

:::{todo}
I've always disliked using fake blocks like in the following pics, and I'd like to address this when we clean up the page. --MF, 4/22/22
:::

Recursive *commands* often have structure like this, with multiple commands in the recursive case:

:::{sidenote}
Recursive procedures can even have *multiple* recursive calls (`tree` is a good example; we called `tree` *twice* from within a single call to `tree`).
:::

```{image} ../../../../img/8-recursive-reporters/rec-command.png
:alt: "recursion(input){if(base case?(input){do something simple} else{do stuff; recursion(smaller input); do stuff}}"
:class: indent
```

Recursive *reporters* have a different structure because they can report *only one* value. Since the `report` block *reports* an answer, you'll need to build the answer before or inside the `report` block call. So, this isn't possible:

:::{sidenote}
You can't even build this script because you won't be allowed to connect any block *below* a `report` block.
:::

```{image} ../../../../img/8-recursive-reporters/bad-rec-reporter.png
:alt: "Cannot do this: recursive reporter(input){if(base case?(input){report (something simple)} else{report something; report(recursive reporter(smaller input)); report something}}"
:class: indent
```

:::{todo}
BH suggests deleting #4-7 here. Discuss some other time? Or just dump it? I like this exercise.
:::

::::{for-you-to-do}
Word processing programs count the number of words and letters in documents. One way to count the number of letters in a phrase is to use a recursive reporter.

:::{comment}
Can we use a phrase that is more familiar to the high schooler's experience? --MF Such as? These are the first words of the Declaration of Independence. I do not want to use the Pledge of Allegiance. -BK
:::

4. The phrase **"in the course of human events"** has 24 letters. How many letters are there in the phrase **"When in the course of human events"**?

5. Recursion always needs a base case to stop the script from calling itself forever. What sort of base case might we use for this situation?

6. Create a `letter count` block that takes a list of words as input and reports the total number of letters in all the words. The `all but first of` block may be useful, but there is more than one way to do this.

   ```{image} ../../../../img/8-recursive-reporters/lettercount.png
   :alt: "letter count(list{We, the. People, of, the, United, States}) reporting 28"
   :class: indent
   ```

7. Create your own version of the `join words` block. This block inputs a list and outputs a string sentence, with spaces:

   ```{image} ../../../../img/8-recursive-reporters/myjoinwords.png
   :alt: "my join words(list{We, the. People, of, the, United, States}) reporting -We the People of the United States"
   :class: indent
   ```

:::{todo}
Again, I am concerned with teaching recursion as "a more complicated way to do what you already know how to do." I don't think `my join words` works because it can be done so much more quickly *non-recursively* by using `combine`. I *do* like `letter count` though because it *does* simplify the code. --MF

```{image} ../../../../img/8-recursive-reporters/recursive-letter-count.png
:alt: "letter count(list){if(length of list=0){report()};report(length of(item(1) of list)+(letter count(all but first of list))}"
:class: indent
```

As noted in email, I don't think `letter count` is an exception, as Mary does. But more important, I don't think students can easily compare their `my join words` with the `join words` in the tools library, because the latter is variadic, taking multiple strings as inputs rather than taking one single list of strings. As a result, its code uses the sort of hidden and obscure "input list" feature of Snap!, which we haven't taught and I'd rather avoid teaching, at least in the middle of teaching other hard stuff. --bh

I need a suggestion to change this. Or is the suggestion to delete the join-words task? Any other things to replace it? Also we should use "empty?" when possible, not "length = 0". -BK
:::
::::

The list operations `all but first of` and `in front of` are frequently used in recursive reporters.

:::{for-you-to-do}
8. Build this `plurals` block, then describe how it works.

   ```{image} ../../../../img/8-recursive-reporters/plurals.png
   :alt: "plurals(words){if(empty?(words)){report(empty list)} else{report((join (item 1 of words)(s) in front of (plurals(all but first of (words)))}}"
   :class: indent
   ```
:::
