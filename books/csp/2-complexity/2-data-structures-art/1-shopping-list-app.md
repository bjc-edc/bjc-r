# Shopping List App

:::{todo}
Add somewhere: "you can double-click on a list watcher to open it in a dialog box which you can then keep around..." --Jens SnapCon 2023
:::

:::{learn}
**In this lab,** you will create tools for storing and accessing data.

**On this page,** you will create a shopping list app.
:::

:::{sidenote}
:size: big

Some programming languages use the word *array* instead of *list*.
:::

Many computer applications—contact lists, playlists, calendars, reminders—involve manipulating *lists* of information using tools that search, sort, or change the items on the list. You've worked with lists before as you customized the gossip project.

{anchor}`exam-1`

::::::{ap-exam}
:size: full

{ap-standard}`AAP-1.C.1 second sentence, AAP-1.D.7`

:::::{div}
:class: pseudop

::::{python-preview}
:::{dropdown} What would this look like in Python?
```python
["Señora", "Ms. C", "my cat", "Hannah", "Jake"]
```
:::
::::

The list expression ![list{Señora, Ms. C, my cat, Hannah, Jake}](../../../../img/1-introduction/list-from-who.png) would be written as `[Señora, Ms. C, my cat, Hannah, Jake]`. The items are positioned in the list in the order they appear in the text: "Señora" has index 1, "Ms. C" has index 2, and so on.
:::::
::::::

:::::{for-you-to-do}
```{image} ../../../../img/icons/pair-programming-swap-reminder.png
:alt: "Remember to Do Pair Programming Swaps"
:class: imageRight
```

1. [![Click here to load a starter project. Then save it.](../../../../img/icons/load-save.png)](snap:prog/2-complexity/U2L2-ShoppingList.xml) This project contains button costumes for the sprites that the user will click to control the items on their shopping list.

   ::::{endnote}
   :::{dropdown} Click for a video showing how this might look.
   ```{image} ../../../../img/3-lists/shopping-list-project-v3.gif
   :alt: "animation of shopping list app"
   :class: indent
   ```
   :::
   ::::

2. :::{sidenote}
   :size: big

   You learned how to initialize (create and set) a global variable on [Unit 2 Lab 1 Page 4: Keeping Score with Global Variables](../1-variables-games/4-keeping-score.md).
   :::

   {ap-standard}`AAP-1.C`

   Initialize a {var}`shopping list` variable to store the information.

   1. Make a global variable called {var}`shopping list`.

   2. Set {var}`shopping list` to an *empty* list (a list with nothing in it). You will need a ![list ()](../../../../img/blocks/list-full-size.png) block.

      :::{div}
      :class: narrower

      Use its left arrow to get rid of the input slot so that it looks like this: ![list](../../../../img/blocks/empty-list-block.png). That way, you will have an empty list rather than a list with one empty item.
      :::
:::::

{anchor}`exam-2`

::::::{ap-exam}
:size: full

{ap-standard}`AAP-1.D.7 bullet 2`

:::::{div}
:class: pseudop

::::{python-preview}
:::{dropdown} What would this look like in Python?
```python
shoppingList = []
```
:::
::::

The assignment instruction ![set (shopping list) to (list)](../../../../img/2-complexity/example-blank-list-assignment.png) would be written as `shoppingList ← []` or ![shoppingList ← \[\]](../../../../img/2-complexity/shoppinglist-empty-list-assignment-blocktran.png).
:::::

{ap-standard}`AAP-1.D.7 bullet 1`

:::::{div}
:class: pseudop

::::{python-preview}
:::{dropdown} What would this look like in Python?
```python
shoppingList = ["apples", "bread", "carrots", "rice", "pasta"]
```
:::
::::

