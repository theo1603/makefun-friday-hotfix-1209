"""One commit subject for the Friday deploy nobody wanted.

A good hotfix subject has to read like it was typed by someone who
is already looking at the clock. It needs the action, the target,
and a hint of stakes, all inside a hundred characters.

Candidates I weighed before settling on a draft:

1. "fix: urgent production rollback"
   Accurate and dead on arrival. It could belong to any week of the
   year, and Friday is the whole point of the joke.

2. "hotfix: undo the deploy before the weekend starts"
   Better, because the weekend gives it a deadline with feelings.
   But "undo" is vague, and there is no timestamp to make it sting.

3. "fix(prod): revert deploy, go home"
   Short and punchy. The trouble is it sounds pleased with itself,
   when the real mood is relief mixed with mild panic.

4. "revert: the 4:58 deploy was a mistake"
   The specific time does a lot of work here. Still, it explains
   after the fact instead of sounding like an order given in haste.

5. "fix(prod): roll back Friday's last bad idea"
   I like the voice, but "last bad idea" is a wink that costs
   characters better spent on what actually happens next.

Conventional-commit shape matters because the format itself is part
of the humour: a tidy prefix wrapped around a very untidy moment.
The scope should say prod, the verb should be revert, and the tail
should explain why waiting until Monday is not an option.

My draft used the timestamp and the weekend, the two details that
make this Friday rather than any other day. I then sharpened the
tail so the deploy threatens to take the weekend hostage, which
turns the revert into a rescue instead of routine maintenance.

Either way it stays well under the character gate, so clarity wins
over squeezing out one more abbreviation.
"""

LINE = "fix(prod): revert the 4:58 deploy before it takes the weekend hostage"


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
