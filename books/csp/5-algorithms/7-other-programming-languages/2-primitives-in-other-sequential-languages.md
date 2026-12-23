# Snap! Primitives in Other Sequential Languages

:::{learn}
**On this page,** you will learn about similarities between Snap! and other common sequential languages.
:::

Central programming language features having to do with flow of control (![Control](../../../../img/5-algorithms/Control.png)), data management (![Variables](../../../../img/5-algorithms/Variables.png) and ![Lists](../../../../img/5-algorithms/Lists.png)), and computation (![Operators](../../../../img/5-algorithms/Operators.png) and a few ![Sensing](../../../../img/5-algorithms/Sensing.png) blocks) have direct equivalents in most languages.

::::{for-you-to-do}
1. Look over the following table of examples to see how some of the blocks you've learned in Snap! are coded in two other sequential languages.

   :::{div}
   :class: bjc-table

   <table>
   <tr><th>Snap!</th><th>Python</th><th>JavaScript</th></tr>
   <tr><td><img src="../../../../img/5-algorithms/for.png" alt="&lt;code&gt;for&lt;/code&gt; block"></td><td><pre><code class="language-text">for i in range (1, 11):
               action()</code></pre></td><td><pre><code class="language-text">for (i=1; i &lt;= 10; i++) {
               action()
           }</code></pre></td></tr>
   <tr><td><img src="../../../../img/5-algorithms/repeat-until.png" alt="&lt;code&gt;repeat until&lt;/code&gt; block"></td><td><pre><code class="language-text">while (not condition):
               action()</code></pre></td><td><pre><code class="language-text">while (not condition) {
               action()
           }</code></pre></td></tr>
   <tr><td><img src="../../../../img/5-algorithms/if-else.png" alt="&lt;code&gt;if/else&lt;/code&gt; block"></td><td><pre><code class="language-text">if condition:
               action1()
           else:
               action2()</code></pre></td><td><pre><code class="language-text">if (condition) {
               action1()
           } else {
               action2()
           }</code></pre></td></tr>
   <tr><td><img src="../../../../img/5-algorithms/reporter-if.png" alt="&lt;code&gt;if/else&lt;/code&gt; reporter block"></td><td><pre><code class="language-text">yes if condition else no</code></pre></td><td><pre><code class="language-text">(condition ? yes : no)</code></pre></td></tr>
   <tr><td><img src="../../../../img/5-algorithms/report.png" alt="&lt;code&gt;report&lt;/code&gt; block"></td><td><pre><code class="language-text">return value</code></pre></td><td><pre><code class="language-text">return value</code></pre></td></tr>
   <tr><td><img src="../../../../img/5-algorithms/stop-block.png" alt="&lt;code&gt;stop this block&lt;/code&gt; block"></td><td><pre><code class="language-text">return</code></pre></td><td><pre><code class="language-text">return</code></pre></td></tr>
   <tr><td><img src="../../../../img/5-algorithms/function-ring.png" alt="&lt;code&gt;function ()&lt;/code&gt; block in a gray ring"></td><td><pre><code class="language-text">lambda x : some_function(x)</code></pre></td><td><pre><code class="language-text">function (x) {
               return someFunction(x)
           }</code></pre>   or <pre><code class="language-text">(x) =&gt; someFunction(x)</code></pre></td></tr>
   <tr><td><img src="../../../../img/5-algorithms/times.png" alt="&lt;code&gt;a times b&lt;/code&gt; block"></td><td><pre><code class="language-text">a * b</code></pre></td><td><pre><code class="language-text">a * b</code></pre></td></tr>
   <tr><td><img src="../../../../img/5-algorithms/power.png" alt="&lt;code&gt;a to the power b&lt;/code&gt; block"></td><td><pre><code class="language-text">a ** b</code></pre></td><td><pre><code class="language-text">a ** b</code></pre></td></tr>
   <tr><td><img src="../../../../img/5-algorithms/and.png" alt="&lt;code&gt;a and b&lt;/code&gt; block"></td><td><pre><code class="language-text">a and b</code></pre></td><td><pre><code class="language-text">a &amp;&amp; b</code></pre></td></tr>
   <tr><td><img src="../../../../img/5-algorithms/join.png" alt="&lt;code&gt;join (hello) (world)&lt;/code&gt; block"></td><td><pre><code class="language-text">" ".join(["hello","world"])</code></pre>   or <pre><code class="language-text">"hello " + "world"</code></pre></td><td><pre><code class="language-text">"hello".concat(" ","world")</code></pre>   or <pre><code class="language-text">"hello " + "world"</code></pre></td></tr>
   <tr><td><img src="../../../../img/5-algorithms/set.png" alt="&lt;code&gt;set (foo) to (87)&lt;/code&gt; block"></td><td><pre><code class="language-text">foo = 87</code></pre></td><td><pre><code class="language-text">foo = 87</code></pre></td></tr>
   <tr><td><img src="../../../../img/5-algorithms/change.png" alt="&lt;code&gt;change (foo) by (5)&lt;/code&gt; block"></td><td><pre><code class="language-text">foo += 5</code></pre></td><td><pre><code class="language-text">foo += 5</code></pre></td></tr>
   <tr><td><img src="../../../../img/5-algorithms/list.png" alt="&lt;code&gt;list (John) (Paul) (George) (Ringo)&lt;/code&gt; block"></td><td><pre><code class="language-text">["John", "Paul", "George", "Ringo"]</code></pre></td><td><pre><code class="language-text">["John", "Paul", "George", "Ringo"]</code></pre></td></tr>
   <tr><td><img src="../../../../img/5-algorithms/item.png" alt="&lt;code&gt;item (1) of (value)&lt;/code&gt; block"></td><td><pre><code class="language-text">value[0]</code></pre></td><td><pre><code class="language-text">value[0]</code></pre></td></tr>
   <tr><td><img src="../../../../img/5-algorithms/bf.png" alt="&lt;code&gt;all but first of (value)&lt;/code&gt; block"></td><td><pre><code class="language-text">value[1:]</code></pre></td><td><pre><code class="language-text">value.slice(1)</code></pre></td></tr>
   <tr><td><img src="../../../../img/5-algorithms/map.png" alt="&lt;code&gt;map (some function) over (value)&lt;/code&gt; block"></td><td><pre><code class="language-text">list(map(some_function, value))</code></pre>   or <pre><code class="language-text">[some_function(x) for x in value]</code></pre></td><td><pre><code class="language-text">value.map(someFunction)</code></pre></td></tr>
   <tr><td><img src="../../../../img/5-algorithms/foreach.png" alt="&lt;code&gt;for each (item) of (value): action(item)&lt;/code&gt; block"></td><td><pre><code class="language-text">for item in value:
               action(item)</code></pre></td><td><pre><code class="language-text">value.forEach(action)</code></pre></td></tr>
   </table>
   :::
