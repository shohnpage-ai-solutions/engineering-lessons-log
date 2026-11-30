# Entry 0008: A watcher must say what it is watching

- **Theme:** Delivery
- **Applies to:** engineers, operators, anyone who writes a wait loop

## What happened
A script waited for a build to finish by looking for a process with a certain name. It returned within a second, twice, while the build ran for several more minutes. The build had been started through a shortcut, so its command line never contained the name being searched for. The loop matched nothing and read "nothing" as "finished". A wrong diagnosis was then built on top of that false completion.

## Why it was missed
At the start of a wait, the thing being waited for is supposed to exist. A watcher that finds nothing at the start looks the same as one whose work has finished, and the output said neither.

## The rule
A watcher prints what it is watching for and how many matches it found on its first look, and treats zero matches at the start as an error.

## How to check it
- Print the pattern, and print the number of matches on the first poll.
- Prefer a signal that cannot be renamed away: a process ID recorded at launch, a lock file, the modification time of the output, or the shell's own wait.
- Test the watcher against a job you know is running before relying on it.
- Be wary of pattern kills for the same reason. Stop only the processes you started, by the ID you recorded.

## Related entries
[0002](0002-could-not-look-is-not-found-nothing.md), [0001](0001-a-success-message-is-not-a-result.md)
