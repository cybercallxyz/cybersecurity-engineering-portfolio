# File Integrity Monitoring - Practical Evidence

Date: October 1, 2026
Platform: Wazuh 4.14.8
Endpoint: Ubuntu 22.04.5 LTS

| Rule ID | Detection | Level | Count |
|---|---|---|---|
| 550 | Integrity checksum changed | 7 | 1 |
| 553 | File deleted | 7 | 1 |
| 554 | File added | 5 | 1 |

Result: All three monitored file operations generated alerts.

Source: Original Wazuh FIM report retained in lab.
