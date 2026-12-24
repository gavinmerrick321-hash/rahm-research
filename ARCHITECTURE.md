# How the eight Genesis agents review a case

[RAHM Research](README.md) · [Replay Genesis v1.0](Genesis-v1.0.md) · [Explore Genesis 3.7](Genesis-v3.7.md)

**Does the photo add another 180 pounds?** In the [v1.0 shop tally](Genesis-v1/case.json), a loose sheet and a photo both name batch C. They agree on the weight. Neither gives the week.

## Genesis v1.0 · Seven reports and one decision

The [Python runner](Genesis-v1/chamber.py) checks the baseline and input, then starts eight processes on one host. Each receives the same case. The runner collects reports in [role order](Genesis-v1/baseline/roles.json). Only the Integrity Guardian receives the other workers’ reports.

```mermaid
sequenceDiagram
    participant R as Runner
    participant W as Agents 1–7
    participant G as 8 · Integrity Guardian
    R->>W: Start each with the case
    R->>G: Start with the same case
    W-->>R: 1 · Observation counts 1,680 lb
    W-->>R: 2 · Contradiction flags C's missing week
    W-->>R: 3 · Causality suggests a 180 lb duplicate
    W-->>R: 4 · Translation maps hamburger to beef
    W-->>R: 5 · Provenance links both copies of C
    W-->>R: 6 · Simulation bounds the total at 1,240–1,420 lb
    W-->>R: 7 · Adversarial Review checks for conflicting copies
    R->>G: Forward all seven reports
    alt A check fails or a question remains
        G-->>R: HOLD with reasons
    else All checks clear
        G-->>R: READY_FOR_REVIEW with proposed pounds
    end
```

### What changes the answer?

Compare the [first output](Genesis-v1/before.json) with the [reviewed output](Genesis-v1/after.json). **All seven reports stay the same.** The Guardian also reads the case itself, where a [register entry](Genesis-v1/reviewed.json) now assigns C to the prior week.

| Evidence about batch C | Guardian’s result |
|---|---|
| Two copies, week unknown | `HOLD` · Check the original register |
| Register says prior week | `READY_FOR_REVIEW` · 700 + 540 = 1,240 lb |
| Register says current week | `READY_FOR_REVIEW` · 700 + 540 + 180 = 1,420 lb |
| STOP flag set, even with a matching entry | `HOLD` · No proposed total |

The [scenario tests](Genesis-v1/test_chamber.py) exercise all four cases. The runner trusts supplied batch IDs and register labels. A false label can mislead it. Invalid inputs or worker failures can abort a run before the Guardian returns a decision. The action list stays empty and nothing posts to a ledger.

## Genesis 3.7 · A second round of review

[Operation Beautiful Day](Genesis-v3.7.md) asks whether a reader could have captured two events during a simulated outage. In the [3.7 archive](RAHM-Genesis-3.7.zip), `oversight.py` gives Adversarial Review the first six reports and the Guardian all seven. Then all eight workers receive the complete set and can challenge the Guardian’s findings. They share the same physical checks in `property_review.py`.

Allow backup power and the reported captures go from physically contradictory to **unknown**. Eight workers can agree while relying on the same assumption. Both experiments use deterministic Python and synthetic data. Live deployment remains on hold.
