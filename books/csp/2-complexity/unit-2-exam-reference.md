# Unit 2 On the AP Exam

## Lab 1: Games

:::::{ap-exam}
from [**Lab 1, Page 1**](1-variables-games/1-number-guessing-game.md#exam-1)

::::{python-preview}
:::{dropdown} What would this look like in Python?
```python
secretNumber = 7
```

(Python uses one equals sign to set the value of a variable.)
:::
::::

{ap-standard}`AAP-1.B.2`

:::{div}
:class: pseudop

![set (secret number) to (7)](../../../img/2-complexity/set-secret-number-to-7.png) would be written as `secretNumber ← 7` or <img src="../../../img/2-complexity/secret-number-assignment-blocktran.png" alt="a white rounded rectangle containing the text &#x27;secretNumber ← 7&#x27;" class="nopadtb">.
:::
:::::

:::::{ap-exam}
from [**Lab 1, Page 2**](1-variables-games/2-checking-player-guess.md#exam-1)

::::{div}
:class: pseudop

The code ![ask (Why did the chicken cross the road?) and wait; set (user response) to (answer)](../../../img/2-complexity/chicken-script.png) would be written as

:::{div}
:class: pre-container

`DISPLAY("Why did the chicken cross the road?") userResponse ← INPUT()`
:::

or ![a white rounded rectangle containing two smaller white rounded rectangles: The first one contains first the word 'DISPLAY' in all caps and then a smaller white rectangle containing the quoted text 'Why did the chicken cross the road?'. The second one contains the text 'userResponse ← INPUT()'](../../../img/2-complexity/chicken-script-blocktran.png).
::::

{ap-standard}`AAP-3.A.8, AAP-3.A.9`

:::{div}
:class: pseudop

Notice that the procedure `INPUT()` accepts the value from the user and returns that input value, which is then assigned to the variable `userResponse` with the `←` syntax. In Snap!, this is just like how `answer` accepts a value from the user and reports it, and that report is what the computer `set`s the variable {var}`user response` to.
:::

::::{python-preview}
:::{dropdown} What would this look like in Python?
```python
input = prompt("Why did the chicken cross the road?")
userResponse = input
```
:::
::::
:::::

::::::{ap-exam}
from [**Lab 1, Page 4**](1-variables-games/4-keeping-score.md#exam-1)

:::::{div}
:class: pseudop

::::{python-preview}
:::{dropdown} What would this look like in Python?
```python
score = score + 1
```
:::
::::

<img src="../../../img/2-complexity/change-score-by-1.png" alt="change (score) by (1)" class="nopadtb"> (which means ![set(score) to (score+1)](../../../img/2-complexity/set-score-to-score-plus-one.png)) would be written as `score ← score + 1` or ![score ← score + 1](../../../img/2-complexity/score-increment-blocktran.png).
:::::
::::::

::::{ap-exam}
from [**Lab 1, Page 5**](1-variables-games/5-choosing-avatar.md#exam-1)

{ap-standard}`AAP-2.N.1 bullet 1`

:::{div}
:class: pseudop

The list expression ![item (2) of (costumes)](../../../img/2-complexity/item-2-of-costumes.png) would be written as `costumes[2]` or ![costumes\[2\]](../../../img/2-complexity/accessing-blocktran.png). All three versions of this code would report/return the penguin costume (if only the AP language had costumes as a data type):

```{image} ../../../img/2-complexity/item-2-of-costumes-reporting-penguin.png
:alt: "item (2) of (costumes) reporting a picture of the penguin costume"
:class: indent
```
:::
::::

::::{ap-exam}
from [**Lab 1, Page 5**](1-variables-games/5-choosing-avatar.md#exam-2)

{ap-standard}`AAP-2.N.1 bullet 7`

:::{div}
:class: pseudop

The expression ![length of (words list)](../../../img/2-complexity/example-length.png) would be written as `LENGTH(wordsList)` or ![LENGTH(wordsList)](../../../img/2-complexity/length-blocktran.png).
:::
::::

## Lab 2: Making Lists

::::::{ap-exam}
from [**Lab 2, Page 1**](2-data-structures-art/1-shopping-list-app.md#exam-1)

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

The list expression ![list{Señora, Ms. C, my cat, Hannah, Jake}](../../../img/1-introduction/list-from-who.png) would be written as `[Señora, Ms. C, my cat, Hannah, Jake]`. The items are positioned in the list in the order they appear in the text: "Señora" has index 1, "Ms. C" has index 2, and so on.
:::::
::::::

::::::{ap-exam}
from [**Lab 2, Page 1**](2-data-structures-art/1-shopping-list-app.md#exam-2)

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

The assignment instruction ![set (shopping list) to (list)](../../../img/2-complexity/example-blank-list-assignment.png) would be written as `shoppingList ← []` or ![shoppingList ← \[\]](../../../img/2-complexity/shoppinglist-empty-list-assignment-blocktran.png).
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

The assignment instruction ![set (shopping list) to {apples, bread, carrots, rice, pasta}](../../../img/2-complexity/example-list-assignment.png) would be written as `shoppingList ← [apples, bread, carrots, rice, pasta]` or ![shoppingList ← \[apples, bread, carrots, rice, pasta\]](../../../img/2-complexity/shoppinglist-full-list-assignment-blocktran.png). (In this app, you'll want the `shopping list` to begin empty, and then the user will `add` or `insert` additional grocery items one at a time.)
:::::
::::::

::::::{ap-exam}
from [**Lab 2, Page 1**](2-data-structures-art/1-shopping-list-app.md#exam-3)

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

![insert (tomatoes) at (2) of (shopping list)](../../../img/2-complexity/insert-tomatoes-at-2-of-shopping-list.png) would be written as `INSERT(shoppingList, 2, "tomatoes")` or ![INSERT(shoppingList, 2, 'tomatoes')](../../../img/2-complexity/insert-blocktran.png). See an example.

:::{dropdown} See an example.
```{image} ../../../img/2-complexity/shopping-list-1.png
:alt: "{\"apples\", \"bread\", \"carrots\", \"rice\", \"pasta\"}"
:class: indent
```

<span style="font-size:1.5em;">→</span> ![{"apples", "tomatoes", "bread", "carrots", "rice", "pasta"}](../../../img/2-complexity/shopping-list-2.png)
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

![add (tomatoes) to (shopping list)](../../../img/2-complexity/add-tomatoes-to-shopping-list.png) would be written as `APPEND(shoppingList, "tomatoes")` or ![APPEND(shoppingList, 'tomatoes')](../../../img/2-complexity/add-blocktran.png).

:::{dropdown} See an example.
```{image} ../../../img/2-complexity/shopping-list-1.png
:alt: "{\"apples\", \"bread\", \"carrots\", \"rice\", \"pasta\"}"
:class: indent
```

<span style="font-size:1.5em;">→</span> ![{"apples", "bread", "carrots", "rice", "pasta", "tomatoes"}](../../../img/2-complexity/shopping-list-3.png)
:::
:::::
::::::

::::::{ap-exam}
from [**Lab 2, Page 1**](2-data-structures-art/1-shopping-list-app.md#exam-4)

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

![delete item (2) of (shopping list)](../../../img/2-complexity/delete-item-2-of-shopping-list.png) would be written as `REMOVE(shoppingList, 2)` or ![REMOVE(shoppingList, 2)](../../../img/2-complexity/remove-blocktran.png).
:::::
::::::

:::::{ap-exam}
from [**Lab 2, Page 1**](2-data-structures-art/1-shopping-list-app.md#exam-5)

::::{div}
:class: pseudop

The items in a list are *values*, so **you can use `item of` anywhere you can use any other expression**. For example:

{ap-standard}`AAP-2.N.1 bullets 2 and 3`

- You can assign a list item to a variable. On the exam...

  :::{dropdown} On the exam...
  - ![set (my favorite food) to item (3) of (shopping list)](../../../img/2-complexity/assigning-element-to-variable.png) would be written as `myFavoriteFood ← shoppingList[3]` or ![myFavoriteFood ← shoppingList\[3\]](../../../img/2-complexity/assigning-element-to-variable-blocktran.png)
  :::

- You can assign *any* value to a list item (a number, a string, a sprite, a costume, a script, another list, etc.). On the exam...

  :::{dropdown} On the exam...
  - ![replace item (2) of (shopping list) with (your favorite food)](../../../img/2-complexity/assigning-variable-to-element.png) would be written as `shoppingList[2] ← yourFavoriteFood` or ![shoppingList\[2\] ← yourFavoriteFood](../../../img/2-complexity/assigning-variable-to-element-blocktran.png).
  - ![replace item (1) of (shopping list) with (item (3) of (shopping list))](../../../img/2-complexity/assigning-element-to-element.png) would be written as `shoppingList[1] ← shoppingList[3]` or ![shoppingList\[1\] ← shoppingList\[3\]](../../../img/2-complexity/assigning-element-to-element-blocktran.png).
  :::
::::
:::::

:::::{ap-exam}
from [**Lab 2, Page 1**](2-data-structures-art/1-shopping-list-app.md#exam-6)

When you run this script in Snap!, the second line of code assigns to {var}`shopping list 2` the value of {var}`shopping list` (that is, the same list, not a copy). So, the third line of code modifies *both* variables:

```{image} ../../../img/2-complexity/example-list-by-reference.png
:alt: "set(shopping list) to (list(apple)(banana)) set(shopping list 2) to (shopping list) add (carrot) to (shopping list)"
:class: indent
```

```{image} ../../../img/2-complexity/example-list-by-reference-stage.png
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

:::::{ap-exam}
from [**Lab 2, Page 3**](2-data-structures-art/3-traversing-list.md#exam-1)

{ap-standard}`AAP-2.O.3`

::::{div}
:class: pseudop

:::{sidenote}
The procedure `goto()` isn't built in to the AP's language so it is written in lower case like other programmer-defined procedures.
:::

The script ![for each (point) of (my drawing) (go to (point))](../../../img/2-complexity/example-for-each-point.png) would be written as

:::{div}
:class: pre-container

`FOR EACH point IN myDrawing { goto(point) }`
:::

or ![FOR EACH point IN myDrawing { goto(point) }](../../../img/2-complexity/for-each-blocktran.png).
::::

::::{python-preview}
:::{todo}
Should we discuss that the `goto` procedure had to have been defined (as we do with the college board stuff just above and to the right?? --MF, 2/20/25
:::

:::{dropdown} What would this look like in Python?
```python
for each point in myDrawing:
    goto(point)

```
:::
::::
:::::

## Lab 3: Making Decisions

::::::{ap-exam}
from [**Lab 3, Page 1**](3-predicates/1-what-is-predicate.md#exam-1)

{ap-standard}`AAP-2.E.2`

:::::{div}
:class: pseudop

You may see these five relational operators: `=, >, <, ≥, ≤` as well as a sixth: `≠`, which means "not-equal" and reports `false` if the two inputs are equal and otherwise reports `true` (if they are not equal). When you write the ![() not equal ()](../../../img/2-complexity/not-equal.png) block, it will work like this:

::::{python-preview}
:::{dropdown} What would this look like in Python?
```python
3 != 4
```
:::
::::

```{image} ../../../img/2-complexity/not-equal-reporting-true.png
:alt: "(3) not equal (4) reporting true"
:class: indent
```

```{image} ../../../img/2-complexity/not-equal-reporting-false.png
:alt: "(3) not equal (3) reporting false"
:class: indent
```
:::::

These six relational operators all report a Boolean value (`true` or `false`).
::::::

::::{ap-exam}
from [**Lab 3, Page 2**](3-predicates/2-combining-predicates.md#exam-1)

{ap-standard}`AAP-2.F.1`

:::{div}
:class: pseudop

The ![() and ()](../../../img/blocks/and-full-size.png), ![() or ()](../../../img/blocks/or.png), and ![not ()](../../../img/blocks/not.png) blocks will appear as `AND`, `OR`, and `NOT` and will work exactly the same way as they do in Snap!.
:::
::::

## Lab 4: Making Computers Do Math

:::::{ap-exam}
from [**Lab 4, Page 1**](4-making-computers-do-math/1-mod-operator.md#exam-1)

::::{div}
:class: pseudop

:::{sidenote}
Different programming languages have different ways of handling negative inputs to the mod function. So you won't see any negative numbers used with mod on the exam.
:::

**The `mod` operator:** The expression <img src="../../../img/1-introduction/17-mod-5.png" alt="(17) mod (5)" class="nopadtb"> would be written as `17 MOD 5` on the exam. If you see an expression with variables as input to `mod`, such as `a MOD b`, you can assume that {var}`a` is zero or positive, and {var}`b` is strictly positive (because you can't divide by 0).
::::

{ap-standard}`AAP-2.B.5, AAP-2.C.1, AAP-2.C.2, AAP-2.C.3, AAP-2.C.4`

:::{div}
:class: pseudop

On the exam, you may see these four arithmetic operators: `+`, `-`, `*`, `/` (plus, minus, times, divide) as well as `MOD`. Arithmetic operators are part of most programming languages. (Most text languages use `*` rather than `×` for multiplication because `×` isn't on most keyboards, and because it looks too much like the letter x.)
:::

::::{python-preview}
:::{dropdown} What would this look like in Python?
```python
17 mod 5
```
:::
::::

{ap-standard}`AAP-2.L.2`

:::{div}
:class: pseudop

**Order of operations:** In a block language, the nesting of blocks determines the order of operations. For example, in <img src="../../../img/6-computers/3-times(5+4).png" alt="3 × (5 + 4)" class="nopadtb"> you can *see* that the `+` block is an input to the `×` block, so the expression means 3×(5+4). Similarly, <img src="../../../img/6-computers/(3-times-5)+4.png" alt="(3 × 5) + 4" class="nopadtb"> means (3×5)+4. In Snap!, it's as if there are parentheses around *every* operation. But in text languages, you can write `3 * 4 + 5` without parentheses, so they need the rules you learn in math class (multiplication before addition, and so on). The `mod` operator is like multiplication and division; it happens *before* addition and subtraction. So for example, `7 + 5 MOD 2 - 6` means `7 + 1 - 6`, which is, of course, 2.
:::

::::{python-preview}
:::{dropdown} What would this look like in Python?
```python
3 * (5 + 4)
(3 * 5) + 4

```
:::
::::
:::::

:::::{ap-exam}
from [**Lab 4, Page 1**](4-making-computers-do-math/1-mod-operator.md#exam-2)

{ap-standard}`AAP-2.H.2`

::::{sidenote}
:::{div}
:class: pseudop

The procedures `move()` and `turn_clockwise()` aren't built in to the AP's language so they are written in lower case like other programmer-defined procedures.
:::
::::

::::{div}
:class: pseudop

The conditional expression ![if (size > 15) {repeat (4) {move (size) steps, turn clockwise (90) degrees}}](../../../img/2-complexity/if-example-preview-fractal-art.png) would be written as

:::{div}
:class: pre-container

`IF(size > 15) { REPEAT 4 TIMES { move(size) turn_clockwise(90) } }`
:::

or ![IF(size > 15) { REPEAT 4 TIMES { move(size) turn clockwise(90) } }](../../../img/2-complexity/if-blocktran.png)
::::

As in Snap!, if the condition `(`{var}`size``) > 15` is `true`, the code inside the `if` statement runs; if the condition is `false`, the code does not run.

::::{python-preview}
:::{dropdown} What would this look like in Python?
```python
if size > 15:
    for i in range(0, 4):
        move(size)
        turn_clockwise(90)

```
:::
::::
:::::

::::::{ap-exam}
from [**Lab 4, Page 3**](4-making-computers-do-math/3-other-math-reporters.md#exam-1)

{ap-standard}`AAP-3.C.2`

:::{sidenote}
You saw the procedure definition for a command in [Unit 1 Lab 3 Page 4: Modify Your Pinwheel](../1-introduction/3-drawing/4-modify-your-pinwheel.md).
:::

:::::{div}
:class: pseudop

The definition for a reporter looks much like the definition for a command except that it includes a `RETURN` (like `report`). For example, this definition

:::{sidenote}
In many languages (including Snap!) variables must be *declared* in some way (in Snap!, you can click the "Make a variable" button or use the `script variables` block). But the AP's language doesn't include variable declarations, so you won't see them on the exam.
:::

```{image} ../../../img/2-complexity/square-roots-definition.png
:alt: "square roots of (number) {script variables (positive root), set (positive root) to ((sqrt) of (number))), report (list (positive root) ((-1) × positive root))"
:class: indent
```

would be written as

:::{div}
:class: pre-container

`PROCEDURE squareRoots(number) { positiveRoot ← sqrt(number) RETURN([positiveRoot, -1 * positiveRoot]) }`
:::

or ![square roots of (number) {script variables (positive root), set (positive root) to ((sqrt) of (number))), report (list (positive root) (() - positive root))](../../../img/2-complexity/square-roots-definition-blocktran.png)

{ap-standard}`AAP-3.A.7`

:::{div}
:class: pseudop

As with `report` in Snap!, when a `RETURN` statement is executed, the flow of control returns to the place in your code where the procedure was called, and the procedure returns the value of the expression inside the `RETURN` command or `report` block.
:::

::::{endnote}
:::{div}
:class: pseudop

Also, the procedure `sqrt` isn't built in to the AP's language so it is written in lower case like other programmer-defined procedures.
:::
::::
:::::

::::{python-preview}
:::{dropdown} What would this look like in Python?
```python
def squareRoots(number):
    positiveRoot = sqrt(number)
    report [positiveRoot, -1 * positiveRoot]

```

(Note that in Python, there's nothing like the `script variables` block. The first time you set a variable, it is automatically created.)
:::
::::
::::::

:::::{ap-exam}
from [**Lab 4, Page 3**](4-making-computers-do-math/3-other-math-reporters.md#exam-2)

{ap-standard}`AAP-2.H.3`

::::{div}
:class: pseudop

The conditional expression ![if (a > b) { report true } else { report (a = b) }](../../../img/2-complexity/ge-ifelse-no-hat.png) would be written as

:::{div}
:class: pre-container

`IF(a > b) { RETURN(true) } ELSE { RETURN(a = b) }`
:::

or ![IF(a > b) { RETURN(true) } ELSE { RETURN(a = b) }](../../../img/2-complexity/if-else-blocktran.png)
::::

:::{div}
:class: pseudop

As in Snap!, if the condition `a > b` is true, the code in first block of statements runs; if it is false, the code in second block of statements runs.
:::

::::{python-preview}
:::{dropdown} What would this look like in Python?
```python
if a > b:
    report True
else:
    report a == b

```

(Notice that Python uses two equals signs to check for equality.)
:::
::::
:::::
