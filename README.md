# RAHM Research

[![Archive integrity on main](https://github.com/gavinmerrick321-hash/rahm-research/actions/workflows/verify.yml/badge.svg?branch=main&event=push)](https://github.com/gavinmerrick321-hash/rahm-research/actions/workflows/verify.yml)

What should a system do when a sender says an action succeeded, the recipient disagrees, and the record looks convincing?

These offline experiments use synthetic events, local Python programs and SQLite to test how a decision survives retries, delays, restarts and conflicting evidence. **Live deployment remains on hold.** A test can pass by reproducing a known failure.

[Eight-agent architecture](ARCHITECTURE.md) · [Failure registry](FAILURES.md) · [Research roadmap](ROADMAP.md) · [Verify the archives](#verification-and-scope)

## [Genesis 5.8 · Three departments, one wrong order](Genesis-v5.8.md)

Cutting, dispatch and billing agreed. Where did the order change? [Follow the three records by hand](Genesis-v5.8.md#a-trace-you-can-check-by-hand) and see when a shared paper trail can mislead the reviewers. This is a research note with a synthetic example. The verified archive catalogue is unchanged.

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

The [GitHub Actions workflow](.github/workflows/verify.yml) runs on pushes and pull requests to `main`. It requires the full set of 13 archives and runs the verifier’s regression and tamper tests. The badge shows the latest push result on `main`. Click it for the logs.

From a trusted checkout, run one command at the repository root with Python 3.9+ (standard library only).

```bash
python3 verify.py
```

The verifier chooses the layout from the study folders. To require a specific layout, use `python3 verify.py --profile main`, substituting `campaign` or `weekly` for a dedicated branch. This also works without Git metadata.

| Layout | Archives checked | Payload files |
|---|---:|---:|
| `main` · both lines, shared material and both standalone Genesis releases | 13 | 552 |
| `campaign` · campaign and shared material | 4 | 142 |
| `weekly` · weekly and shared material | 9 | 164 |

The verifier checks the pinned [archive catalogue](archives.csv) and folder checksum lists, the listed field reports, each public ZIP's SHA-256 and its complete internal inventory. Counts exclude the checksum list itself. Historical original hashes remain for comparison with private copies.

On `main`, the two published Genesis hashes are pinned separately in `verify.py`. Both releases are required. Their inventories cover 13 and 253 files respectively. The listed files and checksum list in `Genesis-v1/` must also match the v1.0 ZIP.

Success prints the totals and returns zero. A mismatch returns a nonzero status. Check the reported path against a trusted copy before updating any pins.

For the verifier's regression and tamper tests, run `python3 -B -m unittest -v test_verify`. Tests use temporary copies and in-memory ZIPs.

Verification runs offline without extracting files or running experiment code. It checks integrity relative to the trusted verifier. It cannot establish authorship, independently validate results or authorize operational use. **Live deployment remains on HOLD.**

For an individual download, first compare its SHA-256 with the public digest in the catalogue or Genesis walkthrough. After extraction in a disposable directory, run `sha256sum -c SHA256SUMS.txt` from the directory containing the list.

[Release notes](METHODS.md) describe omitted material, checks performed, and known limits. No license has been added.