The assignment instruction ![set (shopping list) to {apples, bread, carrots, rice, pasta}](../../../../img/2-complexity/example-list-assignment.png) would be written as `shoppingList ← [apples, bread, carrots, rice, pasta]` or ![shoppingList ← \[apples, bread, carrots, rice, pasta\]](../../../../img/2-complexity/shoppinglist-full-list-assignment-blocktran.png). (In this app, you'll want the `shopping list` to begin empty, and then the user will `add` or `insert` additional grocery items one at a time.)
:::::
::::::

## Adding Items to a List

{anchor}`vocab-1`

::::{vocab}
:size: big

\: **Element**

:::{comment}
AAP-1.C.2
:::

An **element** is another name for an item in a list. (If the same value is in the list twice, that counts as two different elements.) Each element has a unique *index* (position) in the list.
::::

You can use the ![insert (thing) at (1) of 'list input slot'](../../../../img/blocks/insert.png) or ![add (thing) to 'list input slot'](../../../../img/blocks/add.png) block to add elements to a list.

- `Insert` puts the new item *before* the place you specify.
- `Add` puts the item *after* the last existing item.

{ap-standard}`AAP-1.D.6`

Assigning a list to a variable lets you use one name to represent all the elements of a list as a unit.

{anchor}`exam-3`

::::::{ap-exam}
:size: full

{ap-standard}`AAP-2.N.1 bullet 4`

:::::{div}
:class: pseudop

::::{python-preview}
:::{dropdown} What would this look like in Python?
```python
shoppingList.insert(1, "tomatoes")
```

(In Python, the first item of a list is item number 0, so the second item is in position 1.)
:::
::::

![insert (tomatoes) at (2) of (shopping list)](../../../../img/2-complexity/insert-tomatoes-at-2-of-shopping-list.png) would be written as `INSERT(shoppingList, 2, "tomatoes")` or ![INSERT(shoppingList, 2, 'tomatoes')](../../../../img/2-complexity/insert-blocktran.png). See an example.

:::{dropdown} See an example.
```{image} ../../../../img/2-complexity/shopping-list-1.png
:alt: "{\"apples\", \"bread\", \"carrots\", \"rice\", \"pasta\"}"
:class: indent
```

<span style="font-size:1.5em;">→</span> ![{"apples", "tomatoes", "bread", "carrots", "rice", "pasta"}](../../../../img/2-complexity/shopping-list-2.png)
:::
:::::

{ap-standard}`AAP-2.N.1 bullet 5`

:::::{div}
:class: pseudop

::::{python-preview}
:::{dropdown} What would this look like in Python?
```python
shoppingList.append("tomatoes")
```
:::
::::

![add (tomatoes) to (shopping list)](../../../../img/2-complexity/add-tomatoes-to-shopping-list.png) would be written as `APPEND(shoppingList, "tomatoes")` or ![APPEND(shoppingList, 'tomatoes')](../../../../img/2-complexity/add-blocktran.png).

:::{dropdown} See an example.
```{image} ../../../../img/2-complexity/shopping-list-1.png
:alt: "{\"apples\", \"bread\", \"carrots\", \"rice\", \"pasta\"}"
:class: indent
```

<span style="font-size:1.5em;">→</span> ![{"apples", "bread", "carrots", "rice", "pasta", "tomatoes"}](../../../../img/2-complexity/shopping-list-3.png)
:::
:::::
::::::

::::{for-you-to-do}
{ap-standard}`AAP-2.N part a`

:::{sidenote}
:size: big

You've seen the `ask` and `answer` blocks on [Unit 2 Lab 1 Page 2: Checking the Player's Guess](../1-variables-games/2-checking-player-guess.md).

You've worked with multiple sprites on [Unit 1 Lab 2 Page 2: Making Programs Talk](../../1-introduction/2-gossip-and-greet/2-gossip.md).
:::

3. Write a script for the "Add Item" button sprite so that when that sprite is clicked, it will `ask` the user for a new item, and then put the user's `answer` in the grocery list.
4. Test your "Add Item" button several times and fix any problems.
::::

## Removing Items from a List

:::{for-you-to-do}
5. Write a script for the "Clear List" button sprite that asks the user if they're sure and then sets {var}`shopping list` back to an empty list.
6. Test your "Clear List" button and fix it if needed.
:::

