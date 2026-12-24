# 🐧 RHEL Incident Health and Backup Kit

A hands-on lab on **RHEL** (running in an Oracle VirtualBox VM with 4096 MB RAM and 2 vCPUs) managed remotely from **PowerShell on Windows over SSH**. It includes 🩺 system health diagnostics and 💾 compressed backup scripts paired with `systemd` units (`service` and `timer`) to ⏱️ automate recurring checks.

## 🖥️ Environment and Remote Access

* 📀 **Guest OS:** Red Hat Enterprise Linux (RHEL) running in VirtualBox (`RHEL.vdi`, 20 GB)
* 🌐 **Networking & SSH:** Configured with a **Bridged Adapter** bound to the host network interface, with `sshd.service` enabled and running inside RHEL so you can connect directly from **PowerShell** on Windows via `ssh lmartinez@<RHEL_IP>` without relying on NAT port forwarding rules
* 🛠️ **Stability Adjustments:** Unmounted `VBoxGuestAdditions.iso` from the IDE optical drive and avoided keeping problematic NAT port forwarding rules that caused freezes

![sshd status and remote session](screenshots/01-sshd-status-and-session.jpg)

## 📂 Repository Structure

```text
rhel-health-backup-kit/
├── .gitignore
├── README.md
├── scripts/
│   ├── health_check.sh
│   └── backup_kit.sh
├── systemd/
│   ├── rhel-health-check.service
│   └── rhel-health-check.timer
└── screenshots/
    ├── 01-sshd-status-and-session.jpg
    ├── 02-troubleshooting-203-exec.png
    ├── 03-health-check-service-success.png
    ├── 04-backup-kit-execution.png
    └── 05-systemd-timer-enabled.png
```

> 📝 **Note:** Runtime directories such as `logs/` and `backups/` are excluded from Git tracking via `.gitignore` (`backups/`, `logs/`, `*.tar.gz`, `*.log`).

## 🧰 Kit Components

### 📜 Scripts (`scripts/`)

* 🩺 `scripts/health_check.sh`: Generates a timestamped health report under `~/rhel-health-backup-kit/logs/health_YYYY-MM-DD_HHMMSS.log`, covering date, hostname, kernel version, uptime and load, memory (`free -h`), disk usage (`df -hT`), and failed systemd units (`systemctl --failed`).
* 💾 `scripts/backup_kit.sh`: Archives `scripts/`, `systemd/`, and `logs/` into a `.tar.gz` bundle under `~/rhel-health-backup-kit/backups/` and verifies the archive integrity with `tar -tzf`.

### ⚙️ `systemd` Automation (`systemd/`)

* 🔧 `systemd/rhel-health-check.service`: A `oneshot` service unit running as `lmartinez` that invokes `/bin/bash /home/lmartinez/rhel-health-backup-kit/scripts/health_check.sh`.
* ⏲️ `systemd/rhel-health-check.timer`: A `systemd` timer (`OnBootSec=5min`, `OnUnitActiveSec=6h`) bound to `rhel-health-check.service` for periodic execution.

## 📥 Installation

From the project folder inside RHEL, install the `systemd` units and enable the timer:

```bash
sudo cp systemd/rhel-health-check.* /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable --now rhel-health-check.timer
```

> ⚠️ **Note:** The `.service` unit is set up for the user `lmartinez` and expects the project at `/home/lmartinez/rhel-health-backup-kit`. On a different machine, update `User=` and `ExecStart=` before copying the units.

## 🚀 Usage and Verification

### 1️⃣ Connect from PowerShell on Windows

```powershell
ssh lmartinez@<RHEL_IP>
```

### 2️⃣ Run the health check manually

```bash
bash ~/rhel-health-backup-kit/scripts/health_check.sh
ls -lh ~/rhel-health-backup-kit/logs/
```

### 3️⃣ Test the `systemd` service

```bash
sudo systemctl start rhel-health-check.service
systemctl status rhel-health-check.service --no-pager
```

![Health check service success](screenshots/03-health-check-service-success.png)

### 4️⃣ Create and verify a compressed backup

```bash
bash ~/rhel-health-backup-kit/scripts/backup_kit.sh
ls -lh ~/rhel-health-backup-kit/backups/
```

![Backup kit execution](screenshots/04-backup-kit-execution.png)

### 5️⃣ Check the scheduled timer

```bash
systemctl list-timers --no-pager rhel-health-check.timer
```

![systemd timer enabled](screenshots/05-systemd-timer-enabled.png)

## 🐞 Troubleshooting

**`status=203/EXEC` failure in `rhel-health-check.service`**

* ❌ **Problem:** Starting the unit via `systemd` failed when invoking the script directly.
* ✅ **Fix:** Recreated `health_check.sh` cleanly with Unix line endings (`#!/bin/bash` and `chmod 755`) and set `ExecStart=/bin/bash /home/lmartinez/rhel-health-backup-kit/scripts/health_check.sh` in the `.service` unit, after which `systemctl daemon-reload` and `systemctl start rhel-health-check.service` succeeded.

![Troubleshooting 203/EXEC](screenshots/02-troubleshooting-203-exec.png)