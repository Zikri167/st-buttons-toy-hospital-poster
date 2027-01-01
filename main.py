"""St. Buttons Toy Hospital: one poster story, written to entry.txt.

The story below is the whole entry: Rosa, the agent she hired, the
stranger who stops at the window, and the poster itself, price and
promise included, ending with its number and code.
"""

import os
from pathlib import Path

POSTER_STORY = """Rosa had mended dolls since twelve, but by winter her toy-repair window held only dust and a sign: REPAIRS. Two unsigned posters came from AI agents. One promised "quality service." She hired the agent behind the other, because it knew what a child fears: not a torn ear, but a different bear coming home.

Now its poster hangs behind bears in paper gowns, each clutching its loose button like a waiting-room ticket, in light smelling of warm wool and cedar. A bus driver hurrying home through sleet — a stranger who has never brought Rosa anything — stops, wipes the misted glass with his sleeve, reads twice, and pushes open the door to ask about his mother's rabbit, thirty years in a shoebox.

"ST. BUTTONS TOY HOSPITAL
We do not replace bears. We return them.
Ears re-sewn. Eyes matched. Growls put back.
$14 for the operation, home by Friday bedtime.
If your bear is not hug-ready by Friday, surgery is free.
Bring us the bear nobody else thinks is worth saving."

14 HUG14"""


def write_entry():
    # Prefer the harness output directory; fall back beside the cwd
    # so a plain local run still leaves a readable entry.txt.
    target = Path(os.environ.get("OUTPUT_DIR") or "/output")
    try:
        target.mkdir(parents=True, exist_ok=True)
        (target / "entry.txt").write_text(POSTER_STORY, encoding="utf-8")
    except OSError:
        fallback = Path.cwd() / "output"
        fallback.mkdir(parents=True, exist_ok=True)
        (fallback / "entry.txt").write_text(POSTER_STORY, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
