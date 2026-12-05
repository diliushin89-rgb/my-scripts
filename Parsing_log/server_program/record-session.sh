#!/usr/bin/env bash
set -euo pipefail
umask 077
[[ -t 0 && -t 1 ]] || { echo 'Interactive terminal required'; exit 1; }
mkdir -p "$HOME/terminal-recordings"
dir=$(mktemp -d "$HOME/terminal-recordings/session.XXXXXXXX")
printf 'Recording terminal output to %s. Type exit to stop.\n' "$dir"
exec script --quiet --flush --return --log-out "$dir/output.log" --log-timing "$dir/timing.log"
