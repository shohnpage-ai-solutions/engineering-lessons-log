# engineering-lessons-log

Short write-ups of problems caught, how they were found, and the rule adopted afterward.

**Who this is for:** project managers, team leads and engineers who want to learn from mistakes without making them first. Each entry takes about two minutes to read and needs no technical background beyond the idea of running a program or checking a number.

## Why this log exists

Most project failures are not dramatic. A report says "done" and it is not. A check passes because it could never fail. A number gets repeated until it sounds true. A handoff leaves out the one thing the next person needed. These are ordinary mistakes made by careful people, and they repeat because the lesson is rarely written down in a form someone else can use.

This log keeps those lessons short and practical. Every entry contains a rule you can apply and a check you can run.

## Entry format

Every entry has the same five parts:

1. **What happened.** The situation, in general terms.
2. **Why it was missed.** The reason a careful person did not catch it.
3. **The rule.** One or two sentences, usable without reading the story.
4. **How to check it.** Concrete steps, each able to fail.
5. **Related entries.** Where the lessons connect.

## Index by theme

### Verification
| Entry | Lesson |
|---|---|
| [0002](entries/0002-could-not-look-is-not-found-nothing.md) | Could not look is not the same as found nothing |
| [0003](entries/0003-prove-the-check-can-fail.md) | Prove the check can fail |
| [0004](entries/0004-run-the-whole-suite.md) | Verify a shared change with the whole set of tests |

### False successes
| Entry | Lesson |
|---|---|
| [0001](entries/0001-a-success-message-is-not-a-result.md) | A success message is not a result |

### Data
| Entry | Lesson |
|---|---|
| [0006](entries/0006-count-the-right-unit.md) | Count the right unit |
| [0007](entries/0007-source-the-number-that-saves-you-work.md) | Check first the number that saves you work |

### Delivery
| Entry | Lesson |
|---|---|
| [0005](entries/0005-not-seen-is-not-impossible.md) | Not seen is not the same as not allowed |
| [0008](entries/0008-a-watcher-must-say-what-it-watches.md) | A watcher must say what it is watching |
| [0011](entries/0011-read-only-means-read-only.md) | Read-only means read-only |

### Handoffs
| Entry | Lesson |
|---|---|
| [0009](entries/0009-write-handoffs-for-a-stranger.md) | Write handoffs for a stranger, and keep them current |
| [0010](entries/0010-a-brief-is-source.md) | A brief is source, and a verifier is not handed the answer |

## The rules at a glance

- Look at what was produced, not at what the tool said.
- "Could not check" and "checked and fine" must look different.
- A check is only a check if it has been seen to fail.
- Verify shared changes with the whole set of tests.
- Evidence that something did not happen is not permission for it to happen.
- Say what one unit of a number is before you quote it.
- Check first the figure that lets you skip work.
- A watcher says what it watches.
- Hand work on as if to a stranger.
- A command that says "check" must not change anything.

## Add a new entry

1. Copy [TEMPLATE.md](TEMPLATE.md) to `entries/NNNN-short-title.md`, using the next number.
2. Write it in general terms. Leave out names of people, clients, products and places, and any file paths or machine names.
3. Add it to the index above under one theme.
4. Run `python3 tools/check_entries.py` to confirm the format and the index.

## How these entries were written

Each entry describes a real kind of failure in general terms. Situations are simplified or combined, details are changed, and no figures from any real project are quoted. Where an entry gives a step to take, it is a recommendation, not a record of what any one team did.

## About the data

All example content in this repo is made up or generic. Nothing here comes from a real client, employer or person.

## Contact

Shohn Page, shohn.projectmanager@gmail.com

## License

MIT. See [LICENSE](LICENSE).
