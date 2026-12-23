# Transforming Every List Item

:::{learn}
**On this page,** you will use the `map` block to create an `initials from name` block and then use `map` together with `initials from name` to find the initials of all of your contacts.
:::

:::::{dialogue}
:::{div}
:class: stagedir

Morgan, Jasmine, and Omar are building an `initials from name` block that accepts one contact as input and reports that person's initials.

```{image} ../../../../img/3-lists/initials-reporting.png
:alt: "initials from name (name from contact( (item (1) of (contact list)) reporting 'BA'"
:class: indent
```
:::

<strong>Jasmine:</strong> I used the ![split () by ('pink dot indicating a space character')](../../../../img/blocks/split-by.png) block to break up the contact's full name into a list of their names, and then I joined the first letter of each name:

```{image} ../../../../img/3-lists/initials-definition.png
:alt: "initials from contact: (contact) { script variables (list of names) set (list of names) to (split (name from contact (contact)) by (word)) report (join (letter (1) of (item (1) of (list of names))) (letter (1) of (item (2) of (list of names))) ) }"
:class: indent
```

::::{endnote}
:::{dropdown} What's the difference between splitting by spaces and splitting by words?
Try it! (Each brown dot represents a space.)

```{image} ../../../../img/3-lists/split-space.png
:alt: "split \"hello␠␠␠␠␠␠␠world\" by (␠)"
:class: indent
```

```{image} ../../../../img/3-lists/split-word.png
:alt: "split \"hello␠␠␠␠␠␠␠world\" by word"
:class: indent
```

In one case, `split` is focusing on the exact characters in the string. In the other case, it's giving you what you really want: the words in the contact's name. At a low level of abstraction, text is made of characters and you look through each of the characters. But at a higher level of abstraction (such as when you are reading), text is made up of words. Snap! lets you think at this higher level of abstraction.
:::
::::

<strong>Morgan:</strong> But what about someone who goes by three names like Martin Luther King? It would just report "ML" for him.

<strong>Omar:</strong> Oh, that's because the block only takes the first letter of items 1 and 2. We have to add in `letter (1) of (item (3) of (list of names))`.

<strong>Jasmine:</strong> But what if someone has more names than that? In my aunt's family they each have five or six names...

<strong>Omar:</strong> Well, then we need to take `letter (1) of` *each* item in the {var}`list of names`. That sounds as if what we need is a *higher-order function*. Higher-order functions are good at doing things with individual items in a list.

{anchor}`vocab-1`

:::{vocab}
:size: full

\: **Higher-Order Function**

A **higher-order function** is a function that takes a function as input (or reports a function as output).
:::
:::::

:::{for-you-to-do}
1. Build and experiment with these examples of the `map` function.

   ```{image} ../../../../img/3-lists/map-join-s.png
   :alt: "map (join( )(s)) over (list{block, script, Boolean})"
   :class: indent
   ```

   ```{image} ../../../../img/3-lists/map-3x.png
   :alt: "map ((3) * ( )) over (list{7, 8, 1})"
   :class: indent
   ```

   ```{image} ../../../../img/3-lists/map-letter-1.png
   :alt: "map (letter (1) of ( )) over (list{bounce, join, clear})"
   :class: indent
   ```

2. ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner.png) Discuss and then explain in writing what these expressions are doing.
:::

The ![map 'reporter input slot' over 'list input slot'](../../../../img/blocks/map.png) block takes two inputs: a function (a reporter with a blank input slot) and a list, and it reports a new list in which each item is the result of calling the function with an item from the original list as input. For example:

```{image} ../../../../img/3-lists/map-example-2.png
:alt: "map (join( )(s)) over (list {cat, dog, bird}) reporting {cats, dogs, birds}"
:class: indent
```

```{image} ../../../../img/3-lists/map-example-3.png
:alt: "map (round ( )) over (list{3.14159, 87, 5.4}) reporting {3, 87, 5}"
:class: indent
```

:::::{take-note}
**You choose the function that describes the result for one input item, and `map` applies that function to each item in the input list and then reports the list of result values.** If your function has `item 1 of` or `item 2 of` in it, you're probably trying to do `map`'s part of the job.{anchor}`hofreview`

`Map` is a higher-order function just like `keep` and `combine`. The function mapped over the list always has a blank input slot. This is where the list item goes each time the function is performed.

::::{endnote}
This picture shows how the three higher-order functions could be used:

```{image} ../../../../img/3-lists/hof-chart.png
:alt: "picture of map transforming each item, keep blocking some input items so they don't appear in the result, and combine superimposing them into one icon"
:class: indent
:height: 157px
```

:::{dropdown} See the higher-order function expressions with these (imaginary) shape procedures.
```{image} ../../../../img/3-lists/map-list-figures.png
:alt: "map (shade figure ()) over (list of figures)"
:class: indent
```

```{image} ../../../../img/3-lists/keep-list-figures.png
:alt: "keep items (is () a polygon?) over (list of figures)"
:class: indent
```

