# 🚩 CTF (Capture The Flag) Challenge — Walkthrough & Solution

This repository folder contains the step-by-step resolution, evidence screenshots, and documentation for an academic CTF challenge developed during my **Diploma in Cybersecurity at UNTREF**. 

The challenge covers multi-stage problem-solving involving encoding analysis, file extraction, steganography, hash identification, and offline dictionary cracking.

> **Note:** All documentation, configuration files, runbooks, and reports within this folder and its subdirectories are written in **Spanish**.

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

* **`Resolucion_CTF.docx`**: Detailed official report and written walkthrough of the four levels.
* **`Level1.png` to `Level4-2.png`**: Step-by-step evidence screenshots capturing tool configurations, terminal executions, and successful extractions across Windows and Kali Linux environments.

---

## 🎯 Key Skills & Tools Applied
* **Data Decoding:** CyberChef (Base64).
* **Forensics & Steganography:** Kali Linux, `steghide`, hidden file extraction.
* **Cryptographic Analysis:** Hash identification, structure analysis, and dictionary cracking (`md5decrypt`).
* **Analytical Troubleshooting:** Multi-stage dependency resolution (using outputs from one level as keys/inputs for the next).

---

## ⚖️ Credits & Disclaimer

* **Lab Guidelines & Statements:** All lab guidelines, instructions, and base scenarios belong entirely to their respective creators, instructors, and the **Universidad Nacional de Tres de Febrero (UNTREF)**.
* **Scope of Content:** I share strictly **my own personal solutions, technical execution steps, configuration outputs, and documentation** developed to complete course requirements and strengthen practical skills in defensive and offensive security operations.