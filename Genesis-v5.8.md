# Genesis 5.8 · Three departments, one wrong order

[RAHM Research](README.md) · [F02 · A missed copy](FAILURES.md#f02-a-missed-copy) · [Research roadmap](ROADMAP.md#later--does-the-copy-warning-generalize)

December 24, 2026 · Synthetic records · Observation only

Cutting, dispatch and billing all reported that a bulk order was off. The receiving slip said it was booked. Where did the story change?

## A trace you can check by hand

In case `edit-0001`, follow the parent references backward from the three department records. All document IDs, people, bookings and messages are fictional. The table shows the three paths relevant to the question.

| Start | Report | Recorded parents, nearest first |
| --- | --- | --- |
| Cutting D54276 | No bulk booked | D19213 → D62488 → D39754 → D80065 → D82443 |
| Dispatch D10915 | No bulk booked | D39533 → D80065 → D82443 |
| Billing D11425 | Skip bulk prep | D35596 → D90602 → D33874 → D80065 → D82443 |

Every entry on these paths means “no bulk order” except D82443. Receiving recorded “Bulk booked” there. The scheduling work list D80065 first said “Skip bulk prep.” The three departments inherited that same change. The simulated order arrived.

If three separate workers each mistranscribe one correct booking, they share a root but have three different origins for the error. Genesis tested that case separately. It made no judgment about anyone's intent.

## What the test could establish

The rule followed explicit references or unique transfer receipts between records. Each document used one of ten predefined phrases. A missing link, conflicting evidence, ambiguous receipt or cycle left the case unresolved. For an exact result all three reported origins had to match the generator's private record.

In 1,024 mixed cases, 481 had three agreeing reports that were wrong at the time of the booking. The table covers those 481 cases only.

| Actual origins of the false reports | All three traced correctly | At least one wrong attribution | Unresolved | Total |
| --- | ---: | ---: | ---: | ---: |
| One source | 115 | 19 | 57 | 191 |
| Two sources | 67 | 2 | 26 | 95 |
| Three sources | 113 | 16 | 66 | 195 |
| Total | 295 | 37 | 149 | 481 |

Across all 1,024 cases, 615 had exact origins, 79 had an incorrect attribution and 330 remained unresolved. In 42 of the 79 errors, the number of origins was right but the identities were wrong. The generator deliberately included missing, conflicting and misleading links. These counts do not estimate real workplace rates.

## Failure worth preserving

In a separate stress test, three independent reports each had a consistent but incorrect trail to the same unrelated entry. The rule merged them in all 256 cases. Agreement between two records derived from the same faulty filing process can preserve an error. An independently retained record of the original handoff would help test the link.

This study addresses the question raised by F02 using a different task and different inputs. It cannot measure improvement over Genesis 3.6.8. Eight Python workers split the cases and one sequential pass reproduced their outputs. Two governors recorded recommendations only. This note provides a hand-checkable example and aggregate observations. The full implementation and trial archive are outside this release. **Live deployment remains on hold.**
