# 🛡️ Linux Server Hardening Lab

A technical demonstration of baseline security hardening applied to a Linux environment using **UFW** and **OpenSSH**, focused on reducing attack surface and applying the **Principle of Least Privilege**.

---

## 🚀 Objective

Secure a Linux host against common external threats by configuring a default-deny incoming firewall policy, hardening SSH daemon settings, and creating a dedicated non-root administrative user with `sudo` access.

---

## 🛠️ Technologies & Environment

* **OS:** Linux (Kali Linux environment used in lab; concepts apply to Ubuntu/Debian)
* **Shell:** PowerShell (`pwsh 7.5.2`) / Bash
* **Tools:** `ufw` (Uncomplicated Firewall), OpenSSH (`sshd`), `nano`, `adduser`, `usermod`

> **Note:** Built for educational purposes. Always test firewall and SSH changes in a virtualized environment before applying them to remote or production systems.

---

## ⚙️ Step-by-Step Execution

### 1. Network Perimeter Security (UFW)
Installed `ufw`, configured incoming traffic to **deny** by default, allowed SSH, enabled the firewall, and verified the active ruleset.

* ![Install UFW](screenshots/01-install-ufw.png)
* ![UFW Installed and Default Deny](screenshots/02-ufw-installed-set-default-deny.png)
* ![UFW Allow SSH and Enable](screenshots/03-ufw-allow-ssh-and-enable.png)
* ![UFW Status Verbose](screenshots/04-ufw-status-verbose.png)

### 2. SSH Hardening
Edited `/etc/ssh/sshd_config` using `nano` to disable direct root login (`PermitRootLogin no`) and change the listening port from `22` to `2222`, then validated the syntax (`sudo sshd -t`) and restarted the `ssh` service.

* ![Default Port in sshd_config](screenshots/05-sshd-config-default-port.png)
* ![Default PermitRootLogin Setting](screenshots/06-sshd-config-root-login-default.png)
* ![Disable Root Login](screenshots/07-sshd-config-disable-root-login.png)
* ![Change SSH Port to 2222](screenshots/08-sshd-config-change-port-2222.png)
* ![Save sshd_config](screenshots/09-sshd-config-save-file.png)
* ![Validate and Restart SSH](screenshots/10-sshd-test-and-restart-service.png)

> **Operational Reminder:** When changing `Port` in `/etc/ssh/sshd_config` (e.g., to `2222`), make sure UFW allows `2222/tcp` before closing or restricting port `22/tcp` so you do not lock yourself out of remote sessions.

### 3. Identity & Access Management (Least Privilege)
Created a dedicated user account (`Lucas`), added it to the `sudo` group (`sudo usermod -aG sudo Lucas`), and verified group membership using `groups Lucas`.

* ![Create User Lucas](screenshots/11-adduser-lucas-start.png)
* ![Confirm User Details](screenshots/12-adduser-lucas-confirm.png)
* ![Verify Sudo Group Membership](screenshots/13-usermod-sudo-and-groups-verify.png)

---

## 🔑 Key Takeaways

* **Defense in Depth:** Combining firewall rules, stricter `sshd_config` settings, and least-privilege accounts reduces exposure even if one layer is misconfigured.
* **Proactive Security:** Moving away from default settings and validating configurations (`sshd -t`, `ufw status verbose`) helps prevent avoidable operational and security issues.

---

**Author:** Lucas Martinez