Ubuntu/Debian, x86_64 or aarch64. Use only on authorized systems with informed users.
1. sudo bash install-audit.sh
2. Run /usr/bin/id in a normal login session. sudo ausearch -k training_exec -ts today -i
3. bash export-audit.sh (exports private logs for today into a new private directory).
4. bash record-session.sh (voluntary recording of terminal output, exit to stop).
5. scriptreplay --log-timing PATH/timing.log --log-out PATH/output.log
6. sudo bash remove-audit-rule.sh (removes only the added rules file; if rules remain active, reboot after checking existing configuration).
Audit tracks external program executions for login users with AUID >= UID_MIN, and direct root login AUID=0. It excludes unset AUID and does not record shell builtins or all file modifications. Existing rules or immutable audit configuration can prevent loading. Check auditctl -l and auditctl -s, including lost events. No raw keystroke logging. Recordings and command arguments may contain secrets. Never publish raw files. Scripts syntax checked, not tested on a running target server.
