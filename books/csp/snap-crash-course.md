# Snap! Crash Course

```{image} ../../img/ref-guide/repeat-example.png
:alt: "repeat (4) times { move (100) steps turn ↻ (90) degrees }"
:class: imageRight
```

Once you've learned how to program in one language (at least any language that your AP Computer Science Principles class would have used), it's *much* easier to learn another language. And Snap! will be especially easy to pick up quickly because it's all visual; you just snap blocks together, and you don't have to worry about any syntax (parentheses, commas, semicolons, quotation marks, etc.).

This page is designed to get you up and running in Snap! as quickly as possible. It will help you pick up Snap! quickly if you take the time to read (or at least skim) this whole page. Click the links below to learn about each topic.

## Getting Started in Snap!

:::{dropdown} Important Links
```{image} ../../img/course/snap-logo-large.png
:alt: "Snap! logo"
:class: imageRight
:height: 100px
```

- **[snap.berkeley.edu/run](https://snap.berkeley.edu/run)** – Snap! programming environment (**the most important link**)

- [Snap! Cheat Sheet](snap-cheat-sheet.md) – shows how each procedure on the AP CSP Exam Reference Sheet looks and is used in Snap!

- [Snap! Reference Manual](https://snap.berkeley.edu/snap/help/SnapManual.pdf) – many more details about Snap! than this brief crash course; you can also access this by clicking the Snap! logo in the upper left corner of any Snap! window:

  ```{image} ../../img/ref-guide/manual-menu.png
  :alt: "The menu that is normally hidden under the Snap! logo is now showing and the option 'Reference manual' is highlighted."
  :class: indent
  ```

- [snap.berkeley.edu](https://snap.berkeley.edu/) – Snap! community website with example projects, shared projects, and an online forum where Snap! programmers connect

- [Snap! Programming Environment](https://www.youtube.com/watch?v=R0tflxPP27w&feature=youtu.be) and [Tips for Using the Snap! Programming Environment](https://www.youtube.com/watch?v=YSsG0Iks8HM&feature=youtu.be) – Two videos that go through the basics of Snap!
:::

:::{dropdown} Creating a Snap! Account
You may want to create a Snap! account so you can save and access all your Snap! projects in the cloud. (You don't *need* an account; you could save all your Snap! projects on your own computer and drag them onto a Snap! window to load them.) Instructions for creating an account and logging in to and out of your Snap! account are in the first lab of the Beauty and Joy of Computing CSP curriculum:

- [Saving Snap! Projects](1-introduction/1-building-an-app/2-creating-a-snap-account.md)
:::

:::{dropdown} Saving and Loading Snap! Projects
To save a project, choose "Save" from the Snap! File menu, ![File menu button](../../img/1-introduction/file_button.png) (or press control-s).

To load a project, choose "Open..." from the Snap! File menu (or press control-o), select the project you wish to open, and click "Open." Always remember to save the project you were working on before opening a new one.
:::

::::{dropdown} The Snap! Interface
```{image} ../../img/1-introduction/interface.jpg
:alt: "image of the snap interface with the toolbar at the top labeled 'Tool Bar'; the palette running down the left side labeled 'Palette' and several of the blocks inside the palette labeled 'Blocks'; the central column (with a pair of blocks snapped together) labeled 'Scripting Area'; the white rectangle in the upper right but below the toolbar labeled 'Stage' and the arrowhead in the center of the stage saying 'Hello World!' labeled 'Sprite'; the gray rectangle in the lower right below the stage (which contains small copies of both the sprite and the stage) labeled 'Sprite Corral'"
:class: imageRight
```

- The **Toolbar** includes several menus, stage control buttons, and project control buttons. Click here to learn more about the buttons in the toolbar.

  :::{dropdown} Click here to learn more about the buttons in the toolbar.
  - The Snap! menu, <img src="../../img/course/snap-logo-large.png" alt="Snap! logo" height="30">, where you can find the detailed [Snap! Reference Manual](https://snap.berkeley.edu/snap/help/SnapManual.pdf)
  - The File Menu, ![File menu button](../../img/1-introduction/file_button.png), for loading and saving projects and loading libraries and sprite costumes and sounds
  - The Cloud menu, ![Cloud menu button](../../img/1-introduction/cloud_button.png), for logging in/out and changing your Snap! password
  - The Settings menu, ![Settings menu button](../../img/1-introduction/settings_button.png), for controlling the Snap! interface
  - The Visible Stepping button, ![Visible Stepping button](../../img/1-introduction/visible_stepping_button.png), for debugging your code by running it slowly or even one block at time
  - The Resize Stage button, ![Resize Stage button](../../img/1-introduction/screen-size_button.png), for controlling the size of the stage
  - The Presentation Mode button, <img src="../../img/sys/presentation-mode.png" alt="presentation mode button" class="nopadtb">, for switching between seeing a project code beside the stage (as shown at right) and seeing only the stage (presentation mode)
  - The Green Flag button, ![Green Flag button](../../img/1-introduction/green-flag_button.png), which starts any blocks that begin with a ![when green flag clicked](../../img/blocks/when-green-flag-clicked-full-size.png) block
  - The Pause button, ![Pause button](../../img/1-introduction/pause_button.png), which pauses the running of your code
  - The Stop button, ![Stop button](../../img/1-introduction/stop_button.png), which stops all scripts in your project
  :::

- ```{image} ../../img/1-introduction/motion-palette-categories.jpg
  :alt: "Palette categories: Motion, Looks, Sound, Pen, Control, Sensing, Operators, and Variables"
  :class: imageRight
  ```

  The **Palette** area includes eight menus (the palette category selector buttons are shown at right), where you will find all the blocks (procedures) in your project (built-in blocks, imported blocks, and custom blocks). Blocks appear in the palettes matching their color (except red and gray blocks which are in the orange "Variables" palette).

- The **Stage** is what users of your project see. One or more *sprites* (characters) live on and can talk and move around on the stage. Sprites begin with an arrowhead costume (as shown in the picture of the Snap! interface), but you can change a sprite's costume (the picture that it wears) by choosing "Costumes..." the Snap! File menu (![File menu button](../../img/1-introduction/file_button.png)).

- The **Scripting Area** is where you drag blocks from the palette and snap them together to build your code. Above the scripting area are three tabs that allow you to view and edit the Scripts, Costumes (or Backgrounds), and Sounds for the sprite (or the stage) that you have selected in the "Sprite Corral."

- The **Sprite Corral** lets you select the sprite (or the stage) you want to work with (either to write or to view code; to control the costumes or background; or to select, import, and record sounds).
::::

::::{dropdown} Sharing Projects
There are two primary ways to share your Snap! projects: sending an XML file containing a copy of your project; and creating a link to your active project file.

- **Exporting an XML file:** If you send someone an XML copy of your project, they will have a snapshot of your work at that day and time; if you make changes to your project, their copy will not change. (If they make changes to their copy, your project won't change.) To create an XML file, choose "Export project..." from the Snap! File menu (![File menu button](../../img/1-introduction/file_button.png)), and an XML file will download to your computer that you can share with others. They can then import that file in Snap! to see your project.

- **Importing an XML file:** The recipient must either drag the XML file into the Snap! window or choose "Import..." from the Snap! File menu and locate the file on their computer. Importing a project will close any project that is open in that Snap! window.

- **Creating a link:** If your project is saved in the Snap! cloud, you can "Share" it, which will make a URL (link) to your project. If you email someone that link, then they will be able to see your project and any changes that you make to it in the future (unless you "Unshare" it). They can't edit your project, but they can save a copy to their Snap! account and edit that. To create a link:

  1. Make sure your current project is saved, and then open the project you want to share.

  2. Then choose "Open..." from the File menu again, and select the project you want to share from the project list.

  3. Click "Share," and then click "Yes" to share. Then click "Cancel" to close the menu.

  4. The URL (the link) at the top of the browser window will have changed. Copy this new URL, and send it to someone else to share the project. Click for images that show where the URL is and how it changes.

     :::{dropdown} Click for images that show where the URL is and how it changes.
     ```{image} ../../img/1-introduction/url-before.png
     :alt: "Snap! window in browser with URL 'snap.berkeley.edu/snapsource/snap.html' circled in the location bar. The circle is labeled 'URL before sharing'"
     :width: 800px
     ```

     ```{image} ../../img/1-introduction/url-after.png
     :alt: "Snap! window in browser with URL 'snap.berkeley.edu/snapsource/snap.html#present:Username=bh&Proje...' circled in the location bar. The circle is labeled 'URL after sharing'"
     :width: 800px
     ```
     :::

- **"Unsharing" a link:** If you want an existing link to your project to stop working for other people, you can "unshare" it. To "unshare" a link:

  1. Choose "Open..." from the File menu , and select the project you want to unshare from the project list.
  2. Click "Unshare," and then click "Yes" to unshare. Then click "Cancel" to close the menu.
::::

## Code-Building Basics

::::{dropdown} Creating Scripts
In Snap!, you drag and attach blocks together to create your scripts. You can learn more about a particular block by right-clicking it (or control-clicking it on a Mac) and selecting "help..." which will bring up a little window with information about how the block works. You can also just click a block to see what it does. Click for an example of accessing the Help menu for a pen block.

:::{dropdown} Click for an example of accessing the Help menu for a pen block.
```{image} ../../img/ref-guide/context-menu.png
:alt: "right-click menu with entries 'help' and 'hide'"
:class: indent
```

```{image} ../../img/ref-guide/pen-help.png
:alt: "help screen for the SET PEN block"
:class: indent
```
:::

Every script you build in Snap! belongs either to a sprite or to the stage. Identifying words in block names such as "I" or "my" refer to that sprite or to the stage (depending on which one is selected in the sprite corral):

```{image} ../../img/ref-guide/my-costume-reporting-bear.png
:alt: "my (costume) reporting a small picture of a white bear waving"
:class: indent
```

```{image} ../../img/blocks/when-i-am-clicked.png
:alt: "when i am (clicked)"
:class: indent
```

Some blocks have little arrows that allow to you to control the inputs:

- Downward pointing arrows (<span style="font-family: Arial; font-size:.6em;">▼</span>) indicate drop-down menus with additional options:

  ```{image} ../../img/ref-guide/set-a-to-expression.png
  :alt: "set (a) to (expression)"
  :class: indent
  ```

  ```{image} ../../img/blocks/item.png
  :alt: "item (1) of 'list input slot'"
  :class: indent
  ```

  ```{image} ../../img/blocks/is-a-number.png
  :alt: "is ( ) a (number) ?"
  :class: indent
  ```

  ```{image} ../../img/blocks/key-space-pressed.png
  :alt: "key (space) pressed?"
  :class: indent
  ```

  If the downarrow is in a *white* box, as in the `item` block above, you can either choose from the menu or type your own value into the box. If the box is block-colored, you can only use the choices in the menu.

- Left/right arrows (<span style="font-family: Arial; font-size:.6em;">◀ ▶</span>) indicate that you can control the number of input slots:

  ```{image} ../../img/ref-guide/join-hello-world-reporting.png
  :alt: "join (hello ) (world) reporting 'hello world'"
  :class: indent
  ```

  ```{image} ../../img/blocks/script-variables(a).png
  :alt: "script variables (a)"
  :class: indent
  ```

  ```{image} ../../img/blocks/empty-list-block.png
  :alt: "list"
  :class: indent
  ```

  ```{image} ../../img/ref-guide/list-bananas-oranges-beans-rice.png
  :alt: "list (bananas) (oranges) (beans) (rice)"
  :class: indent
  ```
::::

:::{dropdown} Block Shapes: Procedures and Events
There are several different block shapes in Snap!, and they each have their own meaning and places they can be used:

- *Commands* have a rectangular, jigsaw-puzzle-piece shape. These are instructions that tell the computer to do something. They are designed to be snapped together one below another. Here are a few command procedures:

  ```{image} ../../img/blocks/go-to-x-y.png
  :alt: "go to x: ( ) y: ( )"
  :class: indent
  ```

  ```{image} ../../img/blocks/clear-full-size.png
  :alt: "clear"
  :class: indent
  ```

  ```{image} ../../img/blocks/set-empty.png
  :alt: "set ( ) to ( )"
  :class: indent
  ```

- *Reporters* have a rounded shape. These blocks report (return) a value. They can either be clicked to report a value to the programmer or be dropped into an input slot of another block, in which case they report a value to that other block. Here are a few reporter procedures and their current output values:

  ```{image} ../../img/ref-guide/x-position-reporting-103.png
  :alt: "x position reporting 103"
  :class: indent
  ```

  ```{image} ../../img/ref-guide/my-costume-reporting-bear.png
  :alt: "my (costume) reporting a small picture of a white bear waving"
  :class: indent
  ```

  ```{image} ../../img/ref-guide/3-times-7-reporting-21.png
  :alt: "(3) × (7) reporting 21"
  :class: indent
  ```

  ```{image} ../../img/ref-guide/list-bananas-oranges-beans-rice-reporting.png
  :alt: "list (bananas) (oranges) (beans) (rice) reporting the list [bananas, oranges, beans, rice]"
  :class: indent
  ```

  ```{image} ../../img/ref-guide/join-hello-world-reporting.png
  :alt: "join (hello ) (world) reporting 'hello world'"
  :class: indent
  ```

  - *Predicates* have a hexagonal shape. They are are a special kind of reporter that only reports `true` or `false`. They are used inside other blocks to help a program decide when to do something or what to report. Here are a few predicate procedures:

    ```{image} ../../img/blocks/greater-than.png
    :alt: "( ) > ( )"
    :class: indent
    ```

    ```{image} ../../img/blocks/pen-down-predicate.png
    :alt: "pen down?"
    :class: indent
    ```

    ```{image} ../../img/blocks/mouse-down-full-size.png
    :alt: "mouse down?"
    :class: indent
    ```

    ```{image} ../../img/blocks/is-a-number.png
    :alt: "is ( ) a (number) ?"
    :class: indent
    ```

    ```{image} ../../img/blocks/not.png
    :alt: "not 'predicate input slot'"
    :class: indent
    ```

    ```{image} ../../img/blocks/key-space-pressed.png
    :alt: "key (space) pressed?"
    :class: indent
    ```

    ```{image} ../../img/blocks/empty.png
    :alt: "is 'list input slot' empty?"
    :class: indent
    ```

    And here are a few blocks that take Booleans (`true` or `false`) as input:

    ```{image} ../../img/blocks/if-full-size.png
    :alt: "if 'predicate input slot' 'c-shaped input slot for instructions'"
    :class: indent
    ```

    ```{image} ../../img/blocks/keep.png
    :alt: "keep items 'predicate input slot' from 'list input slot'"
    :class: indent
    ```

    ```{image} ../../img/blocks/wait-until.png
    :alt: "wait until 'predicate input slot'"
    :class: indent
    ```

    ```{image} ../../img/blocks/when-predicate-input.png
    :alt: "when 'predicate input slot' hat block"
    :class: indent
    ```

    ```{image} ../../img/blocks/not.png
    :alt: "not 'predicate input slot'"
    :class: indent
    ```

    ```{image} ../../img/blocks/repeat-until.png
    :alt: "repeat until 'predicate input slot' 'c-shaped input slot for instructions'"
    :class: indent
    ```

    ```{image} ../../img/blocks/and-full-size.png
    :alt: "'predicate input slot' and 'predicate input slot'"
    :class: indent
    ```

- *Hat blocks* have a hat shape on top and a puzzle-piece shape at the bottom. They detect an event such as clicking on the sprite, pressing a key, or clicking the green flag button (![Green Flag button](../../img/1-introduction/green-flag_button.png)). They can only go at the beginning of a script, and they tell rest of that script to run when that event occurs. (Not every script needs a hat block; you can also run a script by clicking on it.) Here are a few hat blocks:

  ```{image} ../../img/blocks/when-i-am-clicked.png
  :alt: "when i am (clicked)"
  :class: indent
  ```

  ```{image} ../../img/blocks/when-space-key-pressed.png
  :alt: "when (space) key pressed"
  :class: indent
  ```

  ```{image} ../../img/blocks/when-green-flag-clicked-full-size.png
  :alt: "when 'green flag' clicked"
  :class: indent
  ```

  ```{image} ../../img/blocks/when-predicate-input.png
  :alt: "when 'predicate input slot' hat block"
  :class: indent
  ```
:::

:::{dropdown} Communicating Between Sprites
Of course, you can use global variables (more about them below) to share information between sprites, but you can also send messages between your sprites or have one sprite tell another sprite what to do:

- **Sending messages:** The `broadcast` block sends a message to *all* the sprites. To set the message, click the down arrow and select "new..."

  ```{image} ../../img/blocks/broadcast-open.png
  :alt: "broadcast block with menu open showing one option: new..."
  :class: indent
  ```

  ```{image} ../../img/ref-guide/broadcast-game-ready-to-start.png
  :alt: "broadcast (game ready to start)"
  :class: indent
  ```

  Once that message has been sent out, any scripts in your project that begin with the `when I receive` hat block with that same message will run:

  ```{image} ../../img/ref-guide/when-i-receive-showing-game-ready.png
  :alt: "when I receive (game ready to start)"
  :class: indent
  ```

- **`Tell`ing sprites what to do:** You can tell a specific sprite (or the stage) what to do by using the `tell` block to send instructions (not just messages):

  ```{image} ../../img/ref-guide/tell-sprite-2.png
  :alt: "tell (Sprite2) to (go to x:(0) y:(0), stamp, say (I moved and stamped a copy of myself onto the stage!))"
  :class: indent
  ```

- **`Ask`ing sprites questions:** You can ask a specific sprite (or the stage) a question using the `ask` block to send an expression:

  ```{image} ../../img/ref-guide/ask-sprite2-xposition.png
  :alt: "ask ('sprite(2)') for (x position)"
  :class: indent
  ```
:::

:::{dropdown} Creating Variables
There are several kinds of variables in Snap!. Here are the most important:

- ```{image} ../../img/ref-guide/draw-square-def.png
  :alt: "draw square, size: (size) { pen down repeat (4) { move (size) steps turn ↻ (90) degrees } }"
  :class: imageRight
  ```

- **Input variables (parameters)** store the input values (arguments) passed to a custom block. For example, {var}`size` is an input variable to the `draw square` block shown at right. There is more information about creating blocks with input parameters below.

- **Script (local) variables** only exist within the script that creates them. You can create script variables using the ![script variables (a)](<../../img/blocks/script-variables(a).png>) block. Place that block at the point in your code where you want to create a variable. You can click a variable name in the `script variables` block to change the name; you can click the right arrow (<span style="font-family: Arial; font-size:.6em;">▶</span>) to create additional variables at the same point in your program. To use a script variable, drag it from the `script variables` block to wherever you want to use it (in the same script).

- **Iteration variables** change in value as a block repeats a set of commands. You can change the name of an iteration variable by clicking on it. In Snap!, there are two iteration blocks that have built in variables: `for` uses {var}`i` (unless you change the name) to hold the index number of the iteration, and `for each` uses {var}`item` (unless you change the name) to hold each list item as it traverses (travels through) the list:

  ```{image} ../../img/blocks/for-full-size.png
  :alt: "for (i) = (1) to (10) 'c-shaped input slot for instructions'"
  :class: indent
  ```

  ```{image} ../../img/2-complexity/for-each-(item)-of().png
  :alt: "for each (item) of 'list input slot' 'c-shaped input slot for instructions'"
  :class: indent
  ```

- **Global variables** can be accessed from anywhere in your program. You can create them by clicking the ![Make a Variable](../../img/sys/make-a-variable.png)button in the Variables palette.

Because Snap! is a visual language (not a text-based language), you can use multi-word variable names. It will be clear to you and others when reading the code that those separate words are all part of the same variable name:

```{image} ../../img/ref-guide/multi-word-variable-names-example.png
:alt: "set (player 1 score) to ((player 1 score) + (points from this round))"
:class: indent
```
:::

:::{dropdown} Creating Custom Blocks (Procedures)
To program your own block:

1. **Create a new block.** There are several ways to start: click ![make a block button](../../img/1-introduction/make-a-block.png) near the end of the palette, click the **+** sign in the top right corner of the palette (shown below), or right-click (or control-click on a Mac) on any empty spot in the scripting area and choose "make a block..." (shown below).

   ```{image} ../../img/1-introduction/plus-sign.png
   :alt: "plus sign atop palette"
   :class: indent
   ```

   ```{image} ../../img/1-introduction/make-a-block.jpg
   :alt: "make a block option"
   :class: indent
   ```

2. **Choose the color** (palette), **type the title**, **select the shape** (block type), and **click OK**.

   ```{image} ../../img/1-introduction/make-a-block-labeled.png
   :alt: "image of 'Make a block' dialog box with palette with 10 menus (Motion, Looks, Sound, Pen, Lists, Control, Sensing, Operators, Variables, Other) labeled 'Choose a color (a palette)'; a text box labeled 'Type a title for your block.'; three block shape options (puzzle-shaped/'Command', oval/'Reporter', and hexagonal/'Predicate') labeled 'Select a shape.'; two radio boxes ('for all sprites', which is checked, and 'for this sprite only', which is not checked) with no label; and two buttons (OK and Cancel) labeled 'Click OK.'"
   :class: imageRight noshadow
   ```

   - Just as you can use multi-word variable names in Snap!, you can also use multi-word names for your custom blocks (procedures).

3. **Program your block.** Drag in blocks from the palette, snap them in after the hat block, and click OK.

   - Note that if you create a reporter or predicate block, the block editor will open with a <img src="../../img/blocks/report.png" alt="report" class="nopadtb"> block already attached to the hat block. All of your block code will go between these two blocks or inside the `report` block; whatever input you give to `report` will be the value reported (returned) by your new block.
:::

:::{dropdown} Creating Custom Blocks with Input Variables (Parameters)
1. **Create a new block, choose the color and shape, type the block name *and a label for your input*, and click OK**.

   ```{image} ../../img/ref-guide/make-a-block-input.png
   :alt: "image of the 'Make a Block' window with the Motion palette selected and 'draw square, size:' typed into the title input space"
   :class: indent
   ```

2. **Click a plus sign (+)** between (or before or after) the words in your hat block where you want the input slot to appear. Then, **type the name of the input**, and click OK.

   ```{image} ../../img/ref-guide/draw-square-size+.png
   :alt: "hat block labeled 'draw square, size:' with a dark circle with a plus sign in it just after 'size:'"
   :class: indent
   ```

   ```{image} ../../img/ref-guide/create-input-name-size.png
   :alt: "Create Input Name dialog box with 'size' typed into the text space and 'Input name' selected"
   :class: indent
   ```

   - You can also add text to the name of the block by clicking a plus sign: Just change the option in the "Create input name" menu from "Input name" to "Title text."

   - If you can't see the plus signs, hover your mouse pointer over where they would be and they will appear one at a time, or just turn off "Plain prototype labels" in the Snap! Settings menu:

     ```{image} ../../img/1-introduction/plain-protoype-labels.jpg
     :alt: "image of the Snap! Settings menu showing the 'Plain prototype labels' option highlighted and checked; there is a hover-over bubble that says 'uncheck to always show (+) symbols in block prototype labels'"
     :class: indent
     ```

3. **Program your block**, dragging in the input variable(s) wherever you need it (them).
:::

:::{dropdown} Input Types
There are several kinds of input slots that tell the programmer what kind of data is expected:

- Number: ![move 'rounded number input slot' steps](../../img/blocks/move-empty-full-size.png)![( ) 'rounded number input slot' ( )](../../img/blocks/a-times-b.png)
- List: ![length of 'list input slot'](../../img/blocks/length-list.png)![is 'list input slot' empty?](../../img/blocks/empty.png)
- Boolean: ![not 'predicate input slot'](../../img/blocks/not.png)![wait until 'predicate input slot'](../../img/blocks/wait-until.png)

- Group of commands: ![forever 'c-shaped input slot'](../../img/blocks/forever-full-size.png)![if 'predicate input slot' 'c-shaped input slot'](../../img/blocks/if-full-size.png)
- Any type: ![say 'rectangular text input slot'](../../img/blocks/say-empty-full-size.png)![join 'rectangular text input slot' 'rectangular text input slot'](<../../img/blocks/join()().png>)

You can chose the input type for the input variables in your custom blocks by clicking the right arrow (▸) to the right of the "Input name" option in the "Create input name" window (as shown below). It's not necessary to set an input type in Snap!. If you don't select one, your input slot will accept any type of input.

```{image} ../../img/ref-guide/create-input-name-type-arrow.png
:alt: "Create Input Name dialog box with a read circle around the right-facing arrow just to the right of the 'Input name' option"
:class: indent
```
:::

::::{dropdown} Grouping Data: Lists/Arrays/Etc.
:::{div}
:class: pseudop

Snap! uses *lists* to group a bunch of values. If you learned to program in another language, you may have used *arrays*. In Snap!, lists are ordered, and **the first item in a list is item number 1.** (Some other languages count items from 0 instead of from 1, so `myList[3]` is ![item (4) of (my list)](../../img/ref-guide/my-list-3.png).)
:::

:::{div}
:class: pseudop

To create a list, use the ![list ( )](../../img/blocks/list-full-size.png) block. Snap! provides the standard list processing functions:

```{image} ../../img/blocks/map.png
:alt: "map 'reporter input slot' over 'list input slot'"
:class: indent
```

```{image} ../../img/blocks/keep.png
:alt: "keep items 'predicate input slot' from 'list input slot'"
:class: indent
```

(called `filter` in some other languages)

```{image} ../../img/blocks/combine.png
:alt: "combine 'list input slot' using 'reporter input slot'"
:class: indent
```

(called `reduce` in some other languages)
:::

:::{div}
:class: pseudop

The gray rings are the equivalent of `function` or `lambda` in other languages. Instead of requiring a parameter name (the `(x)` in many function definitions), Snap! just uses an empty input slot to indicate where the argument should be plugged in:

```{image} ../../img/3-lists/map-example-2.png
:alt: "map (join( )(s)) over (list {cat, dog, bird}) reporting {cats, dogs, birds}"
:class: indent
```
:::

You can read about several other commonly used Snap! list blocks on the [Snap! Cheat Sheet](snap-cheat-sheet.md) page:

```{image} ../../img/blocks/item.png
:alt: "item () of 'list input slot'"
:class: indent
```

```{image} ../../img/blocks/insert.png
:alt: "insert ( ) at (1) of 'list input slot'"
:class: indent
```

```{image} ../../img/blocks/add.png
:alt: "add ( ) to 'list input slot'"
:class: indent
```

```{image} ../../img/blocks/delete.png
:alt: "delete (1) of 'list input slot'"
:class: indent
```

```{image} ../../img/blocks/replace.png
:alt: "replace item (1) of 'list input slot' with ( )"
:class: indent
```

![for each (item) in (list)](../../img/ref-guide/for-each-item-in-list.png)

Some other common list functions aren't built into Snap!, but are available in a library: Select "Libraries..." from the Snap! File menu, and choose "List utilities" near the top of the list.

Python users can use Snap! lists to recreate the behavior of other data aggregates:

- A `tuple` is just a list that you don't modify.

- A `set` is unordered; so just use a list and don't make any assumptions about order. Also, Python sets aren't supposed to include the same value more than once. So when you extend a set, use `remove duplicates` from the Snap! "List Utilities" library.

- A `dictionary` is just a list of two-item lists. In each small list, the first item is the *key* and the second item is the *value*. In Snap!, this might look like:

  ```{image} ../../img/ref-guide/dictionary-example.png
  :alt: "list (list (first name) (Betsy)) (list (last name) (Anderson)) (list (phone number) (212-555-1234))"
  :class: indent
  ```

  In Snap!, you can use `assoc` from the "List Utilities" library to search for a key-value pair and then use `item (2) of` to select the value.
::::

::::{dropdown} Snap! Libraries
Snap! has libraries (collections of additional procedures) for many things, including lists, accessing data on the Internet, external devices, pen colors, audio, and maps. Click for an example of opening the "Words, sentences" library in Snap!

:::{dropdown} Click for an example of opening the "Words, sentences" library in Snap!
```{image} ../../img/6-computers/libraries-1.png
:alt: "Snap! File menu opened with cursor over 'Libraries'"
:class: indent
```

```{image} ../../img/6-computers/libraries-words.png
:alt: "Snap! 'Import library' dialog box highlighting 'Words, sentences' library"
:class: indent
```
:::
::::

:::{dropdown} Exporting and Importing Procedures
You can export one or more blocks into an XML file on your computer, which you can then import into another project or share with another programmer for them to use.

To export:

1. Open the Snap! project with the blocks you want to export, and choose "Export blocks..." from the Snap! File menu.
2. Select only the block(s) you wish to export. You can either *deselect* the blocks you don't need exported, or you can right-click (control-click on a Mac) the background in the window, choose "none," and then select only the ones you want.
3. Click "OK." An XML file will download.

To import:

1. Open the Snap! project where you want to use the blocks from the XML file.

2. To import, either drag the XML file into the Snap! window or choose "Import..." from the Snap! File menu and locate the file on your hard drive.

3. Test the blocks that you imported:

   1. Find the imported block(s) at the *end* of the palettes that contain them.
   2. Try each one to make sure it runs properly.

```{image} ../../img/2-complexity/even-obsolete.png
:alt: "even? (number#){report(Obsolete!)}"
:class: imageRight
```

If you ever see this `Obsolete!` block (shown right) in code you have imported, it means that a block used by the block you imported was not included in the export. You'll have to go back to the original project and export again being sure to select all of the blocks needed by the blocks you want.
:::

:::::{dropdown} Recursion
Here's how to call a procedure from inside itself in Snap!:

1. Create a new procedure, and click "Apply" in the Block Editor.
2. Drag your new procedure out of the palette and use it in your block.

::::{dropdown} Click for an example of a **recursive command** that draws one triangle, and at each corner draws a smaller triangle, and at each corner of those draws another smaller triangle and so on until it reaches the last requested level.
:::{div}
:class: indent

![draw triangle fractal with (levels #) levels and starting size (size #) { repeat (3) { move (size) steps if (levels > 1) { draw triangle fractal with (levels - 1) levels and starting size (size / 2) } turn right (120) degrees } }](../../img/ref-guide/draw-triangle-fractal-definition.png)
:::

:::{div}
:class: indent

This instruction:

![draw triangle fractal with (4) levels and starting size (100)](../../img/ref-guide/draw-triangle-fractal-block.png)

Makes this image:

```{image} ../../img/ref-guide/triangle-fractal.jpg
:alt: "An image of a triangle fractal with 4 levels. That is, one triangle, and at each corner a smaller triangle, and at each corner of those another smaller triangle, and at each of those corners another smaller triangle. There are 40 triangles total."
:class: indent noshadow
```
:::
::::

::::{dropdown} Click for an example of **recursive reporter** that reports the number of triangles drawn by the recursive command shown above (if you clicked the link).
:::{div}
:class: indent

![number of triangles in level (levels #) fractal { if (levels > 1) { report ((3 × number of triangles in level (levels - 1) fractal) + 1) } report 1 }](../../img/ref-guide/number-of-triangles-definition.png)
:::

:::{div}
:class: indent

This expression reports the number of triangles in the image for the `draw triangle fractal with (4) levels` block shown above:

![number of triangles in level (4) fractal reporting 40](../../img/ref-guide/number-of-triangles-reporting.png)
:::
::::

Recursion also lets you traverse a list, just as `for each` does, but without the use of index variables. Instead, you split the list into its first item and everything else:

```{image} ../../img/ref-guide/item-1-of-fruits-reporting.png
:alt: "item (1) of (list (apple) (banana) (orange) (grape)) reporting 'apple'"
:class: indent
```

```{image} ../../img/ref-guide/all-but-first-of-fruits-reporting.png
:alt: "all but first of (list (apple) (banana) (orange) (grape)) reporting [banana, orange, grape]"
:class: indent
```

You compute some function of the first item, and combine that with a call to the same procedure you're writing, but on the smaller list that remains:

```{image} ../../img/ref-guide/plurals-definition.png
:alt: "plurals (words ‘list input symbol’) { if (is (words) empty?) { report (list) } else { report ((join (item (1) of (words)) (s)) in front of (plurals (all but first of (words)))) } }"
:class: indent
```

```{image} ../../img/ref-guide/plurals-fruits-reporting.png
:alt: "plurals (list (apple) (banana) (orange) (grape)) reporting [apples, bananas, oranges, grapes]"
:class: indent
```
:::::

## Debugging and Organizing Snap! Code

::::{dropdown} Slowing or Pausing Your Program
"Visible Stepping" allows you to control how quickly Snap! steps through the blocks of your code.

- **Running slowly:** Click the Visible Stepping button (<img src="../../img/2-complexity/visible-stepping.png" alt="Visible Stepping button with two footprints" class="nopadtb">), and adjust the slider to control the stepping speed. When you run your code, the sprite will slowly execute each block and highlight it in <span style="color: black; background-color:cyan">cyan</span>. Click for an example of adjusting the Visible Stepping slider.

  :::{dropdown} Click for an example of adjusting the Visible Stepping slider.
  ```{image} ../../img/2-complexity/VisualSteppinginFractal.gif
  :alt: "Animation that shows how to use Visible stepping in Snap!"
  :class: indent
  ```
  :::

- **Stepping inside a custom block:** To use visible stepping to see the code *inside* one or more of your custom blocks, follow these steps in order:

  1. Turn on visible stepping
  2. Open a Block Editor window for each block you want to watch
  3. Start your program

  (The order of steps here is important because these will be special Block Editors only for watching, not editing.)

- **Running one step at a time:** You can slow the stepping to only one step at a time, and Snap! will wait for you to tell it to go on to the next step. Move the slider all the way to the left, and then you can press the Run/Pause button (![pause button with play/pause icon](../../img/sys/play-pause-button.png)) to advance through each step of your code. Click for an example of single-stepping through code.

  :::{dropdown} Click for an example of single-stepping through code.
  ```{image} ../../img/2-complexity/VisualPauseSteppinginFractal.gif
  :alt: "Animation that shows how to use single-step Visible stepping in Snap!"
  :class: indent
  ```
  :::

Visible stepping can be useful as you read someone else's code because you can watch it run at human speed instead of computer speed. It's also useful in debugging your own code when something goes wrong.

You can also use ![pause all](../../img/blocks/pause-all.png) to place breaks in your code. When your program reaches this block, *every* script that is running will pause until you click the yellow Run button (![play button](../../img/sys/play-button.png)). Click for an example of using `pause all`.

:::{dropdown} Click for an example of using `pause all`.
```{image} ../../img/2-complexity/Debugging/PauseAll.gif
:alt: "Animation on how to use pause all block"
:class: indent
:width: 800px
:height: 358px
```
:::
::::

::::{dropdown} Viewing Values While Your Code Runs
There are several ways to see the value of variables and sprite attributes while your code is running:

- **Clicking on a reporter** will make it report its value.

- **Checking the checkbox next to a variable or reporter in the palette** (<img src="../../img/2-complexity/var-check.png" alt="Variable with check-box checked" width="82">) will display a *watcher* on the stage that allows you to monitor how the value changes.

- **The ![show variable](../../img/blocks/show-variable-full-size.png)block** displays a watcher on the stage, which is useful for script variables since they aren't shown in the palette.

- **Right-clicking on a script that's running** shows a menu with extra options to display watchers for each currently existing script variable. Click for an example of showing temporary variable watchers.

  :::{dropdown} Click for an example of showing temporary variable watchers.
  ```{image} ../../img/ref-guide/locals.png
  :alt: "A script that is running that includes 'column' and 'row' script variables. There is a right-click menu open overlaying the script, including 'column...' and 'row...' options. The 'column...' option is selected and there is a 'column (temporary)' watcher on the stage."
  :class: indent
  ```
  :::

You can also use the ![say for](../../img/blocks/say-for.png) block to get information about the state of your program while it's running. Click for an example of using `say for` to debug a rectangle drawing script.

:::{dropdown} Click for an example of using `say for` to debug a rectangle drawing script.
```{image} ../../img/2-complexity/Debugging/say-for-in-rectangle.gif
:alt: "Animation on how to use say for blocks for debugging an erroneous rectangle construction."
:class: indent
```
:::
::::

:::{dropdown} Tidying Up Your Code
One way to avoid having bugs in your program in the first place is to keep your code organized:

- You can **clean up your scripting area** by right-clicking (or control-clicking on a Mac) the scripting area and selecting "clean up." This will reposition the scripts so they don't overlap.
- You can **remove a script** from your project by dragging it out of the scripting area and into the palette. (If you drag a block out of the middle of a script, that block and all the ones below it will be removed; the part of the script above that block will remain.)
- You can **delete a single block** from a script by right-clicking (or control-clicking on a Mac) that block and choosing the "delete" option. (Note that removing a block or script from your scripting area is different from the "delete block definition" option which will permanently delete a custom block and all its instances from your entire project.)
- You can **delete all the unused blocks** from your project by selecting "Unused blocks..." from the Snap! File menu. This allows you to permanently delete custom or imported blocks that aren't being used by your project. This is often helpful when you've loaded a library but you only need one or two blocks from that library. (More about libraries below.)
:::

::::{dropdown} Commenting Your Code
You can add comments to your Snap! code by right-clicking (or control-clicking) in the Scripts area and choosing "add comment." Click for an animation that shows how.

:::{dropdown} Click for an animation that shows how.
```{image} ../../img/2-complexity/Debugging/commenting.gif
:alt: "Animation on how to add a comment to a block and how a comment added to a hat block becomes that custom block's help message."
:class: indent
```
:::

You can create a help message for your block by attaching a comment to the hat block in the Block Editor. Then people using your block can find out what your block does without having to look inside. These work just like the help messages for built-in blocks.

```{image} ../../img/1-introduction/good-comments.png
:alt: "block definition for a square-drawing block called 'square' with a comment attached to the hat block that says, 'This block draws a square. The input says how big to make the sides of the square.'"
:class: indent
```

:::{div}
:class: indent

![the 'square' block with the right-click menu open and the 'help...' option selected](../../img/1-introduction/askhelp.png)

![a Help window with a picture of the 'square' block followed by the text 'This block draws a square. The input says how big to make the sides of the square.' and then an 'OK' button](../../img/1-introduction/squarehelp.png)
:::
::::

## Learning More

You can **learn more about programming with Snap!** on the [Snap! Cheat Sheet](snap-cheat-sheet.md), by reading some of the very thorough [Snap! Reference Manual](https://snap.berkeley.edu/snap/help/SnapManual.pdf), or by connecting with other Snap! programmers on the [Snap! community website](https://snap.berkeley.edu/).

There is also a **"find blocks button"** in the palette in case you are thinking of a block you can't find:

```{image} ../../img/sys/find-blocks-button.png
:alt: "image of the magnifying glass icon at the top right of the palette just under the eight palette menus; there is a hover-over bubble that says 'find blocks...'"
:class: indent
```
