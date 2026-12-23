# The Digital Domain: Components

:::{todo}
BH: I would scrap the part about external components, and focus on what's important and on the AP exam: processor, memory, I/O.
:::

:::{learn}
**On this page**, you'll explore the *parts* (components) of the computer hardware.
:::

For as long as people have been teaching other people about computers, they always say "A computer consists of the processor, memory, and input/output (I/O) devices."

In the early days of computers, it was easy to point out the huge racks of equipment that contained each of those three components:

```{image} ../../../../img/6-computers/pdp-10.jpg
:alt: "Digital Equipment Corporation PDP-10 Processor and Memory"
:class: indent
:width: 400px
```

```{image} ../../../../img/6-computers/pdp-10-disks.jpg
:alt: "Digital Equipment Corporation PDP-10 Magnetic tape drives, disk drives, and other I/O devices"
:width: 360px
```

These are pictures of a powerful computer from the 1970s. Each of the big racks full of circuitry is about the size of a refrigerator. Today, a much more powerful computer—more speed, more memory—fits inside a cell phone.

Because today's processors and memory are so small, most of what we see is the **input/output (I/O)** devices, like keyboard, mouse, screens. *Input* devices include the keyboard, mouse, and microphone. *Output* devices include the printer, speaker, and (for laptop or desktop computers) the display screen. On phones and tablets, touchscreens are used for both input and output. Disk drives, optical drives (for CDs and DVDs), and the Internet interface are also used for both.

::::{for-you-to-do}
1. Hover the mouse over the numbers to learn about each of the computer components. (Or download this [Computer Components PDF](../../../../cur/programming/6-computers/1-abstraction/ComputerComponents.pdf).)

:::{div}
:class: hoverinfo

**Scanner:** An input device that can convert the contents of a paper document into a digital image that can be stored in the computer.
:::

:::{div}
:class: hoverinfo

**CPU (Central Processing Unit)** or **the processor:** The "brain" of the computer where programs are run. It is one of the most expensive parts of the hardware. Modern CPUs can perform multiple tasks simultaneously.

```{image} ../../../../img/6-computers/Hardware_img/CPU.jpg
:alt: "CPU"
:class: indent
:height: 150px
```

<span class="small">Image credit: Wikipedia user Solipsist</span>
:::

:::{div}
:class: hoverinfo

**RAM (Random Access Memory):** The computer's high-speed, short-term memory. It temporarily stores data and instructions for programs that run on the computer.

```{image} ../../../../img/6-computers/Hardware_img/RAM.jpg
:alt: "RAM"
:class: indent
:height: 200px
```

<span class="small">Image credit: Wikipedia user Cyberdex</span>
:::

:::{div}
:class: hoverinfo

**Expansion cards:** Circuit boards that can be inserted to add functionality to a computer system (for example: network, sound, or video cards).

```{image} ../../../../img/6-computers/Hardware_img/ExpansionCard.jpg
:alt: "Expansion Card"
:class: indent
:height: 200px
```

<span class="small">Image credit: Wikipedia user Rackmount-guy</span>
:::

:::{div}
:class: hoverinfo

**Power supply:** Converts electricity from the wall into the form that the other computer components use.
:::

:::{div}
:class: hoverinfo

**Optical Drive:** An input/output device that reads data from and writes data to CDs and DVDs.
:::

:::{div}
:class: hoverinfo

**Hard Drive:** An input/output device that serves as the long-term storage memory of the computer. There are two primary kinds: mechanical drives that use a mechanical arm to read and write data on a rotating disk (shown below), and "solid state" drives that have no moving parts. .

```{image} ../../../../img/6-computers/Hardware_img/HardDiskDrive.gif
:alt: "Hard drive"
:class: indent
:height: 200px
```

<span class="small">Video credit: Wikipedia user Peter17</span>
:::

:::{div}
:class: hoverinfo

**Motherboard:** A circuit board that holds and connects various components of the computer and allows their communication.

