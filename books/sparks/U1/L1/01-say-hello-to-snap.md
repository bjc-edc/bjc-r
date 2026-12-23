# Say Hello to Snap!

:::{todo}
from Jadga: "First project „fancy letter” block – K is twice in the list." --MF, 7/24/23
:::

:::{learn}
In this activity, you'll play greet the user in various languages and with fancy text.

```{image} ../../../../sparks/img/U1/lab01/say-hello-fancy-with-inputs-reporting.png
:alt: "say hello to (fancy('Huan') in ('Cantonese') reporting 'nÃ©ih hÃ³u á•¼à¸¢ð•’ï¼®'"
:class: indent
```
:::

Snap! is a block-based programming environment designed to teach the big ideas of computer science. It can be used to make all sorts of programs—image editing, text processing, games, data analysis, scientific computation, sound editing, robotics, and more.

```{image} ../../../../img/course/snap-logo-large.png
:alt: "Snap! logo"
:class: indent
:height: 100px
```

## Making Reporters Report

::::{for-you-to-do}
{anchor}`vocab-1`

:::{vocab}
\: **Block**

A **block** is a piece of code. If you click a block, the computer will run the code.
:::

:::{todo}
Add the open project icon here and on all lab pages going forward. Also update project names to say Sparks instead of BJCMS, and remove any extra blocks added to projects by Snap updates.
:::

1. Open this [Say Hello To Snap](snap:sparks/prog/U1/lab01/say-hello-to-snap.xml) project. It has a single *block* in the "Scripts" area (the central space of the Snap! window):

   ```{image} ../../../../sparks/img/U1/lab01/say-hello.png
   :alt: "say hello to () in ('English')"
   :class: indent
   ```

2. Type a name in the blank slot, and click the block to see what happens. Did you see a bubble pop-up?

   ```{image} ../../../../sparks/img/U1/lab01/say-hello-english-with-inputs-reporting.png
   :alt: "say hello to (Amira) in (English) reporting 'hello, Amira'"
   :class: indent
   ```

3. Change the name, and click the block again.
::::

Every Snap! program is made up of blocks like `say hello` that tell the computer what to do. This block says hello to someone in a specified language.

::::{for-you-to-do}
4. Choose a different language from the dropdown menu that says "English," and click the block again. What changed about the bubble this time?

   :::{endnote}
   If you'd like a demonstration, click the image below to start/stop a video demonstration.

   ```{image} ../../../../sparks/img/U1/lab01/say-hello-change-language.gif
   :alt: "video showing how to choose a different language in the 'say hello' block by clidking the dropdown menu that says 'English'"
   :class: indent
   ```
   :::
::::

{anchor}`vocab-2`

:::{vocab}
:size: full

\: **Reporters** and **Inputs**

- There are several kinds of blocks in Snap!. The `say hello` block is a **reporter** block. (You can tell because it is rounded on the ends.) Reporters do a computation and then "report" the result, such as the reporter block below that is reporting the text "olá Ana."

  ```{image} ../../../../sparks/img/U1/lab01/say-hello-with-inputs-reporting.png
  :alt: "say hello to ('Ana') in ('Portuguese') reporting 'olá Ana'"
  :class: indent
  ```

- Many blocks, like `say hello`, accept an **input** that will customize what they do. Inputs appear as spaces you can edit. The `say hello` block accepts two inputs: a name and a language. As you've seen, changing the inputs to a reporter can change the output it reports.
:::

## Blocks Within Blocks

::::{for-you-to-do}
5. Find the <img src="../../../../sparks/img/U1/lab01/fancy.png" alt="fancy ()" class="inline-block"> reporter block in the palette on the left. Drag it into the Scripts area somewhere separate from the `say hello` block.

6. Type a name into the `fancy` block, and click the block to see what it reports. Does it look… Ƒᵃ𝐍𝓬у?

7. Snap! got its name because you can *snap* blocks together. Drag the `fancy` block inside the first input slot of the `say hello` block, replacing the name from before. Click the combined expression to see the output.

   :::{endnote}
   **Tip:** When you drag one block inside another block, you can see where it will go. It will go in the input slot marked with the white box.

   ```{image} ../../../../sparks/img/U1/lab01/drag-and-drop.jpg
   :alt: "An image showing 'fancy(Huan)' being dropped into 'say hello'. There is a white box around the first input of 'say hello' showing where 'fancy(Huan)' will go."
   :class: indent
   ```
   :::

   You should see a personalized greeting to a fancy version of the input name in the chosen language.

   ```{image} ../../../../sparks/img/U1/lab01/say-hello-fancy-with-inputs-reporting.png
   :alt: "say hello to (fancy('Huan') in ('Cantonese') reporting 'néih hóu ᕼย𝕒Ｎ'"
   :class: indent
   ```

   :::{todo}
   1.1.1.7 change result pic to a language without any special characters on the hello so that the fancy really stands out (both images above) --MF, 8/8/23
   :::

8. ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner.png) Does order matter for blocks inside blocks?

   1. What will be the results of clicking the two expressions below? Will they be the same or different? Don't check in Snap!. Try to figure it out.

      ```{image} ../../../../sparks/img/U1/lab01/say-hello-fancy.png
      :alt: "say hello to (fancy(Esperanza)) in (Spanish)"
      :class: indent
      ```

      ```{image} ../../../../sparks/img/U1/lab01/fancy-say-hello.png
      :alt: "fancy (say hello to (Esperanza) in (Spanish))"
      :class: indent
      ```

   2. After discussing your ideas, check the difference in Snap!. What's going on? Talk to other people until everyone understands what's happening.
::::

:::{learn}
In this activity, you learned to run a block by clicking it, you saw how changing the inputs to a reporter block can change its output, and you used the output of one reporter as the input to another, making a chain of computation.
:::