::::

This is just a small sample of the number of primitive commands and functions in any programming language. Luckily, you don't have to memorize them; you can do a [web search for "javascript list item,"](https://duckduckgo.com/?q=javascript+list+item) for example, to learn any particular one as you need it.

:::{todo}
I haven't done a super close read, but I'm anticipating hinting most of the rest of this page. Except maybe Libraries... --MF, 12/20/21
:::

By the way, look at the Python `join` in the table. It has the very nice feature of allowing you to choose a separator to go between the joined strings:

```text
>>> " ".join(["John", "Paul", "George", "Ringo"])
'John Paul George Ringo'
>>> ",".join(["John", "Paul", "George", "Ringo"])
'John,Paul,George,Ringo'
```

In the first interaction, the string `" "` provides the separator; in the second, the string `","` does. That's an elegant way to extend the idea of joining strings, avoiding the need to put spaces in the input strings. (You could also use an empty string to get the exact effect of the `join` block in Snap!.)

:::{todo}
On the other hand, look at the Python version of `map`. Why do you have to wrap a `list(`...`)` around the call to `map`? It's because Guido van Rossum, the designer of Python, hates higher order functions, so when his users insisted on having them, he made it as painful as possible to use them. Python's `map` doesn't return a list; it returns this strange other thing that you have to convert to a list. (He wants you to use the `for x in` notation instead.) Similarly, he hates anonymous procedures (Snap! gray rings), and so when his users insisted, he grudgingly allowed anonymous reporters that fit on one line, but not longer reporters or any anonymous command scripts. Python could be a really usable language if he didn't have his head wedged on these issues.
:::

But look at the Python equivalent of `for`. Why does `range(1,11)` mean "the numbers from 1 to 10"? The idea is that you're using those numbers to select items from a list, but instead of numbering the items, Python numbers *the spaces between items,* just as when you're using a word processor it displays the cursor as a vertical line between two letters. So `range(1,11)` means "the items to the right of gap number 1 and to the left of gap number 11." You can learn to think that way, but it's not obvious to a beginner. (It's a little more intuitive if you start at position 0, before the beginning of the list; `range(0,5)` selects five items from a list, and you can abbreviate it as `range(5)`.)

What do you think about using `+` to join strings? It's meant as an analogy with arithmetic; you are "adding" one string to another. Using the same symbol to mean two different things in different contexts is called "overloading." It's not too bad in Python, which is very strict about the distinction between a number and a string of digits. (`2+"3"` gives an error message.) But JavaScript, like Snap!, will automatically convert a number into a string of digits if necessary, so `2+"3"` is "23" even though `2+3` is 5. (The automatic conversion isn't a problem in Snap! because Snap! doesn't overload the `+` operator.)

The other block categories, the ones having to do with graphics or sound, don't really have analogs in other languages. Instead, just as Snap! has libraries, other languages also have libraries to provide such capabilities. For example, if you want JavaScript equivalents to the turtle graphics blocks (`move (n) steps`, etc.), you start in your search engine; "JavaScript turtle graphics" will get you to [https://github.com/bjpop/js-turtle](https://github.com/bjpop/js-turtle) from which you can download the file "turtle.js" to include with your own JavaScript program. (On the other hand, because the main purpose of JavaScript is writing programs that will be run inside a browser window, it does have built-in support for the sort of graphics you see in typical browser windows: scrolling text boxes, form-filling, checkboxes, etc.)

Libraries are a little easier in Python because there's a central repository of them. So you can draw a square this way:

```text
from turtle import *

pendown()
for i in range (4):
    forward(100)
    right(90)
```

:::{todo}
## How Can You Learn These Similar Languages?

- [W3Schools C++ Tutorial](https://www.w3schools.com/cpp/default.asp) ← Brian, is C++ the right thing (not C); are you OK with promoting the W3Schools tutorials? Is there anything else you suggest that we promote also/instead? --MF, 6/27/21
- [W3Schools Python Tutorial](https://www.w3schools.com/python/)
- [W3Schools JavaScript Tutorial](https://www.w3schools.com/js/)

I didn't do any of this. W3schools is a little controversial. Some people swear by them; others say they're full of inaccuracies. I don't know enough to have an opinion. But, anyway, kids know how to learn stuff; you search the Web, or you get a book from the library. Or you take APCSA next year.

The kids who could learn programing without us "know how to learn stuff." I'm not convinced that it has to be W3, but I think it would be lovely to (and perhaps even a shame not to) end this page with some "next steps" for kids to explore on their own time. --MF, 12/20/21
:::
