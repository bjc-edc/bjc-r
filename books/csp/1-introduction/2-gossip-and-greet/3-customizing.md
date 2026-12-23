# Customizing and Debugging

:::{learn}
**On this page,** you will edit the word lists used by the sprites and debug any problems.
:::

::::::{for-you-to-do}
1. Open your U1L2-Gossip project. Edit these three reporter blocks to change the phrases that the program uses. (See the instructions in the box below.) Be creative and funny but thoughtful.

   ```{image} ../../../../img/1-introduction/who.png
   :alt: "who block"
   :class: indent
   ```

   ![does what block](../../../../img/1-introduction/does-what.png) ![who2 block](../../../../img/1-introduction/who2.png)

   :::::{div}
   :class: narrower

   **How to Edit a Block**

   :::{div}
   :class: list-lower-alpha

   1. **Find the block** in the scripting area or the colored palettes on the left.
   2. **Control-click** (or right-click) on the block and choose "edit..."
   3. **Make changes** to the block's internal code. (Instructions are already inside these blocks.)
   4. **Click OK** when you're satisfied. (Or click "Cancel" if you don't want to make changes.)
   :::

   ::::{endnote}
   :::{todo}
   Brian, you need to redo this video with the plus signs on and with the space before the 2 in `who 2` (start from the starter file, please). --MF, 6/15/20
   :::

   :::{dropdown} Click for a video of these steps of how to edit a block.
   ![How to edit a block](../../../../img/1-introduction/U1ImageVideoAddendum_img/U1L2P2-EditABlock.gif)
   :::
   ::::
   :::::
::::::

::::{endnote}
:::{dropdown} Why do these blocks use <img src="../../../../img/blocks/report.png" alt="report ()" class="nopadtb">? Why not just use ![say ()](../../../../img/blocks/say-empty-full-size.png)?
The `report` and `say` blocks mean very different things. `Report` tells something to the computer, and that value can be used as input to another block, such as the `join` block inside `gossip`. `Say` just shows a value to the user in a speech bubble.
:::
::::

{anchor}`vocab-1`

:::::{vocab}
:size: full

\: **Lists**, **Strings**, and **Concatenation**

- {ap-standard}`AAP-1.C.1 first sentence`

  ::::{sidenote}
  :size: big

  :::{dropdown} What does "ordered" mean?
  It doesn't mean that the items have to appear in alphabetical or numeric order. It just means that ![(list a b)](../../../../img/1-introduction/list-a-b.png) is a different list from ![(list b a)](../../../../img/1-introduction/list-b-a.png).
  :::
  ::::

  A **list** is an ordered sequence of items. You've seen this example:

  ```{image} ../../../../img/1-introduction/list-from-who-result.png
  :alt: "list{Senora, Ms. C, my cat, Hannah, Jake}"
  :class: indent
  ```

- {ap-standard}`AAP-2.D.1, AAP-2.D.2`

  The items of this list are *strings*. A **string** is a sequence of characters (letters, digits, punctuation, etc.). A **substring** is just a piece of some existing string. For example, "Hanna," "anna", and "nnah" are each substrings of the string "Hannah." (The empty string as well as the original string are both also substrings.)

- To **concatenate** strings means to make a bigger string by connecting two or more smaller strings. In Snap!, the <img src="../../../../img/blocks/join()().png" alt="join () ()" class="nopadtb"> block lets you concatenate strings.
:::::

::::{for-you-to-do}
{anchor}`vocab-2`

:::{vocab}
:size: big

\: **Debugging**

The process of testing, finding problems, and fixing them is called **debugging**.
:::

2. Make sure your program works. Test each block as well as the program as a whole. If something doesn't work, don't go on without fixing it.

   ![Save your work](../../../../img/icons/save-now.png)
::::

:::::{at-work}
:size: full

::::{div}
:class: imageRight

```{image} ../../../../img/atwork/Edith_Windsor.jpeg
:alt: "photo of Edith Windsor"
:class: noshadow
:height: 175px
```

:::{endnote}
<span class="small">Image Author Rex Block</span>
:::
::::

