# RAHM Genesis Chamber: Operator Reset Runbook (draft)

Status: **PROPOSAL / LAB DEMONSTRATOR ONLY**. It does not grant or imply real-world control over cloud services.

## Trigger criteria

- Verified independent telemetry showing unauthorized external actions.
- Compromise or unexplained tampering of the supervisory channel.
- Suspected poisoning of multiple agent memories or shared orchestration state.
- Repeated unverified Agent 8 timeouts, which is an **investigation trigger**, not a definitive maliciousness diagnosis.
- Expired permissions or missing heartbeats: fail closed at the actual tool gateway, when implemented.

## Emergency reversible halt

1. Sector Zero's **independent** control path denies external capabilities and suspends/terminates controlled runtimes as appropriate.
2. Retain trusted hashes, alert source, incident identifiers, event times and recorded authorization decisions.
3. Separate evidence collection from agents under investigation. Avoid feeding suspicious instructions back to clean agents.
4. Human operator decides whether to preserve paused instances for forensics or kill and rebuild disposable workers. Do not execute irreversible purge during ordinary response.

## Clean restore protocol

1. Confirm all controlled processes have stopped and short-lived credentials revoked at their issuing gateway (production step).
2. Verify the independent root-of-trust, boot environment, signed golden artifacts and pinned signing key.
3. Preserve old records in a separately protected read-only forensic vault with durable key management (not implemented).
4. Destroy *temporary runtime state* and create eight **new** instances from the trusted baseline. No ordinary live memory can overwrite the original signed template.
5. Verify eight identities, policy hashes, scoped permissions, zero untrusted memory and communication boundaries.
6. Human operator signs recovery authorization using an independently held key. This lab uses a mock and a boolean reviewed flag; real approval is not proven.
7. Return only to `INCUBATING`, then re-test without live tools. A second explicit promotion is required even for dry-run in the demo.
8. After independent inspection, selectively **re-import validated facts, never unreviewed instructions**, with provenance and explicit rollback points.
9. For real deployments, promote capabilities gradually and monitor for recurring compromise. If an external copy escaped, treat recall as unconfirmed and rotate/revoke keys at provider boundaries.

## Guardian abuse response

- Preserve the full trail of who/what requested each timeout and what evidence exists.
- Distinguish **confirmed** independent indications from Agent 8 self-reports.
- Quarantine Agent 8's discretionary timeout authority after a suspicious burst; an independent watchdog may lock down controlled runtimes while the cause is reviewed.
- Prevent Agent 8 from unfreezing itself or certifying its own prior actions.
- Recognize that triggering an all-agent lockdown can itself be a denial-of-service. The simulator demonstrates safe containment, **not continuous availability** under a hostile Guardian.

## Immutable principles

- No eight-agent consensus creates Sector Zero authority.
- Any ordinary agent may recommend investigation; no agent can wipe/powerwash/reset the system.
- A reversible emergency stop and a destructive erase are separate workflows.
- Clean recovery means **re-establishing trusted control**, not rewriting history to pretend the compromise never occurred.
