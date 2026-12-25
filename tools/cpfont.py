"""Build full-cmap, four-style CPFont v4 families using Witch(hunt) Reader."""

import argparse
import itertools
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from fontTools.ttLib import TTFont


def build(task):
    region, size, fonts, output, scripts = task
    sys.path.insert(0, str(scripts))
    import fontconvert_sdcard as cp

    base = "GenKiMinEBGaramond" + region
    shared = {}
    for step in ("", "-Medium", "-K05", "-K10", "-K15"):
        name = base + step
        folder = name if step.startswith("-K") else base
        dest = output / name / f"{name}_{size}.cpfont"
        dest.parent.mkdir(parents=True, exist_ok=True)
        styles = {}
        for index, style in enumerate(("Regular", "Bold", "Italic", "BoldItalic")):
            if step == "-Medium" and index in (0, 2):
                style = "Medium" if index == 0 else "MediumItalic"
            if step == "-Medium" and index in shared:
                styles[index] = shared[index]
                continue
            file = fonts / folder / f"{folder}-{style}.ttf"
            with TTFont(file) as face:
                codes = sorted(face.getBestCmap())
            intervals = []
            for _, group in itertools.groupby(
                enumerate(codes), lambda pair: pair[1] - pair[0]
            ):
                seq = list(group)
                intervals.append((seq[0][1], seq[-1][1]))
            data = cp.rasterize_font_style(str(file), size, intervals, style_id=index)
            if data.intervals != intervals:
                raise ValueError(f"Character map mismatch in {file}")
            styles[index] = data
            # Only Medium shares the original bold faces. Each K family has its own.
            if not step and index in (1, 3):
                shared[index] = data
        cp.write_cpfont(styles, str(dest))
        print(dest, flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ("fonts", "output", "scripts"):
        parser.add_argument(arg, type=Path)
    parser.add_argument("--jobs", type=int, default=2)
    args = parser.parse_args()
    tasks = [
        (r, s, args.fonts, args.output, args.scripts)
        for s in range(10, 19)
        for r in ("TC", "TW", "TCVertical", "TWVertical")
    ]
    with ProcessPoolExecutor(args.jobs) as pool:
        list(pool.map(build, tasks))
