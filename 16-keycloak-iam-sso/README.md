# 🔑 Keycloak IAM & SSO

Hands-on **IAM** (*Identity and Access Management*) and **SSO** (*Single Sign-On*) lab deployed with **Keycloak** (*Identity Provider*) on **Docker Compose** (*container orchestration tool*), focused on local reproducibility and security best practices without hardcoding secrets.

---

## 🎯 Scope and Implemented Configurations

### 🐳 Reproducible Deployment

- **Keycloak** running in development mode (`start-dev`) with its default embedded **H2** database, with the port bound to `127.0.0.1:8080:8080`.
- Persistent volume (`keycloak_data`).
- Environment variable parameterization (`KEYCLOAK_IMAGE_TAG`, `KC_ADMIN_USER`, `KC_ADMIN_PASSWORD`).

### 🧼 Credential and Repository Hygiene

- Local secrets stored in `.env`, excluded from version control.
- `.env.example` template with non-sensitive placeholders.
- `.gitignore` protecting sensitive and local files.
- Sensitive data redacted or blurred in screenshots.

### 🛡️ Identity Policies

| Area | Configuration |
|---|---|
| 🏰 **Realm & Passwords** | Dedicated realm `iam-lab`; minimum length of 12 with uppercase, lowercase, digit, and special character |
| 🚨 **Brute Force Detection** | Temporary lockout after failed logins, event auditing (`LOGIN_ERROR`), and lock verification on `testuser` |
| 🔗 **OIDC** (*OpenID Connect* over OAuth 2.0) **with PKCE** (*Proof Key for Code Exchange*) | Standard flow client with PKCE `S256`, bearer token network inspection, and **JWT** (*JSON Web Token*) claims verification (`iss`, `aud`, `azp`, `sub`, `scope: "openid email profile"`, `preferred_username`, `email`) |
| 👥 **RBAC** (*Role-Based Access Control*) | Role `app-user` assigned to group `IAM-Users`, with `testuser` as a member |
| 📲 **MFA** (*Multi-Factor Authentication*) | **OTP** (*One-Time Password*) setup |

---

## 📁 Repository Structure

```text
16-keycloak-iam-sso/
├── README.md
├── docker-compose.yml
├── .env.example
├── .env              # Local only (ignored by Git)
├── .gitignore
└── screenshots/
    ├── 01-keycloak-admin-login.png
    ├── 02-realm-iam-lab-created.png
    ├── 03-password-policy-config.png
    ├── 04-brute-force-detection-config.png
    ├── 05-group-role-mapping.png
    ├── 06-user-group-effective-roles.png
    ├── 07-testuser-account-login.png
    ├── 08-mfa-otp-setup.jpeg
    ├── 09a-oidc-client-capability-pkce.png
    ├── 09b-oidc-client-valid-redirect-uri.png
    ├── 10a-devtools-network-session.png
    ├── 10b-jwt-decoded-claims.png
    ├── 11a-user-temporarily-locked.png
    └── 11b-events-login-errors.png
```

---

## ⚙️ Local Setup

**1️⃣ Create your local `.env` file.** Copy `.env.example` to `.env` and set a local password for your lab:

```powershell
Copy-Item .env.example .env
```

**2️⃣ Validate the Compose configuration.** The `--quiet` flag avoids printing resolved secrets to the console:

```powershell
docker compose config --quiet
```

**3️⃣ Start Keycloak:**

```powershell
docker compose up -d
```

**4️⃣ Open the Admin Console.** Browse to `http://localhost:8080/admin` (or `http://127.0.0.1:8080/admin`) and sign in with the credentials defined in your `.env` file.

### 🔧 Troubleshooting: Volume Credentials

The bootstrap admin credentials are applied on the first run. If you change them in `.env` afterwards and the new ones are not accepted by the embedded H2 database, you can reset the local volume and start the stack again:

```powershell
docker compose down -v
docker compose up -d
```

> [!CAUTION]
> `down -v` permanently deletes the volume, including the `iam-lab` realm, users, roles, clients, and events. Export anything you want to keep before running it.

> [!WARNING]
> This lab uses `start-dev` and local access without **TLS** (*Transport Layer Security*) or **HTTPS** (*HyperText Transfer Protocol Secure*). For production, use `start` with HTTPS/TLS, proper secret management, an external database, pinned and tested image tags, and appropriate network exposure controls.

---

## 📸 Evidence and Screenshots

All screenshots are stored under `screenshots/`, with sensitive information redacted or blurred.

| File | Description |
|---|---|
| [01-keycloak-admin-login.png](./screenshots/01-keycloak-admin-login.png) | Admin Console sign-in screen |
| [02-realm-iam-lab-created.png](./screenshots/02-realm-iam-lab-created.png) | `iam-lab` realm created and selected as active |
| [03-password-policy-config.png](./screenshots/03-password-policy-config.png) | Password complexity policy in `iam-lab` |
| [04-brute-force-detection-config.png](./screenshots/04-brute-force-detection-config.png) | Temporary lockout settings |
| [05-group-role-mapping.png](./screenshots/05-group-role-mapping.png) | Role `app-user` mapped to the `IAM-Users` group |
| [06-user-group-effective-roles.png](./screenshots/06-user-group-effective-roles.png) | `testuser` assigned to the `IAM-Users` group |
| [07-testuser-account-login.png](./screenshots/07-testuser-account-login.png) | `testuser` authenticated in the Account Console |
| [08-mfa-otp-setup.jpeg](./screenshots/08-mfa-otp-setup.jpeg) | Mobile Authenticator (OTP) setup with QR code blurred |
| [09a-oidc-client-capability-pkce.png](./screenshots/09a-oidc-client-capability-pkce.png) | OIDC Standard Flow with PKCE (`S256`) enabled |
| [09b-oidc-client-valid-redirect-uri.png](./screenshots/09b-oidc-client-valid-redirect-uri.png) | Client valid redirect URI configuration |
| [10a-devtools-network-session.png](./screenshots/10a-devtools-network-session.png) | Session request carrying a Bearer token in DevTools |
| [10b-jwt-decoded-claims.png](./screenshots/10b-jwt-decoded-claims.png) | Decoded JWT access token claims for `testuser` |
| [11a-user-temporarily-locked.png](./screenshots/11a-user-temporarily-locked.png) | `testuser` temporarily locked after failed logins |
| [11b-events-login-errors.png](./screenshots/11b-events-login-errors.png) | Realm user events showing `LOGIN_ERROR` entries |

---

## ✍️ Author and Context

- 👤 **Author:** Lucas Martinez
- 🔗 **Repository / Profile:** https://github.com/lucasgm94/cybersecurity-labs
- 🎓 **Purpose:** Cybersecurity portfolio lab covering IAM, SSO, and reproducible container setups.