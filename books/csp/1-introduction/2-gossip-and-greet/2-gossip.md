# Making Programs Talk

:::{learn}
**In this lab,** you will program two sprites to gossip.

```{image} ../../../../img/1-introduction/U1L2-Gossip.jpg
:alt: "Image of stage with two characters talking. One says, 'my cat is in a band with Jake,' and the other says 'Oh, but... Mr. C loves my cat.'"
:class: indent
```

**On this page,** you will experiment with an existing program as an introduction to the project.
:::

## Exploring Custom Blocks

::::{for-you-to-do}
1. [![Click here to load a starter project. Then save it.](../../../../img/icons/load-save.png)](snap:prog/1-introduction/U1L2-Gossip.xml)

   :::{endnote}
   You'll need to be logged in to save to your account. You may wish to review how to log in at [Unit 1 Lab 1 Page 2: Saving Snap! Projects](../1-building-an-app/2-creating-a-snap-account.md)
   :::

2. Perform each experiment (A-D) several times.

3. ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner.png)

   - What does each *reporter* block report?

     ```{image} ../../../../img/1-introduction/who.png
     :alt: "who block"
     :class: indent
     ```

     ![does what block](../../../../img/1-introduction/does-what.png) ![gossip block](../../../../img/1-introduction/gossip.png)

   - What happens when you click this script (labeled D)?

     ```{image} ../../../../img/1-introduction/say-broadcast.png
     :alt: "say (gossip) broadcast (your turn)"
     :class: indent
     ```
::::

{anchor}`exam-1`

::::::{ap-exam}
:size: full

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

There is nothing exactly like <img src="../../../../img/1-introduction/say-gossip.png" alt="say (gossip)" class="nopadtb"> or <img src="../../../../img/1-introduction/say-gossip-for-3-secs.png" alt="say (gossip) for (3) secs" class="nopadtb"> on the AP Exam because they don't have sprites and speech balloons, but their way of showing this text to the user is `DISPLAY(gossip())` if it's written as text or <img src="../../../../img/1-introduction/display(gossip).png" alt="a white rounded rectangle containing first the word &#x27;DISPLAY&#x27; in all caps and then a smaller white rectangle containing the word &#x27;gossip&#x27; in lower case" class="nopadtb"> if it's shown as blocks.
:::::

You won't have to be able to *write* code in this notation on the AP exam. You just have to be able to *read* it so you can answer questions about it.
::::::

::::{endnote}
:::{dropdown} Would you like to make the blocks bigger?
In the Settings menu (![Settings menu gear icon](../../../../img/sys/settings.png)), choose "Zoom blocks...", and adjust the slider.
:::
::::

:::{take-note}
{ap-standard}`AAP-3.B.6, DAT-1.A.5`

**Abstraction** is the most fundamental idea in computer science, but it's hard to define until you've seen some examples. The most basic kind of abstraction is to *give a name* to something in a program. For example, here we gave the name `who` to the idea "pick an item at random from this list of people (or cats)." This is called ***procedural* abstraction** because we use a procedure (a block) to name the idea. This makes your code readable. You'll see other kinds of abstraction later.
:::

{ap-standard}`AAP-3.B.7`

If you find yourself wanting to copy and paste code from one place to another without changing it, then give it a name (open a Block Editor and paste the code there) and call your procedure in both places. If you discover later on that you need to fix a bug in this code, you only have to change it once instead of finding every copy throughout your program.

## Exploring a Second Sprite

::::{for-you-to-do}
4. ```{image} ../../../../img/icons/pair-programming-swap.png
   :alt: "Pair Programming Swap"
   :class: imageRight
   ```

   In the sprite corral, click on the green sprite named "Sprite(2)" to control its scripts and costumes.

   ```{image} ../../../../img/1-introduction/stage-and-sprite-corral.png
   :alt: "stage-and-sprite-corral"
   :class: indent
   ```

5. Perform each experiment (A-C) several times.

6. ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner.png) Write down what `broadcast` does.

7. ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner-mini.png) Discuss how `who2` compares to `who` and how `gossip2` compares to `gossip`.

8. ```{image} ../../../../img/icons/save-now.png
   :alt: "Save your work"
   :class: imageRight
   ```

   Make Sprite(2) tell Sprite to respond. What happens?

   :::{endnote}
   The `broadcast` block sends a message to all the sprites. To set the message, click the down arrow and select "new..."

   ```{image} ../../../../img/1-introduction/broadcast-dropdown.png
   :alt: "broadcast block with menu open showing two options: your turn, new..."
   :class: indent
   ```

   For more information about the `when I receive` block, right-click (or control-click on a Mac) the block and select "help..."

   ```{image} ../../../../img/1-introduction/when-i-receive-dropdown.png
   :alt: "when I receive block with right-click menu open showing four options: help..., duplicate, delete, script pic..."
   :class: indent
   ```
   :::
::::