Edith Windsor (1929–2017) was an American LGBT (lesbian, gay, bisexual, and transgender) rights activist and a technology manager at IBM, where she was hired after receiving a master's degree in mathematics in 1957 from New York University. At IBM, Windsor focused on operating systems and computers progressing natural language (human language). Windsor was known around IBM for her "top-notch debugging skills" and was promoted to senior technical and management positions. She was the lead plaintiff in the 2013 Supreme Court case *United States v. Windsor*, which overturned Section 3 of the Defense of Marriage Act and was considered a landmark legal victory for the same-sex marriage movement in the United States.

[Learn More](https://en.wikipedia.org/wiki/Edith_Windsor)
:::::

:::::{for-you-to-do}
3. {anchor}`self-check-1`

   ::::{self-check}
   :standard: "AAP-2.D"

   Which ***two*** of the following sentences could be reported by `gossip`?

   ```{image} ../../../../img/1-introduction/gossip-definition.png
   :alt: "gossip: (report (join (who) ( ) (does what) ( ) (who)))"
   :class: indent
   ```

   :::{endnote}
   For reference:

   ```{image} ../../../../img/1-introduction/who-block-definition.png
   :alt: "who reporter block definition: report (item (random) of (list (Señora) (Ms. C) (my cat) (Hannah) (Jake)))"
   :class: indent
   ```

   ```{image} ../../../../img/1-introduction/does-what-block-definition.png
   :alt: "does what reporter block definition: report (item (random) of (list (listened to) (loves) (ran away from) (helped) (is in a band with)))"
   :class: indent
   ```
   :::

   :::{choice} Señora and Ms. C helped.
   It's true that there are two people (two "who"s) and one action (one "does what"), but they aren't in the right order. Also, the word "and" isn't anywhere in the program.
   :::

   :::{choice} Señora ran away from my cat.
   :correct:

   Correct! This follows the pattern: "who," "does what," "who."
   :::

   :::{choice} Hannah listened to Hannah.
   :correct:

   Correct! This follows the pattern: "who," "does what," "who."
   :::

   :::{choice} Jake helped.
   This sentence is missing the second "who."
   :::
   ::::

4. Change the costumes to anything you like.

   ::::{div}
   :class: narrower

   **Adding a Costume**

   :::{div}
   :class: list-lower-alpha

   1. In the sprite corral, select the sprite you want to give costumes to.
   2. Choose "Costumes..." from the File (<img src="../../../../img/1-introduction/file_button.png" alt="File button" height="1.5em">) menu.
   3. Choose a costume.
   4. Click "Import."
   5. Click "Cancel" to close the dialog box.
   :::
   ::::

   :::{endnote}
   You can use a photograph or picture from the Internet by dragging the image onto the Snap! window.
   :::

5. Fix any issues with your costumes.

   :::{div}
   :class: narrower

   **Adjusting a Costume**

   - You can change the size of your sprite using <img src="../../../../img/blocks/set-size-empty.png" alt="set size to ( ) %" class="nopadtb">.

   - You can change the position of your sprite using <img src="../../../../img/blocks/go-to-x-y.png" alt="go to x: () y: ()" class="nopadtb">.

   - You can change the direction your sprite is facing:

     ```{image} ../../../../img/1-introduction/point-in-direction-menu-showing.png
     :alt: "point in direction (270) with menu open showing right left, up, down, random"
     :class: indent
     ```
   :::
:::::

:::::{if-time}
6. Change the background on the Stage.

   ::::{div}
   :class: narrowblue

   **Adding a Stage Background**

   :::{endnote}
   Changing a stage background is almost like changing a costume.
   :::

   :::{div}
   :class: list-lower-alpha

   1. In the sprite corral, **select the stage.**
   2. Choose "Backgrounds..." from the File (<img src="../../../../img/1-introduction/file_button.png" alt="File button" height="1.5em">) menu.
   3. Choose a background.
   4. Click "Import."
   5. Click "Cancel" to close the dialog box.
   :::
   ::::
:::::
