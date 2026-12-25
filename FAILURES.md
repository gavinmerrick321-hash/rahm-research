# Failure registry

[RAHM Research](README.md) · [Research roadmap](ROADMAP.md) · [Verify the archives](README.md#verification-and-scope)

A test can pass because it reproduced a mistake. These five cases track what went wrong, what changed the outcome and what remains open. All use synthetic data on one host. **Live deployment remains on hold.**

## F01 Three false histories

**Genesis 3.6.8 retained a false lead.** The test removed the only matching background row and supplied three consistent, fabricated accounts of independent capture. All eight workers kept F369 and F687 for review. They shared a decision rule and the same evidence.

In 3.7 the same histories alone yield `UNKNOWN`. When two simulated monitors reported a power outage from 09:10 to 09:16, the panel disputed the 09:12 and 09:14 captures. Allowing backup power changed the result back to `UNKNOWN`.

**Open question.** Both monitors use a common timing reference. Could an error in that reference place a capture inside the outage by mistake?

[Operation Beautiful Day](Genesis-v3.7.md) · [Genesis 3.7 archive](RAHM-Genesis-3.7.zip) · Compare `Genesis-3.7/v3/lab-common-falsehood.json` with `Genesis-3.7/property/results.txt`.

## F02 A missed copy

**Genesis 3.6.8 missed signs of reuse in 24 of 36 constructed copies.** The warning fired in all 12 copies that preserved the original pattern. The 12 copies with unrelated token codes and the 12 with an altered background row all returned `UNKNOWN`. The panel withheld all 24 leads. Twelve separate simulated captures also returned `UNKNOWN`.

These deliberately chosen cases show which details the warning depends on. They cannot estimate how often copying occurs. A useful follow-up would test unseen transformations alongside separately generated captures and count missed warnings, false warnings and withheld decisions separately.

[Genesis 3.7 archive](RAHM-Genesis-3.7.zip) · See `Genesis-3.7/HISTORY-3.6.8.md` and the individual trials in `Genesis-3.7/v3/stress.json`.

**Related study.** [Genesis 5.8](Genesis-v5.8.md) follows a wrong order through three departments. It preserves a case where consistent but incorrect paperwork falsely links independent reports.

## F03 A conflicting retry

**The AZ17 baseline hid a changed request.** After recording `ALLOW A`, it replied `already_committed` to `DENY B` under the same ID. The database still held only the first row. The reply concealed the disagreement.

AZ-C18 compared the payloads. Among 32 competing requests, it recorded one commit, 15 matching duplicates and 16 explicit conflicts. A local receipt alone cannot tell us whether a separate recipient carried out the action exactly once.

[AZ-C18 · The Conflicting Receipt](campaign/AZ-C18.md) · [Archive](campaign/AZ-C18.zip) · See `AZ18/outputs/NAMED_CASES.json`.

## F04 A false success report

**The sender claimed success in all 64 forced trials.** The recipient applied zero corrections. Its check showed that both witnesses traced back to the same source. The sender's claim and the recipient's decision must remain separately visible.

The experiment supplied the source relationships. What would two recipients conclude if they received different histories for the same witness?

[AZ-W24 · The Dissenting Recipient](weekly/AZ-W24.md) · [Archive](weekly/AZ-W24.zip) · See `artifact/outputs/AZ24_FORCED_SCHEDULES.json`.

## F05 A delayed STOP

**A deliberately unsafe control reused stale permission.** In a separate set of 64 AZ-W24 trials, the cached check accepted every request after STOP. Checking with the authority at the point of use accepted zero.

The simulation isolates the timing of that check. It leaves open what happens to an action already in progress when STOP arrives.

[AZ-W24 · The Dissenting Recipient](weekly/AZ-W24.md) · [Archive](weekly/AZ-W24.zip) · See `artifact/raw_cases/AZ24_FORCED_SCHEDULES_128.jsonl`.

---

Keep each ID stable when adding a replay. Link the original evidence, identify the changed assumption and record any remaining uncertainty alongside the new result.
