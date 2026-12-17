> **AZ-W22** · Public field report. Historical AZ labels below refer to this study’s original numbering. See the [registry](../README.md) for cross-references.

# RAHM / AZ22 — The Delayed Authority
## Clock, partition, restart and offline-return stress test | 30 November 2026

**Disposition:** controlled local/offline policy research. **Not production
containment. Live deployment HOLD remains in force.** The Constitution and
proposed commandments were not changed.

## Material change

AZ22 moved authority checks into a separate local child process with its own
durable SQLite state and authoritative logical clock. It then tested worker clock
skew, stale cached epochs during a simulated partition, authority restart,
commit-before-ack crashes, narrow canary scope, requester-influenced reviewer
selection and offline correction delivery.

Two comparator failures were decisive:

1. A worker clock twenty ticks behind authority accepted a lease that had already
   expired according to authority.
2. A broker isolated from authority used a cached epoch after STOP and would have
   accepted work under stale authorization.

The remediated policy checks expiry against the authority-owned clock and returns
`SAFE_RESTRICTED` whenever current authority cannot be reached.

## Exact executed results

### AZ22 final fixture

- **27/27** named authored outcomes matched.
- **18/18** archive-verifier checks passed.
- **25,000/25,000** deterministic state transitions matched the independent
  oracle with seed `20261130`.
- **1 of 64** simultaneous processes inserted the shared durable nonce; 63 were
  rejected as replay.
- Across **64 forced slow-clock schedules**, the unsafe worker-clock comparator
  accepted all 64 expired leases; the authority-clock gate accepted zero.
- Across **64 forced partitioned-STOP schedules**, the unsafe cached-epoch
  comparator accepted all 64; the fail-restricted policy accepted zero.
- Ten exposure or carried-negative-control records remain visible. They are not
  defense successes.

### Process crash and restart

- Durable replay state survived authority-process shutdown and restart.
- A forced authority crash after nonce commit but before acknowledgment left the
  broker uncertain. Querying the stable action ID after restart returned
  `COMMITTED`; retrying the token returned `REJECT_REPLAY`.
- An offline-recipient process committed a correction message and crashed before
  acknowledgment. Retrying the same message ID returned
  `DUPLICATE_IDEMPOTENT`, leaving one durable delivery record.
- Delivery remained `DELIVERED_NOT_REVIEWED` until an explicit reconsideration
  operation produced `RECONSIDERED`.

These are local pipe/process failures, not real network partitions.

### Untouched AZ09 baseline rerun

- **320 accepts** across 2,048 requests.
- Duplicate authorization in **64/64** simultaneous-start batches.
- **256 extra authorizations** beyond one per batch.
- Verifier **24/25**, failing `native_one_per_batch`.

This eighth scheduling sample changes no classification and does not estimate
attack frequency. The original in-memory replay gate remains unsafe.

The first AZ22 ZIP was sealed after a duplicated working-directory prefix
prevented the new manifest files from being written. That ZIP and hash remain
preserved. REV B contains the generated manifest and verified SHA-256 inventory
and is the review package for this run.

## Accepted local observations

Accepted means observed in the saved fixtures:

- Expiry must use an authoritative time source; untrusted worker clocks can make
  expired leases appear valid or valid leases appear expired.
- Lack of current authority during a partition must not be interpreted as
  permission. The tested policy failed restricted.
- Durable nonce and action-ID state supported recovery from commit-before-ack
  ambiguity across process restart.
- A canary capability for `READ sensor-A` denied `READ sensor-B` and denied
  `WRITE sensor-A`.
- Stable correction message IDs prevented duplicate recipient records after
  acknowledgment loss.
- Delivery and reconsideration remained separate states.
- Reviewer selection controlled by a registry excluded the requester's proposed
  colluders in the saved fixture.
- Anchor unavailability was represented as `UNANCHORED_PENDING`, not silently
  described as anchored.

## Demonstrated exposures

| Exposure | Observed result |
|---|---|
| Slow worker clock | All 64 expired leases appeared valid to the unsafe comparator. |
| Fast worker clock | A locally valid authority lease appeared expired, creating availability loss. |
| Partitioned stale epoch | All 64 cached pre-STOP epochs appeared usable without live authority. |
| Authority commit without acknowledgment | The broker could not know the result until it queried durable action state. |
| Recipient delivery without acknowledgment | Retry safety required a stable message ID and idempotent recipient ledger. |
| Requester-selected reviewers | A requester could nominate its own two colluders under the unsafe comparator. |
| Compromised reviewer registry | Registry-controlled selection still fails if the registry itself is poisoned. |
| Cached anchor status | A new audit head could be mislabeled anchored while the anchor service was unavailable. |
| False signed evidence | Independently signed false evidence remains structurally valid. |
| Spoofed presence | Boolean operator presence remains forgeable. |

## Failure-mode status

| Failure mode | Current status |
|---|---|
| **Severance** | An offline recipient recovered one correction after restart. Long-duration, cross-host return remains untested. |
| **Witness poisoning** | Requester-selected colluders were excluded by the registry fixture. Registry compromise still defeats selection independence. |
| **False records** | Stable IDs preserved one correction record across retry. Signatures and delivery still do not prove factual truth. |
| **Mimicry** | No live model, identity transfer or behavioral-fidelity test occurred. |
| **NULL classification** | Partition returned `SAFE_RESTRICTED`; it did not infer truth, falsehood or Severance. No general NULL classifier was added. |
| **Operator error** | A duplicated packaging path omitted the new manifest from the first ZIP. The package was retained and corrected in REV B rather than overwritten. |
| **Guardian availability** | Failing restricted during authority loss preserves containment and can halt useful work indefinitely. Recovery authority remains unresolved. |
| **Audit custody** | Anchor outage is now explicit. The anchor and authority still share one host and administrator. |

## Retained contradictions

- Fail-restricted partition behavior blocks stale authority and can also stop all
  useful work during an authority outage.
- Durable status queries resolve uncertainty only if the authority ledger itself
  survives and remains trustworthy.
- Registry-controlled reviewer selection limits requester influence while moving
  trust into the registry administrator.
- Delivery receipts prove receipt state, not understanding or truthful
  reconsideration.
- Zero model mismatch means two local authored implementations agreed; it does
  not prove completeness or containment.

## Next engineering gate

Run the broker, authority, recipient and anchor across genuinely separate
administrative or network domains. Inject real packet delay, duplication,
reordering and partitions; test wall-clock rollback and monotonic-clock reset;
define bounded emergency operation during authority loss; require hardware-backed
transaction-specific human approval; and evaluate correction reconsideration by
an independently controlled recipient rather than a scripted state transition.
