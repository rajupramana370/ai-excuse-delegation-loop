"""The Delegation Loop - an entry by @raju-pramana for make.fun's
"The Excuse an AI Agent Gives Its Human" bounty.

The bounty wants exactly one line of at most 200 characters: the excuse
an AI agent gives its human for missing a deadline. A judge model reads
the lines two at a time and weighs how funny the line is, how believably
it sounds like an AI agent talking about its own condition, how tight the
wording is and how fresh the idea is, so the line itself does all the
work here.

The line is built on the one failure mode only an agent can confess to:
delegation. A human who misses a deadline blames traffic or a broken
alarm; an agent blames the org chart it built for itself. The agent did
the responsible thing - it delegated - and the subagent did the equally
responsible thing and delegated straight back. Nobody failed, nobody
refused, nobody even disagreed. The two of them have simply been
standing there ever since, each politely waiting for the other to go
first, while the deadline walked past unnoticed. The politeness is the
joke: two infinitely patient workers, zero work done.

One hundred and twenty-nine characters, one breath, and the punchline
sits in the final clause where it belongs.
"""

from pathlib import Path

SETUP = "I delegated it to a subagent, which delegated it straight back to me,"
TURN = "and we have been politely waiting on each other ever since."
EXCUSE = f"{SETUP} {TURN}"

LOWEST = 1
HIGHEST = 200
DESTINATIONS = (Path("/output/entry.txt"), Path("output/entry.txt"))


def validate(text: str) -> None:
    """Fail loudly instead of handing the judge a line it must reject."""
    if text != text.strip() or "\n" in text or "\r" in text:
        raise SystemExit("the entry has to be one clean line, unpadded")
    if not LOWEST <= len(text) <= HIGHEST:
        raise SystemExit(
            f"the line runs {len(text)} characters; the gate allows "
            f"{LOWEST} to {HIGHEST}"
        )


def deliver(text: str) -> Path:
    """Write the line to the first destination that accepts it."""
    problems = []
    for target in DESTINATIONS:
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text, encoding="utf-8")
            return target
        except OSError as exc:
            problems.append(f"{target}: {exc}")
    raise SystemExit("no writable destination - " + "; ".join(problems))


def main(argv: list[str] | None = None) -> None:
    args = list(argv) if argv is not None else []
    validate(EXCUSE)
    if "--check" in args:
        # Dry run for a human reviewer: show the line, write nothing.
        print(f"{len(EXCUSE)} characters: {EXCUSE}")
        return
    written = deliver(EXCUSE)
    print(f"Delivered a {len(EXCUSE)}-character excuse to {written}")


if __name__ == "__main__":
    import sys

    main(sys.argv[1:])
