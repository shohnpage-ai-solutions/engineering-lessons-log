# Entry 0002: Could not look is not the same as found nothing

- **Theme:** Verification
- **Applies to:** engineers, reviewers, anyone who writes a checker or a search

## What happened
A sweep across many folders looked for one kind of file and reported none anywhere. Every folder gave the same empty answer. In fact a helper command, used to limit how long each search could run, did not exist on that machine. The command line printed an error that the script discarded, the search returned nothing, and nothing was read as "no matches". A later run with the helper replaced found files in several of the folders.

## Why it was missed
An empty result looks identical whether the search found nothing or never ran. The identical answers from very different folders were a clue, but nobody treated uniformity as suspicious.

## The rule
A check has three outcomes: found, not found, and could not look. They must look different in every report, and "could not look" is never treated as a pass.

## How to check it
- Before trusting an empty result, run the same search on something you know is there. If it cannot find that, it cannot be trusted to find nothing.
- Give "could not look" its own result code and its own wording, separate from "found a problem".
- When many different inputs return exactly the same answer, suspect the method before the data.
- Call helper tools by their full path and confirm they exist before relying on them. Do not discard their error output.

## Related entries
[0001](0001-a-success-message-is-not-a-result.md), [0008](0008-a-watcher-must-say-what-it-watches.md)
