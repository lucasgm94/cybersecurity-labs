# Technical Report: SQL Injection Login Bypass in OWASP Juice Shop

## 1. Executive Summary

A SQL Injection vulnerability affecting the authentication endpoint (`POST /rest/user/login`) in **OWASP Juice Shop** allows an attacker to bypass password verification by injecting SQL syntax into the `email` parameter. By closing the string literal and forcing a boolean condition that evaluates to true while commenting out the remainder of the query, an unauthenticated user can obtain a valid session token (`authentication.token`) without knowing valid account credentials.

- **Target:** `http://127.0.0.1:3000` (`POST /rest/user/login`)
- **Vulnerability Class:** SQL Injection / Broken Authentication (`CWE-89` / `OWASP Top 10` — Injection & Identification and Authentication Failures)
- **Status:** Verified in local lab environment

## 2. Environment & Tooling

- **Operating System:** Kali Linux running in Oracle VM VirtualBox
- **Target Service:** OWASP Juice Shop Docker container (`bkimminich/juice-shop`, container `juice-shop` / `a447e071fe11`, exposed on `127.0.0.1:3000->3000/tcp`)
- **Proxy & Analysis Tool:** Burp Suite Community Edition `v2026.2.4` (listening on `127.0.0.1:8080`, using Chromium via Burp's `Open browser` feature)

## 3. Step-by-Step Reproduction

### Step 3.1 — Establish Baseline with Invalid Credentials

1. Open OWASP Juice Shop in the Burp Chromium browser at `http://localhost:3000/#/login` and submit dummy credentials (`email`: `test@test`, `password`: `123456`).
2. Observe that the web UI rejects the attempt with `Invalid email or password.` (captured in `screenshots/02-login-form-error.png`).
3. Locate the `POST /rest/user/login` request in Burp (`Proxy > HTTP history`) and send it to **Repeater** (`Ctrl+R`).
4. Send the unmodified request in Repeater with JSON body:

```json
{
  "email": "test@test",
  "password": "123456"
}
```

Result: The server responds with `HTTP/1.1 401 Unauthorized` (`Content-Length: 26`) and body `Invalid email or password.` (captured in `screenshots/01-baseline-401.png`).

### Step 3.2 — Exploit SQL Injection in Burp Repeater

In Repeater, keep `"password": "123456"` unchanged and modify the `"email"` value in the JSON body to `' or 1=1-- ` (including the trailing space after `--`):

```json
{
  "email": "' or 1=1-- ",
  "password": "123456"
}
```

Click **Send** to transmit the modified `POST /rest/user/login` request.

Result: The application responds with `HTTP/1.1 200 OK` (`Content-Length: 784`) and a JSON payload containing an `authentication` object with a JWT token (captured in `screenshots/03-sqli-repeater-200.png`).

### Step 3.3 — Verify Authenticated Session in Application

1. Repeat the login bypass using the web interface with `' or 1=1-- ` and a password value.
2. Inspect `Proxy > HTTP history` in Burp Suite and confirm `POST /rest/user/login` returns status `200` (`Length: 1174`, MIME type: JSON) followed by authenticated application requests such as `/rest/user/whoami` and `/rest/basket/1` (captured in `screenshots/04-http-history-200.png`).
3. Confirm in the browser that the session advances past `/#/login` into the application interface at `http://localhost:3000/#/search` (captured in `screenshots/05-authenticated-ui.png`).

## 4. Technical Root Cause Analysis

The login handler processes user-supplied input from the `email` field in a way that alters the underlying SQL query structure rather than treating the input strictly as a literal data value:

- **String Termination & Boolean Tautology:** The leading single quote (`'`) terminates the expected string literal in the query predicate. The injected `or 1=1` clause introduces a condition that evaluates to true.
- **Comment Truncation:** The SQL comment sequence `-- ` (with trailing whitespace) instructs the SQL parser to ignore subsequent clauses (such as password checks or closing syntax) that follow the injection point.
- **Token Issuance Without Valid Password:** Because the query condition is satisfied, the authentication flow issues a session token even when an arbitrary password (`123456`) is supplied.

## 5. Impact

- **Authentication Bypass:** Attackers can authenticate into the application without knowing a valid password.
- **Account Takeover / Privilege Risk:** Depending on how matching rows are selected or ordered by the query, a login bypass can grant access to existing user accounts—potentially including privileged accounts—and expose authenticated API endpoints and user data.

## 6. Remediation & Defensive Controls

- **Use Parameterized Queries / Prepared Statements:** Bind user inputs as parameters rather than interpolating or concatenating strings into SQL queries. If using an ORM, ensure raw queries or dynamic filter expressions use bound parameters and strict allow-lists.
- **Enforce Strong Password Verification:** Always verify the supplied password against a salted cryptographic password hash (such as Argon2id or bcrypt) for the resolved user record, and never issue authentication tokens solely from a relaxed lookup predicate.
- **Validate & Constrain Inputs:** Validate expected input formats (for example, strict email format checks where applicable) and enforce consistent error handling without leaking internal database details.
- **Harden Session & Account Controls:** Apply rate limiting, structured logging, and monitoring on authentication endpoints (`POST /rest/user/login`) to detect anomalous or automated login attempts.

## 7. Evidence Index

| File | Description |
|---|---|
| `screenshots/01-baseline-401.png` | Burp Repeater showing `HTTP/1.1 401 Unauthorized` for `test@test` / `123456` |
| `screenshots/02-login-form-error.png` | OWASP Juice Shop `#/login` displaying `Invalid email or password.` |
| `screenshots/03-sqli-repeater-200.png` | Burp Repeater showing `HTTP/1.1 200 OK` and `authentication.token` after injecting `' or 1=1-- ` |
| `screenshots/04-http-history-200.png` | Burp `Proxy > HTTP history` showing `POST /rest/user/login` with `200` status and follow-up API calls |
| `screenshots/05-authenticated-ui.png` | Chromium browser loaded into OWASP Juice Shop at `http://localhost:3000/#/search` |