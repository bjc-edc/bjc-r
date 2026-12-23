# Choosing a Costume

:::{learn}
In Click Alonzo, the game switched back and forth between two different versions of the Alonzo costume in order to tell the player whether they successfully clicked Alonzo. **On this page,** you will allow the user of your Click Alonzo program to choose the sprite's costume.
:::

::::{for-you-to-do}
1. :::{sidenote}
   You learned how to add costumes on [Unit 1 Lab 2 Page 3: Customizing and Debugging](../../1-introduction/2-gossip-and-greet/3-customizing.md).
   :::

   If it isn't open already, open your U2L1-ClickAlonzo project.

2. Set up what you need for this new version:

   1. Add several costumes.
   2. Delete the backwards-Alonzo costume.
   3. Remove the code in the program that changes the costume when you click the sprite.

3. Experiment with the <img src="../../../../img/blocks/switch-to-costume.png" alt="switch to costume []" class="nopadtb"> block using different inputs to switch the sprite's costume manually a few times.
::::

:::{take-note}
If *you're* playing your game and you want to change the costume, you can just choose the costume you want by name, in the `switch to costume` block's pulldown menu. But imagine you're giving this game to a non-programmer friend to play. You want to *program* the selection of a new costume inside the game, so your friend doesn't have to know anything about blocks.
:::

When you used `item of` before (for example, inside `who` and `does what`) , you were accessing items of the list *randomly*. But you can also select a specific item by specifying its *position*.

{anchor}`vocab-1`

:::{vocab}
:size: full

\: **Index**

The position number is called the **index** of the item in the list.

```{image} ../../../../img/3-lists/item-2-of-list-reporting.png
:alt: "item (2) of (list (apple) (cantaloupe) (banana)) reporting 'cantaloupe'"
:class: indent
```

In this list, 1 is the index of the item "apple," 2 is the index of the item "cantaloupe," and so on.

{ap-standard}`AAP-1.D.8`

In Snap! and on the AP exam, the index is always a whole number (1, 2, 3, 4, etc.). It is an error to use an index less than 1 or greater than the length of the list.
:::

Lists can contain anything: letters or words, costumes, other lists, or even blocks. You can use `my` to report a list of the costumes for your sprite.

:::{sidenote}
The `my` block looks like ![my (neighbors)](../../../../img/blocks/my-neighbors.png) until you select "costumes" from its drop-down menu.
:::

```{image} ../../../../img/2-complexity/my-costumes-reporting.png
:alt: "my (costumes) reporting a list of three costumes: a girl with an afro, a penguin, and a unicorn"
:class: indent
```

And you can use `item of` together with `my` to select a costume in a specific position in the list.

:::::{endnote}
::::{python-preview}
:::{dropdown} What would these look like in Python?
```python
costumes[1]
len(costumes)

```
:::
::::

Some blocks (such as `item of`) have input slots that expect a list. You can tell because the input slot looks kind of like a list:

```{image} ../../../../img/blocks/item.png
:alt: "item (1) of 'list input slot'"
:class: indent
```

```{image} ../../../../img/2-complexity/listpic.png
:alt: "picture of 2-item list"
:class: indent
```
:::::

::::{for-you-to-do}
4. {ap-standard}`AAP-2.N part a`

   Practice using the *index* of the costumes in your list to switch the sprite's costume a few times.

   :::{div}
   :class: narrower

   You can drag blocks into the input slot of `switch to costume` even though it's a drop-down menu.

   ```{image} ../../../../img/blocks/switch-to-costume.png
   :alt: "switch to costume []"
   :class: indent
   ```

   ```{image} ../../../../img/2-complexity/switch-to-costume(item-of).png
   :alt: "switch to costume (item (1) of 'list input slot')"
   :class: indent
   ```
   :::

5. {ap-standard}`AAP-2.N part a`

   :::{sidenote}
   You used `ask` and `answer` on [Unit 2 Lab 1 Page 2: Checking the Player's Guess](2-checking-player-guess.md).
   :::

   Modify your code so the player can select the sprite costume:

   :::{div}
   :class: list-lower-alpha

   1. Use a {var}`costumes` script variable to store the list of sprite costumes.
   2. Use <img src="../../../../img/blocks/show-variable-full-size.png" alt="show variable []" class="nopadtb"> to show the contents of that variable.
   3. `Ask` the player "Which costume number do you want?"
   4. Change to the costume with the index number in the player's `answer`.
   5. Hide the costume list.
   :::
::::

{anchor}`exam-1`

::::{ap-exam}
:size: full

{ap-standard}`AAP-2.N.1 bullet 1`

:::{div}
:class: pseudop

The list expression ![item (2) of (costumes)](../../../../img/2-complexity/item-2-of-costumes.png) would be written as `costumes[2]` or ![costumes\[2\]](../../../../img/2-complexity/accessing-blocktran.png). All three versions of this code would report/return the penguin costume (if only the AP language had costumes as a data type):

```{image} ../../../../img/2-complexity/item-2-of-costumes-reporting-penguin.png
:alt: "item (2) of (costumes) reporting a picture of the penguin costume"
:class: indent
```
:::
::::

:::::{for-you-to-do}
6. ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner.png) **Without using Snap!**, predict what each of the following expressions will report:

   1. ![length of ( list (pineapple) (strawberry) (kiwi) (mango))](../../../../img/2-complexity/list-length-quiz-list.png)

   2. ![length of ( join (pineapple) (strawberry) (kiwi) (mango))](../../../../img/2-complexity/list-length-quiz-join.png)

   3. ![length of ( list (list (pineapple) (strawberry) (kiwi)) (mango))](../../../../img/2-complexity/list-length-quiz-nested.png)

   4. {ap-standard}`AAP-2.N part b`

      ![length of (item (1) of (list (list (pineapple) (strawberry) (kiwi)) (mango)))](../../../../img/2-complexity/list-length-quiz-item-of-nested.png)

7. Experiment in Snap! to verify your predictions.

8. {anchor}`self-check-1`

   ::::{self-check}
   :standard: "AAP-2.N part b"

   Which of the following blocks will report **a list of length 3**?

   Choose **all** that apply.

   :::{choice} ![list (pineapple strawberry kiwi)](../../../../img/3-lists/check1length3c1.png)
   No, this makes a list of one item, even though it has more than a single word.
   :::

   :::{choice} ![item 3 of {pineapple, strawberry, kiwi}](../../../../img/3-lists/check1length3c4.png)
   No, item 3 of the list is the word "kiwi" which isn't a list at all.
   :::

   :::{choice} ![item 2 of {lemon, {pineapple, strawberry, kiwi}}](../../../../img/3-lists/check1length3c5.png)
   :correct:

   This is one of the two correct answers.
   :::

   :::{choice} ![list () (pineapple) ()](../../../../img/3-lists/check1length3c7.png)
   :correct:

   This is one of the two correct answers.
   :::
   ::::
:::::

{anchor}`exam-2`

::::{ap-exam}
:size: full

{ap-standard}`AAP-2.N.1 bullet 7`

:::{div}
:class: pseudop

The expression ![length of (words list)](../../../../img/2-complexity/example-length.png) would be written as `LENGTH(wordsList)` or ![LENGTH(wordsList)](../../../../img/2-complexity/length-blocktran.png).
:::
::::
