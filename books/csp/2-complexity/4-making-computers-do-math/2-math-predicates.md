# Making a Mathematical Library

:::{learn}
**In this project**, you will create a *library* (a collection) of math tools that builds on the blocks you created in [Lab 3 Page 2: Combining Predicates](../3-predicates/2-combining-predicates.md).
:::

{ap-standard}`AAP-2.M.3, AAP-3.D.3`

Using *libraries* simplifies the development of new programs. When you use procedures that you already know work correctly, you reduce the amount of time you need to spend coding, the number of possible bugs your code can have, and how much of your project you need to test.

{anchor}`vocab-1`

::::{vocab}
:size: full

\: **Software Library**

:::{comment}
AAP-3.D.1
:::

A **software library** is a collection of procedures that can be used in programs.
::::

::::::{for-you-to-do}
1. Export the mathematical blocks from your U2L3-Predicates project.

   :::::{div}
   :class: narrower

   **Exporting Blocks**

   ::::{div}
   :class: list-lower-alpha

   1. **Open the Snap! project** from which you want to export blocks. (In this case, your U2L3-Predicates project.)

   2. **Choose "Export blocks..."** from the Snap! file menu (![File menu button](../../../../img/1-introduction/file_button.png)).

   3. **Select only the block(s) you wish to export**. (In this case, you want <img src="../../../../img/2-complexity/between.png" alt="is () between () and ()?" class="nopadtb">, <img src="../../../../img/blocks/less-than-or-equal.png" alt="less than or equal" class="nopadtb">, <img src="../../../../img/blocks/greater-than-or-equal.png" alt="greater than or equal" class="nopadtb">, and <img src="../../../../img/2-complexity/not-equal.png" alt="() not equal ()" class="nopadtb">.)

      :::{endnote}
      You can either *deselect* the blocks you don't need exported, or you can right-click the background, choose "none," and then select only the ones you want.
      :::

   4. :::{sidenote}
      :size: big

      Snap! libraries and Snap! projects are both exported as XML files.
      :::

      **Click "OK."** An XML file will download.
   ::::
   :::::

2. Import these blocks into your U2L4-MathLibrary project, test them and resolve any issues, and save.

   :::::{div}
   :class: narrower

   **Importing Blocks**

   ::::{div}
   :class: list-lower-alpha

   1. **Open the Snap! project** into which you want to import blocks. (In this case, your U2L4-MathLibrary project.)

   2. **Import the XML file** by dragging the XML file from your downloads folder into the Snap! window.

      :::{endnote}
      You can also import the XML file by choose "Import..." from the Snap! file menu, locating the XML file on your computer, and clicking "Open."
      :::

   3. **Test the blocks** that you imported:

      1. **Find the imported block(s)** at the *end* of the palettes that contain them.
      2. **Click each imported block to make sure it runs properly.**
   ::::
   :::::
::::::

:::{endnote}
You are creating a math library. Snap! has libraries for many things, such as one for accessing different parts of words and sentences...

```{image} ../../../../img/6-computers/libraries-1.png
:alt: "Snap! File menu opened with cursor over 'Libraries'"
:class: indent
```

```{image} ../../../../img/6-computers/libraries-words.png
:alt: "Snap! 'Import library' dialog box highlighting 'Words, sentences' library"
:class: indent
```
:::

:::{take-note}
**DebuggingDependencies**

```{image} ../../../../img/2-complexity/even-obsolete.png
:alt: "even? (number#){report(Obsolete!)}"
:class: imageRight
```

You created your `even?` block using another custom block, `divisible by?`. If you want to use `even?` in another project one day, you must export *both* blocks in order for `even?` to work properly.

If you ever see this red `Obsolete!` block in code you have imported, it means that a required block was not exported. You'll have to go back to the original project and export again being sure to select all of the blocks needed by the blocks you want.
:::

:::{for-you-to-do}
3. {ap-standard}`AAP-2.M parts a and b, AAP-3.D`

   Copy and modify the code from your `even?` predicate to develop an `odd?` predicate for your library.

   ```{image} ../../../../img/2-complexity/odd-6-reporting.png
   :alt: "odd? (6) reporting false"
   :class: indent
   ```

   ```{image} ../../../../img/2-complexity/odd--7-reporting.png
   :alt: "odd? (-7) reporting true"
   :class: indent
   ```
