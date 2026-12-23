# Lab 2: Gossip

::::::{ap-exam}
from [**Lab 2, Page 2**](2-gossip-and-greet/2-gossip.md#exam-1)

{ap-standard}`AAP-3.A.6`

:::::{div}
:class: pseudop

::::{python-preview}
:::{dropdown} What would this look like in Python?
```python
print(gossip())
```
:::
::::

There is nothing exactly like <img src="../../../img/1-introduction/say-gossip.png" alt="say (gossip)" class="nopadtb"> or <img src="../../../img/1-introduction/say-gossip-for-3-secs.png" alt="say (gossip) for (3) secs" class="nopadtb"> on the AP Exam because they don't have sprites and speech balloons, but their way of showing this text to the user is `DISPLAY(gossip())` if it's written as text or <img src="../../../img/1-introduction/display(gossip).png" alt="a white rounded rectangle containing first the word &#x27;DISPLAY&#x27; in all caps and then a smaller white rectangle containing the word &#x27;gossip&#x27; in lower case" class="nopadtb"> if it's shown as blocks.
:::::

You won't have to be able to *write* code in this notation on the AP exam. You just have to be able to *read* it so you can answer questions about it.
::::::

:::::{ap-exam}
from [**Lab 2, Page 4**](2-gossip-and-greet/4-making-a-new-block.md#exam-1)

::::{python-preview}
:::{dropdown} What would this look like in Python?
```python
def double(number):
    return 2 * number

```
:::
::::

{ap-standard}`AAP-3.A.7, AAP-3.C.2`

- The procedure ![PROCEDURE double (x) { RETURN (2 * x) }](../../../img/1-introduction/double-block-definition.png) would be written as

  :::{div}
  :class: pre-container

  `PROCEDURE double(x) { RETURN(2 * x) }`
  :::

  or ![PROCEDURE double(x) { RETURN(2 * x) }](../../../img/1-introduction/double-blocktran.png).

  Many languages (and the AP CS Principles Exam) use `return` instead of `report` as the name of the command to give a value back at the end of a function call.

- The exam uses "value of a procedure" to mean the value the procedure returns when called. For example, "the value of `double(5)`" means 10.

  {ap-standard}`AAP-3.A.9`
:::::

:::::{ap-exam}
from [**Lab 2, Page 5**](2-gossip-and-greet/5-if-else.md#exam-1)

{ap-standard}`AAP-3.E.1, AAP-3.E.2`

:::{div}
:class: pseudop

The expression ![pick random (1) to (10)](../../../img/blocks/pick-random-1-to-10-full-size.png) would be written as `RANDOM(1, 10)` or ![RANDOM(1, 10)](../../../img/1-introduction/random-blocktran.png). Every time you run this code, you will get a different random number between 1 and 10.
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

## Lab 3: Modern Art with Polygons

::::::{ap-exam}
from [**Lab 3, Page 4**](3-drawing/4-modify-your-pinwheel.md#exam-1)

{ap-standard}`AAP-3.C.1, AAP-2.K.2`

:::::{div}
:class: pseudop

::::{python-preview}
:::{dropdown} What would this look like in Python?
```python
def pinwheel(number_of_branches):
    for i in range(0, number_of_branches):
        move(100)
        move(37)
        turn_clockwise(360 / number_of_branches)

```
:::
::::

The procedure definition for the custom `pinwheel` command

```{image} ../../../img/1-introduction/pinwheel-definition.png
:alt: "pinwheel, branches: (number of branches) { repeat(number of branches) { move (100) steps move (-37) steps turn clockwise (360 / number of branches) degrees } }"
:class: indent
```

would be written as

:::{div}
:class: pre-container indent

```text
PROCEDURE pinwheel(numberOfBranches)
{
    REPEAT numberOfBranches TIMES
    {
        move(100)
        move(-37)
        turn_clockwise(360 / numberOfBranches)
    }
}
```
:::

or ![PROCEDURE pinwheel(numberOfBranches) { REPEAT numberOfBranches TIMES { move (100) move (-37) turn_clockwise (360 / numberOfBranches) } }](../../../img/1-introduction/pinwheel-blocktran-definition.png)
:::::

:::::{endnote}
:::{div}
:class: pseudop

The procedures `move()` and `turn_clockwise()` aren't built in to the AP's language so they are written in lower case like other programmer-defined procedures.
:::

::::{python-preview}
:::{dropdown} What would this look like in Python?
```python
def pinwheel(number_of_branches):
```
:::
::::

:::{div}
:class: pseudop

Notice that the hat block, <img src="../../../img/1-introduction/pinwheel-hat-block.png" alt="pinwheel, branches: (number of branches)" class="nopadtb">, would be written as `PROCEDURE pinwheel(numberOfBranches)`. The word `PROCEDURE` tells you that that line of the code is like a hat block; the variable name in the parentheses on that line is the input that the procedure takes.
:::
:::::
::::::

:::::{ap-exam}
from [**Lab 3, Page 4**](3-drawing/4-modify-your-pinwheel.md#exam-2)

::::{python-preview}
:::{dropdown} What would this look like in Python?
```python
pinwheel(6, 80, 20)
```
:::
::::

{ap-standard}`AAP-3.A.5`

:::{div}
:class: pseudop

This instruction <img src="../../../img/1-introduction/U1ImageVideoAddendum_img/U1L3-PinwheelwithInputs1.png" alt="setup; pinwheel, branches: (6) size: (80) backup: (20)" height="50"> would be written as `Pinwheel(6, 80, 20)` or <img src="../../../img/1-introduction/pinwheel-blocktran.png" alt="a white rounded rectangle containing first the word &#x27;PINWHEEL&#x27; in all caps and then a smaller white rectangle containing the inputs &#x27;6, 80, 20&#x27;" class="nopadtb">.
:::

You may hear people use the term "pseudocode" to refer to this pseudo-language used on the AP CS Principles exam, but it's *not* pseudocode. Pseudocode isn't a programming language at all, it's the use of normal human language to describe an algorithm.
:::::

## Lab 5: Follow the Leader

:::::{ap-exam}
from [**Lab 5, Page 2**](5-follow-the-leader/2-sprite-interaction.md#exam-1)

{ap-standard}`AAP-2.K.3`

::::{sidenote}
:size: big

:::{div}
:class: pseudop

The language used on the AP Exam doesn't allow spaces in names of inputs (such as {var}`number of fish`) or in programmer-defined procedures (such as `mouse y`, which isn't built into their language). So this example translates them to `numFish` and `MouseY()`.
:::

:::{div}
:class: pseudop

The reason for the `()` or box after `MouseY` is that `MouseY()` is a procedure call even though it doesn't take any inputs.
:::
::::

The script

```{image} ../../../img/1-introduction/example-repeat-until.png
:alt: "repeat until (mouse y < 0) {say (number of fish)}"
:class: indent
```

would be written as

:::{div}
:class: pre-container indent

```text
REPEAT UNTIL(mouseY() < 0)
{
    DISPLAY(numFish)
}
```
:::

or ![a gray rounded rectangle containing all of the following: on the first line, first the words 'REPEAT UNTIL' in all caps and then a smaller gray rounded rectangle containing 'mouseY () < 0' and on the second line, a white rounded rectangle with a smaller white rounded rectangle inside that contains first the word 'DISPLAY' in all caps and then a smaller white rectangle containing 'numFish'](../../../img/1-introduction/repeat-until-blocktran.png)

Remember, you don't need to learn to write the made-up language used on the AP exam. You just have to be able to read and answer questions about it.
:::::
