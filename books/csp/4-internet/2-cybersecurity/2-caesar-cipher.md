# Caesar Cipher Project

:::{todo}
Brian, I added "initials part deux" as an ITIT on this page. See below. Is it too much for an ITIT? Should it be a TIF? I can't decide. If you like it, please add it to the solutions file and *only then* cut this comment. If you don't, please revise it or cut it. --MF, 7/4/20
:::

:::{learn}
**On this page,** you will program a shift cipher procedure to encrypt/decrypt text.
:::

Computers store keyboard characters (capital and small letters, punctuation marks, space, digits, symbols, and so on) as numbers called Unicode. This table shows the Unicode for some of the keyboard characters:

::::{div}
:class: unicode-tables

:::{div}
:class: bjc-table table-striped table-bordered table-condensed text-center unicode-table

| Code | Char | Code | Char | Code | Char |
| --- | --- | --- | --- | --- | --- |
| 32 | (space) | 48 | 0 | 64 | @ |
| 33 | ! | 49 | 1 | 65 | A |
| 34 | " | 50 | 2 | 66 | B |
| 35 | # | 51 | 3 | 67 | C |
| 36 | \$ | 52 | 4 | 68 | D |
| 37 | % | 53 | 5 | 69 | E |
| 38 | & | 54 | 6 | 70 | F |
| 39 | ' | 55 | 7 | 71 | G |
| 40 | ( | 56 | 8 | 72 | H |
| 41 | ) | 57 | 9 | 73 | I |
| 42 | \* | 58 | : | 74 | J |
| 43 | + | 59 | ; | 75 | K |
| 44 | , | 60 | \< | 76 | L |
| 45 | - | 61 | = | 77 | M |
| 46 | . | 62 | > | 78 | N |
| 47 | / | 63 | ? | 79 | O |
:::

:::{div}
:class: bjc-table table-striped table-bordered table-condensed text-center unicode-table

| Code | Char | Code | Char | Code | Char |
| --- | --- | --- | --- | --- | --- |
| 80 | P | 96 | \` | 112 | p |
| 81 | Q | 97 | a | 113 | q |
| 82 | R | 98 | b | 114 | r |
| 83 | S | 99 | c | 115 | s |
| 84 | T | 100 | d | 116 | t |
| 85 | U | 101 | e | 117 | u |
| 86 | V | 102 | f | 118 | v |
| 87 | W | 103 | g | 119 | w |
| 88 | X | 104 | h | 120 | x |
| 89 | Y | 105 | i | 121 | y |
| 90 | Z | 106 | j | 122 | z |
| 91 | \[ | 107 | k | 123 | { |
| 92 | \\ | 108 | l | 124 | \| |
| 93 | \] | 109 | m | 125 | } |
| 94 | ^ | 110 | n | 126 | \~ |
| 95 | \_ | 111 | o | 127 | `DEL` (Delete) |
:::
::::

The `unicode of` block reports the number that is used for a particular character:

```{image} ../../../../img/4-internet/img_CaesarCipher/SnapUnicode1.png
:alt: "unicode of (a) reporting '97'"
:class: indent
```

The `unicode as letter` block reports the character that a given Unicode number represents:

```{image} ../../../../img/4-internet/img_CaesarCipher/SnapUnicode2.png
:alt: "unicode (65) as letter reporting 'A'"
:class: indent
```

::::::{for-you-to-do}
1. Experiment with the `unicode of` and `unicode as letter` blocks. Try changing a word into Unicode, telling the Unicode to a friend, and then having them change it back into a word.

2. On paper, use a shift cipher to encrypt and decrypt a short message to get a feel for how this cipher works.

3. Write a Caesar cipher procedure that works for *any input text* and *any shift value*.

   :::::{endnote}
   ::::{dropdown} Why do we see characters like **= ? @ # ^ \* {** or **\~** ?
   You can safely assume that shifting any set of text characters a reasonable distance will result in a set of printable characters, which may include non-alphanumeric (not letter or digit) characters.

   For example, if we use a shift of 4 to encrypt:

   :::{div}
   :class: indent

   ***Invasion of Normandy is on 6 June 1944***
   :::

   it becomes:

   :::{div}
   :class: indent

   ***Mrzewmsr\$sj\$Rsvqerh}\$mw\$sr\$:\$Nyri\$5=88***
   :::

   - Which character in ciphertext (the coded version) represents a space in the plaintext?
   - In this code, 1 becomes 5 and 4 becomes 8, clearly showing the shift of 4. What does 9 become?
   ::::

   :::{dropdown} What if your decrypted text is missing some letters?
   If you copy your encrypted message with a method other than by using copy and paste (for example, by writing it by hand or typing it into a phone), some characters may disappear from your message. This is because some of the Unicode characters after 126 are printing characters that symbolize things like "delete." These characters won't get displayed in Snap!, so you can't copy them by hand, but if you use copy and paste, Snap! knows they are there. In Take It Further exercise A, you can develop a method of encryption that avoids this problem.
   :::
   :::::

4. Now test your work. Agree with your partner on a shift value for the encryption. Then use your program to encrypt a secret message and e-mail it to your partner. Then let your partner decrypt your message by using the program to reverse the shift.

   :::{endnote}
   You can extract the encrypted messages from the Snap! interface by right-clicking on the variable that holds the encrypted message and selecting the “Export” option which will download a text file to your computer which then you can copy/paste.

   ```{image} ../../../../img/4-internet/img_CaesarCipher/Export.png
   :alt: "export option"
   :class: indent
   :width: 350px
   ```
   :::
::::::

:::::{if-time}
5. Improve your `initials` block from your U3L2-ContactList project so that it will find the initials for a person with a hyphenated name like Alexandria Ocasio-Cortez.

   ```{image} ../../../../img/4-internet/initials-reporting-aoc.png
   :alt: "initials of (Alexandria Ocasio-Cortez) reporting AOC"
   :class: indent
   ```

   ::::{endnote}
   :::{dropdown} Click for some hints.
   There are several ways you could solve this problem. Both of the following ways require higher order functions. (You can review the higher order functions `map`, `keep`, and `combine` on [Unit 3 Lab 2 Page 5: Transforming Every List Item](../../3-lists/2-contact-list/5-mapping-over-list.md#hofreview).)

   - One way is to use the `unicode` block to select all the capital letters rather than splitting by word breaks.

     - If you want to use Unicode, you'll probably want to build or import a block like `is between?` from your U2L4-MathLibrary project to check which Unicode values are capital letters. (You learned about exporting and importing blocks on [Unit 2 Lab 4 Page 2: Making a Mathematical Library](../../2-complexity/4-making-computers-do-math/2-math-predicates.md).)

   - Another way is to use the `split` block to check for hyphens as well as to check for spaces between words.

     - If you want to use `split`, note that the second input to `split` can be the character you want to use as the word separator. (You learned about `split` on [Unit 3 Lab 2 Page 5: Transforming Every List Item](../../3-lists/2-contact-list/5-mapping-over-list.md).)
   :::
   ::::
:::::

::::{take-it-further}
:::{div}
:class: list-upper-alpha

1. Implement a version of the Caesar Cipher that not only shifts the characters but also wraps them around the alphabet when the end of the alphabet is reached. You may wish to restrict your alphabet to the set of printable characters shown above in the Unicode table.
2. Do some research on other types of ciphers used historically. Especially read about the Vigenere Cipher which was used extensively in communicating sensitive information during World War 2.
3. Create your own encryption/decryption scheme and implement it in Snap!.
:::
::::
