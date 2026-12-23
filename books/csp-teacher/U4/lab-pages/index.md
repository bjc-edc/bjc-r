# Teaching Guide for Unit 4: How the Internet Works

## Purpose

**Technical Focus:** Network Protocols, Cybersecurity, Bits

The three technical labs in this unit are relatively independent of each other, not telling a sequential story as in the programming-specific units. What these labs have in common is that they meet requirements of the AP CSP Framework outside of their programming Big Idea. Lab 1 is mainly about their Computer Systems and Networks, Lab 2 about Impact of Computing, Lab 4 about Data. (Some parts of these Big Ideas are elsewhere in the curriculum, and some parts of other Big Ideas appear here.) Within each lab, though, we have tried to tell a coherent, sequential story; this has sometimes required including material not directly addressing the Framework.

Lab 1 tells the story of the Internet. Students who are younger than the Internet may have trouble understanding just how big it is, and how hard it was to design a structure that works at that scale. Its predecessor, the Arpanet, had a hundred-odd computers; at that scale, for example, [one person](https://en.wikipedia.org/wiki/Jon_Postel) did essentially all the work that is now the purview of ICANN, a large and politically-charged bureaucracy. *Redundancy* is one of the key ideas, and it's one that can be important in writing software even on much smaller scales. *Levels of abstraction,* unsurprisingly, are also crucial, especially in the four-layer hierarchy of protocols; we emphasize how TCP (transport layer) and IP (Internet layer) are central to this architecture. We also touch briefly on the international politics of the Internet.

Lab 2 is about security, and in particular about cryptography. By far the most important idea here is *public key cryptography;* without this invention, there could be no Internet commerce. Try to get students to understand that this isn't just a more complicated encryption algorithm. For example, the Enigma cipher machine used by the Germans in World War II and famously cracked by Alan Turing's team of mathematicians was enormously complicated, but it was *not* a public key system, and wouldn't last a day under the conditions of the Internet, where interception of messages is all too common. It's not that the Enigma has gotten easier to crack; it's that in *any* symmetric-key encryption, the key itself is subject to interception.

*<u>Please</u>* do not overemphasize the last page of this lab, on which the College Board preaches to students (through us) about password hygiene. The only really important idea on that page is in its first sentence: "It should not be the responsibility of the individual to ensure their safety online just as it's not their responsibility to do a safety inspection of every subway car before boarding." This is the Beauty and Joy of Computing, not the Fear and Trembling of Computing.

:::{endnote}
Public-key encryption was invented by Whitfield Diffie and Martin Hellman. (It turned out later that it was earlier invented, but kept secret, at the NSA.) Diffie and Hellman published their idea, for the benefit of the public. The details of their algorithm weren't complete, though, and soon Ron Rivest, Adi Shamir, and Leonard Adleman invented, and patented, the RSA algorithm. (Don't misunderstand; this was not a trivial piece of work, but a serious mathematical achievement.) They founded a company, RSA Security, to license this patent, and got rich. (It later turned out that they, too, had been anticipated by a secret intelligence agency, this time in Britain. Had that been publicly known, RSA could not have been patented.) This is a cautionary tale about the alleged relationship between patents and creativity.
:::

Lab 4 is about bits, bitstreams, and numeric representation. Probably the most important idea to emphasize is that all the representations described are arbitrary, not mathematically necessary. In the history of computing, for example, there have been at least three representations for negative integers, and countless representations for non-integer values. Even positive integers were once represented as "binary coded decimal," with four bits per decimal digit. Next most important: With *n* bits, you can represent 2<sup><span class="small">*n*</span></sup> values.

:::{endnote}
The CS Principles Framework before 2020-21 had a focus on computer hardware that has been dramatically cut back in the new Framework. In earlier versions of BJC, what's now U4L4 was in U6, about computer hardware and systems. This lab is what's left of the CSP hardware requirement, and U6 is now all optional material.
:::

**Social Implications Focus:** Community and Online interactions

The early promise of the Internet was that it was going to enhance human community. And in many ways it has! One important example is that it's been very important to deaf people, who have trouble communicating with hearing people around them, but who are indistinguishable from everyone else on the net. Another example is that people with obscure interests may not have anyone nearby who shares their interest, but can find like-minded people from around the world on the net. On the other hand, we've seen in recent years how poisonous those like-minded Internet communities can become, such as the misogyny in gamer groups. It's important not to lose sight of either the good or the bad. And, as always, the best question to pose is "How could we design a better Internet?"

