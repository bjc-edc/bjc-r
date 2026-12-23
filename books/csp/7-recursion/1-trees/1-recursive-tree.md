# Recursive Tree

:::{learn}
**In this lab,** you will create a tree-drawing program that uses recursion to draw the branches by drawing smaller and smaller trees.

**On this page,** you will explore nesting code for trees inside code for trees.
:::

The branching pattern on many plants has *fractal* structure: the smaller parts are like miniature copies of the whole plant.

{anchor}`vocab-1`

:::{vocab}
\: **Fractal**

A **fractal** is an infinite repeating pattern made up of copies (or slight variations) of the same shape. In this picture, the green branch is (essentially) the same shape as the entire picture.
:::

```{image} ../../../../img/7-recursion/greentree.gif
:alt: "fractal tree"
:class: indent noshadow
```

::::{for-you-to-do}
1. :::{div}
   :class: newProject

   <span class="text">"U7L1-Tree"</span>![Start a New Project called U7L1-Tree](../../../../img/icons/new-project-called.png)
   :::

2. Build the first level.

   1. Build a `tree 1` block. It looks simple, but things will get more complicated soon.

      ```{image} ../../../../img/7-recursion/tree1.png
      :alt: "tree 1, size: (size #) { move (size) steps move (-1 ✕ size) steps<br> }"
      :class: indent
      ```

   2. Point the sprite up, put the pen down, and run ![tree 1, size: (50)](<../../../../img/7-recursion/tree-1(50).png>). You should get a result like this:

      ```{image} ../../../../img/7-recursion/tree-level1.png
      :alt: "tree 1 result: Trunk of tree drawn"
      :class: indent noshadow
      ```

   3. ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner.png) Where does your sprite start? In what direction is it facing? Where does it stop?

3. :::{sidenote}
   Using `tree 1` to draw the branches in `tree 2` is using *abstraction*.
   :::

   Build a `tree 2` block that uses `tree 1` as its branches.

   :::{div}
   :class: indent borderless-table two-col

   ![tree 2, size: (size #) { move (size) steps turn counterclockwise (25) degrees tree 1, size: (size ✕ 0.65) turn clockwise (25) degrees turn clockwise(35) degrees tree 1 size: (size ✕ 0.85) turn counterclockwise (35) degrees move(-1 ✕ size) steps }](../../../../img/7-recursion/tree-2-script.png)

   ![tree 2, size: (50)](<../../../../img/7-recursion/tree-2(50).png>)

   ```{image} ../../../../img/7-recursion/tree-level2.jpg
   :alt: "tree 2 result: Trunk of tree and two branches drawn"
   :class: noshadow
   ```
   :::

4. ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner-mini.png) Describe exactly the position and direction of the sprite when the first `tree 1` stops running. Why is that essential for `tree 2` to work?
::::

{anchor}`vocab-2`

:::{vocab}
:size: full

\: **State Transparency**

**State transparency** means putting everything back exactly as it was when you started. It is especially important when blocks depend on other blocks. Usually, this means returning the sprite to the same position and direction and returning the pen to the same color and size.
:::

::::::{for-you-to-do}
5. Make a `tree 3` block that uses the `tree 2` block as branches.

   :::::{endnote}
   Right-click (or control-click on a Mac) a block to "duplicate" or "relabel" blocks to make these tasks much faster. Click for an example.

   ::::{dropdown} Click for an example.
   :::{comment}
   Needs better alt/title text. --MF, 6/18/20
   :::

   ```{image} ../../../../img/7-recursion/dup-and-relabel.gif
   :alt: "duplicate and relabel menu options"
   :class: indent
   ```
   ::::
   :::::

6. Make a `tree 4` block that uses the `tree 3` block as branches.

7. If you like, make a `tree 5` block that uses the `tree 4` block. Running ![tree 5 size:(50)](<../../../../img/7-recursion/tree-5(50).png>) should produce a result like this. ![Save your work](../../../../img/icons/save-mini.png)

   ```{image} ../../../../img/7-recursion/tree5.png
   :alt: "tree5 result: Tree with trunk and branches"
   :class: indent noshadow
   ```
::::::

These blocks all look essentially the same except that `tree 5` uses `tree 4`, while `tree 4` uses `tree 3`, and `tree 3` uses `tree 2`, etc. So it makes sense to wonder if we can replace all these blocks with a single `tree` block by using a variable for the number that changes.

{anchor}`vocab-3`

::::{vocab}
:size: full

\: **Recursion**

Using a procedure inside of itself is called **recursion**.

:::{endnote}
You learned about recursion on [Unit 3 Lab 1 Page 3: Using Abstraction to Nest Triangles](../../3-lists/1-abstraction/3-fractal-art-recursive.md).
:::
::::

:::{for-you-to-do}
8. This is the general idea for the *recursive* version. ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner-mini.png) What are the differences between this recursive tree script and the code for `tree 2` and `tree 3`, and why are these differences needed?

   ```{image} ../../../../img/7-recursion/tree-nobase.png
   :alt: "tree, level: (level #) size: (size #){ move (size) steps turn counterclockwise (25) degrees tree, level: (level - 1) size: (size ✕ 0.65) turn clockwise (25) degrees turn clockwise (35) degrees tree, level: (level - 1) size: (size ✕ 0.85) turn counterclockwise (35) degrees move(-1 ✕ size) steps }"
   :class: indent
   ```

9. Here is what happens if you run `tree, level: 9 size: 50`.

   ```{image} ../../../../img/7-recursion/treebug.gif
   :alt: "Tree drawing never terminates, stuck at a single branch"
   :class: indent noshadow
   ```

   It doesn't work. Try to debug the script. Consider building the code and running it yourself. ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner.png) What's going wrong?
:::
