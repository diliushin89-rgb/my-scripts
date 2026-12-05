#!/usr/bin/env bash
set -euo pipefail
[[ $EUID -eq 0 ]] || { echo 'Run with sudo'; exit 1; }
rm -f /etc/audit/rules.d/60-training-exec.rules
augenrules --load
auditctl -l