A topic we barely touch on, in considering censorship, is how the Internet both is and is not democratizing. For a while, it seemed as if the "Arab Spring" settled that question, but in fact most of the revolutions in Arab countries have not remained democratic for long. The net gives everyone a soap box, but the voices that aren't drowned out by noise are those of the rich and/or famous. Cell phone penetration has brought Internet access to poor people around the world, which is great, but too often the net they access is censored. This topic could be an entire course!

:::{todo}
That last paragraph is out of date given the whole 5G/coronavirus thing. --MF, 6/6/20
:::

:::{todo}
BH, do we need this commented out content? --MF, 6/6/20
:::

:::{todo}
I'm not convinced that splitting up the reading is really a good strategy. It may keep students interested, but they won't learn the parts they don't read and discuss.
:::

## Big Ideas: CRD, DAT, CSN, IOC; and Computational Thinking Practices and Skills: 1.A, 1.C, 1.D, 2.B, 3.C, 5.A, 5.C, 5.E, 6.B

In this unit, students learn how networks such as the Internet work and about the benefits and vulnerabilities of fault-tolerant systems (Skills: **1.D**, **5.A**; Big Ideas: **CSN**). They learn about cybersecurity practices both at the large scale, such as public key encryption, and the individual level, including practices and software that students can use to keep their data safe (Skills: **5.E**, **6.B**; Big Idea: **IOC**). As they compare compression algorithms and learn to convert integers to and from binary representation, students also learn about digital data representation and compression (Skills: **1.D**, **2.B**, **3.C**; Big Idea: **DAT**). And in their study of social implications, students consider the impact of the Internet on human communication, including positive impacts, such as enhanced collaboration, and negative effects, such as the digital divide (Skills: **1.A**, **1.C**, **5.C**; Big ideas: **CRD**, **IOC**), and they consider the positive and negatives impacts of computing technology on the workplace (Skill: **5.C**; Big Idea: **IOC**).

## Enduring Understandings: CRD-1, CRD-2, DAT-1, CSN-1, IOC-1, IOC-2

Lab 1: Computer Networks covers how data are transferred across computer networks (**CSN-1**). In Lab 2: Cybersecurity, students extend their exploration of the risks of computing innovations that began in Unit 1 (**IOC-2**). In Lab 3: Community and Online Interactions, students extend their study of the impact of computing on collaboration to include the impacts of collaboration on problem solving and society and the benefits of computing innovations (**CRD-1**, **CRD-2**, **IOC-1**). Lab 4: Data Representation and Compression, continues the story of data, addressing how data are stored, interpreted, and displayed by computers (**DAT-1**).

## BJC Videos from UC Berkeley

