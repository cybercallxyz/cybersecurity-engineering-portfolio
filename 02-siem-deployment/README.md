# SIEM Deployment and Endpoint Monitoring

## Objective
Build a centralized Security Information and Event Management
(SIEM) platform for endpoint monitoring, security event
collection and threat detection.

## Technologies
- Wazuh 4.14.8
- Docker and Docker Compose
- Ubuntu Linux
- JSON (JavaScript Object Notation)

## Implementation
- Deployed Wazuh Manager, Indexer and Dashboard using Docker.
- Registered LXU01 as a monitored Linux endpoint.
- Configured centralized collection of Suricata, ClamAV
  and package management logs.
- Enabled File Integrity Monitoring (FIM).
- Configured endpoint inventory and security assessments.

## Practical Achievements
- Verified all three Wazuh containers were running.
- Confirmed active endpoint registration.
- Investigated SSH authentication alerts.
- Generated and investigated file integrity alerts.
- Validated endpoint log collection.

## Skills Demonstrated
SIEM architecture, container administration, endpoint
security, log analysis and security event correlation.

## Practical Command
```bash
sudo /var/ossec/bin/wazuh-control status
```

## Reference
https://documentation.wazuh.com/
