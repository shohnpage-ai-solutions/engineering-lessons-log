# Entry 0006: Count the right unit

- **Theme:** Data
- **Applies to:** analysts, engineers, anyone who quotes a number from a log

## What happened
A report claimed a corrected figure for how many times a service was called for each request. The number could be reproduced exactly from a log with a text search. But the search counted log lines that mentioned a request, which included several lines per call and two separate counters mixed together. The true figure was far lower.

## Why it was missed
The number re-derived perfectly, which made it feel verified. Nobody asked what one unit of the count was.

## The rule
Before relaying a number, say in one clause what one unit of it is, and confirm the way it was extracted can only produce that unit.

## How to check it
- Treat a count taken from a log as a count of lines until shown otherwise.
- Compare the total of a distribution with the stated size of the sample. If they disagree, the method is counting something else.
- Use the program's own counter where one exists, and be sure it is not a running tally that is never reset.
- Sort a list before counting repeats. If repeats are only merged when they sit side by side, one item split across several places gets several small counts instead of one large one.
- Reproducing a number is not the same as verifying the measure behind it.

## Related entries
[0007](0007-source-the-number-that-saves-you-work.md)
