# Unit 4: How the Internet Works

## Lab 1: Computer Networks

{anchor}`vocab-1`

::::{vocab}
[**Lab 1, Page 1**](1-reliable-communication/1-what-is-internet.md#vocab-1): **Internet**, **Computer Network**, **Computing System**, **Computing Device**, and **World Wide Web**

- The **Internet** is a *computer network* that uses open protocols to standardize communication. A *computing device* connected to an Internet-connected device is required to access the Internet.

  - :::{comment}
    CSN-1.A.1, CSN-1.A.2, CSN-1.A.3, CSN-1.A.4, CSN-1.B.1, CSN-1.B.2, CSN-1.D.1, CSN-1.D.3
    :::

    A **computer *network*** is an interconnected *computing system* that is capable of sending or receiving data.

  - A **computing *system*** is a group of *computing devices* and programs working together for a common purpose.

  - A **computing *device*** is a physical object that can run a program, such as computers, tablets, cell phones, and smart sensors.

- The **World Wide Web** is a system of linked pages, programs, and files that uses the Internet.
::::

{anchor}`vocab-2`

:::{vocab}
[**Lab 1, Page 1**](1-reliable-communication/1-what-is-internet.md#vocab-2): **Router** and **ISP**

- A **router** is a computer that passes information from one network to another.

  Your computer probably uses a router that is somewhere in your home to connect to your *ISP*.

- **ISPs** (Internet Service Providers) are the companies who sell Internet access to homes and institutions.

  The computers connected to the Internet and the connections among them don't belong to any one organization. Different ISPs provide the Internet to different communities. And typically within a large organization (such as a university), the Internet connections are provided by the organization itself.
:::

{anchor}`vocab-3`

::::{vocab}
[**Lab 1, Page 1**](1-reliable-communication/1-what-is-internet.md#vocab-3): **Bandwidth** and **The Cloud**

- :::{comment}
  CSN-1.A.7, CSN-1.A.8
  :::

  **Bandwidth** is the maximum amount of data that can be sent in a fixed amount of time (for digital data, it is measured in bits per second). Higher bandwidth is better because the data will travel more quickly.

- Storing data in **the cloud** means storing it *somewhere* on the Internet, but you don't know where. The cloud service provider (Google, Dropbox, Amazon, Snap!, etc.) manages the actual storage location.
::::

{anchor}`vocab-4`

:::{vocab}
[**Lab 1, Page 2**](1-reliable-communication/2-network-redundancy.md#vocab-1): **Path**, **Routing**, **Scalability**, **Redundancy**, and **Fault tolerance**

{ap-standard}`CSN-1.A.5, CSN-1.A.6, CSN-1.B.6, CSN-1.E.2, CSN-1.E.5`

- A **path** is a sequence of directly connected computing devices that connect a sender to a receiver.
- **Routing** is the process of finding a path from sender to receiver.
- **Scalability** is the ability of the Internet to keep working as it grows.
- **Redundancy** is the inclusion of back-up elements in case one part fails.
- **Fault tolerance** is the ability of a system to work around problems.
:::

{anchor}`vocab-5`

:::{vocab}
[**Lab 1, Page 3**](1-reliable-communication/3-open-protocols.md#vocab-1): **Protocol**, **IP Address**, **Packet**, and **Packet Switching**

{ap-standard}`CSN-1.B.3, CSN-1.C.1`

- A **protocol** is set of rules that specify the behavior of a system.
- An **IP address** is a unique number assigned to each device on a computer network.
- A **packet** is a small chunk of any kind of data (text, numbers, lists, etc.) and metadata (information about the data) that is passed through the Internet as a data stream.
- **Packet switching** means that the Internet sends short bursts of information, not long continuous strings.
:::

{anchor}`vocab-6`

:::{vocab}
[**Lab 1, Page 3**](1-reliable-communication/3-open-protocols.md#vocab-2): **TCP/IP**

**TCP/IP** is a pair of protocols that provide two levels of abstraction:

- **IP** (Internet Protocol) lets your computer pretend it has a *direct* connection to another computer. The routers at every connection point on the Internet run IP, which transmits packets from one IP address to another.
- **TCP** (Transmission Control Protocol) lets your computer pretend it has a *reliable* connection to the other computer. The computers (including servers) at the two endpoints of a communication run TCP, which guarantees that packets arrive successfully.
:::

## Lab 2: Cybersecurity

{anchor}`vocab-7`

:::{vocab}
[**Lab 2, Page 1**](2-cybersecurity/1-cryptography.md#vocab-1): **Encryption** and **Decryption**

{ap-standard}`IOC-2.B.5`

- **Encryption** is the process of encoding data to prevent unauthorized access.
- **Decryption** is the process of decoding the data.
:::

{anchor}`vocab-8`

:::{vocab}
[**Lab 2, Page 1**](2-cybersecurity/1-cryptography.md#vocab-2): **Symmetric Encryption**

{ap-standard}`IOC-2.B.5`

Substitution ciphers are examples of **symmetric encryption** because they use the *same key* for both encryption and decryption.
:::

{anchor}`vocab-9`

:::{vocab}
[**Lab 2, Page 3**](2-cybersecurity/3-asymmetric_cryptography.md#vocab-1): **Public Key Encryption**

{ap-standard}`IOC-2.B.5`

**Public key encryption** uses a pair of keys: a public key for encryption and a private key for decryption. The sender uses the public key to encrypt the message, and receiver uses their private key to decrypt it.
:::

{anchor}`vocab-10`

:::{vocab}
[**Lab 2, Page 3**](2-cybersecurity/3-asymmetric_cryptography.md#vocab-2): **SSL/TLS**

**SSL/TLS** (secure sockets layer/transport layer security) is the standard used for cryptographically secured information transfer on the Internet.
:::

{anchor}`vocab-11`

:::{vocab}
[**Lab 2, Page 3**](2-cybersecurity/3-asymmetric_cryptography.md#vocab-3): **Certificate Authorities**

{ap-standard}`IOC-2.B.6`

**Certificate authorities** are organizations that issue digital certificates to verify who owns the encryption keys used for secured communications.

Instead of trusting that the website is who they say they are, you now have to trust that the Certificate Authority is reliable.
:::

{anchor}`vocab-12`

:::{vocab}
[**Lab 2, Page 5**](2-cybersecurity/5-security-risks.md#vocab-1): **Malware**, **Keylogging Software**, **Computer Virus**, **Antivirus** or **Anti-Malware Software**, **Firewall**, and **Phishing**

{ap-standard}`malware: IOC-2.B.9, keylogging: IOC-2.C.2, virus: IOC-2.B.8, antivirus or anti-malware software: IOC-2.B.7, phishing: IOC-2.C.1`

- **Malware** is software that was designed to harm or take partial control over your computer.
- **Keylogging software** is a kind of malware that records every key pressed by a user.
- A **computer virus** is a type of malware that spreads and infects other computers. Viruses can attach themselves to legitimate programs.
- **Antivirus or anti-malware software** is software designed to scan your files and Internet transmissions looking for malware.
- A **firewall** is a security system that controls the kinds of connections that can be made between a computer or network and the outside world.
- **Phishing** is a common security attack in which the victim is tricked into giving up personal information or downloading malware.
:::

{anchor}`vocab-13`

:::{vocab}
[**Lab 2, Page 5**](2-cybersecurity/5-security-risks.md#vocab-2): **DDoS (Distributed Denial of Service) attack**

A **DDoS (Distributed Denial of Service) attack** uses a virus to flood a server with many requests from many computers at once so that users of that server are denied service.
:::

{anchor}`vocab-14`

:::{vocab}
[**Lab 2, Page 5**](2-cybersecurity/5-security-risks.md#vocab-3): **Rogue Access Point**

A **rogue access point** is a wireless access point that gives access to a secure network without the authorization of the network administrator.
:::

## Lab 3: Community and Online Interactions

{anchor}`vocab-15`

:::{vocab}
[**Lab 3, Page 5**](3-community/5-computing-world.md#vocab-1): **Digital Divide**

{ap-standard}`IOC-1.C.1, IOC-1.C.2, IOC-1.C.3`

The **digital divide** refers to unequal access to computers and the Internet based on poverty, racism, sexism, isolation in the countryside, age, and other factors. The digital divide affects both individuals within a country and countries themselves.
:::

{anchor}`vocab-16`

:::{vocab}
[**Lab 3, Page 6**](3-community/6-benefits.md#vocab-1): **Citizen Science** and **Crowdsourcing**

- {ap-standard}`IOC-1.E.3, IOC-1.E.4 (vocab box)`

  **Citizen science** is scientific research conducted in whole or part by distributed individuals, many of whom may not be scientists, who contribute relevant data to research using their own computing devices.

- **Crowdsourcing** is the general term for using the Internet to get a lot of people to help solve a problem. (Citizen science is a type of crowdsourcing.)
:::

{anchor}`vocab-17`

:::{vocab}
[**Lab 3, Page 6**](3-community/6-benefits.md#vocab-2): **Computing Innovation**

{ap-standard}`CRD-1.A.1, CRD-1.A.2`

- A **computing innovation** can be physical (such as a self-driving car), non-physical software (such as picture editing software), or conceptual (such as the idea of e-commerce), but regardless of the form, they must include a program as an integral part of their function.
:::

## Lab 4: Data Representation and Compression

{anchor}`vocab-18`

:::{vocab}
[**Lab 4, Page 1**](4-representation-compression/1-bits.md#vocab-1): **Bit**

{ap-standard}`DAT-1.A.3`

A **bit** is a single unit of data that can only have one of two values. We usually represent the two values as 0 (off) and 1 (on).
:::

{anchor}`vocab-19`

:::{vocab}
[**Lab 4, Page 1**](4-representation-compression/1-bits.md#vocab-2): **Byte** and **Word**

{ap-standard}`DAT-1.A.4`

A **byte** is eight bits.

A **word** is a sequence of however many bits the CPU processes at a time. As of 2017, words are 32 or 64 bits.
:::

{anchor}`vocab-20`

:::{vocab}
[**Lab 4, Page 2**](4-representation-compression/2-sequences.md#vocab-1): **Binary Sequence**

A **binary sequence** (also called a *bitstream*) is a string of ones and zeros.
:::

{anchor}`vocab-21`

:::{vocab}
[**Lab 4, Page 2**](4-representation-compression/2-sequences.md#vocab-2): **Analog**, **Sampling**, and **Sampling Rate**

**Analog** data have values that change smoothly, unlike digital data which change in discrete intervals.

**Sampling** means measuring values, called **samples**, of an analog signal at regular intervals.

The **sampling rate** is the number of samples measured per second.
:::

{anchor}`vocab-22`

:::{vocab}
[**Lab 4, Page 3**](4-representation-compression/3-representing-numbers.md#vocab-1): **Width** and **Word**

**width**: the number of bits that a CPU processes at a time

**word**: a binary sequence of that many bits
:::

{anchor}`vocab-23`

:::{vocab}
[**Lab 4, Page 4**](4-representation-compression/4-floating-point.md#vocab-1): **Floating Point**

Scientific notation (such as 2,350,000 = 2.35 × 10{sup}`6`) uses powers of ten to represent very large or very small values. **Floating point** is the same idea but with powers of two.
:::

:::{vocab}
[**Lab 4, Page 5**](4-representation-compression/5-binary.md#vocab-1): **Bit**

{ap-standard}`DAT-1.A.3`

The word "bit" is an abbreviation for ***bi**nary digi**t**.*
:::

{anchor}`vocab-25`

:::{vocab}
[**Lab 4, Page 6**](4-representation-compression/6-compression.md#vocab-1): **Lossless Compression**

**Lossless data&nbsp;compression** algorithms (such as PNG) are reversible (there is no loss in quality); you can reconstruct the original data.
:::

{anchor}`vocab-26`

:::{vocab}
[**Lab 4, Page 6**](4-representation-compression/6-compression.md#vocab-2): **Lossy Compression**

**Lossy data&nbsp;compression** algorithms are *not* fully reversible; you can reconstruct only an *approximation* of the original data.
:::
