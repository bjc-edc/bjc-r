# The Digital Domain: Logic Gates

:::{todo}
MF: lightly clean up to make the text more concise

Do we have any interest in salvaging the logic gates/XOR project that Selim and I worked on? --MF, 3/25/19
:::

:::{learn}
**On this page,** you review three Boolean operators (`and`, `or`, and `not`) and learn how they relate to electronic circuitry.
:::

In a circuit with billions of transistors, or even thousands of transistors, hardware designers can't think about each individual transistor. Just as programmers use abstraction, hardware architects use abstractions, in which a group of transistors and other circuit elements are considered as a single thing. What kinds of things? There are basically two kinds, one for memory and one for computation.

::::{endnote}
:::{dropdown} Learn more about memory.
Memory is made out of *flip-flops.* A flip-flop is a circuit that has two stable states, on and off. An input signal can tell it to turn on, turn off, or change whatever it's state is. Once that happens, the flip-flop stays in the new state until it gets another signal. It has an output that reflects its state: on if the flip-flop is on, off if it's off.
:::
::::

## Boolean Operators

The circuits to do computation are more interesting. They compute *functions,* just like reporters in Snap!. Since computers do a lot of arithmetic, you might think that the basic circuit functions would be addition, subtraction, multiplication, and division, but that's not the case. Of course there *are* circuits to do those things, but they're made out of *logic gates:* circuits that compute **Boolean functions**: `and`, `or`, and `not`.

The reason that Boolean functions are considered more fundamental is that their inputs and outputs can be represented with a single wire going into or out from the circuit. That's not true about arithmetic functions. If you consider a voltage on a wire as meaning 1, and no voltage as meaning 0, then you have to see that an adder will have *three* possible output values, because 1+1=2, which is neither 0 nor 1. By contrast, if you consider a voltage on a wire as meaning True, and no voltage as meaning False, then the output from a Boolean function of two inputs can still only be True or False, so only one output wire is needed.

You saw some examples in [Unit 2 Lab 3: Making Decisions by Using Predicates](../../2-complexity/3-predicates/1-what-is-predicate.md): `AND`, `OR`, and `NOT`:

```{image} ../../../../img/6-computers/logical-operators/and-TT-reporting.png
:alt: "(true) AND (true) reporting true"
:class: indent
```

```{image} ../../../../img/6-computers/logical-operators/and-TF-reporting.png
:alt: "(true) AND (false) reporting false"
:class: indent
```

```{image} ../../../../img/6-computers/logical-operators/and-FF-reporting.png
:alt: "(false) AND (false) reporting false"
:class: indent
```

```{image} ../../../../img/6-computers/logical-operators/or-TT-reporting.png
:alt: "(true) OR (true) reporting true"
:class: indent
```

```{image} ../../../../img/6-computers/logical-operators/or-TF-reporting.png
:alt: "(true) OR (false) reporting true"
:class: indent
```

```{image} ../../../../img/6-computers/logical-operators/or-FF-reporting.png
:alt: "(false) OR (false) reporting false"
:class: indent
```

```{image} ../../../../img/6-computers/logical-operators/not-T-reporting.png
:alt: "NOT (true) reporting false"
:class: indent
```

```{image} ../../../../img/6-computers/logical-operators/not-F-reporting.png
:alt: "NOT (false) reporting true"
:class: indent
```

:::::{endnote}
**Some other ways to think about Boolean operators:** It is possible to emulate Boolean operations electronically and these operations are sometimes represented as truth tables (either with true/false or ones/zeros).

