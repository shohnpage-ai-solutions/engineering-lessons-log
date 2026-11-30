# Entry 0003: Prove the check can fail

- **Theme:** Verification
- **Applies to:** engineers, reviewers, test authors

## What happened
A fix for a visual bug came with a new test, and the test passed. Later someone undid the fix to see what would happen, and the test still passed. It had been written in the same sitting as the fix, never run against the broken version, and it checked something that was true either way.

## Why it was missed
A passing test feels like confirmation. The only version of the code that could have shown the test works was overwritten the moment the fix went in, so there was nothing left to compare against.

## The rule
A test counts as a control only if it has been seen to fail on the broken version, and that failure can be reproduced later.

## How to check it
- Save the failing test first and the fix as a separate saved version of the project (a "commit"), so the earlier version reruns the failure on demand.
- Where that is not possible, keep the old behavior in a clearly named copy that the test calls, or add a switch that injects the fault.
- When a report says a test "failed before the fix", it says where that can be seen in the same sentence, or says it cannot be reproduced.
- A checker is also unproven until you feed it a deliberate fault and watch it object.

## Related entries
[0002](0002-could-not-look-is-not-found-nothing.md), [0004](0004-run-the-whole-suite.md)
