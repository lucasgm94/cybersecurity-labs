# 🛡️ SQL Injection Authentication Bypass Lab — OWASP Juice Shop

## 📖 Overview

This repository documents a local, hands-on security laboratory demonstrating an authentication **SQL Injection (SQLi) login bypass** vulnerability against **OWASP Juice Shop**. The objective is to understand how unsanitized input in an authentication endpoint can alter query logic to bypass credential verification, verify the resulting session access, and document practical remediation measures.

## ⚠️ Disclaimer & Scope

- **Educational Purpose Only:** All testing in this lab was performed exclusively against a locally hosted instance (`127.0.0.1:3000` / `localhost:3000`) inside a controlled virtual machine environment.
- **Authorization:** Do not execute injection payloads or security testing techniques against systems or applications without explicit written authorization.

## 🖥️ Lab Environment

- **Host / Hypervisor:** Oracle VM VirtualBox
- **Attacker / Testing OS:** Kali Linux
- **Target Application:** OWASP Juice Shop (`bkimminich/juice-shop` Docker container bound to `127.0.0.1:3000->3000/tcp`, container name `juice-shop`, ID `a447e071fe11`)
- **Intercepting Proxy:** Burp Suite Community Edition (`v2026.2.4`, temporary project in memory, proxy listener on `127.0.0.1:8080`)
- **Browser:** Chromium launched via Burp Suite (`Open browser`)

## 📁 Repository Structure

```text
sql-injection-login-bypass-lab/
├── README.md
├── report.md
├── notes/
│   └── observations.md
└── screenshots/
    ├── 01-baseline-401.png
    ├── 02-login-form-error.png
    ├── 03-sqli-repeater-200.png
    ├── 04-http-history-200.png
    └── 05-authenticated-ui.png
```

## 🔍 Summary of Findings

1. **Baseline Failure (`401 Unauthorized`):** Sending invalid credentials (`test@test` / `123456`) to `POST /rest/user/login` returned `HTTP/1.1 401 Unauthorized` with `Invalid email or password.`.
2. **SQLi Login Bypass (`200 OK`):** Injecting `' or 1=1-- ` into the `email` field of `POST /rest/user/login` in Burp Repeater (while keeping `"password":"123456"`) yielded `HTTP/1.1 200 OK` (`Content-Length: 784`) and returned a JSON response containing an `authentication.token` (JWT).
3. **Session Verification:** Performing the bypass through the application login flow resulted in a `200` status on `POST /rest/user/login` in Burp `Proxy > HTTP history` (`1174` bytes) and transitioned the browser session to `http://localhost:3000/#/search`.

## 📄 Key Documentation

- **Technical Report** ([`report.md`](./report.md)): Full walkthrough, technical root-cause analysis, evidence mapping, and remediation guidance.
- **Lab Observations** ([`notes/observations.md`](./notes/observations.md)): Detailed notes from Repeater, Proxy HTTP history, browser behavior, and environment/container cleanup.