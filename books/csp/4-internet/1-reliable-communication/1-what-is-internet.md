# What Is the Internet?

:::{todo}
Consider adding BTB content back:\
Several pages in this lab suggest a brief reading from the [*Blown to Bits* appendix](../../../../docs/blown-to-bits/blown-to-bits.pdf) in the "If There Is Time" sections:

- Page 1: Addresses in a Network of Networks: IP. [*Blown to Bits* pages 301-306](../../../../docs/blown-to-bits/blown-to-bits.pdf).
- Page 2: Reliable Transmission on Unreliable Networks: TCP. [*Blown to Bits* pages 306-309](../../../../docs/blown-to-bits/blown-to-bits.pdf).
- Page 3: A Hierarchy of Open Protocols. [*Blown to Bits* pages 309-312](../../../../docs/blown-to-bits/blown-to-bits.pdf)
- Page 4: Who's in Charge of the Internet? [*Blown to Bits* pages 312-316](../../../../docs/blown-to-bits/blown-to-bits.pdf). Ideally, this assignment will be read before the class period that covers that lab page.
:::

:::{learn}
**In this lab,** you will learn how the Internet works.

**On this page,** you will learn the basics of what the Internet is, what's most important about how it works, and what it means to store information in "the cloud."
:::

:::{comment}
CSN-1.B.1 (minus "open"), CSN-1.D.1, CSN-1.D.2, CSN-1.D.3
:::

{anchor}`vocab-1`

::::{vocab}
:size: big

\: **Internet**, **Computer Network**, **Computing System**, **Computing Device**, and **World Wide Web**

- The **Internet** is a *computer network* that uses open protocols to standardize communication. A *computing device* connected to an Internet-connected device is required to access the Internet.

  - :::{comment}
    CSN-1.A.1, CSN-1.A.2, CSN-1.A.3, CSN-1.A.4, CSN-1.B.1, CSN-1.B.2, CSN-1.D.1, CSN-1.D.3
    :::

    A **computer *network*** is an interconnected *computing system* that is capable of sending or receiving data.

  - A **computing *system*** is a group of *computing devices* and programs working together for a common purpose.

  - A **computing *device*** is a physical object that can run a program, such as computers, tablets, cell phones, and smart sensors.

- The **World Wide Web** is a system of linked pages, programs, and files that uses the Internet.
::::

People talk as if "the Internet" and "the World Wide Web" are the same thing, but they are not. The *Internet* is a network of independent but connected computing devices spread out all over the world. The *World Wide Web* is the collection of interlinked website documents that you can view with a web browser by typing an address like [https://snap.berkeley.edu/snap/snap.html](https://snap.berkeley.edu/snap/snap.html). Most web pages are written with HTML (HyperText Markup Language) and interpreted by your browser using HTTP (HyperText Transfer Protocol).

The Internet is more general than the World Wide Web. It also supports email, mobile apps, texting (SMS or Short Message Service), file transfers, and many other ways that computers communicate.

:::{for-you-to-do}
1. {ap-standard}`CSN-1.D (in #1)`

   ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner.png)![Write Out Your Thoughts](../../../../img/icons/write-out-thoughts.png)\
   What is the difference between the Internet and the World Wide Web?
:::

{ap-standard}`IOC-1.B.1`

The World Wide Web has grown far beyond its original purpose, which was rapid and easy exchange of information within the scientific community. The expansion of the Web to include things like online shopping and personal blogs was an *unintended consequence* of the technology.

{ap-standard}`CSN-1.B.1 ("open" part), CSN-1.E.1`

```{image} ../../../../img/4-internet/redundant-2.jpg
:alt: "graph of a network with a sender and a receiver at each end and multiple connections among multiple notes between them"
:class: imageRight
:height: 250px
```

## How Does the Internet Work?

The Internet is a massive network of computers that facilitate communication around the globe. It works because it's engineered to be fault-tolerant (capable of working even if some of the network breaks down) and uses protocols (a type of abstraction) for routing and transmitting data:

- The Internet is fault-tolerant because it is a **redundant network**. There are *multiple pathways* among its physical connections to create *redundancy*. Even if one pathway is unavailable, there is still another way to transmit a message from sender to receiver (as shown right). Software in the connection points knows how to re-route data if one connection fails.
- Data is transmitted via **open protocols**. Protocols *standardize* communication, so all data is sent by the same rules for sending and receiving the data. These protocols are *open* (available for use by anyone) to ensure that anyone can build systems that connect to the Internet.

