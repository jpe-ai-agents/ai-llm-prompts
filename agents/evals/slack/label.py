"""Draw the label photo of one run before it, and remove it after the run (--teardown)."""
import re
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


def main(argv):
    teardown = argv[0] == "--teardown"
    run_id = argv[2] if teardown else argv[1]
    path = Path(f"agents/evals/results/label-{run_id}.png")
    if teardown:
        path.unlink()
        return
    # assertions.cjs derives the same number from the run ID.
    serial = re.sub(r"\D", "", run_id)[-10:]
    path.parent.mkdir(parents=True, exist_ok=True)
    label = Image.new("RGB", (900, 420), "white")
    text = f"EXAMPLE DEVICES\nMODEL  EX-2000\nS/N  {serial}\nINPUT  12V DC 2A"
    ImageDraw.Draw(label).multiline_text((50, 40), text, "black", ImageFont.load_default(60), spacing=24)
    label.rotate(3, expand=True, fillcolor="gray").save(path)


if __name__ == "__main__":
    main(sys.argv[1:])
