# Lab 1: Trees

::::{self-check}
:::{div}
:class: additional-info

from [**Lab 1, Page 3**](1-trees/3-tree-input-self-check.md#self-check-1)
:::

```{image} ../../../img/7-recursion/tree-level5.jpg
:alt: "A tree with trunk and four levels of branches"
:class: imageRight noshadow
```

If this picture is drawn, what number must be in the {var}`level` input slot of the `tree` procedure?

:::{choice} 6
How many different sizes of line segment are in the picture?
:::

:::{choice} 1
How many different sizes of line segment are in the picture?
:::

:::{choice} 5
:correct:

Nice! There are indeed five different levels present in the tree.
:::

:::{choice} 4
How many different sizes of line segment are in the picture?
:::
::::

::::{self-check}
:::{div}
:class: additional-info

from [**Lab 1, Page 3**](1-trees/3-tree-input-self-check.md#self-check-2)
:::

What would happen if you changed the input {var}`size` to be -100? (Don't use Snap!. The point is to think about it.)

:::{choice} The program will never stop running and a lot of different branches will be drawn.
The program will stop. Try running walking through the function step-by-step using the given inputs.
:::

:::{choice} It will never stop running and only a single branch will be drawn.
The program will stop. Try running walking through the function step-by-step using the given inputs.
:::

:::{choice} It will work just as if the {var}`size` were positive 100.
Not quite. What happens when we plug in a negative value to the `move` block?
:::

:::{choice} The image will be flipped upside down but will otherwise look the same.
:correct:

Nice! Inputting negative values to the move block will make the sprite move *backwards*.
:::

:::{choice} Nothing will be drawn.
Something will be drawn. Try running walking through the function step-by-step using the given inputs.
:::
::::

::::{self-check}
:::{div}
:class: additional-info

from [**Lab 1, Page 3**](1-trees/3-tree-input-self-check.md#self-check-3)
:::

What would happen if you changed the input {var}`level` to be -4? (Don't use Snap!. The point is to think about it.)

:::{choice} The program will never stop running, but it will draw a tree-looking tree with more and more smaller and smaller branches.
It's true that the program will never stop running. Try walking through the code step-by-step to see exactly what it draws.
:::

:::{choice} It will never stop running, and the picture will be a leftward spiral with the sprite spinning around in midair.
:correct:

Correct! The function will never hit the `level = 1` case, and will only ever make the left-branch call to itself.
:::

:::{choice} It will work just as if the {var}`level` were positive 4.
Will the recursion ever reach level 1?
:::

:::{choice} The image will be flipped upside down but will otherwise look the same.
Does the {var}`level` input affect the `move` blocks?
:::

:::{choice} Nothing will be drawn.
Something will be drawn.
:::
::::

::::{self-check}
:::{div}
:class: additional-info

from [**Lab 1, Page 4**](1-trees/4-tree-variations-self-check.md#self-check-1)
:::

```{image} ../../../img/7-recursion/tree-variation-slanted.jpg
:alt: "Tree with trunk and four levels of branches swaying to the left"
:class: imageRight noshadow
```

What was changed in the code?

:::{choice} The turn amount between branches
:correct:

Correct!
:::

:::{choice} The scaling factor (how much the length decreases each time)
Notice how the branches are now tilted differently from those in the original image.
:::

:::{choice} Additional recursive calls to the function and additional `turn` blocks
There are still the same number of branches at each stage.
:::
::::

::::{self-check}
:::{div}
:class: additional-info

from [**Lab 1, Page 4**](1-trees/4-tree-variations-self-check.md#self-check-2)
:::

```{image} ../../../img/7-recursion/tree-variation-extra-branches.jpg
:alt: "Tree with four branches instead of two splitting at each level"
:class: imageRight noshadow
```

What was changed in the code?

:::{choice} The turn amount between branches
We did change angles here, but those are not the only changes we made. Where did those extra branches come from?
:::

:::{choice} The scaling factor (how much the length decreases each time)
The branch lengths look pretty similar to the original.
:::

:::{choice} Additional recursive calls to the function and additional `turn` blocks
:correct:

Correct! There are now five recursive calls (branches).
:::
::::

::::{self-check}
:::{div}
:class: additional-info

from [**Lab 1, Page 4**](1-trees/4-tree-variations-self-check.md#self-check-3)
:::

```{image} ../../../img/7-recursion/tree-variation-longer-and-longer-branches.jpg
:alt: "Tree with longer and longer branches"
:class: imageRight noshadow
```

What was changed in the code?

:::{choice} The turn amount between branches
The angles look pretty similar to the original.
:::

:::{choice} The scaling factor (how much the length decreases each time)
:correct:

Right! At each stage, the branches are getting longer.
:::

:::{choice} Additional recursive calls to the function and additional `turn` blocks
There are the same number of branches, and the angles haven't changed.
:::
::::

::::{self-check}
:::{div}
:class: additional-info

from [**Lab 1, Page 4**](1-trees/4-tree-variations-self-check.md#self-check-4)
:::

```{image} ../../../img/7-recursion/tree-variation-same-size-branches.jpg
:alt: "Tree with same-size branches"
:class: imageRight noshadow
```

What was changed in the code?

:::{choice} The turn amount between branches
The angles look pretty similar to the original.
:::

:::{choice} The scaling factor (how much the length decreases each time)
:correct:

Right! At each stage, the branches are staying the same length, rather than shrinking.
:::

:::{choice} Additional recursive calls to the function and additional `turn` blocks
There are the same number of branches, and the angles haven't changed.
:::
::::

::::{self-check}
:::{div}
:class: additional-info

from [**Lab 1, Page 4**](1-trees/4-tree-variations-self-check.md#self-check-5)
:::

```{image} ../../../img/7-recursion/tree-variation-right-angle-branches.jpg
:alt: "Tree with right angle branches"
:class: imageRight noshadow
```

What was changed in the code?

:::{choice} The turn amount between branches
:correct:

Correct! The turning angles are 90 degrees in this case.
:::

:::{choice} The scaling factor (how much the length decreases each time)
It's a bit hard to tell, but the scale factor is the same as the original.
:::

:::{choice} Additional recursive calls to the function and additional `turn` blocks
There are the same number of branches in this tree.
:::
::::
