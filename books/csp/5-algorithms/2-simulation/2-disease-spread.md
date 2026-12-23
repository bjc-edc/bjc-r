# Disease Spread Project

:::{comment}
Paul suggested we review DHH's Calculus text, which does a great job of building an intellectual model that could be programmed in Snap. --MF, 6/27/21 with BH
:::

:::{learn}
**On this page,** you will model the spread of a disease in a population.

```{image} ../../../../img/5-algorithms/img_disease-spread/disease-spread.gif
:alt: "Simulation of a disease spreading in a population. A single infected individual eventually causes everyone to be infected."
:class: indent
```

**Note:** There was a disease spread simulation in BJC long before covid-19, but we want to acknowledge that right now the spread of a disease isn't an abstract question. Everyone has been affected by isolation at home, and some students may have lost loved ones to this disease. Medical researchers do use simulations (much more complex than this one) to try to predict the future course of the disease.
:::

Suppose you are a medical researcher and would like to understand the factors that contribute to the spread of disease. In particular, you want to know the effect of population size on the time it takes for everyone to be infected, under the simplifying assumption that once infected, a person stays infected.

:::{for-you-to-do}
1. ```{image} ../../../../img/icons/talk-with-your-partner.png
   :alt: "Talk with Your Partner"
   :class: imageRight
   ```

   What would be a sensible hypothesis on how population size affects the elapsed time?

2. What if the people interacted with one and other more frequently?
:::

You may not have enough data to test your hypothesis, and it would be unethical to induce the disease in a population just to gather new data. A simulation would allow you to test your hypotheses without the constraints of time, cost, and ethics.

::::{for-you-to-do}
3. [![Click here to load a starter project. Then save it.](../../../../img/icons/load-save.png)](snap:prog/5-algorithms/U5L2-Simulation.xml)\
   It includes:

   - a {var}`population` variable that stores the total number of people (represented by clones of a sprite)

   - a {var}`percent initially infected` variable that stores the fraction of the population who are sick at the beginning of the simulation

   - a {var}`speed` variable that stores the pace at which the clones move

   - a {var}`sprites ready?` variable that stores a Boolean that keeps track of whether or not all the clones have been created and the simulation can begin

   - a {var}`number infected` variable that keep track of how many clones are currently infected

   - an {var}`infected?` *sprite-local* variable that stores a Boolean that keeps track of whether or not a clone is sick (each clone will have its own separate variable with that name)

   - two costumes, sick (<img src="../../../../img/5-algorithms/img_disease-spread/sick.png" alt="&#x27;sick&#x27; sprite costume: a small red person" height="40">) and well (<img src="../../../../img/5-algorithms/img_disease-spread/well.png" alt="&#x27;well&#x27; sprite costume: a small blue person" height="40">), that display the status of each clone

   - :::{sidenote}
     :size: big

     You learned how to clone a sprite in [Unit 3 Lab 1 Page 5: Building a Tic-Tac-Toe Board](../../3-lists/1-abstraction/5-building-tic-tac-toe.md).

     The primitive block ![my (neighbors)](../../../../img/blocks/my-neighbors.png) reports a list of sprites that are near the sprite that uses it.
     :::

     a `simulate disease` function **for you to complete** that takes three inputs: total population, percent initially infected, and sprite speed; creates the clones that enact the simulation; and outputs the time until the entire population is infected

   - an `initialize simulation` block that initializes the global variables and sets the parent sprite costume

   - a `touching infected person?` predicate **for you to complete** that checks whether the current clone is being exposed to the disease

   - an `initialize clone` block that decides whether a clone will start out sick and positions it randomly on the stage

   - a `when I start as a clone` script **for you to complete** that moves the clones until they are all infected

4. Complete the `simulate disease` function, the `touching infected person?` predicate, and the `when I start as clone` script.

5. ```{image} ../../../../img/icons/talk-with-your-partner.png
   :alt: "Talk with Your Partner"
   :class: imageRight
   ```

   Discuss how your simulation is similar to and different from a real-life disease outbreak. Identify the *simplifying assumptions* you made in this simulation.
::::

You want to know the effect of population size on the time elapsed. Because there is some randomness in the simulation, you are going to get some variation in the reported time. (This isn't a bug; in real life, random events affect the elapsed time.)

::::{for-you-to-do}
6. {ap-standard}`AAP-3.F.8`

   Write a function that takes population size as input, runs the simulation ten times, keeps the percent initially infected at 10 and the speed of infection at 2, and reports the average time elapsed.

   ```{image} ../../../../img/5-algorithms/average-of-disease-spread.png
   :alt: "average time for disease spread with population size: ()"
   :class: indent
   ```

7. {ap-standard}`AAP-3.F.7`

   :::{sidenote}
   :size: big

   Using clones is a form of parallelism. But as you learned on the [Unit 5 Lab 1 Page 8: Parallelism](../1-searching-lists/8-sequential.md), because the clones are all running on one processor, cloning doesn't give you any speedup.
   :::

   Call this function four times with different populations (50, 100, 150, and 200), and write down the results. Create a refined hypothesis about the relationship between population size and time for the entire population to be infected.

8. In real disease scenarios, not everyone ends up getting sick. How would you decide if the simplifications you used in a simulation invalidate the conclusions you might draw?
::::

This is a simplified model. There are many things you could do to make the model more realistic. For example, you could make the infected people get better over time or some people could be immune to the disease, but you will always have to make some simplifications.

::::{take-it-further}
:::{div}
:class: list-upper-alpha

1. Now conduct a similar experiment holding population size constant and varying the percent initially infected. Come up with a hypothesis for this relationship.

2. Then conduct an other experiment by varying movement speed and keeping population size and percent initially infected constant, and create a third hypothesis.

3. Add some more inputs to the simulation block. We've suggested people getting better after time or getting healed by doctors, but there are many more you could think of.

4. You have hypotheses for changing only one variable, but what if you change two things? Do they affect the result independently, or is there a cross effect (for example, if sick people heal quickly, does that change the relationship between population size and time elapsed)? Run experiments to find out.

5. Design and implement a predator-prey simulation in Snap!. For example, you could model an environment with wolf and deer populations where the wolf prey on the deer. What are some parameters you need to incorporate into your model so you can simulate realistic fluctuations in the populations of predator and prey?

6. Imagine you work at a bank that wants to minimize customer wait times in line. The bank is considering two alternatives:

   - a single line where the customers stand in arrival order and wait for the next available teller, or
   - separate lines for each teller.

   Design and implement two simulations in Snap! to help the bank determine the *average wait time* for customers in each scenario in order to choose the best option.

   ```{image} ../../../../img/5-algorithms/img_disease-spread/single-queue.png
   :alt: "Single queue"
   :class: indent
   :height: 180px
   ```

   ```{image} ../../../../img/5-algorithms/img_disease-spread/multiple-queues.png
   :alt: "Multiple queues"
   :height: 180px
   ```

7. Do some research: Why do (most) banks use a single teller line, but (most) grocery stores use a line per checkout station?
:::
::::
