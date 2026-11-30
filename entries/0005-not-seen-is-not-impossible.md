# Entry 0005: Not seen is not the same as not allowed

- **Theme:** Delivery
- **Applies to:** engineers, architects, reviewers

## What happened
A component told the system hosting it that it was free to split its work into pieces and handle them separately. A code comment justified this: across a sample of test runs, the host never did so. Later the host did split the work, the component produced wrong output for the pieces, and users saw blank results.

## Why it was missed
The evidence was real but it answered a different question. "Did the host ever do this in these runs?" is a fact about a sample. "May the host do this?" is a permission that covers everything the host will ever do. No finite number of non-events supports a permission.

## The rule
Any setting that gives another system discretion is justified by what your code can safely handle, not by what has been observed so far.

## How to check it
- Read the verbs. Evidence that says "did not", "has not yet" or "we never saw" cannot support a claim that says "may", "cannot" or "does not happen".
- Write the declaration from what the code can serve, then test the worst case the other system is allowed to send.
- Make refusals loud. If a component declines a request, it records why, because "it throws, so the caller will notice" fails when the caller is the host.
- Treat the lucky failure with suspicion: an error that blanks the output was the kind outcome. A quiet wrong answer would have shipped.

## Related entries
[0006](0006-count-the-right-unit.md)
