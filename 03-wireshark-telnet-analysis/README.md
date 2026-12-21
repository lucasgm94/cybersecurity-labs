# 🛡️ Network Traffic Analysis: Credential Harvesting via Telnet

A practical laboratory demonstrating the security risks of unencrypted remote administration protocols using **Wireshark**, **Kali Linux**, and **Metasploitable 2**.

---

## 📝 Project Overview

The goal of this project is to demonstrate how sensitive information, such as authentication exchanges, commands, and server output, can be observed in cleartext on a network when using legacy protocols like **Telnet** (TCP port 23). This lab was conducted in a controlled, isolated virtual environment to simulate a real-world sniffing or Man-in-the-Middle (MitM) scenario.

---

## 🛠️ Tools & Environment

* **Hypervisor:** Oracle VirtualBox
* **Attacker / Sniffer Machine:** Kali Linux (`10.0.0.10`)
* **Victim Machine:** Metasploitable 2 (`10.0.0.5`)
* **Analysis Tool:** Wireshark
* **Network Config:** Isolated Internal Network (`intnet`)

---

## 🚀 Step-by-Step Execution

### 1. Network Setup & Connectivity Verification

Both virtual machines were configured on an isolated internal network (`10.0.0.0/24`) with static IPs (`10.0.0.5` on Metasploitable 2 and `10.0.0.10` on Kali Linux). Connectivity was verified using ICMP (`ping 10.0.0.5`), confirming **0% packet loss**.

![Metasploitable IP Config](screenshots/01-metasploitable-network-config.png)
![Kali IP Config and Ping](screenshots/02-kali-network-config-and-ping.png)
![Ping Verified](screenshots/03-ping-connectivity-verified.png)

### 2. Traffic Capture & Filtering

Wireshark was launched on Kali Linux, listening on the `eth0` interface and filtered with `tcp.port == 23` to isolate Telnet traffic (`SYN` / `SYN, ACK` / `ACK` handshake, Telnet option negotiation, and payload packets). While capturing, a Telnet session was initiated to the target machine:

```bash
telnet 10.0.0.5
```

<!-- Add the capture screenshots here: ![Description](screenshots/file-name.png) -->

### 3. Authentication, Command Execution & Session Teardown

After authenticating with `msfadmin` / `msfadmin`, basic commands (`ls`, `whoami`) were executed before closing the session with `exit` (`FIN, ACK` teardown visible in Wireshark).

<!-- Add the session screenshots here: ![Description](screenshots/file-name.png) -->

---

## 📊 Results & Vulnerability Analysis

> ⚠️ **Critical Security Flaw: Cleartext Transmission**
>
> Unlike modern encrypted protocols such as SSH, Telnet transmits session data in plaintext over TCP port 23. Reconstructing the stream with Wireshark's **Follow TCP Stream** feature (`tcp.stream eq 1`) displays the ASCII exchange directly, showing why unencrypted sessions expose sensitive data and administrative activity to passive sniffers.

---

## 💡 Key Takeaways & Mitigation

* **The Risk:** Telnet provides no encryption or cryptographic integrity protection, leaving authentication traffic and remote commands exposed to packet sniffing and MitM attacks.
* **The Solution:** Disable Telnet (TCP port 23) and enforce SSH (TCP port 22) for remote administration to encrypt traffic end-to-end and support stronger authentication mechanisms (such as SSH keys).
* **Skills Demonstrated:** VirtualBox isolated lab networking, TCP/IP connectivity testing, Wireshark display filtering (`tcp.port == 23`), TCP stream reconstruction, and network security fundamentals.

---

**Author:** Lucas Martinez