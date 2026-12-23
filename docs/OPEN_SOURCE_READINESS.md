# Open-source readiness

MIT licensing and contribution policies are prepared. The application is not yet a runnable release.

## Security gates

- Review all tracked files and all Git refs with a secret scanner (for example Gitleaks).
- Review deployment inventories, hostnames, internal addresses and personal data separately; secret scanners alone do not cover these.
- Revoke or rotate any exposed credentials immediately. Removing a file does not remove it from Git history, forks or caches.
- Coordinate any history rewrite with repository owners, preserve an access-controlled backup, and obtain explicit approval before force-pushing.
- Confirm private vulnerability reporting is enabled.
- Verify operations CI passes before merging.

Current status: partial manual review; historical scan, full-tree scan and CI results not yet verified. Do not treat this document as a security certification.
