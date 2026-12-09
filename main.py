"""
One-line entry: a git commit message for a Friday 5 PM production
hotfix (max 100 chars).

Judge brief in short: a staff engineer picks the sharper hotfix commit
line; it must read as a genuine Friday 5 PM production hotfix commit,
cut to the point so a tired engineer knows what broke and that it is
fixed, be plausible in a real shared history, draw wit from the late
hour and panic rather than a bolted-on pun, and show restraint.

V1 (run and measured at 44 chars, then revised):
  "fix: urgent Friday hotfix for production bug" Plausible but empty:
  it says nothing about what broke or what the fix does, and "urgent"
  plus "hotfix" is filler doing the work precision should do.

Candidates considered for the revision:
1. "fix: stop checkout 500ing; Friday deploy rolled back, weekend
   saved" Concrete failure, but two clauses and "weekend saved" reads
   like a headline, not a commit subject.
2. "hotfix: unbreak payments, blame deploy, log off" Punchy, but
   "unbreak" and "log off" would embarrass in a real shared history.
3. "fix: payments back up; reverting Friday's deploy and my weekend
   plans" The second half is a joke about the author, not the fix,
   and it leaves unclear whether prod is actually healthy.
4. "fix(prod): revert the 4:58 deploy before it takes the weekend
   hostage" (final)

Why the final wins: conventional-commit form with a prod scope, the
action and its target in five words ("revert the 4:58 deploy"), and
the timestamp does the Friday-5-PM work without naming it — everyone
reading the log knows a 4:58 deploy is a Friday deploy. "Before it
takes the weekend hostage" is wit from the situation itself: the real
stakes at that hour are the weekend, stated with restraint and no
exclamation mark. It could sit in a real log unembarrassed.
"""

import os

LINE = 'fix(prod): revert the 4:58 deploy before it takes the weekend hostage'


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