```{image} ../../../../img/3-lists/combine-list-figures.png
:alt: "combine (list of figures) using (overlay ())"
:class: indent
```
:::

:::{dropdown} Here is a quick review of the higher-order functions `map`, `keep`, `combine`.
- `Map` performs a function on every item of a list and reports the list of changed items.

  ```{image} ../../../../img/3-lists/map-example-1.png
  :alt: "map (( )-(1)) over (list (96) (-100) (4.7)) reporting"
  :class: indent
  ```

- `Keep` uses a predicate function (a true/false question) to check every item in a list and reports the items that make the predicate true. (You learned about `keep` on [Unit 2 Lab 3 Page 5: `Keep`ing Items from a List](../../2-complexity/3-predicates/5-keeping-list-items.md).)

  ```{image} ../../../../img/3-lists/keep-items-(last-letter-h)-reporting.png
  :alt: "keep-items-such-that-(last-letter-of-(input)-equals-h)-from-test-list"
  :class: indent
  ```

- `Combine` uses a combining function (a function with two inputs) to report the results of combining all the items in a list using that function. (You learned about `combine` on [Unit 2 Lab 4 Page 3: More Mathematical Reporters](../../2-complexity/4-making-computers-do-math/3-other-math-reporters.md).)

  ```{image} ../../../../img/3-lists/combine-simple-example.png
  :alt: "combine (list {0, 1, 2}) with (()+()) reporting 3"
  :class: indent
  ```
:::
::::
:::::

::::::{for-you-to-do}
3. If it isn't open already, open your U3L2-ContactList project.

4. Use `map` and `combine` together to build an `initials from name` reporter that takes a name as input and reports that person's initials.

   ```{image} ../../../../img/3-lists/initials-reporting.png
   :alt: "initials from name (name from contact( (item (1) of (contact list)) reporting 'BA'"
   :class: indent
   ```

   ```{image} ../../../../img/3-lists/initials-reporting-mlk.png
   :alt: "initials from name (Martin Luther King) reporting 'MLK'"
   :class: indent
   ```

5. Test and debug your `initials from name` block.

6. Create an expression to report a list of the initials of all your contacts.

   ::::{endnote}
   :::{dropdown} Need a hint?
   First, create an expression to report a list of the names of all your contacts.

   ```{image} ../../../../img/3-lists/contact-list-list-view.png
   :alt: "contact list watcher in list view"
   :class: indent
   ```

   <span style="padding-right: 1em; padding-left: 1em; font-size: 36px;">→</span> ![list in list view containing three items: Jasmine Anderson, Morgan Preston, Gamal Abdel](../../../../img/3-lists/names.png)
   :::
   ::::

   ```{image} ../../../../img/3-lists/contact-list-list-view.png
   :alt: "contact list watcher in list view"
   :class: indent
   ```

   <span style="padding-right: 1em; padding-left: 1em; font-size: 36px;">→</span> ![list in list view containing three items: BA, AP, GA](../../../../img/3-lists/initials.png)

7. {anchor}`self-check-1`

   ::::{self-check}
   Which of the following statements are true about this list?

   ```{image} ../../../../img/3-lists/words_numbers.png
   :alt: "set (words and numbers) to {rabbit, 5, benefit, is, 34, kite, 2, 305, the, 61}"
   :class: indent
   ```

   :::{choice} ![map (letter (1) of ()) over (words and numbers)](../../../../img/3-lists/check2mapc1.png) reports the list {r, 5, b, i, 3, k, 2, 3, t, 6}.
   :correct:

   Correct.
   :::

   :::{choice} ![map (item (1) of ()) over (words and numbers)](../../../../img/3-lists/check2mapc2.png) reports the list {rabbit}.
   The blank space in `item of` expects a list as its input, but `map` puts a single item from {var}`words and numbers` into that slot.
   :::

   :::{choice} Both of the above.
   The input list ({var}`words and numbers`) contains text strings (not lists) so the blank space in the input function should expect a text string (not a list).
   :::

   :::{choice} None of the above.
   `Map` performs the input function over each item in the input list.
   :::
   ::::

