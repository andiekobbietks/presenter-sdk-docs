# Board audit briefing narrations (2026-12-08)

## 01-overview

Board audit, 8 December. Both boards are clean. Presenter board: 62 items, 28 done, 8 in progress, 26 to do. Deep Research board: 50 items, 26 done, 3 in progress, 21 to do. Every open ticket on both boards now carries acceptance criteria: 31 of 31, and 23 of 23. No status drift anywhere. What remains is three decisions, one budget wait, and queued packets in order.

## 02-your-decisions

First, your three decisions. One: merge pull request 55, the ticket templates and gate, with the book articles riding inside it. Two: merge pull request 28, the Deep Research rates registry. Three: decide the stale drafts. Pull request 1, the public docs site, and pull request 2, relay authentication. For pull request 1, issue 48 holds the reconciliation: site fixes shipped through the public subtree are not on its branch. Merge it, supersede it, or close it, but do not leave it drifting.

## 03-budget-wait

Second, the budget wait. Bugs 44, 45 and 46, under epic 50, plus Deep Research issue 27, are all measured as the account Actions budget: jobs never start, so there is no code to fix. The reset date recorded on the tickets is the 1st of January 2027. Until then, local CI is the gate. Nothing to do here but wait, and keep the cause count at one per distinct failure.

## 04-queued-work

Third, the queued work, in order. Bug-proof MVP packets 9 to 13, then the post-MVP packets 14 to 22. Book chapters 3 to 6 and the foreword, stories 59 to 63. Deep Research roadmap epics 22 to 25. Providers test, issue 6, needs probe evidence attached before anyone closes it. And the browser build bug, a real defect, waiting for a fix run. That is the whole list. Nothing is broken in the bookkeeping. The next move is yours: say merge, and the boards update themselves.
