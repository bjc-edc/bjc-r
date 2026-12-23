# Adding Variety to `Gossip`

:::{learn}
**On this page,** you will improve your program so that sometimes the sentences are a bit longer and more complex.
:::

The block ![more complicated who](../../../../img/1-introduction/more-complicated-who.png) has been built for you. It randomly chooses 1, 2, 3, or 4, and if that number is 3, then it reports something more complicated than `who`. Otherwise, it reports `who`, just as before.

:::::{for-you-to-do}
1. If it isn't open already, open your U1L2-Gossip project.

2. Find ![more complicated who](../../../../img/1-introduction/more-complicated-who.png) in the red Lists palette, drag it into the scripting area, and click on it enough times to see how it's different from `who`.

3. Here is the code for `more complicated who`. There are two new things in it: `pick random` and `if else`.

   ```{image} ../../../../img/1-introduction/more-complicated-who-script.png
   :alt: "more complicated who { if (pick random (1) to (4)) = (3) { report (join (who) (' who') (does what) ( ) (who)) } else { report (who) } }"
   :class: indent
   ```

   1. Find ![pick random (1) to (10)](../../../../img/blocks/pick-random-1-to-10-full-size.png) in the green Operators palette, and click it several times. What does the `random` block do?
   2. ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner.png) In the `more complicated who` block, what happens if the `pick random` block picks 3? What if it picks 4?

4. {anchor}`self-check-1`

   ::::{self-check}
   :standard: "AAP-3.E"

   ```{image} ../../../../img/1-introduction/more-complicated-who-script.png
   :alt: "more complicated who { if (pick random (1) to (4)) = (3) { report (join (who) (', who') (does what) ( ) (who) (,)) } else { report (who) } }"
   :class: imageRight
   ```

   About how often will `more complicated who` pick the more complicated choice?

   :::{choice} Half the time
   If a number is chosen randomly from 1, 2, 3, and 4, about how often will that number be 3?
   :::

   :::{choice} A third of the time
   If a number is chosen randomly from 1, 2, 3, and 4, about how often will that number be 3?
   :::

   :::{choice} A quarter of the time
   :correct:

   Correct!
   :::

   :::{choice} Three quarters of the time
   If a number is chosen randomly from 1, 2, 3, and 4, about how often will that number be 3?
   :::
   ::::

   {anchor}`self-check-2`

   ::::{self-check}
   :standard: "AAP-3.E"

   ```{image} ../../../../img/1-introduction/more-complicated-who-script.png
   :alt: "more complicated who { if (pick random (1) to (4)) = (3) { report (join (who) (', who') (does what) ( ) (who) (,)) } else { report (who) } }"
   :class: imageRight
   ```

   Here is the script inside `more complicated who`. What change to this script will make the more complicated phrase appear more often?

   :::{choice} Change the 4 to 5.
   Then three will be the randomly chosen number one out of five times instead of one out of four, and so we'll have a complicated subject less often.
   :::

   :::{choice} Change the 4 to 3.
   :correct:

   Correct! Three will then be the chosen number one out of three times, and so we'll have a complicated subject more often.
   :::

   :::{choice} Change the 3 to 1.
   1 is just as likely a random choice as 3, one out of four times, and we'll have a complicated subject just as often as before.
   :::

   :::{choice} Change the 3 to 5.
   The chosen number can never be 5, so we'll never get a complicated subject.
   :::
   ::::
:::::

{anchor}`vocab-1`

:::{vocab}
:size: full

\: **Expressions** and **Values**

{ap-standard}`AAP-2.B.3, AAP-2.B.4`

- An **expression** is a either a constant value (such as "4" or "winter") or a call to a reporter block including its inputs (such as ![number](../../../../img/2-complexity/number.png), <img src="../../../../img/1-introduction/5+(4x3).png" alt="5 + (4 * 3)" class="nopadtb">, or ![join (who) ( ) (does what) ( ) (who)](../../../../img/2-complexity/join-who-doeswhat-who.png)).
- Expressions are evaluated to produce a *single* **value** (a value can be a number, a string, a sprite, a costume, a script, a list—anything). For example, <img src="../../../../img/1-introduction/5+(4x3).png" alt="5 + (4 * 3)" class="nopadtb"> will be evaluated to 17.
:::

{anchor}`exam-1`

:::::{ap-exam}
:size: full

{ap-standard}`AAP-3.E.1, AAP-3.E.2`

:::{div}
:class: pseudop

