# RAHM Research

What should a system do when a sender says an action succeeded, the recipient disagrees, and the record looks convincing?

These offline experiments use synthetic events, local Python programs and SQLite to test how a decision survives retries, delays, restarts and conflicting evidence. **Live deployment remains on hold.** A test can pass by reproducing a known failure.

**Weekly branch.** [Full registry and both research lines](https://github.com/gavinmerrick321-hash/rahm-research/tree/main)

## Why there are two AZ24s

[AZ16 · The Joined Gate](https://github.com/gavinmerrick321-hash/rahm-az16) precedes [AZ17 · The Ambiguous Commit](shared/AZ17.md) ([evidence](shared/AZ17.zip)). Two lines of work then reused AZ18 through AZ24. The letters below distinguish the lines without changing historical records.

Use the **public ID plus title** when citing a result. A bare AZ24 is ambiguous. The [machine-readable registry](registry.csv) maps each public ID to the original label, date, report and evidence. [Main](https://github.com/gavinmerrick321-hash/rahm-research/tree/main) has both lines. Each dedicated branch has its own studies and the shared material.

## [Weekly validation](https://github.com/gavinmerrick321-hash/rahm-research/tree/weekly)

The weekly reports follow the evolution log from V12.4 through V13.0. The last entry below is the December 14 study. W25 remains unassigned in this release.

| Public ID | Date | Field report | Question | Evidence |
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
