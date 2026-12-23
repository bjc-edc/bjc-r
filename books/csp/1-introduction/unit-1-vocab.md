# Unit 1: Introduction to Programming

## Lab 1: Click Alonzo Game

{anchor}`vocab-1`

:::{vocab}
[**Lab 1, Page 4**](1-building-an-app/4-keeping-score.md#vocab-1): **Sprites** and **Costumes**

The Alonzo character is named after Alonzo Church, a major contributor to early computer science. In this project, there are three objects related to Alonzo:

- One is a ***sprite***, which is like an actor on the stage who knows how to do many different things, such as walk around the stage and speak the lines of the play.
- The other two are ***costumes***, picture that can be "worn" by a sprite.
:::

{anchor}`vocab-2`

:::{vocab}
[**Lab 1, Page 4**](1-building-an-app/4-keeping-score.md#vocab-2): **Transparency**

The **transparency** of an image is how much you can see what's behind it. For example, here is the Alonzo sprite shown with three different transparencies (which have been set using the `ghost effect` block).

```{image} ../../../img/1-introduction/transparency2.png
:alt: "three pictures of Alonzo, with ghost effect 0%, 25%, and 50%, on a background of a brick wall"
:class: indent
```
:::

## Lab 2: Gossip

{anchor}`vocab-3`

:::::{vocab}
[**Lab 2, Page 3**](2-gossip-and-greet/3-customizing.md#vocab-1): **Lists**, **Strings**, and **Concatenation**

- {ap-standard}`AAP-1.C.1 first sentence`

  ::::{sidenote}
  :size: big

  :::{dropdown} What does "ordered" mean?
  It doesn't mean that the items have to appear in alphabetical or numeric order. It just means that ![(list a b)](../../../img/1-introduction/list-a-b.png) is a different list from ![(list b a)](../../../img/1-introduction/list-b-a.png).
  :::
  ::::

  A **list** is an ordered sequence of items. You've seen this example:

  ```{image} ../../../img/1-introduction/list-from-who-result.png
  :alt: "list{Senora, Ms. C, my cat, Hannah, Jake}"
  :class: indent
  ```

- {ap-standard}`AAP-2.D.1, AAP-2.D.2`

  The items of this list are *strings*. A **string** is a sequence of characters (letters, digits, punctuation, etc.). A **substring** is just a piece of some existing string. For example, "Hanna," "anna", and "nnah" are each substrings of the string "Hannah." (The empty string as well as the original string are both also substrings.)

- To **concatenate** strings means to make a bigger string by connecting two or more smaller strings. In Snap!, the <img src="../../../img/blocks/join()().png" alt="join () ()" class="nopadtb"> block lets you concatenate strings.
:::::

{anchor}`vocab-4`

:::{vocab}
[**Lab 2, Page 3**](2-gossip-and-greet/3-customizing.md#vocab-2): **Debugging**

The process of testing, finding problems, and fixing them is called **debugging**.
:::

{anchor}`vocab-5`

:::{vocab}
[**Lab 2, Page 4**](2-gossip-and-greet/4-making-a-new-block.md#vocab-1): **Procedures**, **Reporters**, and **Commands**

{ap-standard}`AAP-3.A.1, AAP-3.A.2`

A **procedure** is a named sequence of instructions that may take inputs and may report a value. Some languages call procedures *methods* or *functions*. Here are two types of procedures you have seen in Snap!:

- **Reporters** have an oval shape. They *report a value*.

  ```{image} ../../../img/blocks/pick-random-empty-full-size.png
  :alt: "pick random () to ()"
  :class: indent
  ```

  ```{image} ../../../img/blocks/list-full-size.png
  :alt: "list ()"
  :class: indent
  ```

  ```{image} ../../../img/1-introduction/plus.png
  :alt: "() + ()"
  :class: indent
  ```

- **Commands** have a jigsaw puzzle shape. They *tell the computer to do something* without reporting a value.

  ```{image} ../../../img/blocks/broadcast.png
  :alt: "broadcast ()"
  :class: indent
  ```

  ```{image} ../../../img/blocks/point-in-direction-blank.png
  :alt: "point in direction ()"
  :class: indent
  ```

  ```{image} ../../../img/blocks/say-empty-full-size.png
  :alt: "say ()"
  :class: indent
  ```
:::

{anchor}`vocab-6`

:::{vocab}
[**Lab 2, Page 5**](2-gossip-and-greet/5-if-else.md#vocab-1): **Expressions** and **Values**

{ap-standard}`AAP-2.B.3, AAP-2.B.4`

- An **expression** is a either a constant value (such as "4" or "winter") or a call to a reporter block including its inputs (such as ![number](../../../img/2-complexity/number.png), <img src="../../../img/1-introduction/5+(4x3).png" alt="5 + (4 * 3)" class="nopadtb">, or ![join (who) ( ) (does what) ( ) (who)](../../../img/2-complexity/join-who-doeswhat-who.png)).
- Expressions are evaluated to produce a *single* **value** (a value can be a number, a string, a sprite, a costume, a script, a list—anything). For example, <img src="../../../img/1-introduction/5+(4x3).png" alt="5 + (4 * 3)" class="nopadtb"> will be evaluated to 17.
:::

## Lab 3: Modern Art with Polygons

{anchor}`vocab-7`

::::{vocab}
[**Lab 3, Page 1**](3-drawing/1-exploring-motion.md#vocab-1)**: Algorithm** and **Pseudocode**

{ap-standard}`AAP-2.A.1, AAP-2.A.2, AAP-2.A.3`

An **algorithm** is a sequence of steps that are usually performed by a computer. The algorithm doesn't have to be written in any particular programming language or even in a programming language at all; you can write your algorithm in English or any other human language. Some people call an algorithm written in human language **pseudocode**. Once you know the steps that the computer will take, you can code your algorithm in the programming language of your choice.

:::{endnote}
What's the purpose of "pseudocode"? Why write an algorithm vaguely in English when you could write it precisely in Snap!? If you were programming in a punctuation-heavy language, designing your program in pseudocode would help you focus on the important ideas instead of on details like quotation marks and semicolons. But pseudocode isn't as necessary with a language like Snap!, and pseudocode can make it easy for you to fall into wishful thinking about what the computer is capable of (such as writing "Pick tomorrow's winning lottery numbers" or "Here's the melody; write the harmony").
:::
::::

{anchor}`vocab-8`

:::{vocab}
[**Lab 3, Page 3**](3-drawing/3-blocks-with-inputs.md#vocab-1): What's an input? **Parameter** vs. **Argument**

{ap-standard}`AAP-3.A.3`

- A **parameter** (or *formal parameter*) is the input *name,* such as {var}`number of branches`. The input name is set in the block definition. It never changes.

  ```{image} ../../../img/1-introduction/example-parameter.png
  :alt: "image of complete pinwheel, branches:(number of branches) block definition with parameter label pointing to number of branches"
  :class: indent
  ```

- An **argument** (or *actual argument*) is the input *value,* such as 6 for a hexagonal pinwheel. The input value is given each time the block is run; it can be a different value each time.

  ```{image} ../../../img/1-introduction/example-argument.png
  :alt: "pinwheel, branches: (6) with argument label pointing to the input 6"
  :class: indent
  ```

We use the word "input" both for parameters (input names) and for arguments (input values).
:::

{anchor}`vocab-9`

:::{vocab}
[**Lab 3, Page 6**](3-drawing/6-the-for-block.md#vocab-1): **Iteration**

{ap-standard}`AAP-2.J.1`

Computer scientists describe a repeating program structure as *looping*, *repetition*, or **iteration**.

{ap-standard}`AAP-2.K.1`

The code can be repeated `forever`, a specific number of times (such as when using `repeat`), or until something specific happens (such as when using `repeat until` as you'll see in Lab 5).

```{image} ../../../img/1-introduction/repeat-4(move-100-turn-right-90).png
:alt: "repeat (4) (move (100), turn clockwise (90))"
:class: indent
```

```{image} ../../../img/1-introduction/move-tiny-no-hat.png
:alt: "repeat until (touching (Leader)?) { point towards (Leader) move (1) steps }"
:class: indent
```
:::

## Lab 4: Protecting Your Privacy

{anchor}`vocab-10`

:::{vocab}
[**Lab 4, Page 1**](4-privacy/1-your-image-in-the-cloud.md#vocab-1): **Personally Identifiable Information (PII)**

{ap-standard}`IOC-2.A.1`

Information that can identify you as an individual is called **personally identifiable information (PII)**. It includes details that could reveal who you are—such as your Social Security number, age, race, phone number(s), medical information, financial information, or biometric data like a thumbprint or face scan.
:::

## Lab 5: Follow the Leader

{anchor}`vocab-11`

:::{vocab}
[**Lab 5, Page 2**](5-follow-the-leader/2-sprite-interaction.md#vocab-1): **Infinite Loop**

When a program keeps running forever, that's called an **infinite loop**.
:::

{anchor}`vocab-12`

:::{vocab}
[**Lab 5, Page 2**](5-follow-the-leader/2-sprite-interaction.md#vocab-2): **Code Segment**

{ap-standard}`CRD-2.B.2, AAP-2.B.2, AAP-2.B.6`

A **code segment** is a sequence of connected instructions that carry out a purposeful action, such as the one pictured on the left, which animates a conversation. The instructions in the code segment are carried out in order, from top to bottom.
:::
