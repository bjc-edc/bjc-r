# Finding the Best Routing Strategy

:::{learn}
In this activity, you'll explore how data is sent across the internet and experiment with routing protocols.
:::

{anchor}`vocab-1`

::::{vocab}
\: **Router**

A **router** is a special type of computing device that knows how to send messages to other internet-connected devices.

![image of a router with one line input, 4 ethernet outputs, and a power socket](../../../../sparks/img/U2/lab04/router.jpg)

:::{endnote}
<span class="small">Image by Wikipedia user Asim18.</span>
:::
::::

The internet is a giant network that enables millions of computing devices to communicate with one another. That communication is possible thanks to *routers*.

Below is an animation demostrating how a message travels through routers across the internet. Click it to watch it play.

```{image} ../../../../img/4-internet/redundancy-simple.gif
:alt: "A network of nodes joined with edges, with a sender node and a receiver node."
:class: indent
```

Your computer sends a request to the nearest router (which you might even be able to see right now, if it's in the same room as your computer). The message then travels from router to router until it finally reaches the destination. There are many possible paths the message can take, including some paths that wouldn't reach the destination.

Fortunately, internet routing protocols help routers decide how to send a message along.

{anchor}`vocab-2`

:::{vocab}
:size: full

\: **Protocol**

A **protocol** is a standard set of rules for communication that everyone agrees to.
:::

That means lots of different kinds of computing devices (laptops, desktops, phones, home assistants, etc), can all communicate with each other, because they all follow the same internet protocols.

:::::{for-you-to-do}
1. Open this [Routers](snap:sparks/prog/U2/lab04/routing-protocols.xml&editMode&noRun) project, and save it to your account.

2. :::{comment}
   It's already drawn. --MF 3/25/25
   :::

   Click the <img src="../../../../sparks/img/U2/lab04/initialize-routers.png" alt="initialize routers" class="nopadtb"> command block. It will draw a simple network on the stage.

   ```{image} ../../../../sparks/img/U2/lab04/router-setup.png
   :alt: "network of routers A-F with some routers most connected than others"
   :class: indent noshadow
   ```

3. :::{comment}
   It's already on the stage. --MF 3/25/25
   :::

   Now you'll send messages between routers A-F. Drag the send message block to the stage.

   ```{image} ../../../../sparks/img/U2/lab04/send-message.png
   :alt: "send message from router () to reouter () with strategy ()"
   :class: indent
   ```

   This block accepts a router name (a letter) in the first blank, a router name (another letter) in the second blank, and an option selected from the strategy dropdown.

4. Try sending a message between two routers that aren't directly connected while experimenting with different routing strategies. For each experiment, note the number of routers and distance traveled. Try the experiment again with a different set of routers.

   ::::{endnote}
   Here's a short description of each strategy:

   - **Closest:** Picks the directly connected router that's closest to the current router.

   - **Farthest:** Picks the directly connected router that's farther from the current router.

   - **Random:** Randomly picks any one of the directly connected routers.

   - **Lookup:** Picks a router based on an internally stored table (i.e. for router A, a lookup for router F suggests going through router C).

     :::{todo}
     If that clear enough? I'm not sure... -MF 3/25/25
     :::
   ::::

5. ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner.png)

   Based on your experiments, which do you think is the best routing strategy? Or do you think it depends? Does the strategy always matter, or are there some situations where the result is always the same?
:::::

The internet uses a strategy most similar to the lookup strategy. When a router receives a message, it checks the destination address of that message and sees an address like 232.56.13.83. It then looks for that address in its internally stored lookup table. If the router is very close to the destination, it might find the entire address and be able to send it directly to the destination router. However, most likely, it'll find part of the address, like 232.56 and then will send the message to the next router that's best for handling those addresses.

It's a lot like the postal system; a postal office in Santa Fe, Mexico may not know the exact post office to handle an address in New Jersey, but it knows how to send the mail on a truck headed for a New Jersey post office. Then the New Jersey post office can figure it out from there!

:::{learn}
In this activity, you learned explore how data is sent across the internet through a network of connected routers accoring to different routing protocols.
:::
