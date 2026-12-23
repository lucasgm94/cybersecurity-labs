#!/bin/bash
set -euo pipefail

BACKUP_DIR="$HOME/rhel-health-backup-kit/backups"
SOURCE_DIRS=(
  "$HOME/rhel-health-backup-kit/scripts"
  "$HOME/rhel-health-backup-kit/systemd"
  "$HOME/rhel-health-backup-kit/logs"
)
mkdir -p "$BACKUP_DIR"

ARCHIVE="$BACKUP_DIR/rhel_kit_backup_$(date +%F_%H%M%S).tar.gz"
tar -czf "$ARCHIVE" "${SOURCE_DIRS[@]}"
tar -tzf "$ARCHIVE" >/dev/null

echo "Backup creado y verificado: $ARCHIVE"
ls -lh "$ARCHIVE"