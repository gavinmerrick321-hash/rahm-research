# Research roadmap

[RAHM Research](README.md) · [Eight-agent architecture](ARCHITECTURE.md) · [Failure registry](FAILURES.md)

**What evidence should change a decision when every reviewer agrees?** In [Genesis 3.7](Genesis-v3.7.md), allowing backup power erased a contradiction. In [AZ-W24](weekly/AZ-W24.md), tracing two witnesses to one source overturned the sender’s claim of success.

The studies below are proposals. They use local simulations and synthetic data. **Live deployment remains on hold.**

## Next · Can two recipients disagree without losing evidence?

Start with [F04](FAILURES.md#f04-a-false-success-report). Give two independently written recipients the same ordered events. Record what each saw and decided before comparing their answers. Then vary one condition per replay.

| Change | What to look for |
|---|---|
| Deliver a correction before its source, then replay it after a restart | Each recipient keeps the unresolved link and applies a valid correction at most once. |
| Give only one recipient evidence that two witnesses share a source | The record preserves both decisions and shows where the inputs diverged. Neither the sender nor a majority can erase the disagreement. |
| Interrupt the update that marks two incompatible corrections as conflicting | After recovery, both records show the conflict or both retain the previous complete state. A half-written pair is a failure. |

Publish the event stream, interruption points and both decision records. If the outcomes differ on identical inputs, save the shortest replay that still shows the difference.

## Then · Can a shared clock fool all eight workers?

In [F01](FAILURES.md#f01-three-false-histories), two outage monitors use the same calibration reference. Hold the capture histories fixed. Shift that reference across the start and end of the outage while keeping a separate record of the simulated times.

Compare the disputed files with the intervals the outage actually covers. Report any false contradiction, missed contradiction or change to `UNKNOWN`. Keep the backup-power and opposing-sensor cases as controls. Publish the first offset that changes each decision, or the full range tested if none does.

## Later · Does the copy warning generalize?

For [F02](FAILURES.md#f02-a-missed-copy), set aside new examples before revising the rule. Include copies with renamed tokens, genuinely separate captures and two logs drawn from a common upstream source. Run the original and revised rules on the same cases.

Report counts by source type, including missed copies, incorrect warnings and withheld decisions. Keep a concrete counterexample for every failure type observed.

## How to record a result

Use the [reproduction notes](METHODS.md#questions-for-independent-reviewers) to identify the exact inputs and software versions. Link the report and replay to the original failure ID. Preserve negative results and state which assumptions still matter. A passing [archive check](README.md#verification-and-scope) confirms that the published files match their recorded digests. Each research claim still needs a replay.
