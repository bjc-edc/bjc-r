# Solving a Word Puzzle

:::{todo}
Nobody would have to ask a computer "Does spaghetti have 5 letters?" The block should be retitled WORD ( ) HAS ( ) LETTERS so that it looks more sensible. --bh

Then chase the change forward into 5.1 starting on page 2, editing started files, solutions, and TG in both units as needed. --MF, 7/14/20
:::

:::{learn}
**On this page**, you will solve a crossword puzzle by combining predicates using the `and` block. You will then use the resulting predicates with `keep` to find words with specific characteristics.

```{image} ../../../../img/2-complexity/radiux.png
:alt: "keeping words with 6 letters with 1st letter r and 3rd letter d"
:class: indent
```
:::

:::::{for-you-to-do}
1. [![Click here to load a starter project. Then save it.](../../../../img/icons/load-save.png)](snap:prog/2-complexity/U2L3-WordPuzzleSolver.xml)

2. You have used the ![length of ()](../../../../img/blocks/length-of-blank-operator.png) block in the Operators palette together with `=` and `keep` to find words of a certain length in the {var}`words list`.

   1. Reassemble that script so that you can find all the words that have 8 letters.

   2. Find all the words that have 11 letters.

   3. You now have an *expression* that you can edit to test any word for any number of letters. This is a useful tool to have. Create and test a predicate *block* that takes a word and number as input and works like this:

      ```{image} ../../../../img/2-complexity/does-orange-6-letters-true.png
      :alt: "does (orange) have (6) letters? reporting true"
      :class: indent
      ```

      ```{image} ../../../../img/2-complexity/does-apple-7-letters-false.png
      :alt: "does (apple) have (7) letters? reporting false"
      :class: indent
      ```

3. Build an *expression* using the ![letter () of ()](../../../../img/blocks/letter-blank-of-blank.png) block with `=` and `keep` to find words that have certain letters in certain places.

   1. Use it to find all the words that begin with the letter i.

   2. Find all the words whose fourth letter is r.

   3. :::{sidenote}
      Your block's title can be different from the one shown here as long as it does the same job.
      :::

      If you have not yet turned your expression into a predicate *block*, do that now. Your block should work like this:

      ```{image} ../../../../img/2-complexity/is-letter-4-of-carrot-o-reporting-false.png
      :alt: "is letter (4) of (carrot) the letter (o)? reporting false"
      :class: indent
      ```

      ```{image} ../../../../img/2-complexity/is-letter-2-of-giraffe-i-reporting-true.png
      :alt: "is letter (2) of (giraffe) the letter (i)? reporting true"
      :class: indent
      ```

4. **Work with another pair.** Use your predicates, along with `and` and `keep`, to solve [this Unit 2 Lab 3 Word Puzzle](https://drive.google.com/open?id=1x8ShDe58qUQJDK8n97xoQGY4J4rw9aDsJCmkY-6SQc0).

   ::::{endnote}
   :::{comment}
   Can we hint this?
   :::

   For example, this expression searches for 6 letter words that start with {var}`r` and have {var}`d` as the third letter:

   ```{image} ../../../../img/2-complexity/radiux.png
   :alt: "keeping words with 6 letters with 1st letter r and 3rd letter d"
   :class: indent
   ```
   ::::

   ::::{div}
   :class: AP-only

   :::{sidenote}
   All the words in the puzzle are related to the AP CS Principles course.
   :::
   ::::

   [<img src="../../../../img/2-complexity/crossword.jpg" alt="Solving a Word Puzzle" class="indent">](https://drive.google.com/open?id=1x8ShDe58qUQJDK8n97xoQGY4J4rw9aDsJCmkY-6SQc0)

```{image} ../../../../img/icons/save-now.png
:alt: "Save your work"
:class: imageRight
```
:::::

::::{take-it-further}
:::{div}
:class: list-upper-alpha

1. Create and test a predicate block that checks whether a certain letter is in a word. Examples below. Your block should:

   - Accept two inputs: a {var}`letter` to check for and a {var}`word`, and
   - Report whether or not the input {var}`word` has the input {var}`letter`.

   ```{image} ../../../../img/2-complexity/is-w-in-boston-reporting-false.png
   :alt: "is there a (w) in (Boston)? reporting false"
   :class: indent
   ```

   ```{image} ../../../../img/2-complexity/is-w-in-new-york-reporting-true.png
   :alt: "is there a (w) in (New York)? reporting true"
   :class: indent
   ```

2. ![Tough Stuff](../../../../img/icons/tough-stuff-mini.png) Create this block:

   ```{image} ../../../../img/2-complexity/pattern-matcher.png
   :alt: "words matching (-e-u--c--g) from (word list)"
   :class: indent
   ```

   The first input is a *pattern,* which is a word in which some of the letters have been replaced by hyphens (minus signs).
:::
::::
