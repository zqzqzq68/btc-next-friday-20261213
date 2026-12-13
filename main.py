"""One exact Bitcoin call for Friday 18 December 2026, with its reason.

The market backdrop when this was written, Sunday 13 December 2026:
spot was near $47,731 after a violent week. The Federal Reserve raised
rates by a quarter point on Wednesday 9 December, Bitcoin dropped from
a $50,432 open on 10 December to a $45,649 low on 11 December, and the
weekend rebound stalled twice just under $48,288.

The flow picture is the deciding input. U.S. spot Bitcoin ETFs finally
snapped a six-week outflow streak with about $571 million of weekly
inflows, but every dollar of that arrived Monday to Wednesday. After
the rate hike the funds lost $41 million on Thursday and $197 million
on Friday, $238 million in two sessions. A relief bid that is already
leaving again, into a level sellers defended twice, is not a bid that
carries price through resistance by Friday. It points the other way:
a drift back toward the middle of the post-hike range, below spot but
above the panic low, as the remaining relief longs trim into thin
weekend-to-weekday liquidity.

So the call is $46,850: exact, checkable against the Friday print,
and tied to one mechanism rather than a mood.
"""

from pathlib import Path

CALL = (
    "$46,850 on Friday Dec 18: ETF inflows rolled over after the Fed "
    "hike, $238M out Thu-Fri, leaving no bid under $48,288 resistance."
)

OUTPUT_PATH = Path("/output/entry.txt")
FALLBACK_PATH = Path("entry.txt")
MAX_CHARS = 160


def render() -> str:
    """Return the single line, refusing anything the gate would reject."""
    line = CALL.strip()
    if not line:
        raise ValueError("the call must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("the call must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"the call is {len(line)} chars, over {MAX_CHARS}")
    if "$" not in line:
        raise ValueError("the call must name an exact dollar figure")
    if "Friday" not in line:
        raise ValueError("the call must date itself to the Friday")
    if line.count("$") < 2:
        raise ValueError("the call needs a price and a level it trades against")
    return line


def write_entry() -> Path:
    """Write the line where the grader reads it, or beside us locally."""
    line = render()
    try:
        OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
        OUTPUT_PATH.write_text(line + "\n", encoding="utf-8")
        return OUTPUT_PATH
    except OSError:
        FALLBACK_PATH.write_text(line + "\n", encoding="utf-8")
        return FALLBACK_PATH


def main() -> None:
    path = write_entry()
    print(f"wrote {len(render())} chars to {path}")
    print(render())


if __name__ == "__main__":
    main()
