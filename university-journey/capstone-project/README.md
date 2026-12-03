# 🛡️ Windows Server Security Audit & AI-Assisted OSINT Lab

Final capstone project for the **UNTREF Cybersecurity Diploma (2026)**. This laboratory demonstrates a complete end-to-end security assessment cycle: deploying an internal intranet on Windows Server 2022, building a custom Python auditing scanner, enforcing HTTPS with self-signed certificates, and performing threat modeling using MITRE ATT&CK frameworks combined with AI-assisted OSINT analysis.

> **🌐 Note on Language:** All internal documentation, research papers, technical reports, presentations, and script comments are written in Spanish, while the repository structure is maintained for professional portfolio organization.

## 👥 Authors

* 💻 **Ezequiel Farias**
* 💻 **Lucas Martinez**
* 💻 **Nicolás Aguaysol**

---

## 📂 Repository Structure & Assets

```text
09-windows-server-security-audit/
├── docs/                      # 📄 Research papers, technical reports, and AI debriefs
├── presentation/              # 📊 PowerPoint slides for the final presentation
├── reports/                   # 📋 Raw output logs generated during execution
├── screenshots/               # 🖼️ Visual evidence captured during lab execution
│   ├── scanner-execution-output.png
│   ├── webroot-exposure-files.png
│   └── intranet-selfsigned-certificate.png
├── scripts/                   # 🐍 Custom Python auditing script (reconstructed from lab telemetry)
└── README.md                  # 📖 Project documentation
```

> **⚠️ Note on the Auditing Script:** The Python scanner included in the `scripts/` directory is a functional reconstruction built precisely from the lab's telemetry, audit logs, and findings. It represents the logic used during the evaluation but is not the exact file originally authored line-by-line by Ezequiel.

---

## 🖼️ Lab Visual Evidence & Screenshots

### 1. 🔍 Custom Auditing Scanner Execution
The custom Python script inspecting firewall profiles, open ports, and the local web root inside the target Windows Server environment:
![Scanner Execution Output](screenshots/scanner-execution-output.png)

### 2. 📂 Web Root Directory Exposure
Inspection of the `C:\inetpub\wwwroot` directory revealing sensitive files exposed to the web root, such as access credentials and directory listing scripts:
![Webroot Exposure Files](screenshots/webroot-exposure-files.png)

### 3. 🔒 HTTPS Deployment with Self-Signed Certificate
Accessing the internal intranet portal (`intranet-diplo.local`) over HTTPS, illustrating browser warnings due to the self-signed certificate:
![Intranet Self-Signed Certificate](screenshots/intranet-selfsigned-certificate.png)

---

## 🚨 Key Findings & Triage Summary

During the audit of the isolated environment (`127.0.0.1`), the custom Python scanner identified the following key exposures:

| Finding | Severity | Priority | Description & Mitigation |
| :--- | :--- | :--- | :--- |
| **🔑 Credential Exposure** | Potential Critical | P1 | `credenciales_de_acceso.txt` located inside `C:\inetpub\wwwroot`. **Mitigation:** Remove file from webroot, rotate secrets, check IIS logs. |
| **📂 File Enumeration** | High | P1 | `listar.aspx` leverages `Server.MapPath` to dump root directory files in plaintext. **Mitigation:** Delete or restrict access to the script. |
| **🔥 Firewall Misconfiguration**| High | P1 | Private and Public firewall profiles were disabled during testing. **Mitigation:** Enable profiles and enforce strict inbound/outbound rules. |
| **🚪 SSH Service Exposed** | Medium/High | P2 | Port 22 open. **Mitigation:** Restrict source IPs via firewall/VPN, disable password authentication in favor of keys. |

---

## 🎯 MITRE ATT&CK Mapping

* **🔍 T1595 (Active Scanning):** Service discovery and network mapping.
* **🌐 T1046 (Network Service Discovery):** Identifying open ports via scanning scripts.
* **📂 T1083 (File and Directory Discovery):** Enumeration via custom ASPX scripts (`listar.aspx`).
* **🎯 T1190 (Exploit Public-Facing Application):** Potential initial access vector for exposed web services.
* **🔑 T1552.001 (Credentials In Files):** Risk associated with exposed credential text files in web roots.

---

## 🚀 Usage Instructions

1. **▶️ Run the Auditing Script:**
   Execute the custom Python scanner inside the target Windows Server environment (run via PowerShell with administrator privileges):
   ```powershell
   python scripts/auditor_scanner.py
   ```
2. **📋 Review the Generated Report:**
   The tool automatically evaluates firewall statuses, port configurations, and inspects the web root directory, exporting findings into `reports/audit_report.txt`.

---

## ⚖️ Credits & Disclaimer

* **Lab Guidelines & Statements:** All lab guidelines, instructions, and base scenarios belong entirely to their respective creators, instructors, and the **Universidad Nacional de Tres de Febrero (UNTREF)**.
* **Scope of Content:** I share strictly **my own personal solutions, technical execution steps, configuration outputs, and documentation** developed to complete course requirements and strengthen practical skills in defensive and offensive security operations.