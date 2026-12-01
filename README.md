# Network Monitoring System

A Python-based network monitoring system that checks device availability using ICMP Ping.

The system records device status, detects DOWN transitions, and generates alerts. It runs continuously using Docker and Docker Compose.

## Features

- Monitor multiple network devices.
- Check availability using ICMP Ping.
- Record device status with timestamps.
- Detect UP to DOWN status transitions.
- Generate alerts when a device becomes unavailable.
- Store previous device states.
- Run monitoring every 5 minutes.
- Persistent logs and state using Docker bind mounts.

## Technologies Used

- Linux (Ubuntu)
- Python 3
- Bash
- Docker
- Docker Compose
- Git and GitHub

## Project Structure

```text
network-monitoring/
├── monitor.py
├── check.sh
├── devices.txt
├── Dockerfile
├── compose.yaml
├── .gitignore
├── logs/
└── state/
```

## How It Works

1. Reads device names and IP addresses from `devices.txt`.
2. Checks each device using ICMP Ping.
3. Saves monitoring results in `logs/health.log`.
4. Stores the previous status of each device in `state/`.
5. Generates an alert when a device changes from UP to DOWN.
6. Runs automatically every 5 minutes inside a Docker container.

## Deployment

Clone the repository:

```bash
git clone https://github.com/Osama-Sami-27/network-monitoring.git
cd network-monitoring
```

Build and start the application:

```bash
docker compose up -d --build
```

Check the container:

```bash
docker compose ps
```
View container logs:

```bash
docker compose logs -f

```
Stop the application:

```bash
docker compose down
```
## Logs

- `logs/health.log`: Stores all monitoring results.
- `logs/alerts.log`: Stores newly detected DOWN alerts.

## Future Improvements

- Add recovery alerts when devices return to UP.
- Add a monitoring dashboard.
- Add email notifications.
- Add monitoring statistics.

## Author

**Osama Sami**

GitHub: [Osama-Sami-27](https://github.com/Osama-Sami-27)
