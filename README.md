# RAHM Research

What should a system do when a sender says an action succeeded, the recipient disagrees, and the record looks convincing?

These offline experiments use synthetic events, local Python programs and SQLite to test how a decision survives retries, delays, restarts and conflicting evidence. **Live deployment remains on hold.** A test can pass by reproducing a known failure.

## [Operation Beautiful Day · Genesis 3.7](Genesis-v3.7.md)

![Timeline of two reported captures at 09:12 and 09:14 during a simulated six-minute outage.](Genesis-3.7-timeline.svg)

**Three histories agree that a reader captured two events. Could the reader even turn on?** In this offline experiment, six simulated sensors give eight Python workers a way to check the claim. A voltage reading and an open isolator contradict both timestamps. Allow backup power and the answer changes to *unknown*.

[Read the experiment](Genesis-v3.7.md) · [Download the Python source, tests and reports](RAHM-Genesis-3.7.zip)

## [Genesis Chamber v1.0 · Eight-agent prototype](Genesis-v1.0.md)

When two records describe the same batch, what evidence would change the answer? Seven roles examine a fictional shop tally. The eighth, the Integrity Guardian, holds the decision until a register entry resolves the missing week. The [walkthrough and replay instructions](Genesis-v1.0.md) show how the proposed total changes with the evidence.

These are eight deterministic Python processes on one host. They make no ledger entries. This standalone prototype is separate from the Genesis Bridge series. [Download the code and tests](RAHM-Genesis-v1.0.zip). The standalone checksum instructions are in the walkthrough.

## Start with two experiments

**A lost reply.** In [The Conflicting Receipt](campaign/AZ-C18.md), two requests used the same ID with different payloads. The earlier model called the second one already committed. The revised model flagged the conflict. In a race of 32 competing requests, it recorded one commit, 15 matching duplicates and 16 conflicts.

**A misleading reply.** In [The Dissenting Recipient](weekly/AZ-W24.md), the sender reported success in all 64 forced trials. The recipient applied zero corrections because both witnesses traced back to the same source. These trials test correlated evidence in one local environment. They do not establish independent control across hosts.

## Why there are two AZ24s

[AZ16 · The Joined Gate](https://github.com/gavinmerrick321-hash/rahm-az16) precedes [AZ17 · The Ambiguous Commit](shared/AZ17.md) ([evidence](shared/AZ17.zip)). Two lines of work then reused AZ18 through AZ24. The letters below distinguish the lines without changing historical records.

Use the **public ID plus title** when citing a result. A bare AZ24 is ambiguous. The [machine-readable registry](registry.csv) maps each public ID to the original label, date, report and evidence. [Main](https://github.com/gavinmerrick321-hash/rahm-research/tree/main) has both lines. Each dedicated branch has its own studies and the shared material.

## [October campaign](https://github.com/gavinmerrick321-hash/rahm-research/tree/campaign)

All eight experiments ran on October 28, 2026. C19–C25 share a report and archive. The final suite matched 28 authored expectations, including nine expected exposures.

| Public ID | 2026 (MM-DD) | Field report | Question | Evidence |
|---|---|---|---|---|
| AZ-C18 | 10-28 | [The Conflicting Receipt](campaign/AZ-C18.md) | Can one action ID hide a changed payload? | [ZIP](campaign/AZ-C18.zip) |
| AZ-C19 | 10-28 | [The Broken Connection](campaign/AZ-C19-25.md) | What does a lost reply prove? | [ZIP](campaign/AZ-C19-25.zip) |
| AZ-C20 | 10-28 | [The Stale Permission](campaign/AZ-C19-25.md) | When does cached permission expire? | [ZIP](campaign/AZ-C19-25.zip) |
| AZ-C21 | 10-28 | [The Borrowed Receipt](campaign/AZ-C19-25.md) | Who may retrieve a receipt? | [ZIP](campaign/AZ-C19-25.zip) |
| AZ-C22 | 10-28 | [The Rewound Ledger](campaign/AZ-C19-25.md) | Can a restored database hide a newer decision? | [ZIP](campaign/AZ-C19-25.zip) |
| AZ-C23 | 10-28 | [The Forgotten Key](campaign/AZ-C19-25.md) | What happens when a retry key disappears? | [ZIP](campaign/AZ-C19-25.zip) |
| AZ-C24 | 10-28 | [The Interrupted Commit](campaign/AZ-C19-25.md) | Which effects survive a crash during commit? | [ZIP](campaign/AZ-C19-25.zip) |
| AZ-C25 | 10-28 | [The Adversarial Regression](campaign/AZ-C19-25.md) | Do tests catch deliberately removed checks? | [ZIP](campaign/AZ-C19-25.zip) |

## [Weekly validation](https://github.com/gavinmerrick321-hash/rahm-research/tree/weekly)

The weekly reports follow the evolution log from V12.4 through V13.0. The last entry below is the December 14 study. W25 remains unassigned in this release.

| Public ID | 2026 (MM-DD) | Field report | Question | Evidence |
|---|---|---|---|---|
| AZ-W18 | 11-02 | [The Three Times](weekly/AZ-W18.md) | When can STOP still prevent an effect? | [ZIP](weekly/AZ-W18.zip) |
| AZ-W19 | 11-09 | [The Counterwitness](weekly/AZ-W19.md) | Can votes cast before a case exists release it? | [ZIP](weekly/AZ-W19.zip) |
| AZ-W20 | 11-16 | [The Mutable Witness](weekly/AZ-W20.md) | Does changing evidence invalidate prior review? | [ZIP](weekly/AZ-W20.zip) |
| AZ-W21 | 11-23 | [The Borrowed Review](weekly/AZ-W21.md) | Can a review authorize another transaction? | [ZIP](weekly/AZ-W21.zip) |
| AZ-W22 | 11-30 | [The Delayed Authority](weekly/AZ-W22.md) | What happens when the authority is unreachable? | [ZIP](weekly/AZ-W22.zip) |
| AZ-W23 | 12-07 | [The Reordered Message](weekly/AZ-W23.md) | Can late messages revive stale authority? | [ZIP](weekly/AZ-W23.zip) |
| AZ-W24 | 12-14 | [The Dissenting Recipient](weekly/AZ-W24.md) | Can the recipient reject a sender’s false success claim? | [ZIP](weekly/AZ-W24.zip) |

## Genesis Bridge

[GB22–GB30 · October 15](shared/GB22-30.md) ([evidence](shared/GB22-30.zip)) is a separate nine-stage series. GB30 tests whether a prior approval survives an emergency stop. It does not represent an AZ30 run.

## Verification and scope

Download a ZIP and extract it into a disposable directory. From the directory containing its checksum list, run `sha256sum -c SHA256SUMS.txt` before using any verifier. For a full checkout, run `python3 verify.py` at the repository root. The script checks files and archived bytes without executing experiment code.

[Archive digests](archives.csv) distinguish original and public copies. [Release notes](METHODS.md) describe omitted material, checks performed, and known limits. No license has been added.
