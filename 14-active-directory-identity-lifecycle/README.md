# 🛡️ Active Directory GRC & IAM Baseline

Technical portfolio documentation covering the deployment, hardening, and verification of **Identity and Access Management (IAM)** and **Governance, Risk, and Compliance (GRC)** controls on **Windows Server 2025** running in **Oracle VirtualBox**.

> [!NOTE]
> **This lab was built in Spanish.** The screenshots, Active Directory object names, and logon banner appear in Spanish, while this documentation is written in English. Quick reference: `Usuarios_Lab` (users), `Grupos_Lab` (groups), `Equipos_Lab` (computers), `Administracion_Privilegiada` (privileged administration), `Bajas_Cuarentena` (offboarding quarantine).

## 🖥️ Environment Overview

| Component | Value |
| :--- | :--- |
| **Domain Controller Hostname** | `DC-LAB` |
| **IPv4 Address** | `192.168.50.10` (IPv6 enabled) |
| **Active Directory Domain** | `lab.local` |
| **Operating System** | Windows Server 2025 Standard Evaluation |
| **Hypervisor** | Oracle VirtualBox |

---

## 📊 GRC & IAM Control Matrix

| ID | Control Area | Evidence | Implementation & Verification Scope |
| :--- | :--- | :--- | :--- |
| **IAM-01** | Server & Network Baseline | [01](./screenshots/01-dc-lab-server-status.png) | Verified `DC-LAB` (`192.168.50.10`) operational state, OS build, and local firewall posture |
| **IAM-02** | OU Segmentation & Delegation Scope | [02](./screenshots/02-ad-ou-hierarchy.png) | Structured `lab.local` into `Usuarios_Lab`, `Grupos_Lab`, `Equipos_Lab`, `Administracion_Privilegiada`, and `Bajas_Cuarentena` |
| **GRC-01** | Initial Password Policy Baseline | [03](./screenshots/03-password-policy-initial.png) | Captured initial domain baseline (`MinPasswordLength: 7`, `LockoutThreshold: 0`) via PowerShell |
| **GRC-02** | Password Complexity & Length | [04](./screenshots/04-gpo-password-length.png) | Enforced 12-character minimum length, password complexity, and 24-password history in GPO |
| **GRC-03** | Account Lockout Threshold | [05](./screenshots/05-gpo-account-lockout.png) | Configured lockout threshold at 5 invalid logon attempts with a 5-minute lockout/reset window |
| **GRC-04** | Policy Enforcement & Verification | [06](./screenshots/06-gpupdate-policy-applied.png) | Executed `gpupdate /force` cleanly and confirmed updated policy state using `Get-ADDefaultDomainPasswordPolicy` |
| **IAM-03** | RBAC: Security Group Provisioning | [07](./screenshots/07-rbac-group-created.png) | Created `GRPAuditoriaLab` inside `Grupos_Lab` using a domain-compatible naming convention |
| **IAM-04** | RBAC: Group Membership Mapping | [08](./screenshots/08-rbac-group-membership.png) | Inspected *Member Of* relationships (`GrpRolAnalistaG...` and `Usuarios del dom...`) to trace role-to-access inheritance |
| **IAM-05** | JML (*Leaver*): Quarantine OU | [09](./screenshots/09-jml-bajas-cuarentena.png) | Disabled the `Victor Carrera` account, then moved it to `Bajas_Cuarentena` to block sign-in and isolate offboarded accounts |
| **GRC-05** | Preventive/Deterrent Logon Banner | [10](./screenshots/10-gpo-security-banner.png) | Configured interactive logon title (`AVISO DE SEGURIDAD Y GRC - LAB.LOCAL`) and audit warning message via GPO |

---

## 🔍 Detailed Evidence Walkthrough

### 1. 🖥️ Server Baseline & Organizational Unit (OU) Architecture

The domain controller `DC-LAB` (`192.168.50.10`) was provisioned on Windows Server 2025, and `lab.local` was organized into dedicated Organizational Units to separate standard users, security groups, workstations, privileged administration, and offboarding quarantine. Segregating objects into clear OUs establishes clean boundaries for GPO targeting, delegated administration, and periodic access reviews.

![DC-LAB Server Status](./screenshots/01-dc-lab-server-status.png)

![Active Directory OU Hierarchy in lab.local](./screenshots/02-ad-ou-hierarchy.png)

### 2. 🔐 Password Hardening & Account Lockout Controls

Before applying changes, the initial domain policy baseline (`MinPasswordLength: 7`, `LockoutThreshold: 0`) was recorded using `Get-ADDefaultDomainPasswordPolicy`. Group Policy settings were then updated to enforce a minimum length of 12 characters, complexity requirements, 24 remembered passwords, and account lockout after 5 failed logon attempts. Finally, `gpupdate /force` was run and re-verified in PowerShell to confirm effective enforcement.

![Initial Password Policy via PowerShell](./screenshots/03-password-policy-initial.png)

![GPO Minimum Password Length Configuration](./screenshots/04-gpo-password-length.png)

![GPO Account Lockout Threshold Configuration](./screenshots/05-gpo-account-lockout.png)

![Post-Update Verification with gpupdate /force](./screenshots/06-gpupdate-policy-applied.png)

### 3. 🧩 Role-Based Access Control (RBAC) & Group Design

Security groups were provisioned under `Grupos_Lab` following a naming convention compatible with Active Directory account naming rules. Reviewing the *Member Of* tab illustrates how user identities map to role and audit/access groups rather than receiving ad-hoc direct permissions, simplifying permission auditing and revocation.

![Audit Security Group Created in Grupos_Lab](./screenshots/07-rbac-group-created.png)

![Group Membership Inspection in Member Of Tab](./screenshots/08-rbac-group-membership.png)

### 4. 🚪 Joiner-Mover-Leaver (JML): Offboarding Quarantine

To model the *Leaver* lifecycle stage and mitigate *privilege creep* or orphaned access, the account for `Victor Carrera` was first disabled, blocking new sign-ins, and then moved into the `Bajas_Cuarentena` OU. Isolating departed or suspended accounts in a dedicated quarantine container supports structured deprovisioning and auditability.

![Account Isolated in Bajas_Cuarentena OU](./screenshots/09-jml-bajas-cuarentena.png)

### 5. ⚠️ Security & Audit Logon Banner via GPO

Using Group Policy security options, a pre-logon legal and monitoring notice was configured with the title `AVISO DE SEGURIDAD Y GRC - LAB.LOCAL` and message text stating that the laboratory system is under access control and auditing, and that unauthorized use will be logged. This control supports deterrence and establishes clear notice for monitoring and incident response.

![Configured GPO Security Banner](./screenshots/10-gpo-security-banner.png)

---

## 📁 Repository Structure & Technical Notes

```text
.
├── README.md
├── docs/
│   └── gpo-and-controls.md
└── screenshots/
    └── 01 … 10 (.png)
```

- [`docs/gpo-and-controls.md`](./docs/gpo-and-controls.md): detailed technical notes on naming constraints, post-change verification, RBAC group design, and JML quarantine practices.
- `screenshots/`: numbered screenshot evidence (`01` through `10`) mapped to each control above.