The expression ![pick random (1) to (10)](../../../../img/blocks/pick-random-1-to-10-full-size.png) would be written as `RANDOM(1, 10)` or ![RANDOM(1, 10)](../../../../img/1-introduction/random-blocktran.png). Every time you run this code, you will get a different random number between 1 and 10.
:::

::::{python-preview}
:::{dropdown} What would this look like in Python?
```python
from random import randint
randint(1, 10)
```

(Notice that the `random` library isn't loaded by default in Python and has to be imported. The `randint` function returns only integers. You can view the [Python documentation](https://docs.python.org/3/library/random.html) to learn more.)
:::
::::
:::::

::::::{for-you-to-do}
5. {anchor}`self-check-3`

   :::::{self-check}
   :standard: "AAP-3.E"

   ::::{sidenote}
   :size: big

   :::{dropdown} Click for a review of odd and even numbers.
   An **even** number is an integer that is divisible by 2 (such as 2, 14, 0, -4, -6, -28, and -176).

   In contrast, **odd** numbers are integers *not* divisible by 2 (such as 1, 3, 9, 17, -5, -33, and -221).
   :::
   ::::

   Which expression will return a random *even* number between 1 and 10?

   :::{choice} `RANDOM(2, 10)`
   `RANDOM(2, 10)` will return 2, 3, 4, 5, 6, 7, 8, 9, or 10.
   :::

   :::{choice} `2 * RANDOM(1, 5)`
   :correct:

   Correct! `RANDOM(1, 5)` will return 1, 2, 3, 4, or 5, and so `2 * RANDOM(1, 5)` will return 2, 4, 6, 8, or 10.
   :::

   :::{choice} `RANDOM(1, 10) / 2`
   `RANDOM(1, 10)` will return 1, 2, 3, 4, 5, 6, 7, 8, 9, or 10, and so `RANDOM(1, 10) / 2` will return ½, 1, 1&nbsp;½, 2, 2&nbsp;½, 3, 3&nbsp;½, 4, 4&nbsp;½, 5.
   :::

   :::{choice} `RANDOM(1, 5)`
   `RANDOM(1, 5)` will return 1, 2, 3, 4, or 5.
   :::
   :::::

   {anchor}`self-check-4`

   ::::{self-check}
   :standard: "AAP-3.E"

   Which expression will simulate the rolling of two dice?

   :::{choice} `RANDOM(1, 6) + RANDOM(1, 6)`
   :correct:

   Correct! `RANDOM(1, 6)` will return 1, 2, 3, 4, 5, or 6 with equal probability, simulating one die, and so `RANDOM(1, 6) + RANDOM(1, 6)` will return 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, or 12 with the same probability as two dice.
   :::

   :::{choice} `2 * RANDOM(1, 6)`
   You have the right idea, using `RANDOM(1, 6)` for the roll of a single die. But this expression doesn't roll two dice; it rolls one die and doubles the result. So `2 * RANDOM(1, 6)` will only return 2, 4, 6, 8, 10, or 12.
   :::

   :::{choice} `RANDOM(2, 12)`
   `RANDOM(2, 12)` will return 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, or 12 equally often. Do you score 2 rolling two dice as often as you score 6?
   :::

   :::{choice} `RANDOM(1, 12)`
   Can you score a total of 1 by rolling two dice?
   :::
   ::::

6. Create a new block <img src="../../../../img/1-introduction/complicated-gossip.png" alt="complicated gossip" class="nopadtb"> that is similar to `gossip` but that uses `more complicated who` instead of `who`. (You can choose which `who` to replace, or you could replace both.)

7. Change the script for Sprite to use `complicated gossip` instead of `gossip`. Run your code, and fix any problems. ![Save your work](../../../../img/icons/save-now.png)
::::::

## Making a Block Call Itself

:::{for-you-to-do}
8. Edit `more complicated who`. Replace *one* of the `who` blocks with a fresh copy of `more complicated who` that you drag in from the palette. Click `more complicated who` enough times to see how it has changed.

9. ![Write Out Your Thoughts](../../../../img/icons/write-out-thoughts.png) Describe the change in behavior, and explain what you think is causing it.

   {ap-standard}`CRD-2.B`
:::

:::{if-time}
10. Make Sprite(2) occasionally give a more complicated reply.
:::

:::{endnote}
Purple "Take It Further" boxes have more challenging activities that are *not required*. If you finish everything else on the page early, try these instead of jumping ahead to the next page.
:::

::::{take-it-further}
:::{div}
:class: list-upper-alpha

1. Make `more complicated who` give the more complicated response three out of four times instead of one out of four times.
2. What happens when you try it out? Was it what you expected? Explain why it happened.
:::
::::
