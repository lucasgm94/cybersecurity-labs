# 🛡️ 15 - Intune Endpoint Compliance

Practical laboratory focused on **Microsoft Entra ID** device join, **Mobile Device Management (MDM)** enrollment, and endpoint compliance evaluation (**Compliant** vs. **Non-compliant**) for a Windows 11 virtual machine managed through **Microsoft Intune**.

---

## 🏗️ Environment & Architecture

| Component | Details |
|---|---|
| 🖥️ **Hypervisor** | Oracle VM VirtualBox |
| 💻 **Managed Endpoint** | `W11-INTUNE-LAB`: Windows 11 Business, version `26H2`, OS build `10.0.26300.9457` |
| 🏢 **Tenant** | `IAM Lab` (`iamlab1994.onmicrosoft.com`) |
| 👤 **Test User** | Lucas Martinez (`lucasm@iamlab1994.onmicrosoft.com`) |
| 🔑 **License** | Microsoft 365 Empresa Premium |
| 📋 **Compliance Policy** | `Pol-Cumplimiento-W11-Lab` (platform: *Windows 10 and later*) |

> [!NOTE]
> 🌐 **Language:** The documentation, folder structure, and file names are in English, while the admin portals, the Windows 11 guest OS, and the policy name are in **Spanish**, as configured in the lab. Screenshots show the Spanish UI labels, for example:
> - *Compatible* / *No conforme* → Compliant / Non-compliant
> - *Versión mínima del sistema operativo* → Minimum OS version
> - *MDM de IAM Lab* / *IAM Lab Entra ID* → MDM and Entra ID connections

---

## 🧰 Tools & Portals Used

- 🟦 **Microsoft 365 Admin Center:** User creation and license assignment.
- 🔐 **Microsoft Entra ID Admin Center:** Device join verification, device management views, *Enterprise State Roaming*, and *Mobility (MDM and WIP)* enrollment scope.
- 📱 **Microsoft Intune Admin Center:** Compliance policy creation, rule editing, non-compliance actions, and reporting.
- ⌨️ **Windows 11 Settings & Command Line** (`dsregcmd /status`, `winver`): Connection inspection, manual MDM sync, and OS build verification.

---

## 🚀 Step-by-Step Execution & Evidence

### 1️⃣ User Licensing and Identity Setup

- Created the user **Lucas Martinez** and assigned the **Microsoft 365 Empresa Premium** license.
  - 📸 [01 - M365 user license](./screenshots/01-m365-user-license.png)

### 2️⃣ Entra ID Join and MDM Enrollment

- Ran `dsregcmd /status` on `W11-INTUNE-LAB`, confirming `AzureAdJoined : YES`, `TpmProtected : YES`, and `DeviceAuthStatus : SUCCESS`.
  - 📸 [02 - dsregcmd status](./screenshots/02-windows-dsregcmd-status.png)
- Verified the VM appears as a *Microsoft Entra joined* device.
  - 📸 [03 - Entra device joined](./screenshots/03-entra-device-joined.png)
- Checked *Settings > Accounts > Access work or school*, showing both **IAM Lab Entra ID** and **MDM de IAM Lab**.
  - 📸 [04 - Work or school MDM](./screenshots/04-windows-work-or-school-mdm.png)
- Confirmed the *MDM user scope* is set to **All** (*Todas*) with the standard Intune enrollment and compliance URLs.
  - 📸 [05 - MDM enrollment settings](./screenshots/05-entra-mdm-enrollment-settings.png)

### 3️⃣ Initial Policy & Compliant State ✅

- Created `Pol-Cumplimiento-W11-Lab` with these initial rules:
  - 🔒 Require a password to unlock mobile devices
  - 🚫 Simple passwords blocked
  - 📏 Minimum password length: `8`
  - ⏱️ Mark device noncompliant: *Immediately*
  - 📸 [06 - Initial compliance policy](./screenshots/06-intune-compliance-policy-initial.png)
- Triggered a manual MDM sync from *Managed by IAM Lab* (`26/12/2026 23:11:26`, succeeded).
  - 📸 [07 - MDM sync success](./screenshots/07-windows-mdm-sync-success.png)
- Verified in Intune that `W11-INTUNE-LAB` evaluated as ✅ **Compliant** (*Compatible*).
  - 📸 [08 - Device compliant](./screenshots/08-intune-device-compliant.png)

### 4️⃣ Forcing a Non-Compliant State ❌

- Expanded the policy (*BitLocker*, *Secure Boot*, *Code integrity*, *Firewall*, password rules) and set **Minimum OS version** to `10.0.27000.0`, higher than the endpoint's `10.0.26300.9457`.
  - 📸 [09 - Minimum OS policy](./screenshots/09-intune-compliance-policy-min-os.png)
- Synced the device and refreshed Intune reporting, confirming the transition to ❌ **Non-compliant** (*No conforme*).
  - 📸 [10 - Device non-compliant](./screenshots/10-intune-device-non-compliant.png)

---

## 🧹 Cleanup & Post-Lab State

- After capturing the non-compliant state, cleared the temporary **Minimum OS version** rule (`10.0.27000.0`) in `Pol-Cumplimiento-W11-Lab`.
- Synced `W11-INTUNE-LAB` and refreshed Intune reporting, confirming the device returned to ✅ **Compliant** (*Compatible*).
  - 📸 [11 - Device compliant after revert](./screenshots/11-intune-device-reverted-compliant.png)