There are a number of BJC videos from the edX version of the curriculum that are relevant to Unit 4. These are available on the [Teacher Resources](../../resources/tg-resources.md#community) page.

## Teacher Guides for Student Labs

:::{todo}
**Mary** needs to go through all these TG pages and make them match our current style and also we need to decide what to do about Teacher's Choice. --MF, 6/15/17 --MF, 11/17/19
:::

- [Lab 1: Computer Networks](1-reliable-communication.md)

  - 2–4 days (80–160 minutes)

- [Lab 2: Cybersecurity](2-cybersecurity.md)

  - 4–7 days (145–290 minutes) for required pages

:::{comment}
Labs 4 and 5 may need edits as they came from other units.
:::

- [Lab 3: Community and Online Interactions](3-community.md)

  - 5–9 days (185–370 minutes) for required pages

- [Lab 4: Data Representation and Compression](4-data-representation.md)

  - 4–7 days (150–300 minutes)

## AP Classroom

After Unit 4, the following AP CSP topics have been covered completely. You may choose to use the [AP Classroom](https://myap.collegeboard.org/login) formative assessment practice questions for the following topics:

- **1.1 Collaboration** (covered in [Unit 1 Lab 2: Gossip](../../U1/lab-pages/2-gossip.md) and [Unit 4 Lab 3: Community and Online Interactions](3-community.md))
- **1.2 Program Function and Purpose** (covered in [Unit 1 Lab 2: Gossip](../../U1/lab-pages/2-gossip.md); [Unit 3 Lab 2: Contact List](../../U3/lab-pages/2-contact-list.md); the [Practice AP Create Task](../../resources/AP-performance-tasks.md); and [Unit 4 Lab 3: Community and Online Interactions](3-community.md))
- **2.1 Binary Numbers** (covered in [Unit 1 Lab 2: Gossip](../../U1/lab-pages/2-gossip.md); [Unit 2 Lab 2: Making Lists](../../U2/lab-pages/2-data-art.md); and [Unit 4 Lab 4: Data Representation and Compression](4-data-representation.md))
- **2.2 Data Compression** (covered in [Unit 4 Lab 4: Data Representation and Compression](4-data-representation.md))
- **3.1 Variables and Assignments** (covered in [Unit 2 Lab 1: Making Games](../../U2/lab-pages/1-variables-games.md); [Unit 3 Lab 1: Dealing with Complexity](../../U3/lab-pages/1-layers-abstraction.md); and [Unit 4 Lab 4: Data Representation and Compression](4-data-representation.md))
- **4.1 The Internet** (covered in [Unit 4 Lab 1: Computer Networks](1-reliable-communication.md))
- **4.2 Fault Tolerance** (covered in [Unit 4 Lab 1: Computer Networks](1-reliable-communication.md))
- **5.1 Beneficial and Harmful Effects** (covered in [Unit 3 Lab 4: Robots and Artificial Intelligence](../../U3/lab-pages/4-robots-ai.md); [Unit 4 Lab 1: Computer Networks](1-reliable-communication.md); [Unit 4 Lab 3: Community and Online Interactions](3-community.md); and [Unit 3 Lab 5: Computers and Work](../../U3/lab-pages/5-work.md))
- **5.2 Digital Divide** (covered in [Unit 4 Lab 3: Community and Online Interactions](3-community.md))
- **5.4 Crowdsourcing** (covered in [Unit 4 Lab 3: Community and Online Interactions](3-community.md))
- **5.5 Legal and Ethical Concerns** (covered in [Unit 1 Lab 4: Protecting Your Privacy](../../U1/lab-pages/4-privacy.md); [Unit 2 Lab 5: Copyrights](../../U2/lab-pages/5-copyrights.md); [Unit 3 Lab 4: Robots and Artificial Intelligence](../../U3/lab-pages/4-robots-ai.md); and [Unit 4 Lab 3: Community and Online Interactions](3-community.md))
- **5.6 Safe Computing** (covered in [Unit 1 Lab 4: Protecting Your Privacy](../../U1/lab-pages/4-privacy.md) and [Unit 4 Lab 2: Cybersecurity](2-cybersecurity.md))

## Assessments and Solutions

The [Unit 4 Assessments and Solutions](https://teachers.bjc.berkeley.edu/pages/csp-unit-4-solutions) are available only to teachers. For access, please [sign up here](http://teachers.bjc.berkeley.edu/).

## Optional Teaching Resources

:::{sidenote}
:size: big

Please note: These documents will automatically open as *copies* in Google Drive.
:::

- [Snap! Project URL Submission Form](https://docs.google.com/document/d/18ahaTqGqUvfXGNQWfcdM_PxIPzTPmXMQPoBr0G4QwBU/copy)

- [Vocabulary Activities: Lab 1](https://docs.google.com/document/d/1Nti_hLNgltdHvUSgpteUZouQtVBJtGPXz-fJP9CqNFY/copy)

- [Vocabulary Activities: Lab 2](https://docs.google.com/document/d/1uOOVLbaJKtbeiyvc2D6oSiwzSiBuE3jQi-D0kayEhLw/copy)

- [Vocabulary Activities: Labs 3-4](https://docs.google.com/document/d/17Zo3rvecTe8QfOgv_xDLQ0TKmH2Ty5Pa713KdwueKpU/copy)

- [Additional Vocabulary Activities: Labs 1-4](https://docs.google.com/document/d/1WnskBF-IV-C7HNNcEVjc2ecOGNSCju7AQZHez9lYXAg/copy)

- [Formative Assessment Questions](https://docs.google.com/document/d/1Tnt3Kr1pBA_ZRYQRixR5HNW72yf4McAqBkhNr2E_Qlc/copy)

- [AP CSP Preparation Prompts](https://docs.google.com/document/d/1RmCs9rQMU_1WPIZI-ldwL-bghCUAd1XnoE-LPj0IoF8/copy)

- [Supplemental Journal Pages](https://docs.google.com/document/d/1GTvD7HL-jUGbPrzvIXp8t-ddcf4ta8Y62ojJ6Be-6w4/copy)