- ::::{dropdown} A circuit emulation and truth tables for `and`.
  This electric circuit shows a simplified way to emulate the Boolean operator `and` electronically. The two switches are in *series*; if both of the switches are on, the current flows and the light bulb turns on.

  :::{todo}
  I wonder about making this simpler by including a pic of a battery in the animation. Students have a lot to manage in this endnote *without* this extra piece of information that isn't critical for the learning they are supposed to be doing. --MF, 12/4/17

  ```{image} ../../../../img/6-computers/LogicGates_img/Animations/gif/AND_Animation_MF.gif
  :alt: "Electric circuit for AND: The animation shows a single loop of wire connecting a light bulb, a battery, and two switches in series (one after the other). When either or both switch is open, the light is off, and when both switches are closed, the light turns on."
  :class: indent
  ```
  :::

  :::{sidenote}
  This symbol in the circuit diagrams represents a battery.\
  <img src="../../../../img/6-computers/LogicGates_img/Circuits/BatterySymbol.png" alt="Battery symbol in a circuit" height="75"> <img src="../../../../img/6-computers/LogicGates_img/Circuits/Battery.png" alt="Battery" height="75">
  :::

  ```{image} ../../../../img/6-computers/LogicGates_img/Animations/gif/AND_Animation.gif
  :alt: "Electric circuit for AND: The animation shows a single loop of wire connecting a light bulb, a battery, and two switches in series (one after the other). When either or both switch is open, the light is off, and when both switches are closed, the light turns on."
  :class: indent
  :width: 333px
  :height: 250px
  ```

  :::{sidenote}
  These two tables are identical. One just shows the same pattern with true/false and the other with ones/zeros.
  :::

  :::{div}
  :class: bjc-table truth

  <table>
  <tr><th colspan="2" scope="colgroup">inputs</th><th scope="col">output</th></tr>
  <tr><th scope="col">A</th><th scope="col">B</th><th scope="col">A <code>and</code> B</th></tr>
  <tr><td>False</td><td>False</td><td>False</td></tr>
  <tr><td>False</td><td>True</td><td>False</td></tr>
  <tr><td>True</td><td>False</td><td>False</td></tr>
  <tr><td>True</td><td>True</td><td>True</td></tr>
  </table>
  :::

  :::{div}
  :class: bjc-table truth bordered

  <table>
  <tr><th colspan="2" scope="colgroup">inputs</th><th scope="col">output</th></tr>
  <tr><th scope="col">A</th><th scope="col">B</th><th scope="col">A <code>and</code> B</th></tr>
  <tr><td>0</td><td>0</td><td>0</td></tr>
  <tr><td>0</td><td>1</td><td>0</td></tr>
  <tr><td>1</td><td>0</td><td>0</td></tr>
  <tr><td>1</td><td>1</td><td>1</td></tr>
  </table>
  :::
  ::::

- ::::{dropdown} A circuit emulation and truth tables for `or`.
  This electric circuit shows a simplified way to emulate the Boolean operator `or` electronically. The two switches are in *parallel*; if either (or both) of the switches are on, the current flows and the light bulb turns on.

  ```{image} ../../../../img/6-computers/LogicGates_img/Animations/gif/OR_Animation.gif
  :alt: "Electric circuit for OR: The animation shows a battery connecting to two switches in parallel (one above the other) via the forking of an electrical wire and then the wire un-forking and connecting to a light bulb before returning to the battery. When either or both switches are closed, the light is on, and when both switches are open, the light turns off."
  :class: indent
  :width: 335px
  :height: 250px
  ```

  :::{sidenote}
  :size: big

  As with the `and` tables, these two tables are identical except for whether they use true/false or ones/zeros.

  In ordinary language, the word "or" can have two slightly different meanings. *Inclusive or* means "at least one of these": If it's raining *or* it's really cold out, you need your overcoat. (If it's both raining and cold, you'd still wear the coat.) *Exclusive or* means "this or that, but not both": Eat your vegetables *or* you won't get any dessert. (You'd feel cheated if you ate the vegetables and still didn't get dessert.) In computer science (as in mathematics) the word "or" by itself always means inclusive or, as you can see in this truth table. If you mean "exclusive or," you have to say that.
  :::

  :::{div}
  :class: bjc-table truth bordered

  <table>
  <tr><th colspan="2" scope="colgroup">inputs</th><th scope="col">output</th></tr>
  <tr><th scope="col">A</th><th scope="col">B</th><th scope="col">A <code>or</code> B</th></tr>
  <tr><td>False</td><td>False</td><td>False</td></tr>
  <tr><td>False</td><td>True</td><td>True</td></tr>
  <tr><td>True</td><td>False</td><td>True</td></tr>
  <tr><td>True</td><td>True</td><td>True</td></tr>
  </table>
  :::

  :::{div}
  :class: bjc-table truth bordered

  <table>
  <tr><th colspan="2" scope="colgroup">inputs</th><th scope="col">output</th></tr>
  <tr><th scope="col">A</th><th scope="col">B</th><th scope="col">A <code>or</code> B</th></tr>
  <tr><td>0</td><td>0</td><td>0</td></tr>
  <tr><td>0</td><td>1</td><td>1</td></tr>
  <tr><td>1</td><td>0</td><td>1</td></tr>
  <tr><td>1</td><td>1</td><td>1</td></tr>
  </table>
  :::
  ::::

