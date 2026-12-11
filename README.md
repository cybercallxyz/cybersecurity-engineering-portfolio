# Cybersecurity Engineering Portfolio

### Security Operations | Threat Detection | Incident Response | Security Automation

**Author: Altin Suloti**

A hands-on cybersecurity engineering laboratory designed to
simulate enterprise security operations, implement defensive
controls, investigate security incidents, and develop repeatable
security automation.

## Practical Achievements

| Security Domain | Demonstrated Achievement |
|---|---|
| Security Infrastructure | Deployed containerized Wazuh SIEM infrastructure |
| Endpoint Security | Integrated Ubuntu Linux endpoint monitoring |
| File Integrity Monitoring | Detected file creation, modification and deletion |
| Network Security | Investigated 4 Suricata reconnaissance alerts |
| Vulnerability Management | Identified 6 package findings associated with CVE-2022-3190 |
| Security Hardening | Improved configuration assessment from 93 to 94 passed checks |
| Threat Hunting | Investigated 12 SSH authentication-related alerts |
| Malware Detection | Detected and documented quarantine of an EICAR test file |
| Security Automation | Implemented custom Python quarantine response logic |
| Digital Forensics | Documented 6 original evidence files in a SHA-256 manifest |
| Penetration Testing | Performed authorized network and service enumeration |

## Laboratory Architecture

The laboratory integrates centralized security monitoring,
Linux endpoint protection, network intrusion detection,
vulnerability assessment, and incident response.

- Containerized Wazuh Manager, Indexer and Dashboard
- Ubuntu Linux monitored endpoint
- Suricata network intrusion detection
- ClamAV malware detection
- Python-based active response implementation
- Isolated, authorized security testing environment

[Explore the laboratory architecture](01-lab-architecture/)

## Technical Projects and Practical Evidence

| Project | Technical Focus | Practical Evidence |
|---|---|---|
| [01 - Lab Architecture](01-lab-architecture/) | Infrastructure and network design | Architecture documentation |
| [02 - SIEM Deployment](02-siem-deployment/) | Centralized security monitoring | [FIM results](02-siem-deployment/fim-evidence.md) |
| [03 - Network Monitoring](03-network-monitoring/) | Intrusion detection and traffic analysis | [Suricata investigation](03-network-monitoring/suricata-incident-summary.txt) |
| [04 - Vulnerability Management](04-vulnerability-management/) | Vulnerability assessment and hardening | [CVE findings](04-vulnerability-management/vulnerability-evidence.md), [Hardening results](04-vulnerability-management/hardening-evidence.md) |
| [05 - Threat Hunting](05-threat-hunting/) | Authentication, process and persistence investigations | [SSH investigation](05-threat-hunting/ssh-investigation.md) |
| [06 - Malware Detection](06-malware-detection/) | Signature-based malware detection | [Incident report](06-malware-detection/incident-report.txt) |
| [07 - Automated Incident Response](07-automated-incident-response/) | Security response automation | [Python script](07-automated-incident-response/clamav-quarantine.py), [Implementation notes](07-automated-incident-response/implementation-notes.md) |
| [08 - Digital Forensics](08-digital-forensics/) | Evidence preservation and integrity | [Incident report](08-digital-forensics/capstone-incident-report.txt), [Evidence integrity](08-digital-forensics/evidence-integrity.md) |
| [09 - Penetration Testing](09-penetration-testing/) | Authorized security assessments | [Nmap assessment](09-penetration-testing/nmap-assessment.txt) |

## Technologies and Tools

| Technology | Purpose |
|---|---|
| Ubuntu Linux | Server administration and endpoint security |
| Docker / Docker Compose | Containerized security infrastructure |
| Wazuh | Security Information and Event Management (SIEM) |
| Suricata | Intrusion Detection System (IDS) |
| ClamAV | Signature-based malware detection |
| Wireshark / TShark | Network packet analysis |
| tcpdump | Network traffic capture |
| Nmap | Network discovery and service enumeration |
| Python | Security automation and event processing |
| Bash | Linux administration and automation |
| SHA-256 | Secure Hash Algorithm for evidence integrity |
| Git / GitHub | Version control and technical documentation |

## Security Engineering Capabilities

- Security Operations Center (SOC) laboratory administration
- Security Information and Event Management (SIEM)
- File Integrity Monitoring (FIM)
- Intrusion Detection System (IDS) monitoring
- Security Configuration Assessment (SCA)
- Common Vulnerabilities and Exposures (CVE) investigation
- Secure Shell (SSH) authentication investigation
- Linux process and persistence analysis
- Malware detection and containment
- Security response automation
- Digital forensic evidence preservation
- Network reconnaissance and service enumeration

## Professional Methodology

Implementation → Testing → Detection → Investigation →
Response → Evidence Collection → Documentation

Projects document technical objectives, implementation,
testing procedures, observed results, limitations,
and security recommendations.

## Additional Resources

- [Security Scripts](scripts/)
- [Technical Documentation](documentation/)

## Professional Development

- CompTIA Security+ — Certified
- CompTIA CySA+ — Certified
- CompTIA PenTest+ — In progress

## Project Status

Core security infrastructure implemented.
Practical exercises completed and documented.

The portfolio continues to evolve through additional
security investigations, automation, hardening,
and authorized security assessments.

## Ethical and Security Statement

All security testing is performed within personally
controlled or explicitly authorized laboratory environments.

Published evidence is sanitized. Original forensic evidence
is retained privately. Laboratory automation is not represented
as production-ready software.

Vulnerability findings do not imply completed remediation.
Documented quarantine results and custom automation
implementation are distinguished where execution evidence
is incomplete.

