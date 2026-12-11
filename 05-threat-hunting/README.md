# Threat Hunting and Linux Security Investigations

## Objective
Identify suspicious endpoint activity and distinguish
legitimate system behavior from potential threats.

## Technologies
- Wazuh
- Suricata
- Linux process and network utilities
- SSH (Secure Shell)
- Systemd

## Implementation
- Investigated authentication events and SSH alerts.
- Examined running processes and parent processes.
- Investigated listening ports and network connections.
- Reviewed services, scheduled tasks and persistence
  mechanisms.
- Correlated endpoint and network security events.

## Practical Achievements
- Investigated SSH brute-force alerts.
- Identified legitimate services listening on local ports.
- Checked executable ownership and package integrity.
- Investigated deleted executables associated with
  software updates.
- Documented security configuration weaknesses.

## Skills Demonstrated
Threat hunting, process analysis, network investigation,
persistence detection and evidence-based decision making.

## Practical Commands
```bash
ps -ef
sudo ss -tulpn
systemctl list-timers --all
```

## Reference
https://attack.mitre.org/
