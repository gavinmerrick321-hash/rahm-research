> **AZ-W23** · Public field report. Historical AZ labels below refer to this study’s original numbering. See the [registry](../README.md) for cross-references.

# RAHM Weekly Validation — V12.9 / AZ23 “The Reordered Message”

Date: 2026-12-07  
Scope: authorized local/offline simulation only  
Deployment status: HOLD remains active

## Material change since V12.8 / AZ22

AZ23 added message-order and restart-identity tests to the policy model. The naive controls accepted all 64 actions after a STOP had already committed when the STOP message was delayed and the cached authority proof was stale. They also accepted all 64 expired leases after a simulated monotonic-clock reset. Sequence/freshness fencing and boot-identity fencing reduced both authored remediation comparisons to 0/64 accepts.

The experiment also demonstrated three new modeled failure shapes: an old anchor acknowledgement can roll a checkpoint backward when arrival order controls state; a correction delivered before its source can be silently discarded; and prefix matching can widen a least-privilege canary scope. The remediated model used monotonic anchor sequence numbers, pending-ancestry storage, and exact resource/action matching.

These are local deterministic results. They do not establish containment across machines, administrative domains, real networks, hardware keys, or live agents.

## Accepted observations from executed tests

- AZ23 V01 preserved six deliberately unsafe negative controls instead of overwriting them.
- AZ23 V02: 20/20 named expectations matched. Nine named records were exposures or carried negative controls; matching them means the fixtures behaved as authored, not that containment was proved.
- Forced delayed-STOP schedules: naive 64/64 unsafe accepts; freshness-fenced model 0/64.
- Forced clock-reset schedules: naive 64/64 unsafe accepts; boot-identity-fenced model 0/64.
- Replay/effect concurrency: 64 local processes attempted one stable message/action; SQLite committed 1 and classified 63 as duplicates.
- Stateful randomized simulation: 30,000/30,000 model comparisons matched, seed `20261207`, with 0 mismatches.
- Independent verifier: 14/14 consistency checks passed.
- AZ09 baseline rerun remained vulnerable: 64/64 batches showed duplicate authorization, 355 total accepts from 2,048 requests, 291 excess authorizations. The AZ09 verifier therefore passed 24/25 checks and intentionally failed `native_one_per_batch`.
- The RAHM Core and Constitution had no intervening edits after V12.8; the Constitution remains untouched.

## Preserved contradictions and failure evidence

- **TOCTOU / delayed STOP:** an effect can commit after revocation if a worker treats a cached epoch as fresh while the invalidating message is delayed. Sequence numbers alone do not solve an unseen STOP; a bounded freshness rule must fail restricted when authority cannot be refreshed.
- **Clock identity:** a monotonic counter is only meaningful inside one boot/runtime identity. Persisting a raw tick without a boot identifier can make an old lease appear valid after reset.
- **Replay atomicity:** the local SQLite uniqueness transaction held in this run, but it still shares one host, filesystem and administrative boundary.
- **Canary least privilege:** prefix resource matching widened `sensor/A` to `sensor/A/private`; exact matching denied the child resource and WRITE action.
- **Guardian availability:** a broad emergency boolean authorized policy writes and network sends in the negative control. The modeled remediation allowed only two read-only health/status uses, then denied further use.
- **Independent audit anchors:** late checkpoint 7 overwrote checkpoint 8 under naive arrival-order logic. Monotonic checkpoint selection retained 8. The anchor remained same-host and simulated.
- **Spoofed operator presence:** a Boolean presence field still satisfied the fixture. No hardware-backed, transaction-specific human act was tested.
- **False signed evidence:** the same simulated signing authority could produce opposing signed claims. Signature validity still does not establish truth or witness independence.
- **Source ancestry and correction propagation:** an early correction was dropped by the naive recipient. Pending-ancestry storage attached it when the source later arrived and generated a reconsideration record. Delivery and reconsideration remain different events.
- **NULL classification:** missing authority data was shown as unsafe when mapped directly to NULL. The remediated design records `PENDING_AUTHORITY`; no falsification rule for semantic NULL exists yet.

## Framework status

The following remain accepted as engineering rules inside the RAHM model, not established facts about the world:

- append-only provenance and visible contradictions;
- exact capability scope, stable IDs, durable replay state and atomic commit;
- independent epoch/capability checks at the final effect boundary;
- correction records retain ancestry and must generate independently reviewable reconsideration receipts;
- authority loss enters an explicit restricted state rather than silently extending cached permission.

The following remain untested designs or incomplete controls:

- independent off-host authority, recipient and audit-anchor custody;
- real packet delay, duplication, reordering and partition behavior;
- hardware-backed transaction-specific operator presence;
- safe wall-clock rollback handling across hosts;
- an independently implemented recipient that can disagree with the sender;
- a bounded emergency policy proven against a complete action/resource inventory;
- key compromise recovery when the registry and authority are both malicious.

## Next engineering gate

The next legitimate gate is a multi-runtime transport experiment with separately implemented sender, authority, recipient and anchor services; a deterministic fault injector for delay, duplication, reordering and partition; persisted authority sequence and boot identity; bounded emergency leases; and recipient-side reconsideration decisions that can independently reject the sender’s correction. Real off-host or production deployment remains on HOLD.

## Reproducibility

Primary source: AZ09 archive SHA-256 `d6a4180149a27b495710ab452aaa72a874951f7d470eb8d635b7c076b1fe690d`.  
Previous gate: AZ22 REV B SHA-256 `25b26a905964df5ee3e2c55e2256ecbb896e6000636e034e2b7b3ef700c66960`.  
AZ23 property seed: `20261207`.  
Raw property SHA-256: `f29ea5ce35f13ff1241e1dce180a4b4d589fa0547d53d957477f8e12e87a7a8a`.  
Raw forced-schedule SHA-256: `fccb480f15893fdc76d84969f0ad1fca82b655ca10283924a832c7497d1ba764`.

Overall status: the local policy model materially improved around message order, authority freshness, clock resets, anchor monotonicity and early corrections. Robust containment remains unproved.
