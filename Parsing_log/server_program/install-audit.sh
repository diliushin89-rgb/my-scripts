#!/usr/bin/env bash
set -euo pipefail
[[ $EUID -eq 0 ]] || { echo 'Run with sudo'; exit 1; }
case "$(uname -m)" in x86_64|aarch64) ;; *) echo 'Unsupported architecture'; exit 1;; esac
apt-get update
apt-get install -y auditd
systemctl enable --now auditd
uid_min=$(awk '$1=="UID_MIN" {print $2; exit}' /etc/login.defs)
uid_min=${uid_min:-1000}
[[ $uid_min =~ ^[0-9]+$ ]]
file=/etc/audit/rules.d/60-training-exec.rules
if [[ -e $file ]]; then echo "Already exists: $file"; exit 1; fi
umask 077
for arch in b64; do
  printf '%s\n' "-a always,exit -F arch=$arch -S execve,execveat -F auid>=$uid_min -F auid!=unset -k training_exec" "-a always,exit -F arch=$arch -S execve,execveat -F auid=0 -k training_exec" > "$file"
done
if [[ $(uname -m) == x86_64 ]]; then
  sed 's/arch=b64/arch=b32/g' "$file" >> "$file.tmp"
  cat "$file.tmp" >> "$file"; rm "$file.tmp"
fi
augenrules --load
auditctl -l
auditctl -s
