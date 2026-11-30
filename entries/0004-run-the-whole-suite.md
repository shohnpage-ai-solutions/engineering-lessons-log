# Entry 0004: Verify a shared change with the whole set of tests

- **Theme:** Verification
- **Applies to:** engineers, reviewers, project leads

## What happened
A change to shared code was checked with a hand-picked group of tests: the ones written for the change plus a few the author remembered. All passed, and the change was reported as verified. The regression sat in a test group that was not in the selection. Only a small part of the full suite had run.

## Why it was missed
Choosing which tests to run is itself a decision about what to check, and it was made by the person with the most faith in the change. The tests most likely to catch a regression are the ones the author did not write, because they hold assumptions the author does not.

## The rule
A change to shared code is verified by the whole set of tests, not a hand-picked part of it. A filtered run is a debugging convenience and is labelled as one.

## How to check it
- Run the full set of tests and quote its own total line (how many ran, how many passed) in the report, instead of paraphrasing it.
- Cite the run you actually did. Totals change over time, so never quote a remembered figure.
- If the full set of tests is too slow, say which parts were skipped and why, and do not use the word "verified".
- For shared code, also check each user of it in the configuration that reaches the change, comparing old behavior with new.

## Related entries
[0003](0003-prove-the-check-can-fail.md)
