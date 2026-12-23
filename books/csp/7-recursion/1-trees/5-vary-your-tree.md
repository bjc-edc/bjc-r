# Vary Your Tree

:::{learn}
**On this page,** you will make experiment freely with the `tree` procedure to see how you can modify the appearance of the result.

```{image} ../../../../img/7-recursion/thicktree.png
:alt: "tree with thick trunk"
:class: indent
```

![a fifth random tree with random branch lengths and angles](../../../../img/7-recursion/random-tree5.jpg)
:::

:::{todo}
BRIAN TO INVESTIGATE

[Comments and request by Tim Matthies at Piazza](https://piazza.com/class/h8yx482idav52y?cid=1993) about how to improve this page such as including animated gifs for each task.

[Tim Matthies at Piazza](https://piazza.com/class/h8yx482idav52y?cid=2004) requesting solutions for this gravity version but also for the rest of Unit 7,8.
:::

:::::{for-you-to-do}
1. Experiment! Try varying your tree in the following ways:

   - Change the turn angle.
   - Change the scale factor.
   - Change the number of branches at each level.
   - Change the branching *structure*. For example, trees can have branches along the trunk <img src="../../../../img/7-recursion/tree-with-five-branches.png" alt="tree with two branches at different locations along trunk and three branches at top" class="noshadow" height="150"> or even a bent trunk <img src="../../../../img/7-recursion/tree-with-bent-trunk.png" alt="tree with trunk bending to the right by 5 degrees at each place where branches emerge" class="noshadow" height="165">.

   ::::{todo}
   Brian thinks this is useless and confusing.

   :::{endnote}
   When you use more complicated structures or bend the trunk, returning the sprite to its original position—maintaining state transparency—becomes more of a nuisance. Instead of undoing each move and turn step by step, you can record the starting position like this

   ```{image} ../../../../img/7-recursion/set-sprite-state.png
   :alt: "script variables(sprite state); set(sprite state) to (sprite pos and direction); set pen color to (brown)"
   :class: indent
   ```

   using a block like this

   ```{image} ../../../../img/7-recursion/sprite-pos-and-direction.png
   :alt: "sprite pos and direction{report(list{x position, y position, direction})}"
   :class: indent
   ```

   and build a `return sprite to state` block that returns the sprite to its original position.

   ```{image} ../../../../img/7-recursion/return-sprite.png
   :alt: "return sprite to state (sprite state)"
   :class: indent
   ```
   :::
   ::::

2. Change the pen thickness between levels, so that the trunk is really thick and the leaves are thin.

   ```{image} ../../../../img/7-recursion/thicktree.png
   :alt: "tree with thick trunk"
   :class: indent noshadow
   ```

3. Make a brown trunk and branches and green leaves.

   :::{sidenote}
   You do not have to get it exactly like the picture.
   :::

   ```{image} ../../../../img/7-recursion/leafytree.png
   :alt: "realistic tree"
   :class: indent noshadow
   ```

   :::{endnote}
   You might have found the green leaves harder to debug than the varying thickness. If so, what went wrong with drawing the leaves green? Why didn't the same problem come up for the thickness?
   :::
:::::

::::{if-time}
4. Put some randomness in the choice of angles and/or scaling factors. Here are some examples:

   :::{div}
   :class: center

   ![a random tree with random branch lengths and angles](../../../../img/7-recursion/random-tree1.jpg) ![a second random tree with random branch lengths and angles](../../../../img/7-recursion/random-tree2.jpg) ![a third random tree with random branch lengths and angles](../../../../img/7-recursion/random-tree3.jpg)
   :::

   :::{div}
   :class: center

   ![a fourth random tree with random branch lengths and angles](../../../../img/7-recursion/random-tree4.jpg) ![a fifth random tree with random branch lengths and angles](../../../../img/7-recursion/random-tree5.jpg) ![a sixth random tree with random branch lengths and angles](../../../../img/7-recursion/random-tree6.jpg)
   :::

5. Make a forest by planting varied trees randomly on the stage.

   ```{image} ../../../../img/7-recursion/forest.png
   :alt: "forest of trees"
   :class: indent
   ```

6. [Search](https://duckduckgo.com/?q=fractals+in+nature&iax=images&ia=images) for images of fractals in nature.
::::

::::{take-it-further}
:::{div}
:class: list-upper-alpha

1. In nature, gravity affects how plants grow. Here is an example of the tree fractal that uses a `gravity` block to weigh down the branches roughly the way gravity would. This tree's branching structure looks like <img src="../../../../img/7-recursion/tree-with-bent-trunk.png" alt="tree with trunk bending to the right by 5 degrees at each place where branches emerge" height="165">. The image below shows what happens when we add gravity. Experiment with this idea or work on whatever alternative you find interesting and beautiful.

   ```{image} ../../../../img/7-recursion/tree-with-gravity.jpg
   :alt: "Tree with gravity"
   :class: indent
   ```

   ```{image} ../../../../img/7-recursion/gravity-block.png
   :alt: "gravity(strength#){point in direction(direction+sin of (direction)*strength)}"
   :class: indent
   ```
:::
::::
