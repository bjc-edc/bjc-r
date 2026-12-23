# Sprite Following the Mouse

:::{learn}
In many programs, the visual elements on the screen need to interact—follow each other, avoid each other, react a certain way when they meet each other, etc. **In this lab,** you will program *two* sprites. One sprite will follow your mouse. The other sprite will chase the first. When they meet, they will have a short conversation.

```{image} ../../../../img/1-introduction/leader-follower-animation.gif
:alt: "animation of a cartoon tiger chasing a cartoon bat that is following the mouse pointer"
:class: indent
```

**On this page,** you will program the first sprite to follow your mouse and program the second sprite to point in the direction of the first sprite in preparation for following it.
:::

## Following the Mouse

:::::::{for-you-to-do}
1. :::{div}
   :class: newProject

   <span class="text">"U1L5-SpriteChase"</span>![Create a new project called U1L5-SpriteChase](../../../../img/icons/new-project-called.png)
   :::

   ::::::{div}
   :class: narrower

   **Creating a New Snap! Project**

   :::::{div}
   :class: list-lower-alpha

   1. Open [Snap!](https://snap.berkeley.edu/run).

      ::::{endnote}
      If you already have Snap! open and there is a project open, follow these steps first:

      :::{div}
      :class: list-lower-roman

      1. If necessary, save your open work in Snap!.
      2. Choose "New" from the Snap! File menu, ![File menu button](../../../../img/1-introduction/file_button.png).
      3. Click "Yes" to open a new project (and close the open one).
      :::
      ::::

   2. Choose "Save As..." from the Snap! File menu, ![File menu button](../../../../img/1-introduction/file_button.png).

   3. Type the project name.

   4. Click the "Save" button.
   :::::
   ::::::

2. ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner.png) Read and think about this script before you build it. What do you expect it to do?

   ```{image} ../../../../img/1-introduction/follow-that-mouse.png
   :alt: "when green flag clicked{forever{go to x:(mouse x) y:(mouse y)}}"
   :class: indent
   ```

3. Now build the script and run it. Move your mouse around the stage while the program is running. What does the `forever` block do?

   :::{endnote}
   To *stop* your script, click the red stop sign: ![stop button](../../../../img/1-introduction/stop_button.png)
   :::

4. ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner-mini.png)Does the program work the way you expected?
:::::::

:::{at-work}
:size: full

Diana Macias, an American born of Mexican parents, co-founded Twitter Able, a group at X (formerly known as Twitter) for disabled employees and allies, and has served as the co-chair of Twitter's Latinx group, Twitter Alas. Macias has a B.S. in Computer Science and Mathematics from California State University, East Bay and over 15 years of experience in software development with a focus on user experience.

[Article: Los 20 Latinos Más Influyentes en Tecnología](https://www.lanacion.com.ar/tecnologia/los-20-latinos-mas-influyentes-en-tecnologia-de-2017-segun-cnet-nid2066888/) ([English](https://www-lanacion-com-ar.translate.goog/tecnologia/los-20-latinos-mas-influyentes-en-tecnologia-de-2017-segun-cnet-nid2066888/?_x_tr_sl=es&_x_tr_tl=en&_x_tr_hl=en&_x_tr_pto=wapp))
:::

## Programming a Second Sprite

::::{for-you-to-do}
5. Create a second sprite by clicking on the ![add a new turtle sprite](../../../../img/1-introduction/add-a-new-turtle-sprite.png) button just below the stage.

   :::{endnote}
   The new sprite, automatically named **Sprite(2)**, appears on the stage. It's brand new, so it has no scripts. The pictures of the sprites beneath the stage let you select the sprite you want to program.
   :::

6. To make your sprite names meaningful, change the name of **Sprite** to **Leader**, and change **Sprite(2)** to **Follower**.

   :::{div}
   :class: narrower

   **Changing the Name of a Sprite**

   Look for the name in a gray box above the scripting area. Click inside the name and you'll be able to edit it.

   ```{image} ../../../../img/1-introduction/change-sprite-name.jpg
   :alt: "image of sprite name input field above the scripting area and below the project name"
   :class: indent
   ```
   :::

7. :::{sidenote}
   :size: big

   While a script is running, its border lights up. If the running time is short, you may not notice the brief flash.
   :::

   Make sure you have the **Follower** sprite selected. Write a script for **Follower** so that once the green flag is clicked, it will point toward **Leader** `forever`.

   ```{image} ../../../../img/blocks/point-towards.png
   :alt: "point towards []"
   :class: indent
   ```

8. :::{sidenote}
   :size: big

   Both sprites have scripts that use ![When 'Green Flag' Clicked](../../../../img/blocks/when-green-flag-clicked-full-size.png), so *both* of those scripts run when ![green-flag button](../../../../img/1-introduction/green-flag_button.png) is clicked.
   :::

   Click ![green-flag button](../../../../img/1-introduction/green-flag_button.png) and check that your scripts do what you intended:

   - **Leader** always follows your mouse when you move your mouse around.
   - **Follower** stays in one place, but always points toward **Leader**.

   ![Save your work](../../../../img/icons/save-now.png)
::::
