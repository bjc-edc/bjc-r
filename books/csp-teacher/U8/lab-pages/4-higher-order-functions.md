# Lab 4: Building Higher-Order Functions

We end the unit by what will seem like a step backwards, to relatively simple linear recursions. But this important lab has a hidden agenda: The simple examples can be generalized into the higher-order functions of Unit 3. For students who've made it through the rest of Unit 8, this lab won't seem hard at all, but implementing higher-order functions is a big idea that students can accomplish. The visual metaphors of Snap! enable this simple treatment.

:::{todo}
Don't warn the students that they'll be writing higher-order functions. We want it to be a surprise, on page 2, when the almost insultingly simple examples of page 1 turn out to lead them to this wizardly conclusion.

It's the lab name and the page names. --MF, 4/29/22
:::

## Pacing

The 3 lab pages could be split across 2–4 days (**80–160 minutes**). Expected times to complete follow:

- 20–40 minutes (\<1 class period) on [Walking Down a List](course:csp/recursive-reporters/building-higher-order-functions/plurals-and-other-recursions)
- 25–50 minutes (\<1 class period) on [Generalizing the Map Pattern](course:csp/recursive-reporters/building-higher-order-functions/generalizing-the-map-pattern)
- 35–70 minutes (1 class period) on [Even Numbers and `Keep`](course:csp/recursive-reporters/building-higher-order-functions/even-number-filter)

## Lab Pages

- **Page 1: Walking Down a List.**

  - **Learning Goal:** Investigate the code pattern that will be generalized into the `map` function on Page 2.

  - **Discussion:** What is the `plurals` code pattern useful for?

    - What is the base case?
    - How does the pattern ensure that the base case is reached?
    - How many recursive calls are needed?
    - Given a list, what sorts of things could this pattern be used for?

  - **Tips:**

    - Students may have a hard time playing along with the concept, so emphasize that you're focusing on a pattern of code.

    - If time permits, work with some more examples like `squares` as a full-class discussion. Try one or more of these examples, then ask the students for their ideas:

      - subtract 1 from each element of a list
      - round each element of a list to the nearest integer
      - converting Unicode numbers to letters

      Doing this may help students realize that the `plurals` code pattern is the same one that `map` uses.

    - If a student does yell out "Oh! We're basically just writing `map`!" just say "Shh! It's a secret."

    - Students may also comment that they could write these procedures iteratively, `add`ing transformed items to a result list. That's true; linear recursions (only one recursive call, unlike partition sort or Pascal's triangle with more than one recursive call per caller) can usually be done iteratively instead. But we are trying to promote *functional programming,* in which you don't use commands to mutate (change) an existing data structure. Don't tell the student that their answer is *wrong,* but depending on the level of the rest of the class, this may be a "yes, see me later about it" sort of issue.

    - The `exaggerate` example is slightly more complicated than the others, because it involves three blocks: `exaggerate`, `exaggerate wordlist`, and `exaggerate word`. We give them the code for `exaggerate`, which is just a sentence-to-list wrapper around `exaggerate wordlist`. That's the important one for our purposes, because, like the other examples, it maps a function over a list. But students will want to spend all their time on `exaggerate word`, which is the most fun because that's where the actual exaggeration is done. Consider having them start with a version that exaggerates only numbers, then make sure they have `exaggerate wordlist` and `exaggerate` working, and *then* let them go wild on `exaggerate word`.

- **Page 2: Generalizing the `Map` Pattern.**

  - **Learning Goals:**

    - Learn how to write the higher-order function `map`.
    - Get to know problems for which you can't use `map` itself but for which you can fall back to the `map` code pattern.

  - **Discussion:** How does `map` work?

    - How is `map` similar to `plurals`? How is it different?
    - What is the base case?
    - How does `map` ensure that the base case is reached?
    - How does `map` use a function as input? What does the `call` block do?
    - Why can't you write `odd numbered items` and `pairup` using the map block? Since you can't, why do we say these are still using "the `map` pattern"?

  - **Tips:**

    - Emphasize the similarity between the three pieces of code on the page, and what a generalization of that pattern might look like. At that point, students understand what `map` does: It is just a flexible *abstraction* of the code pattern used by `plurals`.
    - Remind students about abstracting blocks such as `square` and `triangle` into a general `polygon` block: The blocks for specific polygons took one input, for the size of the shape, while the `polygon` block takes *two* inputs, the original size and an additional one for the number of sides. In general, you generalize (i.e., abstract) a pattern by adding an input to capture what's *different* among the specific examples of the pattern.
    - The details of marking the input as a function and using the `call` block are necessary details, but ultimately the activity is about the fact that `map` isn't very complicated. It's a generalization of the pattern used by a simple recursive reporter. If students get lost in those details they may miss this important point.

- **Page 3: Even Numbers and `Keep`.**

  - **Learning Goals:** Build the higher-order functions `keep` and `combine`.

  - **Discussion:** How does `keep` work?

    - How is `keep` similar to `evens`? How is it different?
    - What is the base case?
    - Why are there two different recursive calls?
    - How does `keep` ensure that the base case is reached?
    - What does `keep` use as input?

  - **Tips:**

    - The page begins with recursive code for the `evens` block. If there is time, start by asking students to build this block, rather than reading the code written here.
    - Emphasize the similarity between `evens`, `ends-e`, and `numbers`, and what a generalization of that pattern might look like. At that point, students understand what `keep` does: It is just a flexible abstraction of the code pattern used by `evens`.
    - Students may have a slight difficulty constructing `keep`, since the details of building its inputs are unusual: As for `map`, an input type must be declared, but this time it is a **predicate** rather than a reporter. (It's not so terrible if they get that part wrong; their code will still work, but their block will have a round gray ring instead of a hexagonal one.)
    - The work on `combine` and `sort` also allow for further opportunities to use the process that built `map` and `keep`. Emphasize to students the types involved, to help them decide when the gray-box input should be a reporter and when it should be a predicate.
    - If there is time, definitely dig into the code of the internal `keep` block. Its code is almost identical to the generalization of `evens`. Expect students' code for `combine` also to be very similar to the code of the internal block.
    - Celebrate! Remind the class that higher-order functions probably seemed pretty magical when they learned about them in Unit 3. But now they're no big deal. This is partly because they have a language that makes otherwise abstract ideas visually apparent, but it's also because the students themselves have stretched their minds a lot; there are plenty of programmers out in the real world who don't really get recursion and don't have a clue about higher-order functions. Hand out wizard hats, or something.

## Solutions

The [Unit 8 Assessments and Solutions](https://teachers.bjc.berkeley.edu/pages/csp-unit-8-solutions) are available only to teachers. For access, please [sign up here](http://teachers.bjc.berkeley.edu/).
