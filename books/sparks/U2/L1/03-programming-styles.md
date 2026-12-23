# Programming Styles

:::{learn}
In this activity, you'll learn about the difference between programming by nesting reporter blocks inside each other and programming by stacking command blocks top to bottom.
:::

## Commands Versus Reporters

Before this unit, you nested blocks inside each other so that the output reported by one block became the input to another. That style of programming is known as *functional programming*, and in Snap!, it uses *reporter* blocks. A reporter computes a value and reports it (to you or to other blocks).

```{image} ../../../../sparks/img/U2/lab01/emoji-example.png
:alt: "songify (emojify (uppercase ('They love soccer so much that it's funny'))) reporting '🎶 THEY ❤️ ⚽️ SO MUCH THAT IT'S 😂 🎶'"
:class: indent
```

In this unit, you've been stacking blocks that carry out *actions,* such as playing a note. This style of programming is called *imperative programming*. In Snap!, imperative programming uses *command* blocks. A command tells the computer to do something, (play a sound, draw, move, change something, etc.). Commands have *effects.*

```{image} ../../../../sparks/img/U2/lab01/fur-elise-snippet.png
:alt: "repeat (2) { play ♪ pitch: (64) beats: (0.5) play ♪ pitch: (63) beats: (0.5) } play ♪ pitch: (64) beats: (0.5) play ♪ pitch: (59) beats: (0.5)"
:class: indent
```

The shapes of the blocks go with the shapes of the places where you can use them. Reporters are round, and they go into round slots in a block. Commands are more rectangular, and they have a tab at the bottom that fits into the gap at the top of another command block. Snap! won't let you put a reporter in a stack of commands or put a command in a round slot.

{anchor}`vocab-1`

::::{vocab}
:size: full

\: **Reporters**, **Predicates**, and **Commands**

