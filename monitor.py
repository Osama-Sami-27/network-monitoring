#!/usr/bin/env python3
import subprocess
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
LOG_FILE = BASE_DIR / "logs" / "health.log"
ALERT_FILE = BASE_DIR / "logs" / "alerts.log"
STATE_DIR = BASE_DIR / "state"


def load_devices():
    devices = []
    for line in (BASE_DIR / "devices.txt").read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        name, ip = line.split()
        devices.append((name, ip))
    return devices


def check_device(ip):
    result = subprocess.run(
        ["ping", "-c", "3", "-W", "2", ip],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    return "UP" if result.returncode == 0 else "DOWN"


def append_line(path, line):
    path.parent.mkdir(exist_ok=True)
    with open(path, "a") as f:
        f.write(line + "\n")


def get_previous_status(name):
    state_file = STATE_DIR / name
    return state_file.read_text().strip() if state_file.exists() else ""


def save_status(name, status):
    STATE_DIR.mkdir(exist_ok=True)
    (STATE_DIR / name).write_text(status + "\n")


if __name__ == "__main__":
    for name, ip in load_devices():
        status = check_device(ip)
        line = f"{datetime.now():%Y-%m-%d %H:%M:%S} | {name} | {ip} | {status}"
        print(line)
        append_line(LOG_FILE, line)

        previous = get_previous_status(name)
        if status == "DOWN" and previous != "DOWN":
            append_line(ALERT_FILE, line)

        save_status(name, status)
