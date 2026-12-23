# Teaching Guide for Unit 7: Fractals and Recursion

## Purpose

**Programming Focus:** Recursion, Abstraction, Fractals

:::{comment}
[Old Recursion TG](https://bjc.edc.org/bjc-r/cur/teaching-guide/U7/old/u5-main.html?course=bjc4nyc_2015-2016_teacher.html&novideo&noassignment)

[U7 Student Labs](course:csp/recursion)
:::

Recursion and functional programming are two programming techniques that go beyond the Framework requirements but they are fundamental to learning to program. Functional programming was introduced in Unit 3, and we'll return to it in Unit 8. Unit 7 is about recursive commands, mainly fractals. <img src="../../../../img/7-recursion/vee-simple.png" alt="V shape with decorations" class="imageRight noshadow"> It starts with a teacher demonstration of the Vee project, in which a short program generates V-shapes with randomly chosen decorations at the ends (shown right).

```{image} ../../../../img/7-recursion/vee-complex.png
:alt: "vee calling vee"
:class: imageLeft noshadow
```

The same program suddenly generates arbitrarily complex results if the `vee` procedure itself is added to the list of possible decorations (shown left). This is a teacher demonstration rather than an independent lab activity because the collective "gasp!" of the class is itself a valuable learning experience.

```{image} ../../../../img/7-recursion/recursive-tree.gif
:alt: "Tree Fractal"
:class: imageRight noshadow
```

After the demonstration, students develop their own *non-recursive* fractal tree program by building up from small cases (a one-level tree is just a trunk; a two-level tree is a trunk with two branches, etc.) so that they are not confronted at first with the seeming magic of a procedure calling itself. Only after they've written several almost-identical procedures (`tree 2`, `tree 3`, `tree 4`, etc.) does the lab suggest combining them into one *recursive* procedure, `tree`. The students then discover why recursive procedures need a *base case* to terminate the recursion (comparable to their `tree 1` block in the non-recursive scheme that draws just one line without calling for any branches).

Once the tree fractal is thoroughly understood, students go on to construct other common fractals (Koch snowflake, Sierpinski gasket, etc.) in Lab 2.

The elegance of the programs themselves helps students see computer programs—and not just the effects they produce—as things of beauty. A key moment in developing that sense is when students understand how a short recursive procedure can generate a deeply complex computational process.

## BJC Videos from UC Berkeley

There are a number of BJC videos from the edX version of the curriculum that are relevant to Unit 7. These are available on the [Teacher Resources](../../resources/tg-resources.md#community) page.

## Teacher Guides for Student Labs

- [Lab 1: Trees](1-trees-in-a-forest.md)

  - 2–4 days (70–140 minutes)

- [Lab 2: Recursion Projects](2-recursion-projects.md)

  - 3–5 days (95–190 minutes) for required pages

## Assessments and Solutions

The [Unit 7 Assessments and Solutions](https://teachers.bjc.berkeley.edu/pages/csp-unit-7-solutions) are available only to teachers. For access, please [sign up here](http://teachers.bjc.berkeley.edu/).

## Optional Teaching Resources

:::{sidenote}
:size: big

Please note: These documents will automatically open as *copies* in Google Drive.
:::

- Vocabulary Activities for Units 7 and 8 are combined in [Unit 8](../../U8/lab-pages/index.md)

- [Snap! Project URL Submission Form](https://docs.google.com/document/d/1skOBiVzkym8yvkHcFJ0tdtqOQhiI664oiG9zi2s-jYI/copy)

- [Formative Assessment Questions](https://docs.google.com/document/d/1yiitRAy5_zlH3h2dL22wcLJpEpYBZ_bEZtkgutioFow/copy)

- [Unit Review Activity](https://docs.google.com/document/d/1ETMtwdCHy7HiNr4MxIwPgMt4Z8zjafzt0MiF_n4ZSb8/copy)

- [Supplemental Journal Pages](https://docs.google.com/document/d/18ybfiTP51lBIFtm2hwzPKdMicUoONoSZjo1YyV-on2Q/copy)
