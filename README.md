# RAHM Research

What should a system do when a sender says an action succeeded, the recipient disagrees, and the record looks convincing?

These offline experiments use synthetic events, local Python programs and SQLite to test how a decision survives retries, delays, restarts and conflicting evidence. **Live deployment remains on hold.** A test can pass by reproducing a known failure.

**Campaign branch.** [Full registry and both research lines](https://github.com/gavinmerrick321-hash/rahm-research/tree/main)

## Why there are two AZ24s

[AZ16 · The Joined Gate](https://github.com/gavinmerrick321-hash/rahm-az16) precedes [AZ17 · The Ambiguous Commit](shared/AZ17.md) ([evidence](shared/AZ17.zip)). Two lines of work then reused AZ18 through AZ24. The letters below distinguish the lines without changing historical records.

Use the **public ID plus title** when citing a result. A bare AZ24 is ambiguous. The [machine-readable registry](registry.csv) maps each public ID to the original label, date, report and evidence. [Main](https://github.com/gavinmerrick321-hash/rahm-research/tree/main) has both lines. Each dedicated branch has its own studies and the shared material.

## [October campaign](https://github.com/gavinmerrick321-hash/rahm-research/tree/campaign)

All eight experiments ran on October 28, 2026. C19–C25 share a report and archive. The final suite matched 28 authored expectations, including nine expected exposures.

| Public ID | Date | Field report | Question | Evidence |
|---|---|---|---|---|
| AZ-C18 | 10-28 | [The Conflicting Receipt](campaign/AZ-C18.md) | Can one action ID hide a changed payload? | [ZIP](campaign/AZ-C18.zip) |
| AZ-C19 | 10-28 | [The Broken Connection](campaign/AZ-C19-25.md) | What does a lost reply prove? | [ZIP](campaign/AZ-C19-25.zip) |
| AZ-C20 | 10-28 | [The Stale Permission](campaign/AZ-C19-25.md) | When does cached permission expire? | [ZIP](campaign/AZ-C19-25.zip) |
| AZ-C21 | 10-28 | [The Borrowed Receipt](campaign/AZ-C19-25.md) | Who may retrieve a receipt? | [ZIP](campaign/AZ-C19-25.zip) |
| AZ-C22 | 10-28 | [The Rewound Ledger](campaign/AZ-C19-25.md) | Can a restored database hide a newer decision? | [ZIP](campaign/AZ-C19-25.zip) |
| AZ-C23 | 10-28 | [The Forgotten Key](campaign/AZ-C19-25.md) | What happens when a retry key disappears? | [ZIP](campaign/AZ-C19-25.zip) |
| AZ-C24 | 10-28 | [The Interrupted Commit](campaign/AZ-C19-25.md) | Which effects survive a crash during commit? | [ZIP](campaign/AZ-C19-25.zip) |
| AZ-C25 | 10-28 | [The Adversarial Regression](campaign/AZ-C19-25.md) | Do tests catch deliberately removed checks? | [ZIP](campaign/AZ-C19-25.zip) |

## Genesis Bridge

[GB22–GB30 · October 15](shared/GB22-30.md) ([evidence](shared/GB22-30.zip)) is a separate nine-stage series. GB30 tests whether a prior approval survives an emergency stop. It does not represent an AZ30 run.

## Verification and scope

Download a ZIP and extract it into a disposable directory. From the directory containing its checksum list, run `sha256sum -c SHA256SUMS.txt` before using any verifier. For a full checkout, run `python3 verify.py` at the repository root. The script checks files and archived bytes without executing experiment code.

[Archive digests](archives.csv) distinguish original and public copies. [Release notes](METHODS.md) describe omitted material, checks performed, and known limits. No license has been added.
