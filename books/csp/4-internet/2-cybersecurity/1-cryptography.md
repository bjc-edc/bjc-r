# Cryptography

:::{todo}
BH: It would be nice to look at some serious ciphers, e.g., Playfair.
:::

:::{learn}
**In this lab,** you will learn about security risks on the Internet and how data can be encoded to protect it.

**On this page,** you will experiment with different ways of encoding and decoding a message and learn a simple method of symmetric encryption.
:::

:::{for-you-to-do}
1. Write a secret message to send to a partner. Invent some way of encoding the message. Then give the *encoded* message to your partner.
2. Your partner will give *you* an encoded message. When you get it, try to decode it. What strategies are you using to decode it?
3. ![Talk with Another Pair](../../../../img/icons/talk-with-another-pair-mini.png)With another pair of students, compare the methods you used to encode your messages. Was anyone able to decode their message? How?
:::

{anchor}`vocab-1`

:::{vocab}
:size: full

\: **Encryption** and **Decryption**

{ap-standard}`IOC-2.B.5`

- **Encryption** is the process of encoding data to prevent unauthorized access.
- **Decryption** is the process of decoding the data.
:::

You might have used a *substitution cipher* to encode your message, substituting each letter of the alphabet with some other letter. You could substitute letters in any order, like this:

:::{div}
:class: indent fixedwidth

ABCDEFGHIJKLMNOPQRSTUVWXYZ
:::

:::{div}
:class: indent fixedwidth

PQVFUBZOTHWYELIXRNAMGDSCKJ<img src="../../../../img/4-internet/this-is-the-key.jpg" alt="This is the key." class="noshadow nopad">
:::

That's called a *simple substitution cipher*.

An easier way is to just shift the letters in order. For example, this is a shift of 3:

:::{div}
:class: indent fixedwidth

ABCDEFGHIJKLMNOPQRSTUVWXYZ
:::

:::{div}
:class: indent fixedwidth

DEFGHIJKLMNOPQRSTUVWXYZABC<img src="../../../../img/4-internet/this-is-the-key.jpg" alt="This is the key." class="noshadow nopad">
:::

That's a special kind of simple substitution cipher called a *Caesar Cipher* (named for Julius Caesar) or a *shift cipher*.

{anchor}`vocab-2`

:::{vocab}
:size: full

\: **Symmetric Encryption**

{ap-standard}`IOC-2.B.5`

Substitution ciphers are examples of **symmetric encryption** because they use the *same key* for both encryption and decryption.
:::

::::{endnote}
There are more complicated methods of symmetric encryption, but they always use the same key at both ends. How has symmetric encryption been used?

:::{dropdown} How has symmetric encryption been used?
Up through the 1970s, symmetric encryption was all people had, but they used much more complicated algorithms than substitution ciphers. These days, simple substitution ciphers are used as puzzles in magazines, but breaking the German Enigma cipher in World War II, which you'll learn about in Unit 5, took a building full of mathematicians and computing equipment.
:::
::::

:::{for-you-to-do}
4. ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner.png)The person who receives your message has to know how to decode it. Describe an algorithm for decoding a message that was created with a Caesar (shift) cipher.
:::

:::{if-time}
5. If you intercepted a message that was created with a simple substitution cipher, how might you decode it without knowing the key?
6. What are some ways the sender and receiver could make the encryption more secure than a simple substitution cipher?
:::

::::{take-it-further}
:::{div}
:class: list-upper-alpha

1. A simple substitution cipher is relatively easy to break because some letters are used more frequently than others.

   - Read about Al-Kindi, the Arabic philosopher and mathematician who first described the frequency analysis method of code-breaking, in "Breaking Substitution Ciphers" ([*Blown to Bits* pages 166-169](../../../../docs/blown-to-bits/blown-to-bits.pdf)).
   - This method is still useful today, even with better cryptography tools: [How a 1200-year-old Hacking Technique Can Already Crack Tomorrow's Encrypted Vaults (Forbes, 9/3/15)](http://www.forbes.com/sites/thomasbrewster/2015/09/03/microsoft-dumb-attacks-cracks-next-gen-cryptography/)

2. Read "Secret Keys and One-Time Pads" ([*Blown to Bits* pages 169-173](../../../../docs/blown-to-bits/blown-to-bits.pdf)) to learn about Vigenère ciphers and methods used during World War 2 and the Cold War.
:::
::::
