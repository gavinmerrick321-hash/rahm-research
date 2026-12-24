# Operation Beautiful Day

**Genesis Chamber 3.7** · 20 December 2026 · Offline simulation

![Two claimed captures fall inside the simulated outage.](Genesis-3.7-timeline.svg)

At 09:12 and 09:14, a yard reader reportedly captured two events. Three histories agree. In the previous experiment, all eight workers kept the lead. This time we hold those histories fixed and ask a different question. **Was the reader able to operate?**

[Download Genesis 3.7](RAHM-Genesis-3.7.zip) · [Back to RAHM Research](README.md)

## One assumption changes the outcome

| Replay | What changes | What the panel can say |
|---|---|---|
| No sensors | The three histories stand alone | Unknown |
| Six-minute outage | The reader supply measures 0.02 V and a separate monitor reports an open isolator | Both captures conflict with the physical model |
| Outage ends at 09:14 | Only the 09:12 capture is fully inside the outage | Only F687 conflicts |
| Backup power allowed | The measured line is no longer the only supply | Unknown |
| Reader indicator lit | The indicator disagrees with the outage monitors | Sensor conflict |

The strongest result depends on a fixed reader that records events as they happen and has no alternate supply. The outage is a designed test condition. The experiment cannot establish intent.

## Inside the replay

The gate monitor checks the first reader. Two monitors observe the yard circuit through different instruments and clocks. Two temperature readings adjust the timing of a simulated acoustic pulse. A sixth node watches a status light. A dark light alone cannot settle the question.

Each event occupies its full reported minute, with two seconds of tolerance on either side. Both outage monitors must cover that entire window. The eight deterministic processes share one host and one decision rule. Their agreement cannot substitute for independent observations.

## Run it locally

Tested on Linux with Python 3.12. Extract the archive in a fresh directory and run the following commands.

```bash
cd Genesis-3.7
sha256sum -c SHA256SUMS.txt
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 -B -m unittest -v test_property
```

The seven property tests cover 14 conditions and additional checks. Run `python3 -B -m unittest -v` for the full 94-test suite. All 94 passed locally, including tests designed to reproduce earlier failures.

Start with `property/results.txt`. Compare `property/outage.json` with `property/backup.json`. The simulation is in `property_lab.py` and the decision rule is in `property_review.py`. Running the simulation again replaces report files, so use a scratch copy.

## Verification

The ZIP includes the full Python source, archived inputs, replay reports and earlier experiments. The public copy adds the project title and dependency file, removes a personal attribution and refreshes the inventory. On `main`, [`python3 verify.py`](README.md#verification-and-scope) checks this ZIP and its inventory directly from the repository root.

ZIP SHA-256

```text
6bc78b22759ee55e90e9ecfb47f3e76487b262a84e24e5d3e418363e72610801
```

All data is synthetic. No live property measurements or external actions were involved. Live deployment remains on hold.
