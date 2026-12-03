# 🚩 CTF (Capture The Flag) Challenge — Walkthrough & Solution

This repository folder contains the step-by-step resolution, report documentation, and evidence screenshots for an academic CTF challenge developed during my **Diploma in Cybersecurity at UNTREF**. 

The challenge covers multi-stage problem-solving involving encoding analysis, file extraction, steganography, hash identification, and offline dictionary cracking.

> **Note:** All content, documentation, reports, and files within this folder and its subdirectories are written in **Spanish**.

---

## 🛠️ Challenge Overview & Methodology

The CTF challenge was structured into four progressive levels, moving from basic data encoding to advanced forensic and cryptographic recovery:

* **Level 1 — Decoding & Data Transformation:**
  * **Objective:** Decode an obfuscated text string.
  * **Tool/Method:** Used **CyberChef** in the browser, applying successive *From Base64* recipes to decode the payload.
  * **Result:** Extracted the passphrase `candadoazul`.

* **Level 2 — Archive Handling & Hint Discovery:**
  * **Objective:** Unlock a protected archive using the output from Level 1.
  * **Tool/Method:** Used `candadoazul` as the password to extract `nivel2.zip`, which contained an instructional text file (`Pista_Level3.txt`) and a carrier image (`vacaciones.jpg`).

* **Level 3 — Steganography & Linux Forensics:**
  * **Objective:** Extract hidden data from an image file using a passphrase.
  * **Tool/Method:** Transferred `vacaciones.jpg` to a **Kali Linux** virtual machine and executed `steghide extract -sf vacaciones.jpg` via terminal, supplying `candadoazul` as the passphrase based on the previous hint.
  * **Result:** Uncovered a hidden text file (`h4sh.txt`) containing an encrypted hash.

* **Level 4 — Hash Analysis & Cryptographic Cracking:**
  * **Objective:** Identify hash characteristics and recover the plaintext flag.
  * **Tool/Method:** Analyzed the extracted hash length and type (128-bit MD5) using **CyberChef**'s *Analyse hash* feature, followed by online dictionary-based hash cracking via `md5decrypt.net`.
  * **Result:** Recovered the final plaintext flag: `integridad`.

---

## 📂 Folder Structure

* **`ctf-report.docx`**: Detailed official report and written walkthrough of the four levels.
* **`screenshots/`**: Directory containing step-by-step evidence screenshots capturing tool configurations, terminal executions, and successful extractions across Windows and Kali Linux environments.

---

## 🎯 Key Skills & Tools Applied
* **Data Decoding:** CyberChef (Base64).
* **Forensics & Steganography:** Kali Linux, `steghide`, hidden file extraction.
* **Cryptographic Analysis:** Hash identification, structure analysis, and dictionary cracking (`md5decrypt`).
* **Analytical Troubleshooting:** Multi-stage dependency resolution (using outputs from one level as keys/inputs for the next).