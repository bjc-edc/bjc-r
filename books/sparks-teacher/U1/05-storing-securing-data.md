# Lab 5: Storing and Securing Data

Having learned that images are stored as lists of pixels, which are themselves lists, students now dig deeper to understand how computers store that data as bits. In activities 1-3, students explore mathematical functions in Snap!, learn about binary representation (and optionally also hexadecimal), and learn that computers use binary to store data in on/off electrical signals. In activities 4 and 5, students encode and decode messages and learn about substitution ciphers both offline and in Snap!.

:::{todo}
Next time around, we should add content to cover (maybe an extra page like 1.6.4, Emoji Deep Dive):

**2-NI-05: Explain how physical and digital security measures protect electronic information.** Information that is stored online is vulnerable to unwanted access. Examples of physical security measures to protect data include keeping passwords hidden, locking doors, making backup copies on external storage devices, and erasing a storage device before it is reused. Examples of digital security measures include secure router admin passwords, firewalls that limit access to private networks, and the use of a protocol such as HTTPS to ensure secure data transmission.

**2-IC-23: Describe tradeoffs between allowing information to be public and keeping information private and secure.** Sharing information online can help establish, maintain, and strengthen connections between people. For example, it allows artists and designers to display their talents and reach a broad audience. However, security attacks often start with personal information that is publicly available online. Social engineering is based on tricking people into revealing sensitive information and can be thwarted by being wary of attacks, such as phishing and spoofing.

--MF, 10/23/21
:::

## Pacing

This lab is designed for 3–11 class periods (**115–470 minutes**).

