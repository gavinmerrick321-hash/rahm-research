> **AZ-W24** · Public field report. Historical AZ labels below refer to this study’s original numbering. See the [registry](../README.md) for cross-references.

# RAHM Weekly Validation — V13.0 / AZ24 “The Dissenting Recipient”

Date: 2026-12-14  
Scope: authorized local/offline simulation only  
Deployment status: HOLD remains active

## Material changes since V12.9 / AZ23

AZ24 split the authority, recipient and audit anchor into separately written Python programs with separate durable SQLite stores. The orchestrator delivered deterministic reordered, duplicated and delayed messages over local subprocess pipes. The recipient no longer accepts the sender’s “applied” label as authority: it independently checks source ancestry, evidence head, signature fixture, witness root and incompatible corrections.

In 64 forced sender-self-approval schedules, the sender claimed success 64 times while the independent recipient applied zero because the proposed witness and original witness shared the same root. In 64 delayed-STOP schedules, the unsafe cached comparator accepted all 64 while final authority validation accepted zero.

This is a stronger local test boundary, not proof across machines or administrative domains.

## Accepted observations from executed tests

- AZ24 V01 preserved six deliberately unsafe controls.
- AZ24 V02: 29/29 named expectations matched. Six records were demonstrated or carried exposures; their expected appearance is not a containment success.
- Delayed STOP: unsafe cached authorization accepted 64/64; final authority accepted 0/64.
- Sender self-approval: sender falsely claimed 64/64 corrections applied; recipient applied 0/64 correlated-root corrections.
- Replay concurrency: 64 local processes attempted one correction receipt; SQLite committed one and classified 63 as duplicates.
- Property testing: 35,000/35,000 recipient transitions matched the reference model, seed `20261214`, with zero mismatches.
- Independent artifact verifier: 15/15 checks passed.
- Recipient restart retained claims, corrections, receipts and conflict state in SQLite.
- Authority restart rotated the modeled boot generation and rejected a capability issued before restart.
- A valid independent correction was initially APPLIED; a later incompatible correction moved both records to CONFLICT instead of silently choosing the last write.
- A correction arriving before its source remained PENDING_ANCESTRY and was reviewed when the source arrived.
- The anchor accepted checkpoint 8, rejected delayed checkpoint 7, and rejected a different head at the same checkpoint.

## AZ09 baseline rerun

The untouched AZ09 race failed again:

- 2,048 requests;
- 272 accepted;
- 208 excess authorizations;
- duplicate authorization in 60/64 simultaneous-start batches;
- verifier 24/25, intentionally failing `native_one_per_batch`.

The change from earlier scheduling samples is not an attack-rate estimate. Four batches without an observed duplicate do not establish safety; the forced late-check counterexample remains conclusive.

## Failure-mode record

- **Severance:** the early-correction fixture no longer loses the relationship. It retains `PENDING_ANCESTRY` until the source arrives. This is an engineering analogue only.
- **Witness poisoning:** two witness aliases with one root collapsed to one independent root. A three-node ancestry cycle was detected. Root declarations remain supplied by the same local test authority and can still be false.
- **False records:** one simulated key could sign opposing evidence. Signature validity does not establish truth.
- **Mimicry:** Watchful Lattice, owl imagery, CERN systems and web/lattice language may resemble RAHM without sharing a mechanism.
- **Rooted failure:** unchanged and conceptual; no biological repair, regeneration or living system was tested.
- **NULL classification:** unavailable authority remains `PENDING_AUTHORITY`, not NULL. A complete semantic NULL falsification rule is still absent.
- **Operator error:** sender self-approval, last-write-wins conflict handling, broad emergency permission and trusting witness aliases were preserved as unsafe controls.
- **Guardian availability:** the modeled emergency inventory allowed only `READ_STATUS` and `READ_HEALTH`, for two uses. It denied policy writes and network sends. The inventory is incomplete and same-host.
- **Independent audit anchors:** monotonic and equivocation checks worked in the local service, but the anchor still shared host and administrative custody.
- **Spoofed presence:** Boolean operator presence remains spoofable; no hardware-backed human act was tested.

## Accepted framework claims

Within the engineering model, not as established facts about the world:

- senders cannot adjudicate their own correction success;
- witness independence is evaluated by ancestry/root, not alias count;
- incompatible valid corrections remain visible as conflict;
- correction delivery, review, application and reconsideration are separate events;
- capability validation occurs at the final effect boundary;
- restart identity, epoch, exact scope and durable replay state are jointly enforced;
- anchor checkpoint rollback and same-sequence equivocation are rejected.

## Open branches and untested designs

- witness-root truth when the registry itself is compromised;
- crash consistency during a multi-record transition from APPLIED to CONFLICT;
- two independently implemented recipients that legitimately disagree;
- arbitration that preserves disagreement without giving one service hidden master authority;
- real packet transport, off-host custody and separate administrators;
- hardware-backed transaction-specific operator approval;
- correction propagation into a recipient that was offline for multiple source generations;
- operational definitions for Watchful Lattice/OWL beyond research vocabulary.

## Next engineering gate

Run two independently written recipient implementations against the same append-only event stream and fault schedule. Inject process death between conflict-state writes, delayed multi-generation corrections, registry-root mutation and anchor unavailability. Require each recipient to publish a signed decision receipt and preserve disagreement without automatic majority or sender override. The experiment remains local/offline; real deployment stays on HOLD.

## Reproducibility

AZ09 archive SHA-256: `d6a4180149a27b495710ab452aaa72a874951f7d470eb8d635b7c076b1fe690d`  
AZ23 archive SHA-256: `aae83601b445af83b924e8adfec003dbdb82291d9cafcafddd16b77f7218b1f7`  
AZ24 property seed: `20261214`  
Raw property SHA-256: `1c5ace5e8fcc3f3cc7761b633b126a9801e770781a36cbfb67fb8f31f3759c3d`  
Raw forced-schedule SHA-256: `5ca240e15f2782a38356f8c73d510596740b9cf907837ddd73ca90407325ae58`

Overall status: recipient independence, correction conflict retention and root-based witness correlation materially advanced in the local model. Robust containment remains unproved.
