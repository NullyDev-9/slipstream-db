# Security

The database is declarative information. It must never carry executable code, shell commands, arbitrary file paths for writes, credentials, downloaded plugins, or operating-system protection workarounds.

Slipstream validates every entry and independently enforces its native file-operation allowlists. Database text cannot enable file writes, backups, Restore, capture, or process access. Unsigned remote entries are read-only.

Report suspected database or validation vulnerabilities through GitHub private vulnerability reporting when enabled. Do not publish exploit details in an issue. If private reporting is unavailable, contact the repository owner privately before sharing technical details.
