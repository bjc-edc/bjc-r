# Mystery Song Game

:::{learn}
In this activity, you will use your `mystery song` block to create a game.
:::

There are command block versions of two blocks you've already seen:

- You've used the <img src="../../../../img/blocks/reporter-if.png" alt="if &#x27;predicate input slot&#x27; then () else ()" class="nopadtb"> reporter. Snap! also has a built-in command version: ![if 'predicate input slot' then 'C-shaped input slot' else 'C-shaped input slot'](../../../../img/blocks/if-else-full-size.png)

  :::::{endnote}
  ::::{dropdown} Learn more about the difference between the reporter `if then else` and the command `if else`.
  :::{todo}
  "what the computer should report." What does that mean? It's not "the computer" that's reporting; it's a particular block, namely the IF THEN ELSE block. If what this means is that IF THEN ELSE appears in a custom reporter and decides what the reporter should report, that's the case only if the IF THEN ELSE is directly the input to a REPORT, rather than part of a larger computation. I think I'd say "... to choose one of two possible values to report." That makes it IF THEN ELSE itself that's reporting. "... what the computer should do" is more defensible, but pretty vague. I'd rather see "to decide which of two scripts to run." --bh 3/3/22\
  I like "to choose one of two possible values to report" or "what the block should report." I don't like 'scripts' as I get confused about what scripts mean. - pf 3/3/22
  :::

  In [Unit 1 Lab 6 Activity 2: L33t Text](../../U1/L6/02-l33t-text.md), you used ![if 'predicate input slot' then () else ()](../../../../img/blocks/reporter-if.png) to decide what the computer should *report*. You can use the command version to decide what the computer should *do*. Like the reporter version, the command `if else` block takes three inputs:

  1. A testing condition (such as <img src="../../../../sparks/img/U2/lab01/answer-equals-stronger.png" alt="(answer) = (&#x27;Stronger&#x27;)" class="nopadtb">)
  2. What to do if it's true
  3. What to do if it's false

  The command block, however, performs a set of commands depending on the result of the condition rather than reporting an output.

  :::{todo}
  I think a specific example, with a picture of an IF ELSE *instruction* (inputs filled in), would help. -bh 3/3/22 +1 -pf 3/3/22
  :::
  ::::
  :::::

  :::{todo}
  When they used the ASK reporter, were they told that it *isn't* a Snap! primitive? If not, the implicit revelation below should be made explicit, or they'll be confused, and even more so if they click the hint box. Also, what's the virtue of teaching ASK AND WAIT? Even in an imperative project, I'd rather use a reporter that connects the question with the answer so you can't have bugs from being confused about what's the most recently asked question. ASK AND WAIT is a kludge, inherited from Scratch in the days when they really didn't much like reporters. I wish ASK were the primitive! --bh 3/3/22

  I don't disagree with anything you are saying in principle, but in this unit, we are trying to begin preparing them for Snap! as it exists in the wild, and that doesn't have `ask`. We could go back and make sure they were told that *everything* they've learned that isn't a primitive isn't a primitive, but instead, we've opted for the to-be-created end-of-unit blocks list that will make the distinction. --MF, 3/6/22
  :::

- You've used the ![ask ()](../../../../sparks/img/U1/lab07/ask.png) reporter. Snap! has a built-in command version: <img src="../../../../img/blocks/ask-empty-full-size.png" alt="ask () and wait" class="nopadtb">, which uses <img src="../../../../img/blocks/answer-full-size.png" alt="answer" class="nopadtb"> to report the user's response.

  ::::{endnote}
  :::{dropdown} Learn more about the difference between the reporter `ask` and the built-in pair `ask and wait` and `answer`.
  In [Unit 1 Lab 7 Activity 3: Collecting Your Data](../../U1/L7/03-collecting-data.md), you used ![ask ()](../../../../sparks/img/U1/lab07/ask.png) to ask the user a question and report the user's response. To use Snap!'s built-in version, first use the command <img src="../../../../img/blocks/ask-empty-full-size.png" alt="ask () and wait" class="nopadtb"> to ask the user your question and then use the reporter <img src="../../../../img/blocks/answer-full-size.png" alt="answer" class="nopadtb"> to access the answer stored the last time `ask and wait` was run.
  :::

  :::{todo}
  Again, a code example would help, a short two-line script that does something with the answer to a question. --bh 3/3/22\
  agreed, especially as its not obvious how to use a command and a reporter together. -pf 3/3/22

  There is an example embedded in the fourth hint. You are looking for something here too? --MF, 3/7/22
  :::
  ::::

