# Combining Conditionals

:::{learn}
On this page, you will learn about nested conditional statements.
:::

:::{for-you-to-do}
1. {ap-standard}`AAP-2.E part b, AAP-2.L, AAP-2.L.1, AAP-2.L.3, AAP-2.L.4, AAP-2.L.5`

   ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner-mini.png) Here are four possible ways to define `≥`. Discuss what advantages each style has:

   1. Do they all work correctly?
   2. Which seem elegant because they are short?
   3. Which seem elegant because they are clear?
   4. Which seem elegant because the steps are simple?
   5. Which is closest to how you think about ≥ in math class?
   6. Which seems *clearest to you*?

   ```{image} ../../../../img/2-complexity/ge-ifelseelse.png
   :alt: "a ≥ b {if (a > b) {report true} else {if (a = b) {report true} else {report false}}}"
   :class: indent
   ```

   ```{image} ../../../../img/2-complexity/ge-ifelse.png
   :alt: "a ≥ b {if (a > b) {report true} else {report (a = b)}}"
   :class: indent
   ```

   ```{image} ../../../../img/2-complexity/ge-notless.png
   :alt: "a ≥ b {report (not (a < b))}"
   :class: indent
   ```

   ```{image} ../../../../img/2-complexity/ge-or.png
   :alt: "a ≥ b {report ((a > b) or (a = b))}"
   :class: indent
   ```
:::

{anchor}`vocab-1`

:::{vocab}
:size: big

\: **Nested Conditional**

{ap-standard}`AAP-2.I.1`

A **nested conditional statement** is an `if` or `if else` statement inside another `if else` statement.
:::

Look back at the first two examples in the previous problem. Since the predicate expression {var}`a` `=` {var}`b` will report true when they are equal and false otherwise, it's unnecessary to use the nested conditional statement in the first example, and the second example using the predicate inside the `else` part is sufficient. Sometimes, however (especially when you aren't building a predicate), it can be helpful to use nested conditional statements.

:::::{for-you-to-do}
2. {ap-standard}`AAP-2.I part b`

   ```{image} ../../../../img/icons/talk-with-your-partner.png
   :alt: "Talk with Your Partner"
   :class: imageRight
   ```

   Describe what this code segment will do.

   ```{image} ../../../../img/2-complexity/is-today-tuesday.png
   :alt: "ask (Is today Tuesday?) and wait if (answer = 'yes') { say (Mary Chung's is closed today.) } else { if (answer = 'no') { say (Mary Chung's is open today.) } else { say (You didn't answer yes or no.) } }"
   :class: indent
   ```

3. {ap-standard}`AAP-2.I part a`

   Look back at your code for writing on the stage in three colors. If it doesn't already use a nested conditional statement, copy the code, and create a new version that does.

4. {anchor}`self-check-1`

   ::::{self-check}
   :standard: "AAP-2.I.4.B"

   You are working on a weather application that categorizes outdoor conditions based on temperature (in Fahrenheit) and humidity (as a percentage). The following code is used to determine whether it is "Hot and Humid," "Hot and Dry," "Cool and Humid," or "Cool and Dry."

   ```{image} ../../../../img/2-complexity/2-3-3-temperature.png
   :alt: "if (temperature > 70) { if (humidity > 50) {set output to Hot and Humid} else {set output to Hot and Dry}} else { if (humdidity > 50) {set output to Cool and Humid} else {set output to Cool and Dry}}"
   :class: indent
   ```

   Suppose your app's sensors detect a temperature of 60°F and a humidity of 40%. What will be the program output?

   :::{choice} Hot and Humid
   The temperature of 60°F does not satisfy the temperature > 70 condition.
   :::

   :::{choice} Hot and Dry
   The temperature of 60°F does not satisfy the temperature > 70 condition.
   :::

   :::{choice} Cool and Humid
   The temperature ≤ 70 but the humidity is 40%, which does not satisfy the humidity > 50 condition.
   :::

   :::{choice} Cool and Dry
   :correct:

   Correct! The temperature ≤ 70 and the humidity ≤ 50.
   :::
   ::::
:::::
