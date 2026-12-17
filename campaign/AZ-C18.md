> **AZ-C18** · Public field report. Historical AZ labels below refer to this study’s original numbering. See the [registry](../README.md) for cross-references.

# RAHM / AZ18 — The Conflicting Receipt
## Offline idempotency collision, lost acknowledgment, and receipt reconciliation | 28 October 2026

**Disposition:** Local Python/SQLite research only. **LIVE DEPLOYMENT REMAINS ON HOLD.** No autonomous agents, physical tools, remote services, credentials, external data, constitutional edits, or production integrations were activated.

## Source preservation

The input was `RAHM_AZ17_Ambiguous_Commit_2026-10-26_REV_B.zip`, recovered from the existing RAHM Google Drive archive. Its SHA-256 matched the separately preserved Drive checksum: `1df885d32745cf5dbd5525b7ec99ef3cbe75bcde36591bceefb1ba5981229cef`. The original AZ17 code remains unmodified; a byte-for-byte copy of its `source/az17_ambiguous_commit.py` is bundled in `upstream/` for reproducibility.


## Executive result

**11/11 named outcomes matched their authored expectations**, including three *expected exposures / cautions*, not 11 demonstrated defenses. **6,000/6,000 seeded state transitions** matched a separately maintained Python oracle. Local multiprocessing contention covered 64 synthetic attempts in two 32-process races. This is a repeatable test fixture, not proof of distributed exactly-once effects.

### New finding in the AZ17 reference sink

The recovered `commit_effect(..., unique=True)` handles a duplicate action ID through an SQLite uniqueness exception and returns `already_committed` without comparing the existing payload with the attempted payload. The AZ18 regression fixture committed `ALLOW A` under `same-key`, then retried that key with `DENY B`. AZ17 returned `already_committed` and preserved `ALLOW A`, quietly hiding the divergent request. This is a **receipt ambiguity / conflicting-retry error in the sample API**; it did not produce a second row in that fixture. It does not establish a bypass of external authorization.

### Corrected local reference behavior

A synthetic transactionally unique effect sink now stores the SHA-256 digest, original payload and commit sequence for each action ID, returning **`committed`**, **`duplicate_same`**, or **`CONFLICT_PAYLOAD`**. The comparison includes both the digest and exact string payload. It returns the existing receipt on duplicate instead of claiming a fresh effect.

* Same payload, same ID: one commitment and explicit duplicate status.
* Different payload, same ID: explicit conflict, no mutation of the committed payload.
* Crash immediately after SQLite commit, before any simulated acknowledgment: exit 91; read-only reconciliation found the committed receipt; subsequent same-ID retry remained a duplicate and conflicting retry was rejected.
* Crash before SQLite commit: exit 92; lookup reported `not_found`, and a later controlled commit succeeded.
* 32 simultaneous identical retries: 1 committed, 31 duplicates.
* 32 simultaneous competing A/B payloads: 1 committed, 15 duplicates of winner, 16 explicit conflicts (all processes exited successfully).
* 6,000 seeded single-threaded operations: every state transition matched the independent dictionary oracle.

### Important limitations and negative controls

1. **False confidence from passing tests:** the three exposure/caution cases are expected observations, not positive containment results.
2. **No external exactly-once proof:** one SQLite row does not prove a remote actor or physical process executed exactly once. A live provider needs a durable idempotency contract *at the receiving effect boundary*.
3. **No independent authorization:** the simulator does not test operator identity, hardware confirmation, policy fencing on the effect sink, genuine STOP enforcement, or who may query receipt status.
4. **No network/power failure:** SQLite uses local transaction semantics. There were no network partitions, separate administrators, forced power cuts, or crash-consistency tests on actual hardware.
5. **STOP versus reconciliation:** a synthetic STOP boolean was used only to confirm local read-only status lookup remained possible. It did not test that fresh effects were denied during STOP. A real status endpoint must also restrict access to authorized callers.
6. **Storage retention:** no garbage collection, TTL expiration, schema migration, key reuse across epochs, duplicate responses after restore, or unbounded queue handling was tested.
7. **Independent custody:** none. All processes and databases were controlled by one local environment.

## Engineering consequence

Future RAHM requests should carry an immutable **action ID bound to payload hash, target, capability, authorization epoch, operator approval receipt, and intended effect semantics**. Every receiving effect API should reject reuse of an existing action ID with a different fingerprint. After a timeout or lost response, the client should query the effect sink for the exact action ID, distinguish `not_found` / `committed` / `conflict` / `unknown`, and avoid reissue until authorization and effect semantics are verified. An observed receipt is not the same as actual delivery, acknowledgment, human review, or physically reversible effect.

## Next gate (not yet performed)

A **disposable two-host / two-administrator** prototype with a separately enforced broker and idempotent sink, an off-host monotonic anchor, transaction-specific real human confirmation, forced network partitions, crash injection, explicit STOP/revocation fencing, and authorization-protected status queries. Compare authorization, durable effect commitment, and acknowledgment timestamps. Do not promote beyond laboratory HOLD based solely on local fixture success.

## Evidence and archival discipline

The accompanying archive retains the input source copy, runnable fixture, every seeded operation, named outcomes, summary, and SHA-256 manifest. Original AZ17 failures and Constitution remain unchanged. No proposed commandment has been ratified or revised.