:::::::{for-you-to-do}
1. If your project isn't open already, log in to Snap!, and open your "Song Player" project.

   :::{comment}
   I cant find the ask block :( I think it has to be in the song player project blocks microworld. -pf 3/3/22

   This needs to be fixed in all XML files, but for now, I fixed the starter file and added this takeNote box to help anyone who has already saved the problem project. --MF, 3/6/22\
   I now realize it's missing the "say" block(s). I also think it’d be nice to have the “When flag clicked” block so a student can share a code-less version of the project (otherwise you can see the answer in the code on the left). -pf 3/6/22
   :::

2. Create a script that plays your mystery song, asks the user what song they think it is, and then tells them whether they are right or wrong.

   ::::{take-note}
   :::{dropdown} Is your project missing the <img src="../../../../img/blocks/say-empty-full-size.png" alt="say ()" class="nopadtb">, <img src="../../../../img/blocks/ask-empty-full-size.png" alt="ask () and wait" class="nopadtb"> and <img src="../../../../img/blocks/answer-full-size.png" alt="answer" class="nopadtb"> blocks?
   There was a mistake! If these blocks are not in your project, go back to [the first activity](01-playing-notes.md), press and hold the shift key while you reload the page, open the project in exercise #2, choose "Save As..." from the Snap! File menu, and save *with a new name* (so you don't lose your prior work).
   :::
   ::::

   :::{todo}
   I think this is a little tricky. How's the following for scaffolding? At the last focus group, we got the message that some kids do better with more scaffolding than we are giving *and* that teachers' CS goals for middle school prioritize engagement over formal CS content which will occur in HS if we hook them now. They were convincing, and I added a final hint here. --MF, 2/11/22
   :::

   ::::::{endnote}
   :::{todo}
   Here you talk about SAY, but in the third hint the picture uses SAY FOR \_\_ SECS. You should decide which. I think plain SAY is fine for this purpose. --bh 3/3/22

   Agreed. To resolve next year. --MF, 3/6/22
   :::

   You can use `ask and wait` to ask the user a question (and store their response), and you can use <img src="../../../../img/blocks/say-empty-full-size.png" alt="say ()" class="nopadtb"> to tell the user something that isn't a question.

   :::::{dropdown} Click for another hint.
   The script for your game needs to do three things:

   :::{div}
   :class: list-lower-roman

   1. Play your mystery song
   2. Ask the user to guess the song
   3. Tell the player whether the guess is correct
   :::

   ::::{dropdown} Click for a third hint.
   Use the `if else` command block to test whether the guess is correct with a predicate like <img src="../../../../sparks/img/U2/lab01/answer-equals-stronger.png" alt="(answer) = (&#x27;Stronger&#x27;)" class="nopadtb">. If the guess is correct, then use `say` to tell the user they are correct; if it's not correct, then use `say` to tell them that.

   :::{dropdown} Click for a fourth hint.
   Try making code that's something like this:

   ```{image} ../../../../sparks/img/U2/lab01/ask-if-example.png
   :alt: "partial script with the code: ask ('What was that song?') and wait if ((answer) = ('Twinkle Twinkle Little Star')) { say ('Correct!') for (2) secs } else { say ('Try again!') for (2) secs }"
   :class: indent
   ```
   :::
   ::::
   :::::
   ::::::

3. ![Now Is a Good Time to Save](../../../../img/icons/save-now.png)
:::::::

::::::{todo}
Cut for now. I believe some of this was here at Dan's request, so I'm not cutting without more attention. --MF, 3/6/22

:::::{take-it-further}
:::{todo}
I'm not sure what you expect them to do here. If the idea is that they nest another IF ELSE in the else clause of the first one, that's a whole new idea, and one students find hard, not appropriate for an ITIT. I'm not sure this is salvageable, but it might be with a serious rewriting. --bh 3/3/22

I assumed it was just using an or. Maybe should explicitly suggest using the or block. You can also say "to allow the user to be correct with different variations on the song title", which is different from having to implement a spell checker (a quite difficult task, as 61A students will attest this semester!). -pf 3/3/22

I made this a TIF for now. (And then I cut it.) ;) --MF, 3/6/22
:::

::::{div}
:class: list-upper-alpha

1. Use a second `if else` block and predicate (hexagonal testing function) to allow the user to be correct even with a different variation of the spelling of the song. For example, you might want the game to approve either "The Alphabet Song" or "Alphabet."

2. If you created two mystery songs, you could make a new command block that randomly chooses which one to play by using `random` together with `if else`.

   :::{todo}
   I like this idea, but I don't see a way to do more than two mystery songs with the blocks they know at this point (e.g., not global or script variables---globals are taught later in this lab). Am I missing anything? --MF, 2/10/22

   I don't understand the question. How can they do even two songs? Presumably by putting the two song scripts in the slots of the IF ELSE. Well, if they can do that, they can nest two IF ELSE blocks, as in the ITIT above, and that gives them three slots for songs, etc. --bh 3/3/22

   I also don't know how to do this without using some variable to track which song they ended up picking and asking about, since we need that to happen before the if/else that checks the answer. Ah okay well I guess you can have the if condition be a random number between 1 and length of songs, and then inside the if/else clause, it plays the song and asks them for their guess, but then I bet they'll end up repeating all that ask-code and it'll be gross. I feel like doing this cleanly is hard. --pf 3/3/22
   :::
::::
:::::
::::::

:::{learn}
In this activity, you used the command `if else` to control what the game says to the player.
:::
