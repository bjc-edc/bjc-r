# Send a Signal

:::{learn}
In this activity, you and a partner will connect your micro:bits and send messages back and forth.
:::

:::{for-you-to-do}
```{image} ../../../../sparks/img/U3/L6/making-with-multiples.png
:alt: "assorted materials for the activity"
:class: imageRight noshadow
:height: 250px
```

1. ```{image} ../../../../img/icons/gather-materials.png
   :alt: "Gather Materials"
   :class: noshadow
   ```

   - Two micro:bits
   - Two USB cables
   - Two battery packs
   - Any additional craft materials, if desired
:::

A micro:bit can use **radio waves** to wirelessly communicate to another micro:bit. One micro:bit can send transmit or a message, the other will receive and can then be programmed to send a message back.

{anchor}`vocab-1`

:::{vocab}
:size: full

\: **Radio Communication**

**Radio** is a way of transmitting and receiving information over a distance.
:::

Many micro:bits in the same room can cause interference and confusion when sending and receiving messages. To avoid this, pick a group that you and your partner will join that's unique from other groups. Start by sending a message back and forth with a partner, but know that you can add more than two micro:bits to a group for communication.

```{image} ../../../../sparks/img/U3/L6/radio-group.png
:alt: "radio block to set group number"
:width: 350px
```

## Text Messaging

Together with a partner, follow along with this example and then make your own.

:::{for-you-to-do}
2. Add the radio communication library by choosing **Library**, then **Radio** and **Scroll Text**.

3. Both partners will create messages to send. It's important that these messages are different from one another to start, but this can be changed later on.

4. **Both Partners**: Add your group number to the `when started` block. The smiley face is a visual check for you to see that you are ready to receive radio messages.

   ```{image} ../../../../sparks/img/U3/L6/radio-when-started.png
   :alt: "when started, set the radio group number"
   :width: 350px
   ```

5. **Each Partner**: Pick a unique word or phrases to send to your partner. You can use the examples below as a test. In this case, Partner 1 has the message of **Beep** (left) on their micro:bit and Partner 2 has the message **Boop** (right).\
   <img src="../../../../sparks/img/U3/L6/beep.png" alt="unique message 1: beep" width="300"> <img src="../../../../sparks/img/U3/L6/boop.png" alt="unique message 1]2: boop" width="300">

6. **Both Partners**: Add this final script that checks for whether your micro:bit has received a message. To create it, start with the `when` block and `radio last received?` by dragging it on top of the green toggle.

   ```{image} ../../../../sparks/img/U3/L6/message-received.png
   :alt: "when message received"
   :width: 350px
   ```

7. Start the project by pressing the green play button in the top right hand corner. The new `when radio last received?` block should illuminate.

   ```{image} ../../../../sparks/img/U3/L6/highlight.png
   :alt: "highlight message after starting project"
   :class: noshadow
   :width: 350px
   ```

8. Test out your code by pressing the **A button** on each micro:bit and see your message scroll by.
:::

## Send an Integer

In addition to sending text, it's also useful to know how to send numbers using radio. This process is very similar to sending strings, though some of the blocks are slightly different.

```{image} ../../../../sparks/img/U3/L6/radio-int.png
:alt: "radio blocks for using integers"
:width: 550px
```

:::{for-you-to-do}
8. Review how the original messages were sent and created.
9. Update the code to send and receive messages with numbers (integers).
:::

:::{if-time}
:open:

Begin brainstorming with your partner about a larger project you would like to build that uses radio communication. Consider bringing in tools and techniques that you've already learned to enhance your project (servo motors, LEDs, etc).
:::

:::{learn}
In this activity, you learned how to connect two micro:bits wirelessly using the radio feature and sent and received messages from a classmate.
:::
