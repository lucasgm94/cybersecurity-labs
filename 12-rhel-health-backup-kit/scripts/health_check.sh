#!/bin/bash
set -euo pipefail

LOG_DIR="$HOME/rhel-health-backup-kit/logs"
mkdir -p "$LOG_DIR"
REPORT="$LOG_DIR/health_$(date +%F_%H%M%S).log"

{
  echo "=== RHEL INCIDENT HEALTH REPORT ==="
  echo "Date: $(date)"
  echo "Host: $(hostname) | Kernel: $(uname -r)"
  echo "--- Uptime & Load ---"
  uptime
  echo "--- Memory ---"
  free -h
  echo "--- Disk Usage ---"
  df -hT -x tmpfs -x devtmpfs
  echo "--- Failed Services ---"
  systemctl --failed --no-pager || true
} | tee "$REPORT"