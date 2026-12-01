FROM python:3.12-slim

RUN apt-get update \
    && apt-get install -y --no-install-recommends iputils-ping tzdata \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY monitor.py .

CMD ["sh", "-c", "while true; do python monitor.py; sleep 300; done"]