- ::::{dropdown} A circuit emulation and truth tables for `not`.
  This electric circuit shows a simplified way to emulate the Boolean operator `not` electronically. This switch is basically a *circuit breaker*: if the switch is *on*, the current flow is broken and the light bulb turns off; if the switch is off, the current flows directly to the light bulb and the light bulb turns on.

  ```{image} ../../../../img/6-computers/LogicGates_img/Animations/gif/NOT_Animation2.gif
  :alt: "Electric circuit for NOT: The animation shows a a single loop of wire connecting a battery to a circuit breaker and a light bulb. When the circuit breaker is open, the light is on, and when the circuit breaker is closed, the light turns off."
  :class: indent
  :width: 335px
  :height: 250px
  ```

  :::{sidenote}
  As with the other tables, these are identical for true/false vs. ones/zeros.
  :::

  :::{div}
  :class: bjc-table truth bordered

  <table>
  <tr><th scope="col">input</th><th scope="col">output</th></tr>
  <tr><th scope="col">A</th><th scope="col"><code>not</code> A</th></tr>
  <tr><td>False</td><td>True</td></tr>
  <tr><td>True</td><td>False</td></tr>
  </table>
  :::

  :::{div}
  :class: bjc-table truth bordered

  <table>
  <tr><th scope="col">input</th><th scope="col">output</th></tr>
  <tr><th scope="col">A</th><th scope="col"><code>not</code> A</th></tr>
  <tr><td>0</td><td>1</td></tr>
  <tr><td>1</td><td>0</td></tr>
  </table>
  :::
  ::::
:::::

## Logic Gates

Inside a computer, Boolean operations are implemented in physical circuitry using logic gates. (A single gate implements one of the basic functions `and`, `or`, or `not`.) Logic circuits are often represented with drawings that help engineers see how the information will flow through a circuit. For example, the following diagram of a logic circuit with two gates represents the Boolean expression ![A or (A and B)](<../../../../img/6-computers/(a)or((a)and(b))-booleans.png>). Can you see how?

```{image} ../../../../img/6-computers/(a)or((a)and(b))-gate.png
:alt: "logic gate diagram of (A or (A and B))"
:class: indent noshadow
```

:::{for-you-to-do}
1. ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner-mini.png) Look at the logic circuit drawn above. For what values of A and B will the output be `true`?
:::

:::{take-note}
On the previous page, you learned about tungsten and tin, and here we're talking about Boolean functions. In what sense is this less abstract? **From the point of view of the chip designer, logic gates are the fundamental building blocks of a digital circuit.** (The actual physical chip fabrication is at an even lower level of abstraction, in the analog domain.)

```{image} ../../../../img/6-computers/hardware-abstraction.png
:alt: "diagram of computer abstraction hierarchy showing three levels of decreasing abstraction: software domain (including applications, programming languages, libraries, and operating systems), digital domain (including architecture, components, integrated circuits, and logic gates), and analog domain (including transistors); there is a dividing line between the software and digital domains labeled 'program abstraction barrier' and a dividing line between the digital and analog domains labeled 'digital abstraction barrier;' there is a vertical double-headed arrow on the right indicating that the items listed first on the list (and their sub-lists) have a 'high level of abstraction' and those lower on the list have a 'low level of abstraction'"
:class: indent noshadow
```
:::

