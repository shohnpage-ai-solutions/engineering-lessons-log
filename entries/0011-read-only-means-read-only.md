# Entry 0011: Read-only means read-only

- **Theme:** Delivery
- **Applies to:** engineers, operators, anyone who runs commands for others

## What happened
A command described as "a check" also moved a file out of its place. For a short time the machine had no working copy of the program it was meant to be checking. The description said look. The command also changed something.

## Why it was missed
The change was folded into the same line as the checks, and the description was written before the command was finalized and never reread.

## The rule
A command labelled as a check, a read or a look contains no writes. A change is its own command, described by what it changes.

## How to check it
- Before running a command, reread it against its description.
- Look for moves, deletes, copies onto live locations, redirects that write, in-place edits, installers, and anything that starts or stops a service.
- Never hide a change behind "ignore errors" syntax.
- If a step both checks and changes, split it in two, and say which is which.

## Related entries
[0001](0001-a-success-message-is-not-a-result.md)
