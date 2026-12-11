#!/usr/bin/env python3

import json
import os
import shutil
import sys
import hashlib
from datetime import datetime

SOURCE = "/home/labuser/cysa-lab/fim-test/eicar.com.txt"
DEST = "/var/quarantine/eicar-auto.com.txt"
LOG = "/var/ossec/logs/active-responses.log"

event = json.loads(sys.stdin.readline())

alert = event.get("parameters", {}).get("alert", {})
path = alert.get("data", {}).get("file_path")
rule = str(alert.get("rule", {}).get("id"))

if event.get("command") != "add":
    sys.exit(0)

if rule != "100200" or path != SOURCE:
    sys.exit(0)
message = {
    "version": 1,
    "origin": {
        "name": "clamav-quarantine",
        "module": "active-response"
    },
    "command": "check_keys",
    "parameters": {
        "keys": [path]
    }
}

print(json.dumps(message), flush=True)

response = json.loads(sys.stdin.readline())

if response.get("command") != "continue":
    sys.exit(0)
if os.path.islink(SOURCE) or not os.path.isfile(SOURCE):
    sys.exit(0)

if os.path.exists(DEST):
    sys.exit(0)

with open(SOURCE, "rb") as f:
    digest = hashlib.sha256(f.read()).hexdigest()

shutil.move(SOURCE, DEST)
os.chown(DEST, 0, 0)
os.chmod(DEST, 0o400)

with open(LOG, "a") as f:
    f.write(f"{datetime.now().isoformat()} "
            f"ClamAV quarantine: {DEST} "
            f"SHA256={digest}\n")