8. {anchor}`self-check-2`

   :::::{self-check}
   Which of the following statements are true about this list?

   ```{image} ../../../../img/3-lists/check1capitals.png
   :alt: "set (capitals) to {{Augusta, Maine}, {Boise, Idaho}, {Columbia, South Carolina}, {Des Moines, Iowa}}"
   :class: indent
   ```

   Choose **all** that apply.

   ::::{endnote}
   :::{dropdown} Why not use an ADT?
   The list inside a list shown above makes it clearest to you now as you answer this self-check item what the structure is, but you're right, in an actual program it would be better to use an abstract data type:

   ```{image} ../../../../img/3-lists/capitals-adt-reporting.png
   :alt: "state: (Augusta) capital: (Maine)"
   :class: indent
   ```
   :::
   ::::

   :::{choice} ![map (item (1) of ()) over (capitals)](../../../../img/3-lists/check2mapc3.png) reports the list {Augusta, Boise, Columbia, Des Moines}.
   :correct:

   Correct.
   :::

   :::{choice} ![map (item (1) of ()) over (capitals)](../../../../img/3-lists/check2mapc3.png) reports the list {Augusta, Maine}.
   No. `Map` performs the input function on *each item of the list*—not on the whole list. The expression `item (1) of (capitals)` (without using `map` at all) would report the list {Augusta, Maine}.
   :::

   :::{choice} ![map (letter (1) of ()) over (capitals)](../../../../img/3-lists/check2mapc4.png) reports the list {A, B, C, D}.
   No. You can find the first letter of a word, but not the first letter of a list. The expression `map (letter (1) of (item (1) of ( ))) over (capitals)` would report the list {A, B, C, D}.
   :::

   :::{choice} ![map (all but first of ()) over (capitals)](../../../../img/3-lists/check2mapc5.png) reports the list {Maine, Idaho, South Carolina, Iowa}.
   No. This is a tricky one. What gets reported is actually a list of one-item lists: {{Maine}, {Idaho}, {South Carolina}, {Iowa}}. You might want to try it in Snap!. The expression `map (item (2) of ()) over (capitals)` would report the list {Maine, Idaho, South Carolina, Iowa}.
   :::

   :::{choice} ![map (all but first of ()) over (capitals)](../../../../img/3-lists/check2mapc5.png) reports the list {{Boise, Idaho}, {Columbia, South Carolina}, {Des Moines, Iowa}}.
   No. `Map` performs the input function on *each item of the list*—not on the whole list. The expression `all but first of (capitals)` (without using `map` at all) would report the list of lists {{Boise, Idaho}, {Columbia, South Carolina}, {Des Moines, Iowa}}.
   :::
   :::::

9. Read the two scripts below; they do the same thing. ![Write Out Your Thoughts](../../../../img/icons/write-out-thoughts.png) Give two reasons why the use of abstraction in the second example is preferred.

   ```{image} ../../../../img/3-lists/abstraction-example-for-each.png
   :alt: "script variables (names of contacts) set (names of contacts) to (list) for each (contact) of (contact list) { add (name from contact: (contact)) to (names of contacts) } report (names of contacts)"
   :class: indent
   ```

   ```{image} ../../../../img/3-lists/abstraction-example-map.png
   :alt: "map (name from contact: ()) over (contacts list)"
   :class: indent
   ```

10. :::{todo}
    This new multiple-choice quizlet misbehaves if you only select some of the correct responses. Need to fix. --MF, 1/13/21
    :::

    {anchor}`self-check-3`

    ::::{self-check}
    Consider this list of squares:

    ```{image} ../../../../img/3-lists/squares.png
    :alt: "set (squares) to {1, 4, 9, 16, 25, 36, 49, 64, 81, 100, 121, 144, 169, 196, 225}"
    :class: indent
    ```

    Which of the following expressions will report a list? Choose all that apply.

    :::{choice} ![map (sqrt of()) over (squares)](../../../../img/3-lists/check2squares1c1.png)
    :correct:

    Correct.
    :::

    :::{choice} ![keep items (()mod(2)=0) from (squares)](../../../../img/3-lists/check2squares1c2.png)
    :correct:

    Correct.
    :::

    :::{choice} ![combine (squares) using (()+())](../../../../img/3-lists/check2squares1c3.png)
    No, + reports a number, so in this case `combine` will report a number.
    :::

    :::{choice} ![keep items (letter (length of ()) of () = 1) from (squares)](../../../../img/3-lists/check2squares1c4.png)
    :correct:

    Correct.
    :::

    :::{choice} ![combine (squares) using (join ()()) items of](../../../../img/3-lists/check2squares1c6.png)
    No. `join`(1,4) will report 14.
    :::

    :::{choice} ![map ((0)-()) over (squares)](../../../../img/3-lists/check2squares1c7.png)
    :correct:

    Correct.
    :::
    ::::
::::::

:::::{take-it-further}
::::{div}
:class: list-upper-alpha

1. Click the picture to load this database project:

   :::{sidenote}
   Data from *Structure and Interpretation of Computer Programs* by Abelson and Sussman. Creative Commons licensed.
   :::

   [<img src="../../../../img/3-lists/microshaft-database.png" alt="list block containing nine instances of the constructor &#x27;employee, name: () job title: () salary: ()&#x27; each with various inputs" class="indent">](snap:prog/3-lists/U3L2-Employee-Database.xml)\
   This is the list of employees of a small company. Each of the smaller lists contains a person's name, job title, and yearly salary.

   "This company spends more money on the big bosses than on the people who do the work," says Alyssa one day. Is she right? Write an expression to compute the total salaries of everyone paid less than \$100,000 per year. Then find the total for everyone paid more than \$100,000 per year.

2. Ben suggests that the results will be more convincing in the form of a list containing that total and all the names of the people in that category (paid less than \$100,000, for example). So, if there are five people in that category, your list will have six items: first the total of the salaries, and then the names of the people. Try this both for less than \$100,000 and for more than \$100,000.

3. Find the *average* salary of people paid less than \$100,000 per year.
::::
:::::
