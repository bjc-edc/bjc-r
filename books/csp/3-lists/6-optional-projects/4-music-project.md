# Music Project

:::{todo}
This page needs KEEP SUCH THAT updated. --MF, 6/22/20
:::

:::{todo}
PG: I'd very much want to have a map-onto-scale one. (I have an example somewhere.) Kids who care about music will find the switches interesting, and even kids who claim not to be able to hear the differences will.

BH: This is fine as far as it goes, but it calls out for more, starting with a note-name-to-midi-number reporter, and then making a round.

MF: BH has reviewing to do (see TG)

This page has been renumbered; need to check if this throws off the numbering in the solutions or TG. --MF, 4/26/19
:::

:::{todo}
See also:

- [Old sound content collected together](https://bjc.edc.org/bjc-r/cur/programming/3-lists/optional-projects/old/music-project-old.html?topic=nyc_bjc%2F3-lists.topic&course=bjc4nyc.html&novideo&noassignment)
- [Old Looks and Sound page](https://bjc.edc.org/bjc-r/cur/programming/new-ideas/graphics/colors-sound.html)
- [The `Map` Block & Music](https://bjc.edc.org/bjc-r/cur/programming/2-complexity/old/new/map-music.html) (has invert and round)
:::

:::{learn}
**In this project,** you will use the Snap! `play note` block to create music while you review abstract data types and higher-order functions.
:::

::::{for-you-to-do}
1. :::{div}
   :class: newProject

   <span class="text">"U3-MusicProject"</span>![Create a new project called U3L2-PlaySong](../../../../img/icons/new-project-called.png)
   :::

2. ![Set Up Your Headphones or Speakers](../../../../img/icons/headphones.png)
::::

## Reviewing Higher-Order Functions with Sound

::::{for-you-to-do}
3. Build and compare these `play` scripts. Run each script a few times.

   1. :::{sidenote}
      The inputs values given to the `play note` block are musical pitches. Higher values create higher notes. You can input any integer from 0 and 127. The number 60 represents middle C.
      :::

      ![play note (item (any) of (list (60) (64) (67) (72) (60))) for (1) beats](../../../../img/3-lists/compare-play-note-1.png)

   2. ![for each (note) of (list (60) (64) (67) (72) (60)) (play note (note) for (1) beats)](../../../../img/3-lists/compare-play-note-2.png)

   3. ![for each (note) of (map (_ + 5) over (list (60) (64) (67) (72) (60))) (play note (note) for (1) beats)](../../../../img/3-lists/compare-play-note-3.png)

   4. ![for each (note) of (keep items such that (() < 65) from (list (60) (64) (67) (72) (60))) (play note (note) for (1) beats)](../../../../img/3-lists/compare-play-note-4.png)

:::{endnote}
**Need to Review?**

- You learned about `for each` in [Unit 2 Lab 2: Checking Each Quiz Answer](../../2-complexity/2-data-structures-art/3-traversing-list.md).
- You learned about `keep` in [Unit 2 Lab 3](../../2-complexity/3-predicates/5-keeping-list-items.md).
- You learned about `map` in [Unit 3 Lab 2](../2-contact-list/5-mapping-over-list.md).
:::
::::

## Creating an Abstract Data Type to Organize Musical Data

::::{for-you-to-do}
4. :::{sidenote}
   :size: big

   *Pitch* is the amount of highness or lowness of a musical note; the pitch value goes in the first input slot of the `play note` block.

   The *length* of a note is the amount of time that the note plays (the number of beats); the length value goes in the second slot of `play note`.
   :::

   Create a `note` ADT to manage the pitch and length of each note in a song.

   1. Create the constructor:

      ```{image} ../../../../img/3-lists/note-constructor.png
      :alt: "note, pitch: () length: ()"
      :class: indent
      ```

   2. Create two selectors:

      ```{image} ../../../../img/3-lists/note-selector-pitch.png
      :alt: "pitch from note: ()"
      :class: indent
      ```

      ```{image} ../../../../img/3-lists/note-selector-length.png
      :alt: "length from note: ()"
      :class: indent
      ```
::::

```{image} ../../../../img/icons/save-now.png
:alt: "Save your work"
:class: imageRight
```

## Creating Blocks to Play Music

::::::{for-you-to-do}
5. Use `for each` together with your selectors to build a <img src="../../../../img/3-lists/play-song-block.png" alt="play song {}" class="nopadtb">block that takes a list of notes as input and plays each {var}`pitch` for the specified number {var}`length` of time.

   ```{image} ../../../../img/3-lists/play-song-data-type.png
   :alt: "Play Song data type definition"
   :class: indent
   ```

   :::::{endnote}
   ::::{dropdown} Chart for note pitch numbers.
   :::{div}
   :class: center

   ![picture of keyboard with keys labeled with letters and numbers; 60 is middle C and the numbers change by 1 with each half step](../../../../img/3-lists/keyboard.jpg)
   :::
   ::::
   :::::

6. Create a reporter to reports the notes for a song of your choosing. Here's an example:

   ```{image} ../../../../img/3-lists/row-row-row-reporter.png
   :alt: "row row row your boat reporter block definition"
   :class: indent
   ```

   ```{image} ../../../../img/icons/save-mini.png
   :alt: "Save Your Work"
   :class: imageRight
   ```

7. Test your song with your `play song` block, and debug any problems.

   ```{image} ../../../../img/3-lists/play-song-row-row-row.png
   :alt: "play song (row row row your boat)"
   :class: indent
   ```

   ```{image} ../../../../img/icons/save-now.png
   :alt: "Save your work"
   :class: imageRight
   ```
::::::

::::{if-time}
8. :::{sidenote}
   BPM stands for "beats per minute."
   :::

   Use the ![set tempo to () bpm](../../../../img/3-lists/set-tempo-to-empty.png) block to change the pace at which the notes are played. A higher number will make your song play faster; a lower number will make it play slower.
::::

## Transposing Music

:::::{for-you-to-do}
9. ```{image} ../../../../img/icons/talk-with-your-partner-mini.png
   :alt: "Talk with Your Partner"
   :class: imageRight
   ```

   Compare the output of these two scripts that you created above. Discuss what `map + 5` does to the sounds you hear:

   ```{image} ../../../../img/3-lists/compare-play-note-2.png
   :alt: "for each (note) of (list (60) (64) (67) (72) (60)) (play note (note) for (1) beats)"
   :class: indent
   ```

   ```{image} ../../../../img/3-lists/compare-play-note-3.png
   :alt: "for each (note) of (map (_ + 5) over (list (60) (64) (67) (72) (60))) (play note (note) for (1) beats)"
   :class: indent
   ```

10. Use `map` together with your ADT blocks to create a reporter that transposes (shifts) a list of notes. It should take a list of notes and a number indicating how much to transpose (shift) the song as input, and it should report the adjusted song. For example:

    ```{image} ../../../../img/3-lists/play-song-transpose-row-row-row-by-19.png
    :alt: "play song (transpose (row row row your boat) by (19))"
    :class: indent
    ```

    ::::{endnote}
    :::{dropdown} Reveal a hint.
    ![transpose block definition hint showing 'transpose (notes) by (shift): report (map (note, pitch: ((pitch from note (\[empty list input slot\])) + (\[something unreadable\])) length: (\[something unreadable\])) over (\[something unreadable\]))'](../../../../img/3-lists/transpose-definition.png)
    :::
    ::::

11. Try playing your song using your `transpose` block with several different shift numbers so that you can *hear* the impact of `map`.
:::::

::::{todo}
Doesn't work in Snap! but would have been a nice way to tie the page together... :/

## Creating a Round

:::{comment}
If kept, include an explanation of what rounds are like on [this draft page](https://bjc.edc.org/bjc-r/cur/programming/2-complexity/old/new/map-music.html).
:::

```{image} ../../../../img/3-lists/musical-round.png
:alt: "launch(play song(row row row your boat)); wait (3) secs; launch(play song(row row row your boat));"
:class: indent
```

[GitHub Issue #1807](https://github.com/jmoenig/Snap--Build-Your-Own-Blocks/issues/1807)
::::

::::{todo}
Boring? Maybe not for A/V kids...

## Using a Frequency Cutoff

:::{for-you-to-do}
12. ```{image} ../../../../img/icons/talk-with-your-partner-mini.png
    :alt: "Talk with Your Partner"
    :class: imageRight
    ```

    Compare the output of these two scripts that you created above. Discuss what `keep < 65` does to the sounds you hear:

    ```{image} ../../../../img/3-lists/compare-play-note-2.png
    :alt: "for each (note) of (list (60) (64) (67) (72) (60)) (play note (note) for (1) beats)"
    :class: indent
    ```

    ```{image} ../../../../img/3-lists/compare-play-note-4.png
    :alt: "for each (note) of (keep items such that (() < 65) from (list (60) (64) (67) (72) (60))) (play note (note) for (1) beats)"
    :class: indent
    ```

13. ...
:::
::::
