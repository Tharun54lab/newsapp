#!/bin/bash
# Fails the deployment if the app does not answer /health within about 60 seconds.
for i in $(seq 1 30); do
  if curl -fsS http://localhost:8000/health >/dev/null; then
    echo "App is healthy"
    exit 0
  fi
  echo "Waiting for app... ($i/30)"
  sleep 2
done
echo "App did not become healthy" >&2
journalctl -u newsapp -n 50 --no-pager || true
exit 1