:::

{ap-standard}`AAP-2.M.1, AAP-3.D.2`

You can create algorithms from scratch or by combining or modifying existing algorithms. When you are thinking of using existing code, you can either use your own code or use code from someone else's library.

:::::::{for-you-to-do}
4. {ap-standard}`AAP-2.M parts a and b`

   Develop a ![number of divisors reporter with numeric input slot](../../../../img/2-complexity/number-of-divisors.png) block (using `keep`), and use it to answer these questions:

   - **What kinds of numbers have an odd number of divisors?**
   - **What kinds of numbers have exactly two divisors?**

   You can do this on your own or follow these steps.

   ::::::{dropdown} these steps.
   :::::{div}
   :class: list-lower-alpha

   1. Build a `divisors` block using `keep`.

      ```{image} ../../../../img/2-complexity/divisors-9-reporting.png
      :alt: "divisors of (9) reporting {1, 3, 9}"
      :class: indent
      ```

      ```{image} ../../../../img/2-complexity/divisors-12-reporting.png
      :alt: "divisors of (12) reporting {1, 2, 3, 4, 6, 12}"
      :class: indent
      ```

      ::::{endnote}
      :::{dropdown} Hints about building the `divisors` block
      - You *could* build this with `for` or `for each`, but it will require less code to build it with <img src="../../../../img/blocks/keep.png" alt="keep items &#x27;predicate input slot&#x27; from &#x27;list input slot&#x27;" class="nopadtb">. (You learned about `keep` on [Unit 2 Lab 3 Page 5: `Keep`ing Items from a List](../3-predicates/5-keeping-list-items.md).)
      - You *could* build this with `mod`, but you already built <img src="../../../../img/2-complexity/divisible-by.png" alt="() divisible by () ?" class="nopadtb"> (using `mod`), so `divisible by?` will be simpler to use.
      - The ![numbers from () to ()](../../../../img/blocks/numbers-from-to.png) block may be helpful.
      :::
      ::::

   2. Build a `number of divisors` block.

      ```{image} ../../../../img/2-complexity/number-of-divisors-9-reporting.png
      :alt: "number of divisors (9) reporting 3"
      :class: indent
      ```

      ```{image} ../../../../img/2-complexity/number-of-divisors-12-reporting.png
      :alt: "number of divisors (12) reporting 6"
      :class: indent
      ```

   3. Build an expression using `keep` to answer each of these questions that were introduced above:

      - **What kinds of numbers have an odd number of divisors?**
      - **What kinds of numbers have exactly two divisors?**
   :::::
   ::::::
:::::::

![Save your work](../../../../img/icons/save-now.png)

:::{if-time}
5. ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner.png) For each of the two questions about divisors above, determine: *why* do these kinds of numbers have these kinds of divisors?
:::

You've now made a small library, and you might want to write a list of instructions for how to use the functions in your library (for example, `divisors of` takes a positive integer as input and reports a list of numbers). The instructions form an *Application Program Interface* for the library.

{anchor}`vocab-2`

::::::{vocab}
:size: full

\: **Application Program Interface (API)**

{ap-standard}`AAP-3.D.4, AAP-3.D.5`

An **application program interface (API)** documents what a programmer needs to know about using a library: it's a description of each procedure's purpose, inputs, and outputs (but not its algorithms).

:::::{endnote}
::::{dropdown} What is a Web API?
A common kind of API is a *web API* in which the library exists on someone else's computer. For example, the [Google Maps API](https://developers.google.com/maps/documentation/embed/start) describes how to embed a Google Map on your own website.

:::{todo}
I'm actually inclined to cut all the rest of this yellow box. --MF, 1/15/20
:::

A web API is just a call to a procedure on another machine. For example, these are three different notations for the same procedure call, which looks up the number of searches for "BJC" in the US:

- [https://trends.google.com/trends/explore?q=BJC&geo=US](https://trends.google.com/trends/explore?q=BJC&geo=US)
- `EXPLORE (q = BJC, geo = US)`
- ![explore, query: (BJC) geographical location: (US)](../../../../img/6-computers/explore-api-example.png)

The only difference is that the URL shows where on the Internet to find the procedure.
::::
:::::
::::::