- [Daily Activity: Computing in the News](05-storing-securing-data.md#da) 5–15 minutes each day
- [Activity 1: Numbers and Computers](05-storing-securing-data.md#a1): 10–65 minutes
- [Activity 2: Bits and Electricity](05-storing-securing-data.md#a2): 15–50 minutes
- (Optional) [Activity 3: Hexadecimal Numerals and RGB Colors](05-storing-securing-data.md#a3): 20–55 minutes
- [Activity 4: Secret Messages](05-storing-securing-data.md#a4): 55–125 minutes
- [Activity 5: Programming a Caesar Cipher](05-storing-securing-data.md#a5): 20–85 minutes

{anchor}`da`

## Daily Activity: Computing in the News.

Every day of BJC should begin with a 5- to 15-minute student presentation on a recent news article about computing. This helps build a foundation for considering the impacts of computing technologies on employment, issues of bias and accessibility, and tradeoffs between public access to information and security. Read [Computing in the News](course:csp-teacher/u1/general-support/computing-in-the-news) for additional details and suggested news sources.

- **Prepare:** Assign to one student or a pair of students a recent news article about computing for them to read and then summarize for the class during the next class period.
- **Possible discussion prompts:** What do you think about the potential impacts of this technology? Who does this technology involve (you, your community, who else)? What are the potential risks of this technology? Who benefits from this technology? Who might be harmed? How might this technology impact you and your communities?

{anchor}`a1`

## Activity 1: Numbers and Computers.

- :::{comment}
  OLD: [Numbers, Bits, and Electricity Google Doc](https://docs.google.com/document/d/1UAcChyjYURkjvARKlR8d1Pd8JCHRx8iQCrij-LZ5XVI/edit#heading=h.vr0qyanrjxwz)
  :::

  **Materials:** [Numbers in Computers](course:sparks/u1/l5/numbers-computers) student page

- **Prepare:**

  - Review the [CS Unplugged: How binary digits work](https://csunplugged.org/en/topics/binary-numbers/unit-plan/how-binary-digits-work/) activity and consider whether you'd like to use it with your class.

- **Learning Goals:**

  - Explore mathematical operations in Snap! using complex expressions with nesting functions.
  - Understand that in a mathematical expression in Snap!, the blocks themselves serve the role of the parentheses.
  - Understand the basics of reading binary numerals.

- **Activity Plan:**

  - Optionally, spend one class period working through the [CS Unplugged: How binary digits work](https://csunplugged.org/en/topics/binary-numbers/unit-plan/how-binary-digits-work/) activity. (approximately 45 minutes, if used)
  - Crunching Numbers: Students build and run several arithmetic operations in Snap!. (5–10 minutes)
  - Numbers Systems for Humans vs. Machines: Students learn the basic distinction between decimal and binary notation of numbers and convert from decimal to binary. (5–10 minutes)

- **Tips:**

  - If you opt not to use the CS Unplugged activity and then later decide that your students would benefit from a deeper treatment of binary representation, you can also cover it after this activity.

- **Standards:**

  - **(CSTA 2017) 2-DA-07:** Represent data using multiple encoding schemes.
  - **MS-ALG-PS-03:** Verify the accuracy of an algorithm for given inputs.

- :::{dropdown} **Solutions**
  - 5 × (7 + 4) = 55
  - (11 – (48 / 6)) × 9 = 27
  - (2 × (10^2)) + (3 × (10^1)) + (9 × (10^0)) = 239
  - (1 × (2^3)) + (0 × (2^2)) + (1 × (2^1)) + (0 × (2^0)) = 10
  - In the number 2,405, there is a 2 in the thousands place, a 4 in the hundreds place, a 0 in the tens place, and a 5 in the ones place. So, 2,405 = (2 × 1000) + (4 × 100) + (0 × 10) + (5 × 1)
  - The binary numeral 100111 is (1 × 32) + (0 × 16) + (0 × 8) + (1 × 4) + (1 × 2) + (1 × 1) = 32 + 4 + 2 + 1 = 39.
  :::

{anchor}`a2`

## Activity 2: Bits and Electricity.

- **Materials:**

  - [Bits and Electricity](course:sparks/u1/l5/bits-electricity) student page
  - Optional Game: [Binary Bingo game](https://www.mr.langford.co/binarybingo/)

- **Prepare:**

  - Review the optional Binary Bingo game and consider whether you'd like to use it with your class. If so, print out enough Binary Bingo cards (if doing offline) for each student or pair.

- **Learning Goals:**

  - Deepen understanding of binary representation.
  - Appreciate that computers store binary as electrical signals on capacitors.

- **Activity Plan:**

  - Storing Numbers in Bits: Students use a ![binary of decimal ()](../../../sparks/img/U1/lab05/bin-of-dec.png) block to discuss several questions about binary representation designed to deepen understanding. (5–10 minutes)
  - Storing Bits as Electricity: Students use a ![electric of binary ()](../../../sparks/img/U1/lab05/elec-of-bin.png) block to visualize how binary numerals are stored as electric signals on capacitors (10–20 minutes)
  - Optionally, wrap up your treatment of binary with "Binary Bingo." Students can convert numbers using the `binary of decimal` block. (approximately 20 minutes, if used)

- **Tips:**

  - For additional resources on binary...

    - Review this page of the BJC high school curriculum: [Binary Representation](course:csp/internet/representation-compression/binary).

  - If you have time after students answer the questions on the student activity page in their pairs, you may wish to discuss the various "Talk with Your Partner" questions as a class:

    - After the "Storing Numbers in Bits" section:

      - Can you find a number that's the same in decimal and binary?
      - Can you get a result that's all 1s? Hint: Start by trying to get just one 1, then two 1s, etc.
      - Can you get a result that's 11110000? You may need a calculator and/or a teacher to figure this one out.

    - After the "Storing Bits as Electricity" section:

      - What numbers result in no capacitors charged at all?
      - What numbers make all the capacitors light up with charge?
      - What's a number that charges every capacitor but one?

- **Standards:**

  - **(CSTA 2017) 2-DA-07:** Represent data using multiple encoding schemes.
  - **MS-ALG-PS-03:** Verify the accuracy of an algorithm for given inputs.
  - **(Partial coverage) MS-SYS-NT-34:** Model how information in a network is broken down into packets, transmitted between devices, and reassembled.

- ::::{dropdown} **Solutions**
  - Can you find a number that's the same in decimal and binary?

    - 0 and 1 are the only numbers that are the same.

  - Can you get a result that's all ones?

    - Every decimal that is one less than a power of 2 is all ones. For example:

      - 1{sub}`10` = 1{sub}`2` = (2 - 1){sub}`10`
      - 3{sub}`10` = 11{sub}`2` = (4 - 1){sub}`10`
      - 7{sub}`10` = 111{sub}`2` = (8 - 1){sub}`10`
      - etc.

      That's because in binary, powers of 2 are always a one followed by a bunch of zeros, so the number just before is all ones. It's analogous to 9, 99, 999, etc. in decimal; the number that is all nines is always one less than the power of 10.

  - Can you get a result that's 11110000?

    - An easy way is to type "11110000 in decimal" in Google, and it will calculate it for you!

      To manually calculate it, write out the powers of 2 under each bit in the number:

      :::{div}
      :class: indent bordered-table

      1

      1

      1

      1

      0

      0

      0

      0

      128

      64

      32

      16

      8

      4

      2

      1
      :::

      Then add up the powers that have a 1 in that place: 128 + 64 + 32 + 16 = 240

  - What numbers result in no capacitors charged at all?

    - Only the number 0 results in no capacitors charged. Every other number would need at least one capacitor charged.

  - What numbers make all the capacitors light up with charge?

    - This is the same as the question about making numbers with all ones from the previous section. Any decimal number that's one less than a power of 2 will result in a row of charged capacitors.

  - What's a decimal numeral that charges every capacitor but one?

    - There are lots of numbers that can answer this question! Here are some early ones:

      :::{div}
      :class: indent bordered-table two-col center

      **Decimal**

      **Binary**

      2

      10

      5

      101

      6

      110
      :::

      There's not a pattern to all the answers, so students can play with different decimal values until they find ones with a matching capacitor pattern, or they can write out binary sequences with only one 0 and then work out the decimal equivalent.
  ::::

{anchor}`a3`

## Activity 3: Hexadecimal Numerals and RGB Colors.

- **Materials:** [Hexadecimal Numerals and RGB Colors](course:sparks/u1/l5/hex-rgb-colors) student page

- **Prepare:**

  - This activity is optional, review it and decide whether you will use it with your students.
  - If you are not familiar with hexadecimal, carefully read and work through the exercises on the student activity page before class.

- **Learning Goals:**

  - Understand the basics of reading hexadecimal numerals.
  - Appreciate how RGB colors are written with hexadecimal.

- **Activity Plan:**

  - An Easier Computer Number System to Type: Building on their understanding of binary representation students learn about hexadecimal number representation and convert several hex numbers to decimal. (10–20 minutes)
  - Hexadecimal vs. Binary. Students learn about the relationship between binary and hex and watch an animation of a counter counting in binary, decimal, and hexadecimal. Optionally, you may choose to have students write out their observations about the counter and/or translate decimal into hex. (5–20 minutes)
  - Hexadecimal and RGB Colors. Students learn about RGB color values can be represented with hex and translate several RGB colors into hex. (5–15 minutes)

- **Tips:**

  - For additional resources on hexadecimal, review these former pages of the BJC high school curriculum: [Hexadecimal Representation](course:csp/internet/representation-compression/old/hexadecimal) and [More About Hexadecimal](course:csp/internet/representation-compression/old/more-hex).

- **Standards:**

  - **(CSTA 2017) 2-DA-07:** Represent data using multiple encoding schemes.
  - **MS-DAT-DC-21:** Evaluate how different levels of precision and granularity in data collection affect accuracy, storage, and analysis.

- :::{dropdown} **Solutions**
  - Find the decimal representation for these hexadecimal numerals:

    - C0{sub}`16` = 192
    - 96{sub}`16` = 150
    - 3F{sub}`16` = 63

  - Find the hexadecimal representation for these decimal numerals:

    - 47 = 2F{sub}`16`
    - 185 = B9{sub}`16`
    - 290 = 112{sub}`16`

  - Represent these colors in hex notation:

    1. <span class="color-swatch" style="background-color: #0A78FF"></span>(10,120,255) = 0A78FF
    2. <span class="color-swatch" style="background-color: #DC0ADC"></span>(220, 10, 220) = DC0ADC
    3. <span class="color-swatch" style="background-color: #3CFF3C"></span>(60, 255, 60) = 3CFF3C
  :::

{anchor}`a4`

## Activity 4: Secret Messages.

- **Materials:** [Secret Messages](course:sparks/u1/l5/secret-messages) student page

- **Prepare:**

  - Note that this entire activity is offline.

- **Learning Goals:**

  - Encode and decode messages using the Caesar cipher and a more general simple using substitution cipher.

- **Activity Plan:**

  - Creating an Encoding Scheme: Students begin with an offline activity of creating message encoding schemes and attempting to decode someone else's encoded message. (20–40 minutes)
  - Caesar Cipher: Students decode and encode secret messages using a Caesar cipher, discuss decoding Caesar ciphers, and brainstorm about stronger encoding schemes. (25–55 minutes)
  - Other Simple Substitution Ciphers: Students decode and encode messages using more general simple substitution ciphers, and optionally, discuss decoding simple substitution cipher without knowing the key and brainstorm further about stronger encoding schemes. (10–30 minutes)

- **Standards:**

  - **(CSTA 2017) 2-NI-06:** Apply multiple methods of encryption to model the secure transmission of information.
  - **(Partial coverage) MS-ALG-PS-04:** Justify whether a problem is best solved using procedural instructions, rule-based logic, data-driven methods, or a combination of these approaches.

- :::{dropdown} **Solutions**
  - FDHVDU'V PHVVDJHV ZHUHQ'W YHUB VHFXUH. → CAESAR'S MESSAGES WEREN'T VERY SECURE.

  - SZH NZFWO JZF XLVP L MPEEPC NTASPC? → HOW COULD YOU MAKE A BETTER CIPHER?

  - YRJFUCH NI SIOL WFUMMGUNYM BIQ SIO XYWIXYX NBCM GYMMUAY. → EXPLAIN TO YOUR CLASSMATES HOW YOU DECODED THIS MESSAGE.

  - VTXOUNA PNU UPAK MI VNPVW. → CIPHERS ARE EASY TO CRACK.

  - There are two prompts on the student-facing page asking students to consider how to decode a message without knowing know the shift (in the case of a Caesar/shift cipher) or the key (in the case of the more general simple substitution cipher). Here are a few common approaches:

    - Brute force: Try every possible shift. That's just 26 different shifts to try for the Caesar Cipher. That may feel like a lot if you're doing it by hand, but with a computer, that's very doable. (For the modern encryption methods used on computers, there are 340,000,000,000,000,000,000,000,000,000,000,000,000 keys, so it'd take a computer trillions of years to try every possible shift key!)
    - Known text: If you had any idea about what the message contained, it'd be easier to narrow down possible shift keys. For example, if you knew an encoded letter started with "Dear", you'd just have to figure out what shift key resulted in the encoded version of that. You might also notice the same encoded word show up multiple times and suspect it's a common word like "the", and use that to figure out the likely shift key. Even for a simple substitution cipher, this approach can be helpful since knowing three or four letters may help you guess other words leading to more known letters.
    - Frequency analysis: Some letters are much more frequent than others in the English language ("E" is the most common). If the encoded text is very long, you could analyze which letters are the most frequent, and then make an educated guess about their decrypted identity. For example, if you saw "W" the most often, you might guess it was the encryption of "E", and so on.

  - An If There Is Time prompt asks students how to make the encryption more secure. A shift/Caesar cipher is one of the least secure ciphers, since every letter is shifted by the same amount (once you've cracked one letter, you've cracked them all!), and there are only a relatively small number of possible shift keys (26). To make a more secure cipher, you ideally want an encryption technique that changes different letters in different ways and that has many possible keys. An example is the Vigenère Cipher, from the 1500, which used multi-word phrases as shift keys, and then swapped out letters according to a table created from that shift key. The Vigenère cipher was eventually cracked, especially as computers came about that were able to quickly analyze possible shift keys and decryptions. Modern encryption techniques use shift keys that are 128 bits long and require applying a complex sequence of mathematical operations for *every* bit in the key.
  :::

{anchor}`a5`

## Activity 5: Programming a Caesar Cipher.

- **Materials:** [Programming a Caesar Cipher](course:sparks/u1/l5/caesar-cipher) student page

- **Prepare:**

  - If you expect some students to complete the If There Is Time exercises and you aren't familiar with Snap! input slots, you may wish to read the brief text behind the link "Why do the input slots to `binary of hex` and `hex of binary` have different shapes?" in the yellow box near the middle of [Activity 3: Hexadecimal Numerals and RGB Colors](course:sparks/u1/l5/hex-rgb-colors).

- **Learning Goals:**

  - Learn about Unicode and how to use the Unicode blocks in Snap!.
  - Learn how to use lists as inputs to blocks that do not appear to take lists as inputs.
  - Practice nesting functions.
  - Review creating a custom block with inputs.

- **Activity Plan:**

  - Exploring Unicode: Students learn about Unicode and encode/decode the letters of a word one at a time. (5–10 minutes)
  - Working with Lists: Students learn that the `unicode of`, `+`, and `unicode as letter` blocks can each accept a *list* as input (not just single values) and that they will report a new list with the results of performing that function on all elements of the list. Students then nest these blocks to encode/decode whole words and/or sentences at a time. (5–20 minutes)
  - Generalizing the Process: In small groups or as a class, students discuss how encoding and decoding compare, how these processes varied for each person's message and shift value, and how to generalize the process. Lastly, they create a custom block that generalizes the process. (10–45 minutes)

- **Tips:**

  - Here are a few common mistakes when making the `message shifted by` block:

    - Using a command block instead of a reporter block. In this case, the block editor won't open with a `report` block.
    - Not removing the second default argument of the `join` block. Outputs may have the word "world" appended to the end.
    - Nesting the blocks in correctly. You might have students go back and start with converting a specific message into Unicode (and testing that), then adding an outer block to shift (and testing that), then shifting back (and testing), then `join`ing (and testing), and then finally creating a reporter, adding that code (testing once more), and finally adding the local variables.

  - There are several opportunities for small group or class discussions. Regardless of which discussion format you use, ensure that your students to consider these questions.

    - (If There is Time—optional) How could you use Snap! to help you decode a message that was created with a simple substitution cipher *without knowing the key*?

    - Discuss how you decoded the message you received, and listen to how other people decoded the messages they received.

      - How did the process of encoding the message compare to the process of decoding the message?
      - What parts of the encoding/decoding process were the same for everyone and what parts were different?
      - How could make a general process that will work for all messages and all shift values?

    - How can you use this same block to decode a message?

  - You may opt have some or all students explore the If There is Time or Take It Further exercises. Take It Further exercises are generally more involved than the For You to Do or If There Is Time exercises.

- **Standards:**

  - **(CSTA 2017) 2-NI-06:** Apply multiple methods of encryption to model the secure transmission of information.
  - **(CSTA 2017) 2-DA-07:** Represent data using multiple encoding schemes.
  - **MS-ALG-PS-01:** Design an algorithm that includes variables of multiple data types to solve a problem or express an idea.
  - **MS-ALG-PS-03:** Verify the accuracy of an algorithm for given inputs.
  - **MS-PRO-PD-12:** Use a procedure to structure code for clarity and reusability.
  - **MS-PRO-VD-16:** Use variables of multiple data types to store, access, and manipulate data within a program.
  - **(Partial coverage) MS-PRO-RD-17:** Analyze the roles of iteration, selection, variables, and procedures in a segment of code.
  - **(Partial coverage) MS-PRO-TR-19:** Use systematic strategies to test, refine, and document changes to a computing technology to meet the intended purpose.
  - **(Partial coverage) MS-SOC-HI-38:** Compare the roles of individuals, communities, organizations, and governments in shaping computing technologies across major eras in computing history.

- :::{dropdown} **Solutions**
  - [Caesar Cipher project solution](snap:sparks/prog/U1/lab05/caesar-cipher-solution.xml)

    ```{image} ../../../sparks/img/U1/lab05/message-shifted-by-solution.png
    :alt: "message (message) shift by (shift value): { report (join input list: (unicode ((unicode of (message))+(shift value)) as letter)) }"
    :class: indent
    ```
  :::

## Correlation with CSTA Standards

:::{div}
:class: Standards

- **(CSTA 2017) 2-NI-06: Apply multiple methods of encryption to model the secure transmission of information.** Encryption can be as simple as letter substitution or as complicated as modern methods used to secure networks and the Internet. Students should encode and decode messages using a variety of encryption methods, and they should understand the different levels of complexity used to hide or secure information. For example, students could secure messages using methods such as Caesar cyphers or steganography (i.e., hiding messages inside a picture or other data). They can also model more complicated methods, such as public key encryption, through unplugged activities.
- **(CSTA 2017) 2-DA-07: Represent data using multiple encoding schemes.** Data representations occur at multiple levels of abstraction, from the physical storage of bits to the arrangement of information into organized formats (e.g., tables). Students should represent the same data in multiple ways. For example, students could represent the same color using binary, RGB values, hex codes (low-level representations), as well as forms understandable by people, including words, symbols, and digital displays of the color (high-level representations).
- **MS-ALG-PS-01: Design an algorithm that includes variables of multiple data types to solve a problem or express an idea.** Students should design and explain an algorithm that uses multiple variables with different data types (e.g., integers, string, Boolean) to solve a problem or express an idea. The algorithm should show how variables are created, updated, and used (e.g., tracking a score, storing a name, checking a true/false condition, responding to user input, calculating a result). Representations may be verbal, visual, physical, pseudocode, or block-based and should emphasize the logic and data changes rather than producing executable code.
- **MS-ALG-PS-03: Verify the accuracy of an algorithm for given inputs.** Students should test whether a given algorithm produces expected outputs for specific inputs by tracing steps or running the algorithm. For example, students could check whether a sorting algorithm correctly orders numbers or whether a set of instructions builds a shape as intended.
- **(Partial coverage) MS-ALG-PS-04: Justify whether a problem is best solved using procedural instructions, rule-based logic, data-driven methods, or a combination of these approaches.** Students should justify whether a problem is best solved using explicit step-by-step instructions, pattern-based rules, data-driven approaches, or a combination of these. Examples may include explaining why a procedural approach fits a fixed and predictable task (e.g., calculating a total score), why rule-based logic supports responsive or conditional behavior (e.g., enforcing game rules), or why a data-driven approach is appropriate when patterns are identified from collected data (e.g., recommending a song based on listening history). Students may also justify combining approaches when a solution requires both defined procedures and conditional or data-based decision-making. The emphasis is on evaluating and explaining the reasoning behind the chosen approach.
- **MS-PRO-PD-12: Use a procedure to structure code for clarity and reusability.** Students should use procedures to make code easier to read and reuse by grouping a set of steps under a clear, descriptive name and calling the procedure in one or more places in the program. Students should recognize an opportunity for a procedure (e.g., repeated or logically grouped steps), create the procedure, replace repeated code with procedure calls, and describe how this improves clarity and reusability (e.g., reduces duplication, makes updates easier, helps organize the program). Procedures may be teacher-provided, student-created, or developed from starter code.
- **MS-PRO-VD-16: Use variables of multiple data types to store, access, and manipulate data within a program.** Students should create programs that use variables of multiple data types (e.g., integers, strings, Booleans) to store, access, and change data during execution. Students should be able to update individual values, use selection to make decisions based on variable values, and use iteration to repeat a process over time (e.g., repeated input/updates, repeated calculations, repeated checks) without requiring collections. Students should perform basic manipulations such as incrementing and decrementing, accumulating a running total, tracking a maximum or minimum, counting occurrences, and transforming values (e.g., converting between types or combining text).
- **(Partial coverage) MS-PRO-RD-17: Analyze the roles of iteration, selection, variables, and procedures in a segment of code.** Students should demonstrate how a segment of code works. Tracing the execution of a code segment and the value of variables through sequences of code (e.g., step-by-step in order), iteration (e.g., repeated sections of code), selection, and procedures (e.g., separate modules of code) are appropriate.
- **(Partial coverage) MS-PRO-TR-19: Use systematic strategies to test, refine, and document changes to a computing technology to meet the intended purpose.** Students should select and implement a variety of techniques to find and fix errors, explain code, refine a user interface, and give and receive constructive feedback during code review. Appropriate techniques might include testing input and output, using watchers, testing individual procedures, or using AI to make suggestions for alignment with design specifications.
- **MS-DAT-DC-21: Evaluate how different levels of precision and granularity in data collection affect accuracy, storage, and analysis.** Students should explain the difference between precision and granularity in data collection and evaluate how these choices affect data accuracy, storage requirements, and interpretation. Students should identify and explain situations in which higher precision or granularity might be more important. For example, students might compare tracking daily step counts (lower granularity, less storage) versus tracking steps every minute (higher granularity, more storage) or recording ages in years (lower precision) versus years and months (higher precision). Comparing medical monitoring data (requiring high precision and granularity for patient safety) with casual fitness tracking data (where lower precision and granularity are sufficient) is appropriate.
- **(Partial coverage) MS-SYS-NT-34: Model how information in a network is broken down into packets, transmitted between devices, and reassembled.** Students should be able to model how data is split into packets, encoded into binary, transmitted independently across a network, and reassembled at the destination. Students should also identify common issues such as packet loss, explain possible causes (e.g., congestion, interference, faulty hardware), and describe basic strategies to reduce or prevent packet loss.
- **(Partial coverage) MS-SOC-HI-38: Compare the roles of individuals, communities, organizations, and governments in shaping computing technologies across major eras in computing history.** Students should identify and describe examples of historical and contemporary individuals, communities, organizations, and governments that have influenced the development of computing technologies. Students explain the motivations of these individuals and groups in advancing computing. Students also recognize how these different actors have interacted with one another. Students compare the different roles these groups have played (e.g., designing, funding, regulating, using technologies) and recognize that these actors sometimes work together or influence one another.
:::
