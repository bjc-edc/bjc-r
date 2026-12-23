# Lab 4: Unsolvable and Undecidable Problems

In earlier labs of this unit, we've explored *practical* limits to computation. In some cases, it's easy to program a simple algorithm for a problem, but the program would take centuries to solve the problem even for not-so-big input values. Students often find that idea easy to understand (although they may not immediately see why an exponential-time algorithm will withstand even dramatic speedups in computer hardware). This lab asks them to understand something harder: that some problems can't be solved, period.

:::{sidenote}
We already know enough about quantum computing to understand that it doesn't influence solvability.
:::

Students may find it hard to accept the idea that some problems are unsolvable *in principle.* What if some entirely new model of computation comes along that is not just faster but different in kind, the way quantum computing is different today? Perhaps something like "Tachyonic computing" (we made up this name for a technology that doesn't exist now) would allow us to solve these problems? To help students access the idea of an unanswerable question, they solve Liar/Truthteller logic puzzles to see that some are tricky but solvable, some set up inherently contradictory situations in which neither true nor false can apply (paradoxical), and a third kind we just don't have enough information to say what the solution is (undecidable). This demonstrates that there exist problems for which truth or falsity can apply but for which the state cannot (ever) be logically determined. The first page is not about computers or algorithms, but these ideas about logic build toward the second page, which *is* about algorithms and relies on student understanding of proof by contradiction and the idea of an unanswerable question.

:::{todo}
Do we need this commented out text? --MF, 6/3/20
:::

## Pacing:

The 2 lab pages could be split across 2–3 days (**65–130 minutes**). Expected times to complete follow:

- If used, 15–30 minutes (\<1 class period) on [Proof by Contradiction](course:csp/algorithms/unsolvable-undecidable/logical-inconsistency)\*
- If used, 50–100 minutes (2–3 class periods) on [An Undecidable Problem](course:csp/algorithms/unsolvable-undecidable/halting-problem)\*

:::{endnote}
**\*** [If you must abridge content to keep on pace](../../U1/overview.md#pacing), these are the pages that are safest to skip.
:::

## Lab Pages

- **Page 1: Proof by Contradiction.**

  - **Learning goals:**

    - Understand *proof by contradiction*.
    - Use proof by contradiction to solve liar/truthteller logic puzzles.
    - Learn that some problems are unanswerable.

  - **Tips:**

    - Paradox *isn't* the important thing for students to learn on this page. (The unsolvable problem presented on the second page isn't paradoxical.) Rather, it's ***proof by contradiction*** that's important. Omar explains this technique in the first dialog.
    - The student page uses the slightly awkward "false-teller" to avoid digressions into the psychology of liars, though *you* may enjoy Martin Gardner's discussion of the "which way to the village" problem in [Hexaflexagons and other mathematical diversions: the first Scientific American book of puzzles & games](http://www.worldcat.org/title/hexaflexagons-and-other-mathematical-diversions-the-first-scientific-american-book-of-puzzles-games/oclc/18018285). It ends with the delightful suggested question, "Did you know that they're giving away free beer in the village?" You ignore their answer and follow the native.

  - **Discussion:** The logic puzzles can be done in small groups, but have a whole-class discussion at the end to be sure everyone understands the idea of proof by contradiction. Use problem #1 in which Adam says, "Eve and I are from the same family," and the Thinking Out Loud dialog below it to focus the discussion.

- **Page 2: An Undecidable Problem.**

  - **Learning goals:**

    - Understand that some computational problems can't ever be solved, no matter how good the computers become.
    - Understand, specifically, that the Halting Problem is a problem that can't be solved, and that we can *prove* that.
    - Appreciate that Turing proved this theorem at a time when practical computers barely existed, and that that was a huge advance in human understanding.

  - **Tips:**

    - It's crucial to the proof that the function given as input to `halts?` takes an input and that `tester` is written so that it tests that function *with itself as input.* It's tempting to leave out the second input in `halts?`, but this is how we get the self-reference that leads to a contradiction proving that there can be no such `halts?` function.

    - :::{dropdown} Some historical background on Hilbert, Turing, and Church
      In 1928, mathematician David Hilbert posed the "decision problem," asking whether any statement in certain mathematical theories (in the sense of formal axiom systems, not "things we don't know for sure") can be proven true or false. (This is *not* one of the numbered list of problems Hilbert famously posed in 1900 as tasks for the coming century.) Turing's work was motivated in large part by this problem; his insight was that to solve the problem, he would need a way to describe what "can be" done effectively. In short, he had to invent the idea of an algorithm. He did this with what is now called the *Turing machine,* a kind of thought-experiment computer too primitive to be of practical use, but just for that reason, simple enough to reason about.

      Turing's 1936 paper was truly remarkable. Not only did he come up with the idea of effective algorithms, he also had to invent the idea that a computer program (the concrete representation of an algorithm) is also data, on which the computer can operate.

      (Turing was actually anticipated, slightly, by Alonzo Church, the patron saint of Snap!, who developed a very different formalization, namely the *lambda calculus,* the study of functions as data. It's Church's work that led to John McCarthy's invention of the Lisp programming language and to the functional programming style central to BJC. Turing is better known than Church partly because of his war work, but also because the imperative, sequential programming style is more widely understood than functional programming. This is just starting to change because of the importance of functional programming to parallel computation.)
      :::

    - The proof of the halting theorem is much easier for us than it was for Turing, because we have the advantage of an advanced programming language that allows procedures to be used as input values. What Turing had to work with was a particularly simple-minded machine language encoded with ones and zeros. He had to work out how to encode a program and then how to write *another* program that could examine the first one. Church's proof of the Halting Theorem looked much more like ours than like Turing's, because Church created a notation for functions of functions. In other words, *the proof depends on the fact that* `tester` *is a higher-order function* (it can take functions as inputs).

    - In order to give you, the teacher, discretion about what is or isn't appropriate in your district and for your students, the student page does *not* describe the end of Turing's life. Turing was hounded to death—sentenced to chemical castration—by the British government because of his homosexuality. This awful truth about social intolerance can become an important part of classroom discussion if your teaching situation permits it.

    - **Extension Activity:** Although it's not directly related to this lab, the story of how Turing enabled the Allied victory against the Nazis is thrilling and engaging. It's told, for example, in the book [*Alan Turing: The Enigma*](http://www.turing.org.uk/book/) by Andrew Hodges. (The link also gives information about other resources on Turing.) Researching Turing's life could be a good extra credit assignment that doesn't involve programming. Students may also be interested in Joan Clarke, the only woman among the Bletchley Park mathematicians. (The code breakers also employed a large number of women in more clerical positions.)

## BJC Videos from UC Berkeley

:::{sidenote}
:size: big

**No YouTube access at your school?**

- [Limits of Computing: Decidability Part 1](http://scratch.mit.edu/discuss/youtube/AjcqqHsXjIE)
- [Limits of Computing: Decidability Part 2](http://scratch.mit.edu/discuss/youtube/SvS1PwOLnyg)
:::

- [Limits of Computing: Decidability Part 1](https://www.youtube.com/watch?v=AjcqqHsXjIE&list=UUtbeOgl8fLn4275JXGRm9iw&index=31)
- [Limits of Computing: Decidability Part 2](https://www.youtube.com/watch?v=SvS1PwOLnyg&list=UUtbeOgl8fLn4275JXGRm9iw&index=33)

## Solutions

The [Unit 5 Assessments and Solutions](https://teachers.bjc.berkeley.edu/pages/csp-unit-5-solutions) are available only to teachers. For access, please [sign up here](http://teachers.bjc.berkeley.edu/).

## Correlation with 2020 AP CS Principles Framework

There are no AP CSP standards connected to this lab.
