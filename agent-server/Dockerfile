FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1

RUN apt-get update && apt-get install -y --no-install-recommends \
    bash ca-certificates git openssh-client \
    && rm -rf /var/lib/apt/lists/*

RUN python -m pip install --upgrade pip \
    && python -m pip install "openhands-agent-server==1.65.0"

WORKDIR /data
COPY entrypoint.sh /usr/local/bin/ragnarok-agent-entrypoint
RUN chmod 0755 /usr/local/bin/ragnarok-agent-entrypoint

EXPOSE 8000
ENTRYPOINT ["/usr/local/bin/ragnarok-agent-entrypoint"]
