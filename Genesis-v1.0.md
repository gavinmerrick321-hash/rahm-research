# [Download Genesis Chamber v1.0](RAHM-Genesis-v1.0.zip)

ZIP SHA-256 `c22252ea0ab937cb8a62e5b5aa4afb61ce68d34a3803e2bf83f4f3029d4b689f`

After extraction, run `sha256sum -c SHA256SUMS.txt` inside `Genesis-v1/`. On `main`, [`python3 verify.py`](README.md#verification-and-scope) checks this ZIP and its inventory directly from the repository root.

# RAHM Genesis Chamber v1.0 | The extra 440 pounds

Offline scenario prototype • 17 December 2026 • live deployment on HOLD

A fictional shop wants this week's ground beef total. Someone sums every line and gets 1,680 lb. A reviewer thinks it should be closer to 1,200. Neither opinion determines the outcome.

| Record | Pounds | What the chamber sees |
|---|---:|---|
| Sheet A | 700 | Current beef |
| Sheet B | 540 | Current hamburger, mapped to beef for this exercise |
| Loose C | 180 | Beef, week missing |
| Photo C | 180 | Same batch C, same missing week |
| Sheet D | 80 | Pork |

Observation keeps all five records. Contradiction flags the missing week. Causality proposes a duplicate, Translation separates pork, and Provenance groups the two C records by their supplied batch ID. Simulation computes 1,240 or 1,420. Adversarial Review asks whether another photograph can date C. The Integrity Guardian withholds a single answer.

In reviewed.json a fictional register entry assigns C to last week. The result is 1,680 − 80 pork − 180 duplicate − 180 prior week = 1,240 lb proposed for human review. Change prior to current in the review field to get 1,420. Set stop to true to withhold the answer in either case. Nothing writes to a ledger.

## Replay from the extracted folder

Tested with Linux, Python 3.12.16 and cryptography 50.0.0. Use a virtual environment with that dependency installed. Installation may need internet access. Runs use local data only.

    python3 chamber.py
    python3 chamber.py reviewed.json
    python3 -m unittest -v

Compare with before.json, after.json and tests.txt. Process IDs and elapsed times vary. Row fields are record ID, batch ID, positive whole pounds, product and week. Use unique record IDs and a shared batch ID for copies. Only one review per fixture is supported. Invalid input or worker failure can abort the run without a decision.

## Scope and evidence

The original v0.2 code, roles, signed manifest and reset guide are in baseline/. Run python3 baseline/genesis.py on a disposable copy to repeat its separate lifecycle tests. This overwrites baseline/genesis_results.json, which contains the v0.2 rerun for this package. The signature covers only the original code and roles. Its key ships with the bundle.

The new runner verifies the old baseline and uses its role names. It starts eight fresh deterministic child processes. Roles 1–7 analyze the same fixture. Role 8 receives their reports. The v0.2 Sector Zero lifecycle controls were tested separately and do not supervise the new runner. STOP here is a fixture flag, not a physical interrupt. There are no live models or external actions.

Batch IDs and register labels are trusted inputs. A fabricated matching label could fool this demo. It cannot authenticate witnesses, read photographs, verify weights or establish independent oversight. All processes share a host. These are authored examples, not independent validation. No operational use or automatic posting is authorized.
