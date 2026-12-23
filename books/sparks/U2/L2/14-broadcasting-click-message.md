# Broadcasting a Click Message

:::{learn}
In this activity, you will use messages to tell other parts of your program what to do when the user clicks your click area.
:::

Since your project will react to clicks on the stage, you'll need to create code for the stage. You can find the stage scripts by clicking the "Stage" icon in the lower right corner of the Snap! window. (You can return to your sprite code by clicking a sprite icon.)

```{image} ../../../../sparks/img/U2/lab02/stage-icon.png
:alt: "screenshot of lower left corner of Snap! window showing the stage icon and two sprite icons"
:class: indent
```

The code for the stage controls only the stage (such as its background). The code for each sprite controls only that sprite (such as its costume or movement). If you want clicking the stage to make a sprite do something, then you need to make the stage talk to the sprite.

In Snap!, *messages* let one part of your program talk to another part of your program. The `broadcast` block sends a message to every part of your project. You can set the message to anything that will help you remember what it means. Here's an example:

```{image} ../../../../img/ref-guide/broadcast-game-ready-to-start.png
:alt: "broadcast (game ready to start)"
:class: indent
```

Once the message has been sent, any scripts in your project that begin with the `when I receive` block with that same message will run, even if those scripts belong to one of your sprites.

```{image} ../../../../img/ref-guide/when-i-receive-showing-game-ready.png
:alt: "when I receive (game ready to start)"
:class: indent
```

:::{for-you-to-do}
1. Experiment with `broadcast` and `when I receive` in a new Snap! project. Try making one sprite tell several other sprites what to do.
2. Open your "Sparks - Interactive Project."
:::

In general, you can use `broadcast` and `when I receive` in either the code for the stage or the code for any sprite. Here, you are creating code for sprites to respond to clicks on the stage, so you'll use `broadcast` in the code for the stage and `when I receive` in the code for your sprites(s).

When the user clicks the stage, the code for the stage will broadcast a message to the rest of your program, and your sprite(s) will use `when I receive` to listen for messages.

:::::{for-you-to-do}
3. Create a script for your stage that broadcasts a message when the stage is clicked. (This is the script that will trigger sprite behavior when the user clicks your click area on the stage, so it has to be a script for the stage. Make sure the stage icon is clicked in the lower right corner of your Snap! window.)

   :::{endnote}
   To set the message, click the down arrow and select "new..."

   ```{image} ../../../../img/blocks/broadcast-open.png
   :alt: "broadcast block with menu open showing one option: new..."
   :class: indent
   ```
   :::

4. Create a script for your sprite(s) that responds to that message. You'll need to decide:

   - Which sprite will respond to the message

   - Whether the stage or the sprite will check if the mouse is in your click area

     ::::{endnote}
     You could either have the stage broadcast a *general* message (such as "stage clicked") and then *have the sprite check* if where the mouse was, or you could *have the stage check* where the mouse was and then broadcast a *specific* message (such as "Jupiter clicked").

     :::{dropdown} Click for an example of broadcasting a general message and having the sprite check the mouse.
     *Note: This project has the sprite go to a specific location and say something. What will yours do?*

     Stage script:

     ```{image} ../../../../sparks/img/U2/lab02/general-message-stage-script.png
     :alt: "when I am (clicked) broadcast ('poster click')"
     :class: indent
     ```

     Sprite script:

     ```{image} ../../../../sparks/img/U2/lab02/general-message-sprite-script.png
     :alt: "when I receive ('poster click') if ((-240 < mouse x < -80) and (180 > mouse y > 40)) { go to x: (-145) y: (80) say ('Mercury is...') }, if ((-80 < mouse x < 80) and (180 > mouse y > 40)) { go to x: (0) y: (80) say ('Unlike other planets, Venus...') }..."
     :class: indent
     ```
     :::

     :::{dropdown} Click for an example of having the stage check the mouse and broadcasting a specific message.
     *Note: This project has the sprite go to a specific location and say something. What will yours do?*

     Stage script:

     ```{image} ../../../../sparks/img/U2/lab02/specific-message-stage-script.png
     :alt: "when I am (clicked) if ((-240 < mouse x < -80) and (180 > mouse y > 40)) {broadcast (Mercury)} if ((-80 < mouse x < 80) and (180 > mouse y > 40)){broadcast (Venus)}..."
     :class: indent
     ```

     Sprite scripts:

     ```{image} ../../../../sparks/img/U2/lab02/specific-message-sprite-script1.png
     :alt: "when I receive ('Mercury') go to x: (-140) y: (80) say ('Mercury...')"
     :class: indent
     ```

     ```{image} ../../../../sparks/img/U2/lab02/specific-message-sprite-script2.png
     :alt: "when I receive ('Venus') go to x: (0) y: (80) say ('Unlike other planets, Venus...')"
     :class: indent
     ```
     :::
     ::::

5. Check that your project does what you want when you click the click area and that it doesn't do it when you click somewhere else.

6. ![Now Is a Good Time to Save](../../../../img/icons/save-now.png)
:::::

:::{if-time}
5. Set up more messages and code to respond to other click areas.
:::

:::{learn}
In this activity, you created click areas that use clicking different parts of the Snap! stage as events that tell the computer to do something.
:::
