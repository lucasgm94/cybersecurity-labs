# 🛡️ DOM XSS Search Bar Lab — OWASP Juice Shop

## 📖 Overview

This repository documents a local, hands-on security laboratory demonstrating a **DOM-based Cross-Site Scripting (DOM XSS)** vulnerability in the search bar of **OWASP Juice Shop**. The objective is to understand how unsanitized input processed on the client side can alter the DOM to execute arbitrary JavaScript, observe why proxy traffic in Burp Suite appears "normal," and document practical remediation measures.

## ⚠️ Disclaimer & Scope

- **Educational Purpose Only:** All testing in this lab was performed exclusively against a locally hosted instance (`127.0.0.1:3000` / `localhost:3000`) inside a controlled virtual machine environment.
- **Authorization:** Do not execute XSS payloads or security testing techniques against systems or applications without explicit written authorization.

## 🖥️ Lab Environment

- **Host / Hypervisor:** Oracle VM VirtualBox
- **Attacker / Testing OS:** Kali Linux
- **Target Application:** OWASP Juice Shop (`bkimminich/juice-shop` Docker container bound to `127.0.0.1:3000->3000/tcp`, container name `juice-shop`, ID `83f6f9f72d99`)
- **Intercepting Proxy:** Burp Suite Community Edition (`v2026.2.4`, temporary project in memory, proxy listener on `127.0.0.1:8080`)
- **Browser:** Chromium launched via Burp Suite (`Open browser`)

## 📁 Repository Structure

```text
dom-xss-search-bar-lab/
├── README.md
├── report.md
├── notes/
│   └── observations.md
└── screenshots/
    ├── 01-docker-status-running.jpg
    ├── 02-juice-shop-container-up.jpg
    ├── 03-baseline-search-apple.png
    ├── 04-payload-typed-in-search.png
    ├── 05-dom-xss-alert-executed.png
    ├── 06-iframe-rendered-no-results.png
    └── 07-burp-http-history-search.png
```

## 🔍 Summary of Findings

1. **Baseline Search:** Searching for `apple` navigated to `http://localhost:3000/#/search?q=apple` and returned normal product results (`1 – 3 of 3`).
2. **DOM XSS Execution:** Injecting `<iframe src="javascript:alert('XSS')">` into the search bar updated the URL to `http://localhost:3000/#/search?q=<iframe%20src%3D"javascript:alert('XSS')">`, triggered the JavaScript popup `localhost:3000 says XSS`, and rendered the `<iframe>` inside the DOM alongside `No results found`.
3. **Proxy Traffic Analysis:** In Burp Suite `Proxy > HTTP history`, the captured backend requests (`GET /rest/products/search?q=` returning `304 Not Modified` and `GET /api/Quantitys/`) appeared completely normal, confirming that the payload parsing and execution occurred on the client side inside the browser.

## 📄 Key Documentation

- [Technical Report](report.md) (`report.md`): Full walkthrough, technical root-cause analysis, evidence mapping, and remediation guidance.
- [Lab Observations](notes/observations.md) (`notes/observations.md`): Detailed notes from Burp HTTP history, browser behavior, Docker troubleshooting, and differences compared to SQL Injection.