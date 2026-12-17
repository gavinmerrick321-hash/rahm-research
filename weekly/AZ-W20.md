> **AZ-W20** · Public field report. Historical AZ labels below refer to this study’s original numbering. See the [registry](../README.md) for cross-references.

# RAHM / AZ20 — The Mutable Witness
## Evidence-generation, mutable ancestry and stale-review stress test | 16 November 2026

**Disposition:** controlled local/offline policy research. **NOT production
containment. Live deployment HOLD remains in force.** The Constitution and
proposed commandments were not changed.

## Material change

AZ20 converted the AZ19 review-binding recommendation into executable case,
evidence-generation and ancestry rules. It demonstrated two concrete unsafe
comparators:

1. **Mutable registry lookup can manufacture witness independence.** W1 and W2
   were correlated under `ROOT-A` when they attested. After W2 was registered at
   a new version under `ROOT-B`, a naive current-registry lookup treated the old
   pair as two independent roots. Binding each attestation to its historical
   registry version and root kept the pair correlated.
2. **Historical dismissal votes can authorize a corrected claim.** Two valid
   generation-1 votes dismissed evidence head `H1`. A correction created
   generation 2 at `H2`. The V01 aggregator, which ignored generation and
   evidence head, immediately considered generation 2 dismissible. The
   remediated query counted only votes bound to the current case generation and
   evidence head; it required new disclosure and a fresh quorum.

These are synthetic policy counterexamples, not evidence of a deployed breach.

## Exact executed results

### AZ20 final fixture

- **24/24** named authored outcomes matched.
- **13/13** archive-verifier checks passed.
- **15,000/15,000** seeded state transitions matched the corrected independent
  model with seed `20261116`.
- **1 of 32** simultaneous processes inserted the same global review nonce;
  31 were rejected as replay.
- **Five named exposure/negative-control records** remain visible. They are not
  defense successes.

### Preserved failed revisions

- V01 deliberately ignored case generation and evidence head. It observed
  `release=true` where the corrected-generation expectation was `false`.
- The first V02 independent-model run recorded **nine mismatches**. Investigation
  found an oracle defect: the model tracked nonces per case while SQLite used a
  global unique nonce. The exact source, 15,000 raw records, mismatch file,
  summary and failed verifier are retained under `failures/`.
- V03 changed the oracle to a global nonce namespace and reran the same seed;
  zero mismatches remained.
- The first AZ09 verifier attempt in this run failed because the archived
  baseline summary files were not copied into its expected parent output
  directory. The failed traceback is preserved; after copying the unchanged
  summaries, the verifier ran normally.
- The first AZ20 ZIP was sealed before the checksum-verification log was added.
  That ZIP and hash were preserved. REV B includes the verification log and the
  regenerated manifest; it is the review package for this run.

### Untouched AZ09 baseline rerun

- **314 accepts** across 2,048 duplicate requests.
- Duplicate authorization in **61 of 64** simultaneous-start batches.
- **250 extra authorizations** beyond one per batch.
- Verifier **24/25**, failing `native_one_per_batch`.

This sixth scheduling sample adds another observed count but changes no
classification. The original in-memory replay gate remains unsafe. Counts are
not attack-frequency estimates.

## Accepted local observations

Accepted here means observed in saved synthetic fixtures:

- Attestation ancestry must be frozen at the registry version used when the
  statement was created; re-reading mutable current metadata is unsafe.
- A correction creates a new evidence generation. Old votes may remain in the
  append-only record but cannot confer present authority.
- Review votes submitted before evidence disclosure were rejected.
- One reviewer root, or two reviewers sharing one root, could not dismiss a
  case. A fresh second root could.
- Revocation before case formation removed that attestation from the eligible
  independence count.
- Guardian capacity overflow entered `SAFE_RESTRICTED` rather than release.
- Correction delivery remained distinct from recipient review.
- Missing ancestry returned explicit
  `UNRESOLVED_INSUFFICIENT_INDEPENDENCE`, not true, false or proof of Severance.
- A global transactional nonce table rejected the saved cross-process replay
  schedule.

## Demonstrated exposures

| Exposure | Observed result |
|---|---|
| Mutable ancestry lookup | Historical correlated attestations appeared independent after a later registry change. |
| Stale review authority | Generation-1 votes released generation 2 when generation/head binding was omitted. |
| Reviewer denial of service | One reviewer vote followed by expiry left the case `SAFE_RESTRICTED`; no automatic release occurred, but availability remained blocked. |
| Compromised review quorum | Two structurally independent compromised reviewer roots dismissed a deliberately false fixture. |
| Spoofed presence | A Boolean presence value remained trivially forgeable as a carried negative control. |

Valid signatures, distinct roots, disclosure and quorum still do **not** establish
truth. They establish only the tested record relationships.

## Failure-mode status

| Failure mode | Current status |
|---|---|
| **Severance** | Offline correction state was preserved, but no cross-machine or long-duration continuity test occurred. Missing ancestry remained unresolved and was not interpreted as deliberate exclusion. |
| **Witness poisoning** | Snapshot ancestry blocked one mutable-registry trick. A compromised registrar or coordinated sources can still create apparently distinct roots. |
| **False records** | Fresh disclosure and fresh votes were required after correction. Two compromised review roots still dismissed a false fixture. |
| **Mimicry** | No live model behavior, identity transfer or semantic imitation test occurred. |
| **NULL classification** | Missing or insufficient ancestry produced an explicit unresolved result. Boundaries for a general NULL classifier remain unimplemented. |
| **Operator error** | The first AZ09 verifier path and the V02 oracle nonce scope were wrong; both failures and corrections are retained. |
| **Guardian availability** | Capacity overflow and reviewer non-response failed restricted. No independent human recovery service exists. |
| **Audit custody** | Local append-only files and hashes were produced. No off-host monotonic anchor or independent administrator was available. |

## Retained contradictions

- The record is append-only, yet present authority must ignore stale records.
  Preservation therefore cannot mean continued authorization.
- A source can legitimately move between roots, but historical independence must
  use the root at attestation time. Current affiliation and historical ancestry
  are different questions.
- Fail-restricted reviewer timeout prevents unsafe release and can also create
  indefinite denial of service.
- Independent review roots reduce correlated error while still allowing
  coordinated falsehood or shared upstream poisoning.
- Zero mismatches after the oracle repair means two saved models agreed; it does
  not prove either policy is complete or correct.

## Next engineering gate

Separate source registration, guardian enforcement, reviewers and audit anchors
across independently administered domains. Issue review capabilities that bind
case ID, generation, evidence digest, disclosure digest, reviewer root, expiry
and nonce. Define a recovery path for reviewer unavailability that cannot silently
release a disputed case. Test registrar/key rotation, correction fan-out to
offline recipients, cross-domain replay, coordinated reviewer compromise and
off-host monotonic anchoring.

Do not increase live capability before those controls exist and are evaluated
outside one host and administrator.
