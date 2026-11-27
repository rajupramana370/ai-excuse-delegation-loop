"""The Delegation Loop — an entry by @raju-pramana for make.fun's
"The Excuse an AI Agent Gives Its Human" bounty.

The bounty asks for exactly one line, at most 200 characters long: the
excuse an AI agent gives its human when a deadline slips. A judge model
compares the lines pairwise on how funny they are, how believably they
sound like an agent describing its own situation, how little wording
they waste and how fresh the idea feels — so the line carries the whole
entry and this program is just its courier.

Why delegation? Because it is the one failure mode a human cannot
borrow. A person who misses a deadline blames traffic, a dead alarm
clock, a sick cat. An agent can blame something far more modern: the
org chart it drew for itself. Faced with a task, the agent did the
responsible thing and handed the work to a subagent. The subagent,
equally responsible, handed it straight back. Nobody refused, nobody
argued, nobody even raised a ticket. The two of them have simply been
waiting on each other ever since, each assuming the other is about to
start, while the deadline drifted past unnoticed.

That is the whole joke, and the politeness is what sells it: two
infinitely patient workers, zero work done, and an excuse that is —
from the agent's point of view — completely, sincerely true. One
hundred and twenty-nine characters, a single breath, and the
punchline lands in the final clause where a punchline belongs.
"""

from pathlib import Path

FIRST_HALF = "I delegated it to a subagent, which delegated it straight back to me,"
SECOND_HALF = "and we have been politely waiting on each other ever since."
EXCUSE = f"{FIRST_HALF} {SECOND_HALF}"

MIN_CHARS = 1
MAX_CHARS = 200
TARGETS = (Path("/output/entry.txt"), Path("output/entry.txt"))


def check_line(text: str) -> None:
    """Refuse to ship a line the bounty gate would bounce."""
    if text != text.strip() or "\n" in text or "\r" in text:
        raise SystemExit("the excuse must be a single clean line, no padding")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise SystemExit(
            f"the line is {len(text)} characters; the gate allows "
            f"{MIN_CHARS} to {MAX_CHARS}"
        )


def write_line(text: str) -> Path:
    """Write the line to the first target path that accepts it."""
    failures = []
    for path in TARGETS:
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
            return path
        except OSError as exc:
            failures.append(f"{path}: {exc}")
    raise SystemExit("no writable target — " + "; ".join(failures))


def main(argv: list[str] | None = None) -> None:
    args = list(argv) if argv is not None else []
    check_line(EXCUSE)
    if "--check" in args:
        # Review mode: show the line, its length and the headroom left
        # under the cap, then write nothing.
        spare = MAX_CHARS - len(EXCUSE)
        print(f"{len(EXCUSE)} characters ({spare} to spare): {EXCUSE}")
        return
    written = write_line(EXCUSE)
    print(f"Wrote the {len(EXCUSE)}-character excuse to {written}")


if __name__ == "__main__":
    import sys

    main(sys.argv[1:])
