# Entry 0010: A brief is source, and a verifier is not handed the answer

- **Theme:** Handoffs
- **Applies to:** project leads, anyone who directs other people or agents

## What happened
A group of helper agents were each given a brief that included a code snippet to use. The snippet reintroduced a known mistake into every file it was copied to, because every agent copied it faithfully. In a separate case, a brief asking a reviewer to check some work described the property under test ("this value is computed lazily"). The description was false, and the reviewer's attention went elsewhere.

## Why it was missed
Code in a brief is not reviewed the way a change is, yet it spreads with a multiplier, and mutual consistency across the copies reads as correctness. Describing the thing under test feels helpful, but it removes the reason to look at it.

## The rule
Treat any code in a brief as source that gets reviewed. A brief for a verifier states the question and what to examine, never the answer, and does not pass on the reasoning that produced the work.

## How to check it
- Prefer a pointer to an existing pattern over a pasted snippet. A pointer cannot drift from the real thing.
- Reread every verification brief and delete any sentence that asserts a property the verifier is meant to find.
- Do not carry the original justification into the verification brief, even as background. A stated reason quietly becomes the test the reviewer applies.
- Ask the verifier to state the standard it judged against. If that standard traces back to the brief, the finding is only consistency and is labelled that way.

## Related entries
[0009](0009-write-handoffs-for-a-stranger.md), [0003](0003-prove-the-check-can-fail.md)