You can also remove items from a list using ![delete (1) of 'list input slot'](../../../../img/blocks/delete.png). The `delete` block takes an item number and a list as input and it removes the item at that position from the list.

{anchor}`exam-4`

::::::{ap-exam}
:size: full

:::::{div}
:class: pseudop

{ap-standard}`AAP-2.N.1 bullet 6`

::::{python-preview}
:::{dropdown} What would this look like in Python?
```python
shoppingList.pop(1)
```
:::
::::

![delete item (2) of (shopping list)](../../../../img/2-complexity/delete-item-2-of-shopping-list.png) would be written as `REMOVE(shoppingList, 2)` or ![REMOVE(shoppingList, 2)](../../../../img/2-complexity/remove-blocktran.png).
:::::
::::::

:::{for-you-to-do}
7. Write a script for the "Delete Item" button sprite so that when that sprite is clicked, it will ask the user to "Enter the number of the grocery item you wish to delete," and then remove the item with that number from the grocery list.
8. Test your "Delete Item" button.
:::

{anchor}`exam-5`

:::::{ap-exam}
:size: full

::::{div}
:class: pseudop

The items in a list are *values*, so **you can use `item of` anywhere you can use any other expression**. For example:

{ap-standard}`AAP-2.N.1 bullets 2 and 3`

- You can assign a list item to a variable. On the exam...

  :::{dropdown} On the exam...
  - ![set (my favorite food) to item (3) of (shopping list)](../../../../img/2-complexity/assigning-element-to-variable.png) would be written as `myFavoriteFood ← shoppingList[3]` or ![myFavoriteFood ← shoppingList\[3\]](../../../../img/2-complexity/assigning-element-to-variable-blocktran.png)
  :::

- You can assign *any* value to a list item (a number, a string, a sprite, a costume, a script, another list, etc.). On the exam...

  :::{dropdown} On the exam...
  - ![replace item (2) of (shopping list) with (your favorite food)](../../../../img/2-complexity/assigning-variable-to-element.png) would be written as `shoppingList[2] ← yourFavoriteFood` or ![shoppingList\[2\] ← yourFavoriteFood](../../../../img/2-complexity/assigning-variable-to-element-blocktran.png).
  - ![replace item (1) of (shopping list) with (item (3) of (shopping list))](../../../../img/2-complexity/assigning-element-to-element.png) would be written as `shoppingList[1] ← shoppingList[3]` or ![shoppingList\[1\] ← shoppingList\[3\]](../../../../img/2-complexity/assigning-element-to-element-blocktran.png).
  :::
::::
:::::

{anchor}`exam-6`

:::::{ap-exam}
:size: full

When you run this script in Snap!, the second line of code assigns to {var}`shopping list 2` the value of {var}`shopping list` (that is, the same list, not a copy). So, the third line of code modifies *both* variables:

```{image} ../../../../img/2-complexity/example-list-by-reference.png
:alt: "set(shopping list) to (list(apple)(banana)) set(shopping list 2) to (shopping list) add (carrot) to (shopping list)"
:class: indent
```

```{image} ../../../../img/2-complexity/example-list-by-reference-stage.png
:alt: "shopping list watcher showing the contents of the variable to be apple, banana, carrot; and the shopping list 2 watcher showing the contents of the variable to be apple, banana, carrot"
:class: indent
```

{ap-standard}`AAP-1.D.7 bullet 3, AAP-2.N.2`

:::{div}
:class: pseudop

However on the exam, the statement `shoppingList2 ← shoppingList` makes a *copy* of the list. So modifying one of them *does not* modify the other.
:::

The rules for how to use lists and how they behave differ depending on the programming language you are using.

::::{python-preview}
:::{dropdown} What would this look like in Python?
```python
shoppingList1 = ["apple", "banana"]
shoppingList2 = shoppingList1
shoppingList1.append("carrot")

```
:::
::::
:::::
