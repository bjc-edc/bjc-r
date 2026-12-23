# Unit 2: Sequencing and Iteration

## Lab 1: Song Player

{anchor}`vocab-1`

:::{vocab}
[**Lab 1, Page 1**](L1/01-playing-notes.md#vocab-1): **Command**

A **command** block tells the computer to do something *without reporting a value*.
:::

{anchor}`vocab-2`

:::{vocab}
[**Lab 1, Page 2**](L1/02-visualizing-loops.md#vocab-1): **Looping** or **Iteration**

Repeating the same set of commands (such as with `repeat` or `forever`) is called **looping** or **iteration**.
:::

{anchor}`vocab-3`

::::{vocab}
[**Lab 1, Page 3**](L1/03-programming-styles.md#vocab-1): **Reporters**, **Predicates**, and **Commands**

:::{sidenote}
You learned about reporters in [Unit 1 Lab 1 Activity 4: Say Hello to Snap!](https://bjc.edc.org/bjc-r/sparks/student-pages/U1/L1/04-say-hello-to-snap.html?topic=sparks%2F1-functions-data.topic&course=middle-school.html).
:::

A **reporter** block does a calculation and reports the result. Reporters have an oval shape.

```{image} ../../../img/blocks/item.png
:alt: "item () of 'list input slot'"
:class: indent
```

```{image} ../../../img/blocks/join.png
:alt: "join () ()"
:class: indent
```

```{image} ../../../img/blocks/reporter-if.png
:alt: "if 'predicate input slot' then () else ()"
:class: indent
```

:::{sidenote}
You learned about predicates in [Unit 1 Lab 6 Activity 2: L33t Text](../U1/L6/02-l33t-text.md).
:::

A **predicate** is a special kind of reporter that asks a true/false question and reports either true or false. Predicates have a hexagon shape.

```{image} ../../../img/blocks/is-a-list.png
:alt: "What does IS () A (LIST)? do?"
:class: indent
```

```{image} ../../../img/blocks/mouse-down-full-size.png
:alt: "mouse down?"
:class: indent
```

```{image} ../../../img/blocks/equal.png
:alt: "() = ()"
:class: indent
```

:::{sidenote}
You'll use commands much more in Unit 2.
:::

A **command** block tells the computer to do something *without reporting a value*. Commands have a puzzle shape and can be snapped together one after another.

```{image} ../../../img/blocks/set-tempo-to-60-bpm.png
:alt: "set tempo to () bpm"
:class: indent
```

```{image} ../../../img/blocks/repeat.png
:alt: "repeat () {}"
:class: indent
```

```{image} ../../../img/blocks/delete-empty.png
:alt: "delete () from 'list input slot'"
:class: indent
```

:::{endnote}
Unlike reporters, a command block doesn't report anything, so you can't use its result as the input to another block—its result is an action, not a value!
:::
::::

:::{vocab}
[**Lab 1, Page 3**](L1/03-programming-styles.md#vocab-2): **Abstraction**

Hiding away the details of how code works (such as by moving it inside a new block) is a form of *abstraction*.
:::

{anchor}`vocab-5`

:::::{vocab}
[**Lab 1, Page 5**](L1/05-beat-repeat.md#vocab-1): **List**

A **list** is an ordered sequence of items. You've been using lists throughout this course: to store words for a story, to manipulate the letters of a secret message, and even to store lists such as each individual's responses to the question in a survey.

::::{endnote}
:::{dropdown} What does "ordered" mean?
It doesn't mean that the items have to appear in alphabetical or numeric order. It just means that these are different lists:

```{image} ../../../img/1-introduction/list-a-b.png
:alt: "(list a b)"
:class: indent
```

```{image} ../../../img/1-introduction/list-b-a.png
:alt: "(list b a)"
:class: indent
```
:::
::::
:::::

{anchor}`vocab-6`

:::{vocab}
[**Lab 1, Page 6**](L1/06-storing-songs.md#vocab-1): **Global Variable**

A **global variable** is a variable that is usable by all scripts in the program.
:::

{anchor}`vocab-7`

:::{vocab}
[**Lab 1, Page 7**](L1/07-song-mapper.md#vocab-1): **Higher-Order Function**

Recall, a function that takes a function as input (like `map`) is called a **higher-order function**.
:::

## Lab 2: Graphics and Animation

{anchor}`vocab-8`

:::{vocab}
[**Lab 2, Page 1**](L2/01-costumes-backgrounds.md#vocab-1): **Sprites** and **Costumes**

- A **sprite** is like an actor who can do many different things, such as move, talk, follow other sprites, and whatever else you program it to do!
- A **costume** is a picture that can be "worn" by a sprite.
:::

{anchor}`vocab-9`

:::{vocab}
[**Lab 2, Page 1**](L2/01-costumes-backgrounds.md#vocab-2): **Stage** and **Background**

- The **stage** is the big rectangle in the upper right of the Snap! window. (It's white when you first open Snap!.) The stage is what users of your project see, and it's where your sprites live.

- A **background** is a picture that can be "worn" by the stage.

  ```{image} ../../../sparks/img/U2/lab02/snap-stage-label.png
  :alt: "image of the Snap! window with 'This is the Snap! stage.' typed in the big rectangle in the upper right of the Snap! window"
  :class: indent
  :height: 244px
  ```
:::

{anchor}`vocab-10`

:::{vocab}
[**Lab 2, Page 9**](L2/09-responding-events.md#vocab-1): **Event**

An **event** is something that happens, such as clicking on a sprite, pressing a key, or clicking the green flag button (![green-flag button](../../../img/sys/button-green-flag.png)) that tells the computer to do something.
:::

{anchor}`vocab-11`

::::{vocab}
[**Lab 2, Page 13**](L2/13-setting-up-click-areas.md#vocab-1): **Predicate**

A **predicate** is a hexagon-shaped reporter that asks a true/false question.

:::{endnote}
You learned about predicates in [Unit 1 Lab 6 Activity 2: L33t Text](../U1/L6/02-l33t-text.md).
:::
::::

## Lab 3: Make Some Noise

{anchor}`vocab-12`

::::{vocab}
[**Lab 3, Page 1**](L3/01-visualizing-sound-data.md#vocab-1): **Oscilloscope**

- An **oscilloscope** is an instrument that graphs a signal's intensity over time. You'll create a sound oscilloscope that shows volume (loudness) over time.

  :::{sidenote}
  <span class="small">Image from Wikipedia user Pittigrilli.</span>
  :::

  ```{image} ../../../sparks/img/U2/lab03/Tektronix_Oscilloscope_475A.png
  :alt: "real oscilloscope with many buttons and knobs and a display screen showing the plot of a wave"
  :class: indent
  ```
::::

{anchor}`vocab-13`

:::{vocab}
[**Lab 3, Page 3**](L3/03-spectrum-analyzer.md#vocab-1): **Frequency** and **Spectrum Analyzer**

- The **frequency** of a sound is its pitch. High frequencies sound "high" (sharp), and low frequencies sound "low" (boomy).
- An **spectrum analyzer** is an instrument that graphs a signal's intensity at each frequency. You'll create a sound spectrum analyzer that shows the volume of each frequency.
:::

{anchor}`vocab-14`

:::{vocab}
[**Lab 3, Page 5**](L3/05-making-noise.md#vocab-1): **Sample Rate**

The **sample rate** is how many intensity samples fit in one second of sound samples detected by the microphone.

```{image} ../../../sparks/img/U2/lab05/sample-rate-mic-samples-reporting.png
:alt: "(sample rate) of sound (microphone(samples)) reporting 44100"
:class: indent
```
:::

## Lab 4: Routing Protocols

{anchor}`vocab-15`

::::{vocab}
[**Lab 4, Page 1**](L4/01-routing.md#vocab-1): **Router**

A **router** is a special type of computing device that knows how to send messages to other internet-connected devices.

![image of a router with one line input, 4 ethernet outputs, and a power socket](../../../sparks/img/U2/lab04/router.jpg)

:::{endnote}
<span class="small">Image by Wikipedia user Asim18.</span>
:::
::::

{anchor}`vocab-16`

:::{vocab}
[**Lab 4, Page 1**](L4/01-routing.md#vocab-2): **Protocol**

A **protocol** is a standard set of rules for communication that everyone agrees to.
:::

{anchor}`vocab-17`

:::{vocab}
[**Lab 4, Page 2**](L4/02-redundancy.md#vocab-1): **Redundancy**

Network **redundancy** means multiple paths to get to the same place.
:::

{anchor}`vocab-18`

:::{vocab}
[**Lab 4, Page 2**](L4/02-redundancy.md#vocab-2): **SPOF**

In a network, a **single point of failure (SPOF)** is any connection that will bring down a piece of the network if it fails.
:::
