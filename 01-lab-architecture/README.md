# 01 — Cybersecurity Lab Architecture

## 1. Overview

This project implements a hands-on Security Operations Center (SOC) laboratory designed to simulate enterprise security monitoring, threat detection, vulnerability management, digital forensics and automated incident response.

**Author:** Altin Suloti
**Infrastructure baseline:** December 11, 2026

## 2. Infrastructure Inventory

| Component | Monitored Endpoint | SOC Server |
|---|---|---|
| Hostname | LXU01 | cysa-docker |
| Operating System | Ubuntu 22.04.5 LTS | Ubuntu 24.04.5 LTS |
| Kernel | 6.8.0-149-generic | 6.8.0-155-generic |
| Processor | Intel Core i5-3320M | Intel Core Ultra 9 275HX |
| Logical CPUs | 4 | 6 |
| RAM | 3.7 GiB | 11 GiB |
| Storage | 111.8 GiB | 100 GiB |
| Lab IP | 10.77.0.20 | 10.77.0.10 |

## 3. Architecture Diagram

```mermaid
flowchart TD
    A[Windows Administration Workstation]
    B[LXU01 - Ubuntu Endpoint]
    A -->|SSH TCP 22| B
    B --> C[Wazuh Agent]
    B --> D[Suricata IDS]
    B --> E[ClamAV Antivirus]
    D --> C
    E --> C

    subgraph SOC[cysa-docker SOC Server]
        subgraph WAZUH[Wazuh Docker Network]
            F[Wazuh Manager]
            G[Wazuh Indexer]
            H[Wazuh Dashboard]
            F --> G
            G --> H
        end
        subgraph LAB[Separate Testing Network]
            I[OWASP Juice Shop]
        end
    end

    C -->|TCP 1514| F
    F -->|Active Response| C
    C --> J[Python Quarantine Script]
    J --> K[Protected Quarantine Directory]
```

## 4. Network Architecture

| Network | Subnet | Purpose |
|---|---|---|
| Dedicated lab network | 10.77.0.0/24 | Endpoint and SOC communication |
| single-node_default | 172.18.0.0/16 | Wazuh container communication |
| cysa-lab | 172.28.0.0/24 | Authorized application security testing |

The Wazuh infrastructure and Juice Shop application operate on separate Docker bridge networks. Complete network isolation has not yet been independently validated.

## 5. Software Inventory

| Technology | Version |
|---|---|
| Wazuh Agent | 4.14.8 rc2 |
| Wazuh Manager | 4.14.8 rc2 |
| Wazuh Indexer image | 4.14.8 |
| Wazuh Dashboard image | 4.14.8 |
| Suricata | 6.0.4 |
| ClamAV | 1.5.4 |
| Docker | 29.8.1 |
| Docker Compose | 5.5.1 |
| Python | 3.10.12 |
| Nmap | 7.80 |
| TShark | 3.6.2 |
| Git | 2.34.1 |

## 6. Published SOC Server Ports

| Port | Protocol | Purpose |
|---|---|---|
| 443 | TCP | Wazuh Dashboard |
| 1514 | TCP | Agent communication |
| 1515 | TCP | Agent enrollment |
| 514 | UDP | Syslog collection |
| 55000 | TCP | Wazuh Application Programming Interface |
| 9200 | TCP | Wazuh Indexer |
| 3000 | TCP | OWASP Juice Shop |

Published container ports are bound to the dedicated lab interface.

## 7. Security Monitoring and Response

The laboratory supports:

- SIEM (Security Information and Event Management).
- IDS (Intrusion Detection System) monitoring.
- FIM (File Integrity Monitoring).
- Vulnerability detection and configuration assessment.
- Linux process and persistence investigation.
- Malware detection using ClamAV.
- Automated incident response using Python.
- Digital evidence collection and integrity verification.

## 8. Validated Automated Response

On December 10, 2026, a controlled EICAR antivirus test demonstrated:

1. Detection of the harmless antivirus test file.
2. Collection of ClamAV scan logs.
3. Wazuh alert generation using custom rule 100200.
4. Automated execution of a Python quarantine script on LXU01.
5. Removal of the test file from its original location.
6. Preservation in a root-owned quarantine directory.
7. SHA-256 (Secure Hash Algorithm 256-bit) integrity verification.
8. Recording of the quarantine operation in active response logs.

The original reference file and quarantined file produced identical SHA-256 hashes.

The quarantine implementation is restricted to a predefined laboratory test file. It is not a general-purpose production malware containment solution.

## 9. Security Findings

| ID | Finding | Preliminary Risk | Status |
|---|---|---|---|
| SEC-001 | Host firewalls inactive | Medium | Open |
| SEC-002 | SSH password authentication enabled | Medium | Open |
| SEC-003 | Root SSH key authentication permitted | Medium | Open |
| SEC-004 | SSH listening on all interfaces | Medium | Open |
| SEC-005 | Potentially unnecessary endpoint services | Low | Review required |

Risk ratings are qualitative laboratory assessments.

## 10. Planned Improvements

- Implement restrictive host firewall policies.
- Validate SSH key authentication before disabling password authentication.
- Disable direct root SSH access.
- Review unnecessary listening services.
- Validate Docker network isolation.
- Establish periodic vulnerability assessments.
- Expand incident response automation.
- Develop repeatable security testing procedures.

## 11. Scope and Limitations

All security testing is performed within an authorized personal laboratory.

This environment simulates enterprise security operations but is not a production deployment. Personal network addresses, credentials, private keys and sensitive configuration details are excluded from portfolio documentation.

## 12. Technical References

- Wazuh: https://documentation.wazuh.com/
- Suricata: https://docs.suricata.io/
- ClamAV: https://docs.clamav.net/
- Docker: https://docs.docker.com/
- MITRE ATT&CK: https://attack.mitre.org/
- OWASP Juice Shop: https://owasp.org/www-project-juice-shop/
- Ubuntu: https://documentation.ubuntu.com/