The Internet isn't just a network of computers, though. It's a *network of networks*. The connection points between networks are called **routers**, networking devices that route traffic between subnetworks on the Internet. Making sense of the information happens at the destination computer.

:::{sidenote}
<span class="small">Image from [UC San Diego Jacobs School of Engineering](http://jacobsschool.ucsd.edu/news/news_releases/release.sfe?id=685).</span>
:::

{anchor}`vocab-2`

:::{vocab}
:size: big

\: **Router** and **ISP**

- A **router** is a computer that passes information from one network to another.

  Your computer probably uses a router that is somewhere in your home to connect to your *ISP*.

- **ISPs** (Internet Service Providers) are the companies who sell Internet access to homes and institutions.

  The computers connected to the Internet and the connections among them don't belong to any one organization. Different ISPs provide the Internet to different communities. And typically within a large organization (such as a university), the Internet connections are provided by the organization itself.
:::

[<img src="../../../../img/4-internet/network-of-networks.jpg" alt="Dandelion-like Graph of Internet from UC San Diego Jacobs School of Engineering," class="indent noshadow" height="512">](http://jacobsschool.ucsd.edu/news/news_releases/release.sfe?id=685)

:::{for-you-to-do}
2. ```{image} ../../../../img/icons/talk-with-your-partner.png
   :alt: "Talk with Your Partner"
   :class: imageRight
   ```

   Why does the graph of the Internet look like a tangle in the middle with fireworks on the outside?

3. Discuss how this shape is related to how people connect to the Internet (though an *ISP*, etc.). Write out a brief description and/or explain it to someone else.

4. {ap-standard}`CSN-1.A`

   ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner.png) ![Write Out Your Thoughts](../../../../img/icons/write-out-thoughts.png) Describe how computing devices are connected in a network.
:::

## What Is the Cloud?

{anchor}`vocab-3`

::::{vocab}
:size: big

\: **Bandwidth** and **The Cloud**

- :::{comment}
  CSN-1.A.7, CSN-1.A.8
  :::

  **Bandwidth** is the maximum amount of data that can be sent in a fixed amount of time (for digital data, it is measured in bits per second). Higher bandwidth is better because the data will travel more quickly.

- Storing data in **the cloud** means storing it *somewhere* on the Internet, but you don't know where. The cloud service provider (Google, Dropbox, Amazon, Snap!, etc.) manages the actual storage location.
::::

In the early days of the Internet, *bandwidth* was slow, so people couldn't send video (only text and small pictures). Back then, computers were huge and expensive, so people went to a computer center to do their computations. As the technology became smaller and more efficient, however, these centers became less important because people could do computations on personal computing devices.

More recently, though, certain kinds of computation (such as web searches and voice recognition) require more computational power, and these tasks are instead sent to huge "computer farms" where tens of thousands of computers work together on a problem. These computer farms, all together, are referred to as *the cloud*. You have been using the cloud throughout this course: all of your Snap! projects are stored in the cloud. You still use computer at your desk, but some of the programs actually run on the cloud.

:::{endnote}
When you save your Snap! projects to your account, they aren't stored on your local computer but on the cloud; that's why you have to log in to access them. Similarly, if you use Google Drive or Dropbox, all of those files are stored in the cloud. And if you use a web-based email service (such as Gmail or Yahoo), your emails are stored in the cloud too.
:::

:::::{for-you-to-do}
5. {anchor}`self-check-1`

   ::::{self-check}
   Which of the following is ***not*** an advantage of storing data using *cloud computing*?

   :::{choice} Prevents loss of data due malfunction of user’s personal computer.
   This is a main advantage of cloud computing.
   :::

   :::{choice} Easy to scale up from individual use to implementation by large companies.
   This is a main advantage of cloud computing.
   :::

   :::{choice} Has potential to be environmentally friendly due to many users efficiently sharing large systems and resources.
   This is a main potential advantage of cloud computing.
   :::

   :::{choice} Improved security and privacy over storing data on a personal computer.
   :correct:

   Correct. With cloud computing, you are trusting someone else with your data.
   :::
   ::::
:::::
