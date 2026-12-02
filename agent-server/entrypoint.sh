#!/bin/sh
set -eu

PROJECT_DIR="/data/workspace/project"
mkdir -p /data/workspace

if [ ! -d "$PROJECT_DIR/.git" ]; then
  git clone --depth 1 --branch feature/unreal-5.6-cpp-foundation \
    https://github.com/redisgood2000/private-ragnarok-mobile.git "$PROJECT_DIR"
  git -C "$PROJECT_DIR" switch -c agent/openhands-validation
fi

cd /data
exec python -m openhands.agent_server --host 0.0.0.0 --port "${PORT:-8000}"
