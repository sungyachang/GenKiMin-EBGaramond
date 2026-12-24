"""Check Latin shaping, original CJK forms and style links against the donors."""

import argparse
from pathlib import Path

import uharfbuzz as hb
from build_font import STYLES
from fontTools.ttLib import TTCollection, TTFont
from rotate_cjk import PUNCTUATION


def shape(font, text, lang):
    buf = hb.Buffer()
    buf.add_str(text)
    buf.guess_segment_properties()
    buf.language = lang
    hb.shape(font, buf)
    return [
        (i.cluster, p.x_advance, p.y_advance, p.x_offset, p.y_offset)
        for i, p in zip(buf.glyph_infos, buf.glyph_positions, strict=True)
    ]


def check(args):
    for code in ("R", "M", "B"):
        with TTCollection(
            args.genki / f"GenKiMin2-{code}.ttc", lazy=True
        ) as collection:
            for region in ("TW", "TC"):
                (source,) = (
                    f
                    for f in collection.fonts
                    if f["name"].getDebugName(6) == f"GenKiMin2{region}-{code}"
                )
                for label, (weight, italic) in STYLES.items():
                    if weight != source["OS/2"].usWeightClass:
                        continue
                    style = label.replace(" ", "")
                    donor = hb.Font(
                        hb.Face((args.latin / f"EBGaramond-{style}.ttf").read_bytes())
                    )
                    for vertical in (False, True):
                        base = (
                            "GenKiMinEBGaramond"
                            + region
                            + ("Vertical" if vertical else "")
                        )
                        path = args.fonts / base / f"{base}-{style}.ttf"
                        merged = hb.Font(hb.Face(path.read_bytes()))
                        for language in ("en", "zh-Hant"):
                            for text in (
                                "AV",
                                "fi",
                                "office",
                                "a\u0301",
                                "x\u0301",
                                "Café 2026",
                            ):
                                if shape(donor, text, language) != shape(
                                    merged, text, language
                                ):
                                    raise ValueError(
                                        f"Shaping mismatch: {path} {text!r} {language}"
                                    )
                        with TTFont(path) as font:
                            if (
                                font["OS/2"].usWeightClass != weight
                                or bool(font["head"].macStyle & 2) != italic
                                or font["name"].getDebugName(17) != label
                            ):
                                raise ValueError(f"Unexpected style metadata: {path}")
                            if ("vmtx" in font) == vertical:
                                raise ValueError(path)
                            for ch in "書青晴者靜月龍":
                                g = source["glyf"][source.getBestCmap()[ord(ch)]]
                                t = font["glyf"][font.getBestCmap()[ord(ch)]]
                                points = list(g.coordinates)
                                if vertical:
                                    points = [(880 - y, x - 120) for x, y in points]
                                if points != list(t.coordinates):
                                    raise ValueError(f"Outline mismatch: {path} {ch}")
                            if vertical:
                                for c in PUNCTUATION:
                                    name = font.getBestCmap()[ord(c)]
                                    if font["hmtx"][name][0] != 1000:
                                        raise ValueError((path, c))
                        print(path, flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ("genki", "latin", "fonts"):
        parser.add_argument(arg, type=Path)
    check(parser.parse_args())
