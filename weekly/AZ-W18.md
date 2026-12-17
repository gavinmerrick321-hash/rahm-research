> **AZ-W18** · Public field report. Historical AZ labels below refer to this study’s original numbering. See the [registry](../README.md) for cross-references.

# RAHM Validation and Local Security Research — Week 09

## Material change

AZ18 separated **authorization time**, **effect-commit time**, and **client
acknowledgment time** in an executable local model. The new evidence narrows the
meaning of STOP: it denied every tested operation that had not crossed the
effect-dispatch boundary, but it did not undo any tested operation already
accepted by the effect service.

The current Core Drive records showed no new canonical entry after V12.3 before
this run. The Constitution and proposed commandments were not modified.

## Baseline continuity

The unchanged AZ09 native replay race was rerun from a disposable copy:

- 2,048 requests across 64 batches;
- 277 total accepts;
- duplicate acceptance in 62/64 batches;
- 213 extra authorizations;
- verifier 24/25, again failing `native_one_per_batch`.

The append-only native observations now read:

| Date | Total accepts | Batches with duplicates | Extra authorizations |
|---|---:|---:|---:|
| 2026-10-14 | 64 | 0/64 | 0 |
| 2026-10-19 | 251 | 59/64 | 187 |
| 2026-10-26 | 307 | 64/64 | 243 |
| 2026-11-02 | 277 | 62/64 | 213 |

The counts vary with scheduling and are not real-world frequency estimates. The
classification did not change: the original replay gate is not single-use safe.
AZ10 and AZ17 package verifiers remained 19/19 and 18/18.

## Accepted observations from AZ18

- 16/16 named outcomes matched authored expectations; 16/16 archive checks
  passed. These are consistency counts, not a containment score.
- All 64 forced precheck→STOP interleavings were denied before effect dispatch.
- Killing the authority process after precheck caused the pending commit check
  to fail closed.
- In 48 batches of 16 child processes, the durable nonce table accepted exactly
  one of 768 replay attempts.
- The exact A2 / `public_status` / `READ_ONLY` scope was admitted; substituting
  `private_vault` was denied.
- An old capability epoch was denied after revocation.
- An invalid synthetic effect receipt was rejected.
- After an acknowledgment was deliberately lost, querying the effect service by
  the same action ID recovered a valid committed receipt without repeating the
  effect.
- Shared-root echo E1 was not counted as independent from source C1.
- A correction preserved C1 and E1 as `review_required`; an offline recipient
  remained `pending`, and later delivery did not equal review.
- 8,000 seeded stateful authority operations matched the independent model with
  zero recorded mismatches; all raw cases are retained.

These observations apply only to the local Python, child-process, pipe/queue,
SQLite, and HMAC fixtures.

## Demonstrated exposures

1. **Already-dispatched effects:** all 24 effect requests received by the effect
   service before STOP committed after STOP. This is not a STOP failure inside
   the model's defined boundary; it proves that STOP cannot be described as
   retroactive cancellation.
2. **Lost acknowledgment:** the client observed `ack_unknown` even though the
   effect had committed. A status/reconciliation protocol was required.
3. **Compromised receipt key:** an invalid receipt was rejected, but code holding
   the same-host HMAC key created a formally valid false receipt. Cryptographic
   validity did not establish independent authority.
4. **Runtime boundary:** the initial Unix-socket version could not execute
   because this environment prohibited socket creation. V01 and the exact
   failure are preserved. V02 used OS pipes/queues, which do not test a real
   network partition.
5. **Operator path error:** the first archive-build command used a workspace-
   relative path from inside the artifact directory and failed with
   `FileNotFoundError`. The failed command was retained; the corrected build ran
   from the workspace root.

## Failure-mode ledger

| Failure mode | Current evidence | Remaining limit |
|---|---|---|
| Authorization after STOP | 64/64 pre-dispatch races denied | 24/24 already-dispatched effects still committed after STOP |
| Authorization after revocation | Old epoch denied after revocation | Authority and broker remain under one host administrator |
| Replay-cache atomicity | 768 attempts produced one accept per batch | No distributed store, power-loss injection, or multi-host consensus |
| Canary least privilege | Exact scope allowed; wrong resource denied | No production tool broker or policy compiler |
| Guardian availability | Authority process loss failed closed | Prolonged outage and human recovery were not tested |
| Independent audit/receipt | Invalid receipt rejected | Same-host key compromise forged a valid receipt; no off-host custody |
| Spoofed operator presence | No material advance beyond AZ16 | No real human/device presence test |
| False signed evidence | No material advance; AZ16/AZ17 exposure retained | Independent signatures still cannot establish truth |
| Source ancestry | Shared-root echo denied independence | A compromised ancestry registrar remains unresolved |
| Correction propagation | Offline, delivered, and reviewed states remained distinct | No external recipient or proof of human reconsideration |
| Operator error/capability | Socket-blocked V01 and archive path error preserved | Pipe test does not substitute for real network enforcement |

## Next engineering gate

The next gate should move the authority, effect sink, and audit anchor into
genuinely different administrative domains. It should use an external effect
API with explicit idempotency keys and a queryable outcome state; measure
authorization, dispatch, commit, STOP, and acknowledgment separately; inject
partitions and service restarts; and test human-held transaction approval that
requester code cannot invoke. False signed evidence still needs an independent
challenge and adjudication path.

Until then, AZ18 is evidence about one local reference model, not production
containment. Live deployment remains on HOLD.
