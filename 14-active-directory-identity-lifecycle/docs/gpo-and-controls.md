# GPO & IAM/GRC Technical Notes — `DC-LAB` (`lab.local`)

This document provides detailed engineering and governance notes supporting the Active Directory baseline documented in `README.md`, based on the configuration and evidence captured on `DC-LAB` (`192.168.50.10`, domain `lab.local`) running Windows Server 2025 in Oracle VirtualBox.

## 1. Organizational Unit (OU) Design & Scope Control
- **Directory Structure:** `lab.local` is organized into dedicated Organizational Units (`Usuarios_Lab`, `Grupos_Lab`, `Equipos_Lab`, `Administracion_Privilegiada`, and `Bajas_Cuarentena`) alongside standard domain containers.
- **GRC/IAM Rationale:** Separating objects by purpose and operational state prevents policies from being applied indiscriminately across all accounts and computers. It establishes clean boundaries for GPO linking, least-privilege delegation, and targeted compliance reviews (`./screenshots/02-ad-ou-hierarchy.png`).

## 2. Password Policy & Account Lockout Hardening
- **Initial Baseline vs. Hardened State:** The initial domain policy (`./screenshots/03-password-policy-initial.png`) showed a minimum password length of 7 characters (`MinPasswordLength: 7`) and no account lockout threshold (`LockoutThreshold: 0`), leaving accounts exposed to brute-force and credential-stuffing attempts.
- **Applied Controls:** Group Policy was configured to enforce a minimum password length of 12 characters (`./screenshots/04-gpo-password-length.png`), maintain password complexity and a 24-password history, and enforce account lockout after 5 invalid logon attempts with a 5-minute lockout/reset window (`./screenshots/05-gpo-account-lockout.png`).
- **Verification Discipline:** After updating policy settings, `gpupdate /force` was executed and `Get-ADDefaultDomainPasswordPolicy` was re-run (`./screenshots/06-gpupdate-policy-applied.png`) to confirm that policy changes took effect rather than assuming configuration alone guarantees enforcement.

## 3. Role-Based Access Control (RBAC) & Group Naming
- **Naming Standards:** Active Directory group and account names are subject to length and character constraints (`sAMAccountName`). Using clean alphanumeric identifiers such as `GRPAuditoriaLab` (`./screenshots/07-rbac-group-created.png`) avoids object creation errors and maintains consistency across `Grupos_Lab`.
- **Role-to-Access Relationships:** Reviewing *Member Of* relationships (`./screenshots/08-rbac-group-membership.png`) demonstrates how user accounts align with role and audit/access groups (`GrpRolAnalistaG...`, `Usuarios del dom...`). Modeling access through groups makes access reviews, permission tracing, and revocation much more auditable than assigning direct permissions to individuals.

## 4. Joiner-Mover-Leaver (JML) & Quarantine Workflow
- **Mitigating Privilege Creep:** Leaving accounts in active OUs or retaining unused group memberships after a role change or departure creates unnecessary exposure.
- **Quarantine Staging (`Bajas_Cuarentena`):** Placing `Victor Carrera` inside `Bajas_Cuarentena` (`./screenshots/09-jml-bajas-cuarentena.png`) models the *Leaver* stage by isolating accounts outside standard active user containers so access removal and offboarding checks can be tracked cleanly.

## 5. Logon Banner as a Preventive/Deterrent Control
- **Pre-Logon Notice:** Group Policy security options were configured (`./screenshots/10-gpo-security-banner.png`) with the title `AVISO DE SEGURIDAD Y GRC - LAB.LOCAL` and message text stating that the system is under access control and auditing, and that unauthorized use will be logged.
- **Governance Value:** While a logon banner does not technically block authentication on its own, it sets clear expectations before access occurs and supports auditability and incident response documentation.