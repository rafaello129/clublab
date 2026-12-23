# D00 — Server readiness audit / Auditoría de preparación del servidor

The original environment-specific inventory is intentionally omitted from the public documentation. Keep deployment-specific inventories in an access-controlled location.

## Reusable audit checklist

- Verify CPU, memory, storage and operating system capacity.
- Inventory container runtimes, networks, existing services and port conflicts privately.
- Confirm network isolation, firewall rules and least-privilege access.
- Verify backup and recovery procedures before deployment.
- Reserve isolated lab networks and check for subnet conflicts.
- Record preflight and smoke test results without publishing real hostnames, addresses, credentials or production service details.

This checklist does not certify any actual server or deployment. See [audit plan](ClubLab_Fase_0_Plan_Auditoria.md).
