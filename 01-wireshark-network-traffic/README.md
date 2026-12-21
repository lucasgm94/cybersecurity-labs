# 🔍 Network Traffic Analysis: HTTP vs. HTTPS (Wireshark)

This laboratory focuses on packet inspection and network protocol analysis using **Wireshark**. The objective is to compare unencrypted traffic against encrypted sessions and demonstrate the practical security implications of enforcing HTTPS in modern web deployments.

---

## 🛠️ Analysis Tools & Environment

* **Packet Analyzer:** Wireshark
* **Protocols Inspected:** HTTP, TLS (v1.2 / v1.3), TCP, IPv4/IPv6
* **Wireshark Display Filters Used:** `http`, `tls`, `tls.handshake`, `tcp.port == 443`
* **Environment:** Live Wi-Fi traffic capture

---

## 📊 Laboratory Phases

### Phase 1: Cleartext Data Inspection (HTTP)

Using the `http` display filter during a live capture, I intercepted unencrypted web traffic directed to `neverssl.com`:

* **Protocol Vulnerability:** HTTP transmits requests and responses in cleartext over port 80.
* **Deep Packet Inspection:** Packet `#1385` revealed a full `GET / HTTP/1.1` request.
* **Exposed Information:** `Host`, `User-Agent`, `Accept` headers, and the full Request URI (`http://neverssl.com/`) are completely readable in both the packet details and the ASCII/Hex panes by any passive observer or Man-in-the-Middle (MitM) attacker.

![HTTP Cleartext Capture](screenshots/01-http-cleartext-capture.png)

---

### Phase 2: Encrypted Traffic Verification (HTTPS / TLS)

After accessing a site deployed on **AWS Amplify** (which enforces HTTPS), I repeated the packet capture:

1. **Zero Cleartext HTTP Traffic:** Applying the `http` filter returned **0 displayed packets** out of 1,092 captured, confirming that no unencrypted HTTP application traffic was transmitted.

   ![HTTPS Filter Zero Results](screenshots/02-https-http-filter-zero-results.png)

2. **Encrypted Payload Analysis:** Inspecting `TLSv1.2` `Application Data` packets (e.g., packet `#12459`) showed unreadable **ciphertext** in the ASCII/Hex panel, protecting the confidentiality and integrity of the payload in transit.

   ![TLS Encrypted Payload](screenshots/03-https-tls-encrypted-payload.png)

---

## 🛡️ Cybersecurity Insights

| Feature | HTTP (Insecure) | HTTPS / TLS (Secure) |
| :--- | :--- | :--- |
| **Confidentiality** | ❌ None. Headers and payload are transmitted in cleartext. | ✅ High. Application data is encrypted (*ciphertext*). |
| **Integrity** | ❌ Vulnerable to tampering and packet injection. | ✅ Protected via cryptographic integrity checks (MAC / AEAD algorithms such as AES-GCM or ChaCha20-Poly1305). |
| **Authentication** | ❌ No server identity validation. | ✅ Verified via X.509 SSL/TLS certificates and digital signatures. |
| **Metadata Visibility** | Everything is visible. | Payload is hidden, though IPs, ports, packet sizes/timing, and typically the **SNI** (*Server Name Indication*) remain visible without ECH (*Encrypted Client Hello*). |

---

## 🎓 Key Takeaways

* **Defense in Depth:** Reinforces why modern cloud deployments (such as my AWS Amplify project) must strictly enforce HTTPS/TLS to prevent eavesdropping and MitM attacks.
* **Layered Network Forensics:** Gained hands-on experience inspecting traffic across the OSI Model — **Layer 3 (Network / IPv4-IPv6)**, **Layer 4 (Transport / TCP)**, and **Layer 7 (Application / HTTP & TLS)**.

---

**Author:** Lucas Martinez