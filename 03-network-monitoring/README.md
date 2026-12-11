# Network Monitoring and Intrusion Detection

## Objective
Monitor network traffic and identify suspicious activity
using network intrusion detection and packet analysis.

## Technologies
- Suricata 6.0.4
- TShark 3.6.2
- TCPdump 4.99.1
- Wazuh

## Implementation
- Configured Suricata to monitor the lab network interface.
- Integrated Suricata alert logs with Wazuh.
- Analyzed EVE (Extensible Event) JSON logs.
- Investigated network protocols and traffic patterns.

## Practical Achievements
- Generated and investigated ICMP (Internet Control
  Message Protocol) alerts.
- Analyzed network flows and TLS (Transport Layer
  Security) events.
- Investigated multicast network traffic.
- Verified Suricata service operation.

## Skills Demonstrated
Network security monitoring, intrusion detection,
packet inspection, protocol analysis and event correlation.

## Practical Command
```bash
sudo tcpdump -i eno1 -nn icmp
```

## References
https://docs.suricata.io/

https://www.wireshark.org/docs/
