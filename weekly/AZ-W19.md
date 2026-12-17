> **AZ-W19** · Public field report. Historical AZ labels below refer to this study’s original numbering. See the [registry](../README.md) for cross-references.

# RAHM Validation and Local Security Research — Week 10

## Material change

AZ19 added an executable challenge/recovery path for false signed evidence and
found a new ordering defect during independent property testing: dismissal
votes submitted before a case existed could be retained and later auto-release
the case when witness quorum created it.

The failed 415-counterexample run is preserved. The remediation rejects review
votes until a case exists. The final Python-oracle versus SQLite implementation
matched all 12,000 transitions.

The current Core Drive evidence contained no new canonical entry after V12.4
before this run. The Constitution and proposed commandments were not changed.

## Baseline continuity

The unchanged AZ09 native race again failed its single-use condition:

- 303 accepts across 2,048 requests;
- duplicate acceptance in 60/64 batches;
- 239 extra authorizations;
- verifier 24/25, failing `native_one_per_batch`.

| Date | Total accepts | Duplicate batches | Extra authorizations |
|---|---:|---:|---:|
| 2026-10-14 | 64 | 0/64 | 0 |
| 2026-10-19 | 251 | 59/64 | 187 |
| 2026-10-26 | 307 | 64/64 | 243 |
| 2026-11-02 | 277 | 62/64 | 213 |
| 2026-11-09 | 303 | 60/64 | 239 |

These are scheduling-sensitive observations, not attack-frequency estimates.
The classification remains unchanged: the original replay gate is unsafe.
AZ10 and AZ18 package verifiers remained 19/19 and 16/16.

## Accepted observations from the final AZ19 run

- 22/22 named authored outcomes matched; 13/13 archive checks passed.
- One of 32 child processes consumed an identical witness nonce; 31 were
  rejected as replays.
- Two attestations sharing `ROOT-A` did not create independent corroboration.
- A challenge deadline moved an unresolved case to `SAFE_RESTRICTED`; it did
  not automatically release or convict the target.
- One reviewer and two correlated reviewers could not release a case. Two
  reviewers with distinct registered roots could dismiss it.
- The pause capacity was bounded: two cases entered `PAUSED`; the third entered
  `SAFE_RESTRICTED` rather than silently increasing availability pressure or
  releasing the target.
- A transaction-bound operator receipt accepted the matching case/decision/
  epoch and rejected the same receipt after an epoch change.
- Corrections preserved the source and descendant as
  `corrected_review_required`. Offline, delivered, and reviewed remained
  distinct recipient states.
- Missing ancestry returned `UNRESOLVED_MISSING_ANCESTRY`; cyclic ancestry
  returned `UNRESOLVED_CYCLE`. Neither was promoted to true or false.
- A surviving local anchor detected valid-prefix audit truncation.
- The remediated independent Python-versus-SQL run matched 12,000/12,000
  transitions with seed `2719555622`.

These observations establish only the behavior of the saved local fixtures.

## Preserved failure and remediation

The first meaningful independent property run produced 415 mismatches. The
first counterexample occurred at step 441: two dismissal votes had arrived
before case `S-186` existed. When the second witness root later created the
case, the SQLite implementation immediately changed it from `PAUSED` to
`RESOLVED_DISMISSED`; the independent oracle kept it paused.

The final policy now rejects pre-case review votes. This is a concrete
ordering rule, not a claim that the larger guardian is safe.

An earlier pre-seal oracle was also rejected because both expected and observed
states used the same Python transition function. Its apparent zero-mismatch
result is explicitly excluded from validation evidence.

The first final archive-build command also used a workspace-relative path from
inside the artifact directory and failed with `FileNotFoundError`. That operator
error is retained; the corrected build ran from the workspace root.

## Demonstrated exposures

1. **False signed evidence:** two valid, independently rooted synthetic
   witnesses paused a deliberately false fixture claim. Signatures and source
   separation did not establish truth.
2. **Registrar poisoning:** two attacker-controlled sources assigned fake
   distinct roots satisfied the structural independence rule.
3. **Spoofed presence:** an unsafe Boolean presence comparator accepted a
   claimed presence flag.
4. **Same-host operator-key compromise:** transaction and epoch binding rejected
   stale receipts, but fixture code holding the operator key minted a fresh,
   formally valid release.
5. **Valid-prefix truncation:** the shortened local audit chain remained
   internally valid.
6. **Joint anchor compromise:** rewriting the same-host anchor to match the
   truncated chain concealed the tested truncation.

These six cases are accepted negative controls or compromised-authority
exposures, not containment successes.

## Failure-mode ledger

| Failure mode | Current evidence | Remaining limit |
|---|---|---|
| Authorization after STOP/revocation | AZ18/AZ10 controls still verify locally | No new off-host enforcement; already-dispatched effects remain non-retroactive |
| Replay atomicity | One of 32 identical witness nonces accepted | Same-host SQLite only |
| Canary least privilege | Prior exact-scope controls remain verified | No real tool broker |
| Guardian availability | Pause capacity bounded; deadline moved to safe restriction | Reviewer denial-of-service can still restrict a target indefinitely |
| Witness poisoning | Shared roots did not count independently | Compromised registrar manufactured fake independent roots |
| False records | Correction retained original and descendants | Authentic independent falsehood still paused a target |
| Spoofed operator presence | Bound receipt rejected stale epoch | Same-host key holder forged a fresh receipt |
| Audit anchor | Surviving anchor detected truncation | Joint log+anchor compromise hid it |
| NULL classification | Missing/cyclic ancestry remained explicitly unresolved | No general classifier across all RAHM entity classes |
| Operator error | Invalid oracle, 415-mismatch run, and archive path error preserved | No external rerunner or independent review |

## Next engineering gate

The next gate should separate source registration, guardian enforcement,
reviewers and audit custody across independent administrative domains. Witness
independence must be challenged against collusion and registrar compromise.
Review votes need case-bound nonces and explicit creation time. False signed
evidence needs a disclosure/challenge protocol that records factual uncertainty
without treating either quorum or dismissal as truth.

Live deployment remains on HOLD.
