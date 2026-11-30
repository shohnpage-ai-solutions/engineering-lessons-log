# Entry 0008: A watcher must say what it is watching

- **Theme:** Delivery
- **Applies to:** engineers, operators, anyone who writes a script that waits for another job to finish

## What happened
A script waited for a build to finish by looking for a process with a certain name. It returned within a second, twice, while the build ran for several more minutes. The build had been started through a shortcut, so its command line never contained the name being searched for. The loop matched nothing and read "nothing" as "finished". A wrong diagnosis was then built on top of that false completion.

## Why it was missed
At the start of a wait, the thing being waited for is supposed to exist. A watcher that finds nothing at the start looks the same as one whose work has finished, and the output said neither.

## The rule
A watcher prints what it is watching for and how many matches it found on its first look, and treats zero matches at the start as an error.

## How to check it
- Print the pattern, and print the number of matches on the first poll.
- Prefer a signal that cannot be renamed away: the job's ID number recorded when it started, a marker file the job leaves while it runs, the time the output was last changed, or the command line's own wait command.
- Test the watcher against a job you know is running before relying on it.
- Be wary of stopping jobs by matching part of their name, for the same reason. Stop only the jobs you started, using the ID you recorded.

## Related entries
[0002](0002-could-not-look-is-not-found-nothing.md), [0001](0001-a-success-message-is-not-a-result.md)
