"""Merge GenKiMin2 and EB Garamond for all regions and orientations."""

import argparse
import subprocess
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from build_font import STYLES


def merge(task):
    args, region, style = task
    family = f"GenKiMin EB Garamond {region[:2]}" + (
        " Vertical" if region.endswith("Vertical") else ""
    )
    out = args.output / family.replace(" ", "")
    out.mkdir(parents=True, exist_ok=True)
    code = {400: "R", 500: "M", 700: "B"}[STYLES[style][0]]
    command = [
        sys.executable,
        str(Path(__file__).with_name("build_font.py")),
        "--cjk",
        args.genki / f"GenKiMin2-{code}.ttc",
        "--cjk-ps",
        f"GenKiMin2{region[:2]}-{code}",
        "--cjk-license",
        args.genki / "SIL_Open_Font_License_1.1.txt",
        "--latin",
        args.latin / f"EBGaramond-{style.replace(' ', '')}.ttf",
        "--family",
        family,
        "--style",
        style,
        "--output-dir",
        out,
    ]
    if region.endswith("Vertical"):
        command.append("--koreader")
    subprocess.run(command, check=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ("genki", "latin", "output"):
        parser.add_argument(arg, type=Path)
    parser.add_argument("--jobs", type=int, default=2)
    args = parser.parse_args()
    with ProcessPoolExecutor(args.jobs) as pool:
        list(
            pool.map(
                merge,
                [
                    (args, r, s)
                    for r in ("TW", "TC", "TWVertical", "TCVertical")
                    for s in STYLES
                ],
            )
        )
