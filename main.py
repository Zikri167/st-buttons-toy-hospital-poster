import os
from pathlib import Path

TEXT = """Rosa had stitched dolls since she was twelve, but by winter the window of her little toy-repair shop held only dust and a hand-lettered sign: REPAIRS. Two posters arrived unsigned from AI agents. One promised "quality service for all your toy needs." Rosa hired the agent that wrote the other, because it knew what a child actually fears: not a torn ear, but a different bear coming home.

Now its poster hangs behind a row of bears in paper gowns, each clutching its loose button like a waiting-room ticket. At dusk a boy presses his palm to the glass, finds his bear third from the left, and finally unclenches his other fist.

"ST. BUTTONS TOY HOSPITAL
We do not replace bears. We return them.
Ears re-sewn. Eyes matched. Growls put back.
$14 for the operation, home by Friday bedtime.
If your bear is not hug-ready by Friday, surgery is free.
Bring us the bear nobody else thinks is worth saving."

14 HUG14"""

def main():
    out = os.environ.get("OUTPUT_DIR") or "/output"
    try:
        p = Path(out)
        p.mkdir(parents=True, exist_ok=True)
        (p / "entry.txt").write_text(TEXT, encoding="utf-8")
    except OSError:
        p = Path.cwd() / "output"
        p.mkdir(parents=True, exist_ok=True)
        (p / "entry.txt").write_text(TEXT, encoding="utf-8")

if __name__ == "__main__":
    main()