```{image} ../../../../img/6-computers/Hardware_img/Motherboard.JPG
:alt: "Motherboard"
:class: indent
:height: 200px
```

<span class="small">Image credit: Wikipedia user Julianprescott2604juuly</span>.
:::

:::{div}
:class: hoverinfo

**Speaker:** An input/output device that outputs sound from the computer.
:::

:::{div}
:class: hoverinfo

**Monitor:** An input/output device that displays information visually. Generally, monitors are output devices where the computer visually displays information. *Touchscreens* combine the functions of output and input.
:::

:::{div}
:class: hoverinfo

**Keyboard:** An input device on which the user can type to communicate with the computer.
:::

:::{div}
:class: hoverinfo

**Mouse:** An input device that allows the user to interact with visual objects displayed on the monitor.
:::

:::{div}
:class: hoverinfo

**External Hard Drive:** An input/output device that serves as an extra hard drive used for additional or backup storage.
:::

:::{div}
:class: hoverinfo

**Printer:** An output device that can transfer digital data onto paper.
:::

:::{sidenote}
<span class="small">Image credit: Wikipedia user HereToHelp</span>
:::

```{image} ../../../../img/6-computers/Hardware_img/ComputerComponents.png
:alt: "Computer Components"
:class: indent
:height: 400px
```
::::

::::{endnote}
:::{dropdown} Why is it called *motherboard*?
In a desktop computer, there are other boards too—the Ethernet port, "serial" ports for the keyboard and mouse, and other expansion cards—and **all the other boards plug into the motherboard**. In laptops, there isn't room for many other boards, and there is *no* room for boards perpendicular to the motherboard, but we still use the same name.
:::
::::

:::::{if-time}
2. ```{image} ../../../../img/icons/talk-with-another-pair-mini.png
   :alt: "Talk with Another Pair"
   :class: imageRight
   ```

   Imagine you are buying a new computer. In a group of four, have each person choose *one* of these reasons:

   1. Mainly for reading email and surfing web pages (but *not* watching many movies).
   2. Mainly for playing online video games.
   3. Mainly for storing your photos and music.
   4. Mainly for streaming online movies.

   Assume you each want the least expensive computer that does a great job for your purpose. **Research what features of the computer are most important for your purpose, choose a computer, and compare notes with the rest of the group.** Which computer is most expensive? Least expensive? Did you choose a laptop or a desktop, and why?

3. Create a quiz game to test a player's knowledge of computer hardware.

   :::{sidenote}
   Sprites are set to *not-draggable* so that the numbers don't move. ![Draggable box un-check](../../../../img/1-introduction/snap-center-tabs.png)
   :::

   [![Click here to load a starter project. Then save it.](../../../../img/icons/load-save.png)](snap:prog/6-computers/U6L1-HardwareQuiz.xml)\
   This project file contains a stage background, sprite costumes for the numbered components, and a list of components so you don't have to type them.

   ::::{endnote}
   Things you might think about as you design your program:

   :::{div}
   :class: list-lower-alpha

   1. How will the computer ask questions? Will the program choose randomly from component list?
   2. How will the player answer? Will they click a number on the stage to answer?
   3. How will the program treat player mistakes? Can they try again immediately? Will they move on and repeat later? Or will they have no further chance?
   4. Decide whether to keep score and, if so, how to do it.
   5. Decide whether to keep track of what's been asked so the components don't repeat and, if so, how to do it.
   6. Decide when to end the game and what to do then.
   :::
   ::::

   ```{image} ../../../../img/6-computers/hardware-quiz.jpg
   :alt: "image of computer hardware component quiz with Alonzo saying, 'Click the number for the CPU.'"
   :class: indent
   ```
:::::

::::{take-it-further}
:::{div}
:class: list-upper-alpha

1. Choose one or more of the following questions to research:

   - How does a touchscreen know where your finger is pressing?
   - What's a register? Why do computers have registers?
   - What's a cache? Why do computers have cache?
:::
::::
