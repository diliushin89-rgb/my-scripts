#!/usr/bin/env bash
set -euo pipefail
umask 077
out=$(mktemp -d "${HOME}/audit-export.XXXXXXXX")
sudo ausearch -k training_exec -ts today -i > "$out/commands.txt" || { rc=$?; [[ $rc == 1 ]] || exit "$rc"; }
sudo journalctl -t sshd -t sudo --since today --no-pager -o short-iso > "$out/auth.txt"
printf 'Export: %s\nPrivate data: do not publish without review.\n' "$out"
