# Subsets and Efficiency

:::{todo}
MF: Scrap. Fold into the Subsets OP at the end.
:::

:::{todo}
Pages or lab needs renaming so they aren't duplicative. --MF, 6/15/20
:::

Here is one solution for the `subsets` block:

```{image} ../../../../img/8-recursive-reporters/subset-slow.png
:alt: "subsets(set){if(empty?(set)){report(list{})}else{report(append(subsets(all but first of(set)))(map(item(1) of (set) in front of ()) over(subsets(all but first of(set)))))}}"
:class: indent
```

This solution should remind you of the `pascal` block you have seen in [Unit 8 Lab 3 Page 2: Pascal's Triangle and Efficiency](https://bjc.edc.org/bjc-r/cur/programming/8-recursive-reporters/optional-project-pascals-triangle/2-pascal-efficiency.html?topic=nyc_bjc%2F8-recursive-reporters.topic&course=bjc4nyc.html&novideo&noassignment), which makes two recursive calls and adds the results. The `pascal` block makes two recursive calls *with different inputs*. This version of `subsets` makes *the same* recursive call twice, an inefficiency that can be corrected.

:::{for-you-to-do}
1. Using a `count` variable, as you did for the `pascal` block, count how many recursive calls are made to find the 64 subsets of a six-element list.
2. Figure out how to reduce the number of recursive calls by avoiding redundant calls.
:::
