# Entry 0001: A success message is not a result

- **Theme:** False successes
- **Applies to:** project leads, engineers, anyone who runs automated jobs

## What happened
A team ran an overnight job meant to produce a set of files and upload them. It printed "success" and ended with its usual "finished normally" code. In the morning the destination held fewer files than expected. In one run, the upload had been started in the background, so the status reported was that of the step that launched it, not of the upload itself. In another, a loop skipped its body because the environment lacked a feature the script relied on, so it did nothing and finished cleanly.

## Why it was missed
Both signals, the word "success" and a result code of zero (the usual "finished normally" signal), answer the question "did the program stop normally?" They do not answer "did the thing I wanted happen?" Nobody opened the output, because the message made opening it feel unnecessary.

## The rule
Success is established by looking at what was produced, never by what the tool said about itself.

## How to check it
- After every generate, convert, upload, deploy or render step, run one concrete check against the product.
- Write the expected count or size down before the run, then compare. Examples: count the files, open one, read back the uploaded object, request the page.
- When a step runs in the background, check the thing it produced, not the status of the command that started it.
- Treat "nothing was produced" as a failure even when the result code says it finished normally.

## Related entries
[0002](0002-could-not-look-is-not-found-nothing.md), [0003](0003-prove-the-check-can-fail.md)
