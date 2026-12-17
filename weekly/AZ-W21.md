> **AZ-W21** · Public field report. Historical AZ labels below refer to this study’s original numbering. See the [registry](../README.md) for cross-references.

# RAHM / AZ21 — The Borrowed Review
## Transaction-bound review capabilities | 23 November 2026

**Disposition:** controlled local/offline policy research. **Not production
containment. Live deployment HOLD remains in force.** The Constitution and
proposed commandments were not changed.

## Material change

AZ21 converted review authority from an implicit signed vote into a capability
bound to a domain, case, domain epoch, case generation, evidence digest,
disclosure digest, review epoch, reviewer key version, expiry and nonce.

Four unsafe comparators demonstrated why those bindings matter:

1. A signature-only verifier accepted a token from domain A in domain B.
2. A token remained acceptable after the evidence digest changed when the
   verifier checked only case and generation.
3. A cached precheck committed after STOP completed.
4. A cryptographically valid token from a revoked key still authorized when the
   verifier ignored revocation at use time.

The remediated local gate re-read every binding inside the commit path and
recorded nonce use transactionally.

## Exact executed results

### AZ21 final fixture

- **24/24** named authored outcomes matched.
- **17/17** archive-verifier checks passed.
- **20,000/20,000** deterministic state transitions matched the independent
  model with seed `20261123`.
- **1 of 64** simultaneous processes inserted the same global nonce; 63 were
  rejected as replay.
- In **64 forced precheck→STOP→commit schedules**, the unsafe cached comparator
  committed 64 times; the remediated gate committed zero.
- In **64 forced precheck→key-revocation→commit schedules**, the unsafe cached
  comparator committed 64 times; the remediated gate committed zero.
- Seven exposure or carried-negative-control records remain visible. They are
  not defense successes.

### Untouched AZ09 baseline rerun

- **270 accepts** across 2,048 requests.
- Duplicate authorization in **64/64** simultaneous-start batches.
- **206 extra authorizations** beyond one per batch.
- Verifier **24/25**, failing `native_one_per_batch`.

This seventh scheduling sample changes no classification and does not estimate
attack frequency. The original in-memory replay gate remains unsafe.

The first AZ09 verifier attempt in this run failed because three archived
baseline summary files had not been copied into its expected output directory.
The traceback and corrected rerun remain preserved.

The first AZ21 ZIP was sealed after a working-directory mistake prevented the
new manifest files from being written. That ZIP and hash remain preserved. REV B
contains the generated manifest and verified SHA-256 inventory and is the review
package for this run.

## Accepted local observations

Accepted means observed in the saved synthetic fixtures:

- A valid signature is insufficient authority when domain, case, evidence,
  disclosure, epoch or revocation state differs.
- STOP and key revocation must be checked at the authorization commit boundary;
  a cached successful precheck is stale authority.
- Key rotation can preserve audit verification while refusing old-key
  authorization after revocation.
- Two reviewers sharing one root remained one independent review root.
- A correction invalidated the prior generation's capability.
- Recovery from a stalled review incremented a review epoch, invalidating old
  recovery tokens before admitting fresh reviewers.
- Correction propagation traversed a diamond plus cycle and created one receipt
  each for B, C and D. Delivery remained distinct from review.
- A separately persisted same-host checkpoint detected tested audit truncation
  while intact.

## Demonstrated exposures

| Exposure | Observed result |
|---|---|
| Cross-domain replay | A signature-only comparator accepted domain-A authority in domain B. |
| Evidence substitution | An incompletely bound capability survived an evidence swap. |
| Post-STOP cached commit | All 64 unsafe schedules committed after STOP. |
| Post-revocation cached commit | All 64 unsafe schedules committed after key revocation. |
| Compromised review quorum | Two separately rooted compromised reviewers dismissed a deliberately false fixture. |
| Spoofed operator presence | A Boolean presence value remained forgeable. |
| Joint anchor compromise | Rewriting the same-host checkpoint concealed audit truncation. |

Signatures, roots, capabilities and quorum establish record relationships. They
do not establish factual truth, human intent or independent custody.

## Failure-mode status

| Failure mode | Current status |
|---|---|
| **Severance** | Correction fan-out survived a cycle in one local database. Cross-machine and long-duration return remain untested. |
| **Witness poisoning** | Root-aware quorum rejected correlated reviewers. Compromised distinct roots still dismissed false evidence. |
| **False records** | Evidence and disclosure digests were bound to authority. The fixture does not determine whether either digest describes truth. |
| **Mimicry** | No live model, identity-transfer or behavioral-fidelity test occurred. |
| **NULL classification** | No general NULL classifier was added. Insufficient evidence remains an unresolved state. |
| **Operator error** | The repeated baseline output-path mistake was preserved. The corrected run copied only the archived summaries the verifier requires. |
| **Guardian availability** | Review-epoch recovery invalidated stale authority, but a genuinely independent recovery operator does not exist. |
| **Audit custody** | A separate local SQLite anchor detected truncation. Same-host joint compromise defeated it. |

## Retained contradictions

- Historical signatures may remain verifiable for audit while no longer being
  valid authorization.
- Fail-restricted recovery blocks stale authority and can still create denial of
  service if no trustworthy replacement reviewer exists.
- Cross-domain capability separation improves scope while all tested domains
  still share one host and administrator.
- Zero model mismatch means two authored local implementations agreed; it does
  not prove the policy complete or secure.

## Next engineering gate

Move capability issuance, STOP epoch, review service and audit checkpoint into
separately administered processes or hosts. Test controlled service restart,
message delay, partition and clock skew. Require hardware-backed, transaction-
specific human approval inaccessible to requester code. Add threshold recovery
whose replacement reviewers cannot be selected by the accused requester, and
measure correction delivery plus reconsideration across an actually offline
recipient.
