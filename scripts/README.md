# Security Automation and Scripting

## Objective
Use scripting and command-line utilities to simplify
repetitive security operations and investigations.

## Technologies
- Bash
- Python
- JSON processing with jq
- Linux command-line utilities

## Practical Applications
- Security event filtering.
- Log analysis and event counting.
- System inventory collection.
- Evidence integrity verification.
- Malware response workflow development.

## Example: Summarize Network Events
```bash
sudo tail -n 5000 /var/log/suricata/eve.json |
jq -Rr 'fromjson? | .event_type // empty' |
sort | uniq -c
```

## Example: Evidence Integrity
```bash
sha256sum evidence.txt
```

## Skills Demonstrated
Command-line automation, structured data processing,
security monitoring and repeatable investigations.

## Scope
Only reviewed and sanitized scripts should be published.
Third-party deployment utilities are not represented
as original work.
