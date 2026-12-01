#!/bin/bash

cd "$(dirname "$0")"

LOG_FILE="logs/health.log"
ALERT_FILE="logs/alerts.log"
STATE_DIR="state"

mkdir -p "$STATE_DIR"

while read -r name ip; do
    if ping -c 3 -W 2 $ip > /dev/null; then
        status="UP"
    else
        status="DOWN"
    fi

    line="$(date '+%F %T') | $name | $ip | $status"
    echo "$line" | tee -a "$LOG_FILE"

    prev=$(cat "$STATE_DIR/$name" 2>/dev/null)

    if [ "$status" = "DOWN" ] && [ "$prev" != "DOWN" ]; then
        echo "$line" >> "$ALERT_FILE"
    fi

    echo "$status" > "$STATE_DIR/$name"
done < devices.txt
