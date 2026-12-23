# Unit 1 Self-Check Questions

## Lab 2: Gossip

::::{self-check}
:standard: "AAP-2.D"

:::{div}
:class: additional-info

from [**Lab 2, Page 3**](2-gossip-and-greet/3-customizing.md#self-check-1)
:::

Which ***two*** of the following sentences could be reported by `gossip`?

```{image} ../../../img/1-introduction/gossip-definition.png
:alt: "gossip: (report (join (who) ( ) (does what) ( ) (who)))"
:class: indent
```

:::{endnote}
For reference:

```{image} ../../../img/1-introduction/who-block-definition.png
:alt: "who reporter block definition: report (item (random) of (list (Señora) (Ms. C) (my cat) (Hannah) (Jake)))"
:class: indent
```

```{image} ../../../img/1-introduction/does-what-block-definition.png
:alt: "does what reporter block definition: report (item (random) of (list (listened to) (loves) (ran away from) (helped) (is in a band with)))"
:class: indent
```
:::

:::{choice} Señora and Ms. C helped.
It's true that there are two people (two "who"s) and one action (one "does what"), but they aren't in the right order. Also, the word "and" isn't anywhere in the program.
:::

:::{choice} Señora ran away from my cat.
:correct:

Correct! This follows the pattern: "who," "does what," "who."
:::

:::{choice} Hannah listened to Hannah.
:correct:

Correct! This follows the pattern: "who," "does what," "who."
:::

:::{choice} Jake helped.
This sentence is missing the second "who."
:::
::::

::::{self-check}
:standard: "AAP-3.E"

:::{div}
:class: additional-info

from [**Lab 2, Page 5**](2-gossip-and-greet/5-if-else.md#self-check-1)
:::

```{image} ../../../img/1-introduction/more-complicated-who-script.png
:alt: "more complicated who { if (pick random (1) to (4)) = (3) { report (join (who) (', who') (does what) ( ) (who) (,)) } else { report (who) } }"
:class: imageRight
```

About how often will `more complicated who` pick the more complicated choice?

:::{choice} Half the time
If a number is chosen randomly from 1, 2, 3, and 4, about how often will that number be 3?
:::

:::{choice} A third of the time
If a number is chosen randomly from 1, 2, 3, and 4, about how often will that number be 3?
:::

:::{choice} A quarter of the time
:correct:

Correct!
:::

:::{choice} Three quarters of the time
If a number is chosen randomly from 1, 2, 3, and 4, about how often will that number be 3?
:::
::::

::::{self-check}
:standard: "AAP-3.E"

:::{div}
:class: additional-info

from [**Lab 2, Page 5**](2-gossip-and-greet/5-if-else.md#self-check-2)
:::

```{image} ../../../img/1-introduction/more-complicated-who-script.png
:alt: "more complicated who { if (pick random (1) to (4)) = (3) { report (join (who) (', who') (does what) ( ) (who) (,)) } else { report (who) } }"
:class: imageRight
```

Here is the script inside `more complicated who`. What change to this script will make the more complicated phrase appear more often?

:::{choice} Change the 4 to 5.
Then three will be the randomly chosen number one out of five times instead of one out of four, and so we'll have a complicated subject less often.
:::

:::{choice} Change the 4 to 3.
:correct:

Correct! Three will then be the chosen number one out of three times, and so we'll have a complicated subject more often.
:::

:::{choice} Change the 3 to 1.
1 is just as likely a random choice as 3, one out of four times, and we'll have a complicated subject just as often as before.
:::

:::{choice} Change the 3 to 5.
The chosen number can never be 5, so we'll never get a complicated subject.
:::
::::

:::::{self-check}
:standard: "AAP-3.E"

:::{div}
:class: additional-info

from [**Lab 2, Page 5**](2-gossip-and-greet/5-if-else.md#self-check-3)
:::

::::{sidenote}
:size: big

:::{dropdown} Click for a review of odd and even numbers.
An **even** number is an integer that is divisible by 2 (such as 2, 14, 0, -4, -6, -28, and -176).

In contrast, **odd** numbers are integers *not* divisible by 2 (such as 1, 3, 9, 17, -5, -33, and -221).
:::
::::

Which expression will return a random *even* number between 1 and 10?

:::{choice} `RANDOM(2, 10)`
`RANDOM(2, 10)` will return 2, 3, 4, 5, 6, 7, 8, 9, or 10.
:::

:::{choice} `2 * RANDOM(1, 5)`
:correct:

Correct! `RANDOM(1, 5)` will return 1, 2, 3, 4, or 5, and so `2 * RANDOM(1, 5)` will return 2, 4, 6, 8, or 10.
:::

:::{choice} `RANDOM(1, 10) / 2`
`RANDOM(1, 10)` will return 1, 2, 3, 4, 5, 6, 7, 8, 9, or 10, and so `RANDOM(1, 10) / 2` will return ½, 1, 1&nbsp;½, 2, 2&nbsp;½, 3, 3&nbsp;½, 4, 4&nbsp;½, 5.
:::

:::{choice} `RANDOM(1, 5)`
`RANDOM(1, 5)` will return 1, 2, 3, 4, or 5.
:::
:::::

::::{self-check}
:standard: "AAP-3.E"

:::{div}
:class: additional-info

from [**Lab 2, Page 5**](2-gossip-and-greet/5-if-else.md#self-check-4)
:::

Which expression will simulate the rolling of two dice?

:::{choice} `RANDOM(1, 6) + RANDOM(1, 6)`
:correct:

Correct! `RANDOM(1, 6)` will return 1, 2, 3, 4, 5, or 6 with equal probability, simulating one die, and so `RANDOM(1, 6) + RANDOM(1, 6)` will return 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, or 12 with the same probability as two dice.
:::

:::{choice} `2 * RANDOM(1, 6)`
You have the right idea, using `RANDOM(1, 6)` for the roll of a single die. But this expression doesn't roll two dice; it rolls one die and doubles the result. So `2 * RANDOM(1, 6)` will only return 2, 4, 6, 8, 10, or 12.
:::

:::{choice} `RANDOM(2, 12)`
`RANDOM(2, 12)` will return 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, or 12 equally often. Do you score 2 rolling two dice as often as you score 6?
:::

:::{choice} `RANDOM(1, 12)`
Can you score a total of 1 by rolling two dice?
:::
::::

## Lab 3: Modern Art with Polygons

::::{self-check}
:standard: "AAP-2.A.1"

:::{div}
:class: additional-info

from [**Lab 3, Page 1**](3-drawing/1-exploring-motion.md#self-check-1)
:::

Which of the following are examples of algorithms?

:::{choice} Snap! code that adds two numbers together.
:correct:

This is an example of an algorithm, but it's not the only one on this list.
:::

:::{choice} Directions for how to get from one point to another on a map.
:correct:

This is an example of an algorithm, but it's not the only one on this list.
:::

:::{choice} A sequence of different moves you do in a video game.
:correct:

This is an example of an algorithm, but it's not the only one on this list.
:::

:::{choice} A recipe to bake a cake with precise measurements and instructions.
:correct:

This is an example of an algorithm, but it's not the only one on this list.
:::
::::

:::::{self-check}
:::{div}
:class: additional-info

from [**Lab 3, Page 2**](3-drawing/2-exploring-snap-drawing-motion.md#self-check-1)
:::

What shape would the following script draw?

```{image} ../../../img/1-introduction/pentagon-draw-script.png
:alt: "clear; pen down; repeat (5) {move (100) steps; turn right (360-divided-by-5) degrees}"
:class: indent
```

::::{choice}
:correct:

```{image} ../../../img/1-introduction/pentagon-with-sprite.png
:alt: "pentagon"
:class: noshadow
```

:::{feedback}
Correct! The turn angles, number of steps, and number of turns needed to make this shape matches the script.
:::
::::

::::{choice}
```{image} ../../../img/1-introduction/five-branch-asterisk.png
:alt: "asterisk with five branches"
:class: noshadow
```

:::{feedback}
This shape requires the sprite to move backwards in addition to moving forward.
:::
::::

::::{choice}
```{image} ../../../img/1-introduction/five-sides-not-closed.png
:alt: "figure with five sides, but not a closed polygon"
:class: noshadow
```

:::{feedback}
The turn angles needed to make this shape do not match the script.
:::
::::

::::{choice}
```{image} ../../../img/1-introduction/circle-with-sprite.png
:alt: "circle"
:class: noshadow
```

:::{feedback}
The number of turns, turn angles, and number of steps moved needed to make this shape does not match the script.
:::
::::
:::::

::::{self-check}
:standard: "CRD-2.G.2"

:::{div}
:class: additional-info

from [**Lab 3, Page 3**](3-drawing/3-blocks-with-inputs.md#self-check-1)
:::

Consider these two scripts, and check all that are true.

```{image} ../../../img/1-introduction/1-3-3-compare-script-1.png
:alt: "pen down; repeat (10) {move (10) steps; turn right (15) degrees}"
:class: indent
```

![pen down (with comment: set pen color to green); repeat (10) {move (10) steps; turn right (15) degrees}](../../../img/1-introduction/1-3-3-compare-script-2.png)

:::{choice} Both scripts have the same behavior.
:correct:

Correct! One script has a comment, but it doesn’t change how the program runs.
:::

:::{choice} One script has a comment, but it doesn’t change how the program runs.
:correct:

Correct! Adding a comment does not change the script.
:::

:::{choice} In one script, the pen color will be green.
Adding a comment will not change the behavior of the script.
:::

:::{choice} The script with the comment will not run.
A script will run exactly the same way with or without a comment.
:::
::::

::::{self-check}
:standard: "AAP-3.B.4"

:::{div}
:class: additional-info

from [**Lab 3, Page 4**](3-drawing/4-modify-your-pinwheel.md#self-check-1)
:::

If you were trying to make the image below, what correctly describes the choice of whether or not to use a procedure to draw the pinwheels?

```{image} ../../../img/1-introduction/assorted-pinwheels.png
:alt: "assortment of pinwheels"
:class: indent
```

:::{choice} A procedure should not be used in this case because the pinwheels are too different from each other.
Procedures can handle variations by using parameters.
:::

:::{choice} A procedure could improve the efficiency of drawing pinwheels, resulting in faster drawing of the image on the screen.
While procedures can improve efficiency, it will not change the drawing time for this project.
:::

:::{choice} A procedure would allow for random placement of pinwheels, adding artistic variation to the image.
Using a procedure does not change whether or not new pinwheels are placed randomly.
:::

:::{choice} A procedure would facilitate code reuse, enabling easy replication of pinwheel designs with different input parameters.
:correct:

Correct! Using procedures promotes code reuse and adaptability for different pinwheel designs.
:::
::::

::::{self-check}
:standard: "AAP-3.B.5"

:::{div}
:class: additional-info

from [**Lab 3, Page 5**](3-drawing/5-remix-your-pinwheel.md#self-check-1)
:::

Which statement best illustrates the importance of using parameters in programming procedures (such as {var}`number of branches` in the `pinwheel` code)?

:::{choice} Parameters restrict the flexibility of procedures, making them applicable to only specific input values.
Parameters increase flexibility by allowing different input values.
:::

:::{choice} Parameters make procedures harder to understand for beginners and should be avoided whenever possible.
Parameters can enhance understanding by making procedures adaptable.
:::

:::{choice} Parameters enable procedures to be generalized, allowing them to be reused with various input values (arguments).
:correct:

Correct! Parameters generalize procedures, enabling reuse with different inputs.
:::

:::{choice} Parameters can be omitted without affecting the functionality of a procedure.
Parameters broaden the functionality of procedures.
:::
::::

:::::{self-check}
:standard: "AAP-2.J.1"

:::{div}
:class: additional-info

from [**Lab 3, Page 6**](3-drawing/6-the-for-block.md#self-check-1)
:::

Given the program code below, what will the output be?

```{image} ../../../img/1-introduction/1-3-6-mystery-for-loop.png
:alt: "for (i)=(1) to (4) {repeat (4) {move ((i)*(20)) steps; turn right (90) degrees}}"
:class: indent
```

::::{choice}
```{image} ../../../img/1-introduction/1-3-6-three-nested-squares.png
:alt: "three nested squares"
:class: noshadow
```

:::{feedback}
The pattern is not repeated the correct number of times.
:::
::::

::::{choice}
:correct:

```{image} ../../../img/1-introduction/1-3-6-four-nested-squares.png
:alt: "four nested squares"
:class: noshadow
```

:::{feedback}
Correct! The shape correctly shows increasing steps with four iterations and proper turning.
:::
::::

::::{choice}
```{image} ../../../img/1-introduction/1-3-6-spiral-of-nested-squares.png
:alt: "three nested squares, growing in a spiral"
:class: noshadow
```

:::{feedback}
The pattern is not repeated the correct number of times.
:::
::::

::::{choice}
```{image} ../../../img/1-introduction/1-3-6-three-nested-triangles.png
:alt: "three nested triangles"
:class: noshadow
```

:::{feedback}
The shape does not show the correct turn angle.
:::
::::
:::::

## Lab 4: Protecting Your Privacy

::::{self-check}
:standard: "IOC-2.A.1"

:::{div}
:class: additional-info

from [**Lab 4, Page 1**](4-privacy/1-your-image-in-the-cloud.md#self-check-1)
:::

What is a potential effect of having your PII (personally identifiable information) shared online?

:::{choice} It may limit the number of advertisements you see.
Sharing PII does not limit advertisements.
:::

:::{choice} It can be used for identity theft, harassment, or fraud.
:correct:

Correct! Shared PII can be exploited for identity theft, harassment, or fraud.
:::

:::{choice} It increases the efficiency of your internet browsing.
Sharing PII does not improve internet browsing efficiency.
:::

:::{choice} It automatically updates your software.
PII sharing does not relate to software updates.
:::
::::

::::{self-check}
:standard: "IOC-2.A.5"

:::{div}
:class: additional-info

from [**Lab 4, Page 2**](4-privacy/2-examining-privacy.md#self-check-1)
:::

By selling data to third parties without the consumer's consent, a company is doing which of the following?

:::{choice} Misusing customer data for company profit.
:correct:

Correct! Selling data without consent is misuse for profit.
:::

:::{choice} Using customer data to improve product quality.
Selling data without consent does not improve product quality.
:::

:::{choice} Storing it securely in the third party’s database systems.
The issue is not about secure storage but unauthorized selling.
:::

:::{choice} Collaborating with customers to enhance data protection.
Selling data without consent does not enhance data protection.
:::
::::

::::{self-check}
:standard: "IOC-2.A.8"

:::{div}
:class: additional-info

from [**Lab 4, Page 2**](4-privacy/2-examining-privacy.md#self-check-2)
:::

Which of the following is an example of how PII and other information collected by a website can be used to benefit the user?

:::{div}
:class: list-lower-roman

1. Improving user experience.
2. Restricting access to information based on geographical location.
3. Providing personalized services.
:::

:::{choice} i only
Improving user experience is a benefit, but it’s not the only one.
:::

:::{choice} ii only
Restricting access doesn't directly benefit the user.
:::

:::{choice} i and ii
Restricting access doesn't directly benefit the user.
:::

:::{choice} i and iii
:correct:

Correct! Improving user experience and providing personalized services benefit users are both benefits.
:::
::::

::::{self-check}
:standard: "IOC-1.F.11"

:::{div}
:class: additional-info

from [**Lab 4, Page 4**](4-privacy/4-privacy-affected.md#self-check-1)
:::

What is the primary reason why facial recognition technology is considered controversial?

:::{choice} Because it is less accurate than traditional identification methods.
Facial recognition can be highly accurate.
:::

:::{choice} Due to its potential for misuse in surveillance and privacy violations.
:correct:

Correct! The primary controversy is its potential for misuse and privacy violations. Computing innovations can raise legal and ethical concerns such as these.
:::

:::{choice} Because it requires high computational power.
While it may require computational power, this is not the main controversy.
:::

:::{choice} It is only available to high-end devices.
While access to technology does raise some ethical concerns, availability is not the primary concern with facial recognition technology.
:::
::::

::::{self-check}
:standard: "IOC-2.A.3"

:::{div}
:class: additional-info

from [**Lab 4, Page 4**](4-privacy/4-privacy-affected.md#self-check-2)
:::

What type of data can websites collect about their visitors without their knowledge?

:::{choice} Only the visitor's name and email address
Websites can’t typically collect someone’s name and name and email without their knowledge.
:::

:::{choice} Data related to the visitor's physical health
Data related to physical health is typically not collected by general websites without someone’s knowledge. However, someone's browsing history, which may include information about web searches regarding their health, might be.
:::

:::{choice} Only the visitor's credit card information
Websites can’t typically collect someone’s credit card information without their knowledge.
:::

:::{choice} Information like browsing history, preferences, and login details
:correct:

Correct! Websites collect various data like browsing history, preferences, and login details without the visitors knowledge.
:::
::::

## Lab 5: Follow the Leader

::::{self-check}
:standard: "AAP-2.K.4"

:::{div}
:class: additional-info

from [**Lab 5, Page 2**](5-follow-the-leader/2-sprite-interaction.md#self-check-1)
:::

When the code below is executed, how many times will the sprite move 10 steps?

```{image} ../../../img/1-introduction/1-5-2-less-than.png
:alt: "point in direction (90); go to x:(0) y:(0); repeat until ((x position)<(0)) {move (10) steps}"
:class: indent
```

:::{choice} 0 times
`Repeat until` repeats until the condition is *true*, not until it's false.
:::

:::{choice} 1 time
The code says `<`, not `>`.
:::

:::{choice} 10 times
The sprite moves more than ten times because the x position will always be greater than zero.
:::

:::{choice} Forever
:correct:

Correct! The x position will never be less than zero, so the sprite will continue to move in 10-step increments.
:::
::::

::::{self-check}
:standard: "AAP-2.K.5"

:::{div}
:class: additional-info

from [**Lab 5, Page 2**](5-follow-the-leader/2-sprite-interaction.md#self-check-2)
:::

When the code below is executed, how many times does the sprite move 10 steps?

```{image} ../../../img/1-introduction/1-5-2-greater-than.png
:alt: "point in direction (90); go to x:(100) y:(0); repeat until ((x position)>(0)) {move (10) steps}"
:class: indent
```

:::{choice} 0 times
:correct:

Correct! The sprite starts at an x position greater than zero, so the sprite won’t move at all.
:::

:::{choice} 1 time
`Repeat until` tests its condition before running the enclosed script.
:::

:::{choice} 10 times
The sprite does not move because it starts at an x position greater than zero.
:::

:::{choice} Forever
The sprite does not move because it starts at an x position greater than zero.
:::
::::