:::::{for-you-to-do}
2. {anchor}`self-check-1`

   ::::{self-check}
   Which of the following expressions will report `true`?

   :::{div}
   :class: list-upper-roman

   1. ![(T and F) and (not (T and F))](../../../../img/6-computers/boolean-quiz-a.png)
   2. ![(not (T or F)) or (T or F)](../../../../img/6-computers/boolean-quiz-b.png)
   :::

   :::{choice} I only
   Evaluate each part separately first, and then determine what the outermost block in each expression will report. In expression I: What does `(true) and (false)` report? What does `not((true) and (false))` report? In expression II: What does `(true) or (false)` report? What does `not((true) or (false))` report?
   :::

   :::{choice} II only
   :correct:

   Correct!
   :::

   :::{choice} I and II
   Take another look at expression I. What does `not((true) and (false))` (on the right) report to the outermost `and` block?
   :::

   :::{choice} Neither I nor II
   Take another look at expression II. What does `(true) and (false)` (on the right) report to the outermost `or` block?
   :::
   ::::

3. {anchor}`self-check-2`

   ::::{self-check}
   Which of the following logic circuits will report `true`? (T stands for `true`, and F stands for `false`.)

   :::{sidenote}
   This problem is probably *harder* than something you'll see on the exam, so if you can get this one, you are doing great!
   :::

   :::{div}
   :class: bjc-table

   <table>
   <tr><td><ol start="1"> <li><img src="../../../../img/6-computers/logic-gates-quiz-b.png" alt="logic gate diagram of (not ((T and F)) or (T and F))" class="noshadow"></li> </ol></td><td><ol start="2"> <li><img src="../../../../img/6-computers/logic-gates-quiz-a.png" alt="logic gate diagram of ((T or F) and (not (T or F)))" class="noshadow"></li> </ol></td></tr>
   </table>
   :::

   :::{choice} I only
   :correct:

   Correct!
   :::

   :::{choice} II only
   Try building both diagrams in Snap! similarly to the images in Question 1 above.
   :::

   :::{choice} I and II
   Take another look at diagram II. What signal does the right side send to the AND gate?
   :::

   :::{choice} Neither I nor II
   Take another look at diagram I. What signal does the left side send to the OR gate?
   :::
   ::::
:::::

::::{endnote}
:::{dropdown} How do engineers draw logic gates?
```{image} ../../../../img/6-computers/logic-gates-example-circuit.png
:alt: "logic gate diagram of (not and) and (or)"
:class: imageRight
```

Engineers typically draw logic gates horizontally and use special shapes that represent each gate:

```{image} ../../../../img/6-computers/LogicGates_img/Gates/AND.png
:alt: "AND-gate"
:class: indent
:width: 151px
:height: 80px
```

```{image} ../../../../img/6-computers/LogicGates_img/Gates/OR.png
:alt: "OR-gate"
:class: indent
:width: 156px
:height: 81px
```

```{image} ../../../../img/6-computers/LogicGates_img/Gates/NOT.png
:alt: "NOT-gate"
:class: indent
:width: 126px
:height: 69px
```

For example, engineers would draw the logic circuit shown at right like this:

```{image} ../../../../img/6-computers/LogicGates_img/Circuits/notandandor.png
:alt: "Engineer's version a logic gate with (not and) and (or)"
:class: indent
:height: 250px
```

Do an [image search for "logic gate diagrams"](https://www.duckduckgo.com/?q=logic+gate+diagrams&ia=images&iax=imageslogic+gate+diagrams&ia=images&iax=images) to see more examples.
:::
::::

:::{todo}
There is a commented out ifTime here that would link to the adder project. I think we should add it back in as a TIF once that optional project is done. --MF, 11/30/17
:::