:::{sidenote}
You learned about reporters in [Unit 1 Lab 1 Activity 4: Say Hello to Snap!](https://bjc.edc.org/bjc-r/sparks/student-pages/U1/L1/04-say-hello-to-snap.html?topic=sparks%2F1-functions-data.topic&course=middle-school.html).
:::

A **reporter** block does a calculation and reports the result. Reporters have an oval shape.

```{image} ../../../../img/blocks/item.png
:alt: "item () of 'list input slot'"
:class: indent
```

```{image} ../../../../img/blocks/join.png
:alt: "join () ()"
:class: indent
```

```{image} ../../../../img/blocks/reporter-if.png
:alt: "if 'predicate input slot' then () else ()"
:class: indent
```

:::{sidenote}
You learned about predicates in [Unit 1 Lab 6 Activity 2: L33t Text](../../U1/L6/02-l33t-text.md).
:::

A **predicate** is a special kind of reporter that asks a true/false question and reports either true or false. Predicates have a hexagon shape.

```{image} ../../../../img/blocks/is-a-list.png
:alt: "What does IS () A (LIST)? do?"
:class: indent
```

```{image} ../../../../img/blocks/mouse-down-full-size.png
:alt: "mouse down?"
:class: indent
```

```{image} ../../../../img/blocks/equal.png
:alt: "() = ()"
:class: indent
```

:::{sidenote}
You'll use commands much more in Unit 2.
:::

A **command** block tells the computer to do something *without reporting a value*. Commands have a puzzle shape and can be snapped together one after another.

```{image} ../../../../img/blocks/set-tempo-to-60-bpm.png
:alt: "set tempo to () bpm"
:class: indent
```

```{image} ../../../../img/blocks/repeat.png
:alt: "repeat () {}"
:class: indent
```

```{image} ../../../../img/blocks/delete-empty.png
:alt: "delete () from 'list input slot'"
:class: indent
```

:::{endnote}
Unlike reporters, a command block doesn't report anything, so you can't use its result as the input to another block—its result is an action, not a value!
:::
::::

## Creating a Command Block

You've created a reporter block before. You can create a command block in almost exactly the same way.

::::{endnote}
:::{comment}
Note to Mary for later: Check this link next year after the 1.2 page has been split up. --MF, 2/5/22
:::

You learned how to create a reporter in [Unit 1 Lab 2 Activity 2: Refining the Story](https://bjc.edc.org/bjc-r/sparks/student-pages/U1/L2/02-refining-the-story.html?topic=sparks%2F1-functions-data.topic&course=middle-school.html).
::::

::::{for-you-to-do}
:::{comment}
Note to Mary for later: Older instantiations of this image in [Sparks 1.2.2](https://bjc.edc.org/bjc-r/sparks/student-pages/U1/L2/02-refining-the-story.html?topic=sparks%2F1-functions-data.topic&course=middle-school.html) and [CSP 1.2.4](course:csp/introduction/gossip-and-greet/making-a-new-block) need to be updated for the new palette list ordering. Also the "text box label 'Type a title for your block'" and "label 'Select a shape'" are both gone now. And "with no label of which 'for all sprites' is selected" could be deleted. --MF, 2/9/22

No, it's this picture that should change. The "new ordering" was a bug, now fixed. Also, should this picture be made at zoom level 1 instead of 1.5 so that it looks the way students will see it (with the category chooser centered etc.)? --bh 3/3/22
:::

:::{todo}
I wonder if we should have them save this as a separate project called "Mystery Song". --MF, 2/27/22\
I don't feel strongly either way, or at least not so far. Not sure if I'll change my mind when I go through rest of lab. -PF 3/3/22
:::

```{image} ../../../../sparks/img/U2/lab01/make-a-block-mystery-song-labels.png
:alt: "image of 'Make a block' dialog box with 10 palette menus (Motion, Looks, Sound, Pen, Other, Control, Sensing, Operators, Variables, Lists) of which Sound is selected; a text box in which 'mystery song' has been written; three block shape options (puzzle-shaped/'Command', oval/'Reporter', and hexagonal/'Predicate') of which 'Command' is selected; two radio boxes ('for all sprites', which is checked, and 'for this sprite only', which is not checked); and two buttons ('OK' and 'Cancel')"
:class: imageRight noshadow
```

1. If your project isn't open already, log in to Snap!, and open your "Song Player" project.

   :::{todo}
   We should have a pic of ![mystery song](../../../../sparks/img/U2/lab01/mystery-song.png) somewhere around here. --MF, 4/11/22
   :::

2. Create a new command block called `mystery song`.

   1. Right-click in an empty spot in the Scripts area and choose "make a block..."

      ```{image} ../../../../img/1-introduction/make-a-block.jpg
      :alt: "make a block option"
      :class: indent
      ```

   2. Choose the palette for your block: Sound.

      :::{todo}
      This should be "choose a palette" instead of "choose a color," right Brian? Need to change in [Sparks 1.2.2](https://bjc.edc.org/bjc-r/sparks/student-pages/U1/L2/02-refining-the-story.html?topic=sparks%2F1-functions-data.topic&course=middle-school.html) and [CSP 1.2.4](course:csp/introduction/gossip-and-greet/making-a-new-block). --MF, 2/9/22

      I'm confused by this red box comment. Each attribute of a block has a *meaning* and a visual *representation.* So:\
      color : palette :: shape : report behavior\
      You seem happy to use the representation as the name for Shape, so why not be consistent and use the representation for Color too? Or else change both of them (after inventing a good name for the meaning of the shape; mentally I call it "range" as in "domain and," but that's a stretch. -bh 2/15/22

      P.S. Apparently all this time Jens (following Scratch usage) uses "Palette" to mean that whole left column of the screen, all colors, and uses "Category" to mean what I've been calling the palette. I don't know why he didn't tell me that right at the beginning! My feeling is that changing our vocabulary is too horrible to contemplate. Oh well.

      BRIAN, would you be happy with "Category" both in the pic and in the text? For example: "Choose the category for your block: Sound. ... Select the shape for your block: Command." I understand your point about correlation, but something someone once told me about hobgoblins comes to mind. ;) I think "category" and "shape" will be more helpful to students than "Choose the color for your block: Sound." or "Select the report behavior \[or "range"\] for your block: Command." even if the two I suggest are a bit mis-matched. Thanks for reviewing this! --MF, 2/18/22

      I'm happy as it is! I just commented because you asked. I think we probably shouldn't change it to "category" here unless we're going to do that systematically through the curriculum, both curricula actually, and that's probably not on. -bh 2/21/22
      :::

   3. Type the title (name) for your block: `mystery song`.

   4. Select the shape for your block: Command.

   5. Click "OK."
::::

:::{todo}
By the way, I always try to get people to distinguish between a *command,* which is a block you find in the palette, and an *instruction,* which is a command with its input slots filled in. This is parallel to the distinction between a *reporter* and an *expression.* I'm not suggesting we teach kids to obsess over this, but I'd be happier if we just modeled that use of language so students who are reading closely might pick up on it. --bh 3/3/22

Are you making a suggestion for this text here or a general remark. Please feel free to remove this comment and address as you see fit. --MF, 3/6/22
:::

When you create a reporter, the block editor opens with <img src="../../../../img/blocks/report.png" alt="report" class="inline-block"> attached to the hat block, and whatever input you give to `report` will be the value reported by the new reporter. When you create a command, the block editor opens with only the hat block, and the blocks attached below it will run (one at a time) when the new command is run.

::::{for-you-to-do}
{anchor}`vocab-2`

:::{vocab}
\: **Abstraction**

Hiding away the details of how code works (such as by moving it inside a new block) is a form of *abstraction*.
:::

3. Inside the `mystery song` block, either build a new song for someone else to guess or drag in a song you have already created and attach it to the `mystery song` hat block.

   :::{todo}
   Note to Mary for later: An animation of dragging in a song would be nice here. --MF, 2/9/22
   :::

4. Play your mystery song for someone else, and see if they can guess what it is. Then guess someone else's song.

   :::{endnote}
   You can find your newly created block at the end of the Sound blocks in the sidebar, and drag it out to the scripting area.
   :::

5. ![Now Is a Good Time to Save](../../../../img/icons/save-now.png)
::::

:::{if-time}
:open:

6. Create additional command blocks with different mystery songs.
:::

:::{learn}
In this activity, you created a command block to store a sequence of commands.
:::
