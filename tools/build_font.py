"""Build one static GenKiMin2 + Latin TrueType face."""

import argparse
import re
from copy import deepcopy
from io import BytesIO
from pathlib import Path
from tempfile import TemporaryDirectory
from unicodedata import category, name

from fontTools import subset
from fontTools.merge import Merger
from fontTools.otlLib.maxContextCalc import maxCtxFont
from fontTools.pens.boundsPen import BoundsPen
from fontTools.ttLib import TTCollection, TTFont, newTable
from fontTools.ttLib.tables.otTables import LangSysRecord
from rotate_cjk import PUNCTUATION, prepare_for_koreader

STYLES = {
    "Regular": (400, False),
    "Italic": (400, True),
    "Medium": (500, False),
    "Medium Italic": (500, True),
    "Bold": (700, False),
    "Bold Italic": (700, True),
}


def open_cjk(path, postscript):
    if path.suffix.lower() == ".ttc":
        collection = TTCollection(path, lazy=True)
        try:
            indices = [
                index
                for index, face in enumerate(collection.fonts)
                if face["name"].getDebugName(6) == postscript
            ]
        finally:
            collection.close()
        if len(indices) != 1:
            raise ValueError(f"Expected exactly one {postscript} face in {path}")
        return TTFont(path, fontNumber=indices[0], recalcTimestamp=False)
    font = TTFont(path, recalcTimestamp=False)
    if font["name"].getDebugName(6) != postscript:
        font.close()
        raise ValueError(f"{path} does not contain {postscript}")
    return font


def latin_codepoint(codepoint):
    char = chr(codepoint)
    return (
        0x20 <= codepoint <= 0x7E
        or 0x0300 <= codepoint <= 0x036F
        or (category(char).startswith("L") and "LATIN" in name(char, ""))
    )


def latin_script(font, tag):
    if tag not in font or font[tag].table.ScriptList is None:
        return None
    return next(
        (
            r.Script
            for r in font[tag].table.ScriptList.ScriptRecord
            if r.ScriptTag == "latn"
        ),
        None,
    )


def combine_language_defaults(cjk, latin):
    # A language record on one side otherwise hides the other's default.
    for tag in ("GPOS", "GSUB"):
        scripts = (latin_script(cjk, tag), latin_script(latin, tag))
        if None in scripts:
            continue
        tags = {r.LangSysTag for script in scripts for r in script.LangSysRecord}
        for script in scripts:
            if script.DefaultLangSys is None:
                continue
            existing = {r.LangSysTag for r in script.LangSysRecord}
            for language in sorted(tags - existing):
                record = LangSysRecord()
                record.LangSysTag = language
                record.LangSys = deepcopy(script.DefaultLangSys)
                script.LangSysRecord.append(record)
            script.LangSysRecord.sort(key=lambda r: r.LangSysTag)
            script.LangSysCount = len(script.LangSysRecord)


def data(font):
    buffer = BytesIO()
    font.save(buffer)
    buffer.seek(0)
    return buffer


def set_metadata(font, cjk, donor, family, style, postscript, copyright_notice):
    weight, italic = STYLES[style]
    bold = weight == 700
    medium = weight == 500
    names = newTable("name")
    names.names = [deepcopy(r) for r in donor["name"].names if r.nameID >= 256]
    fields = {
        0: copyright_notice,
        1: f"{family} Medium" if medium else family,
        2: ("Italic" if italic else "Regular") if medium else style,
        3: f"1.000;NONE;{postscript}",
        4: f"{family} {style}",
        5: "Version 1.000",
        6: postscript,
        13: "Licensed under the SIL Open Font License, Version 1.1.",
        14: "https://openfontlicense.org/",
        16: family,
        17: style,
    }
    for name_id, value in fields.items():
        names.setName(value, name_id, 3, 1, 0x0409)
    font["name"] = names
    font["head"].fontRevision = 1.0
    font["head"].macStyle = int(bold) | (int(italic) << 1)
    font["post"].italicAngle = donor["post"].italicAngle
    for tag, source, attributes in (
        ("hhea", cjk, ("ascent", "descent", "lineGap")),
        ("hhea", donor, ("caretSlopeRise", "caretSlopeRun", "caretOffset")),
        ("OS/2", cjk, ("sTypoAscender", "sTypoDescender", "sTypoLineGap")),
        ("OS/2", donor, ("sxHeight", "sCapHeight")),
    ):
        for attr in attributes:
            if hasattr(source[tag], attr):
                setattr(font[tag], attr, getattr(source[tag], attr))
    os2 = font["OS/2"]
    os2.version = max(os2.version, 4)
    os2.achVendID = "NONE"
    os2.usWeightClass = weight
    os2.fsSelection = (
        int(italic) | (int(bold) << 5) | (int(not bold and not italic) << 6) | 128
    )
    os2.usWinAscent = max(cjk["OS/2"].usWinAscent, donor["head"].yMax)
    os2.usWinDescent = max(cjk["OS/2"].usWinDescent, -donor["head"].yMin)
    os2.recalcAvgCharWidth(font)
    os2.recalcUnicodeRanges(font)
    os2.usMaxContext = maxCtxFont(font)


def build(cjk, latin, donor, args, postscript):
    weight, italic = STYLES[args.style]
    if cjk["head"].unitsPerEm != donor["head"].unitsPerEm:
        raise ValueError("Source fonts must have the same units per em")
    for font in (cjk, donor):
        if "glyf" not in font or "fvar" in font:
            raise ValueError("Use static TrueType sources with glyf outlines")
        if any(table.format == 14 for table in font["cmap"].tables):
            raise ValueError("This helper does not merge variation-selector mappings")
        if font["OS/2"].usWeightClass != weight:
            raise ValueError(
                f"{font['name'].getDebugName(6)} does not have weight {weight}"
            )
    if (
        bool(cjk["OS/2"].fsSelection & 1)
        or bool(donor["OS/2"].fsSelection & 1) != italic
    ):
        raise ValueError(
            "Use upright CJK and the Latin style matching the requested slant"
        )

    cjk.getGlyphOrder()
    if args.koreader:
        prepare_for_koreader(cjk)
    preferred = {cp for cp in donor.getBestCmap() if latin_codepoint(cp)}
    if not set(range(0x20, 0x7F)) <= preferred:
        raise ValueError("Latin source does not cover printable ASCII")
    expected = {
        cp: cjk.getGlyphID(glyph)
        for cp, glyph in cjk.getBestCmap().items()
        if cp not in preferred
    }
    for table in cjk["cmap"].tables:
        if table.isUnicode():
            for cp in preferred:
                table.cmap.pop(cp, None)

    options = subset.Options()
    options.layout_features = ["*"]
    options.hinting = False
    selector = subset.Subsetter(options=options)
    selector.populate(unicodes=preferred)
    selector.subset(latin)
    combine_language_defaults(cjk, latin)

    if "vmtx" in cjk:
        latin["vhea"] = deepcopy(cjk["vhea"])
        latin["vmtx"] = newTable("vmtx")
        latin["vmtx"].metrics = {
            glyph: (
                cjk["head"].unitsPerEm,
                cjk["hhea"].ascent - getattr(latin["glyf"][glyph], "yMax", 0),
            )
            for glyph in latin.getGlyphOrder()
        }
    index_start = len(cjk.getGlyphOrder())
    expected.update(
        (cp, index_start + latin.getGlyphID(glyph))
        for cp, glyph in latin.getBestCmap().items()
    )
    merger = Merger()
    merger.options.drop_tables = ["BASE", "DSIG"]
    merged = merger.merge([data(cjk), data(latin)])
    merged.recalcTimestamp = False
    if "BASE" in cjk:
        merged["BASE"] = cjk["BASE"]
    header = args.cjk_license.read_text(encoding="utf-8-sig").split("\n\n", 1)[0]
    credits = [
        cjk["name"].getDebugName(0) or " ".join(header.splitlines()),
        donor["name"].getDebugName(0),
    ]
    set_metadata(
        merged,
        cjk,
        donor,
        args.family,
        args.style,
        postscript,
        "\n".join(credit for credit in credits if credit),
    )
    return merged, expected


def verify(path, expected, args):
    with TTFont(path, lazy=True, checkChecksums=2) as font:
        actual = {
            cp: font.getGlyphID(glyph) for cp, glyph in font.getBestCmap().items()
        }
        if actual != expected:
            raise ValueError(
                "Compiled Unicode glyph mappings differ from the expected sources"
            )
        if (
            font["name"].getDebugName(16) != args.family
            or font["name"].getDebugName(17) != args.style
        ):
            raise ValueError("Compiled font uses unexpected family or style metadata")
        if args.koreader:
            glyph_set = font.getGlyphSet()
            for char in PUNCTUATION:
                glyph = font.getBestCmap()[ord(char)]
                pen = BoundsPen(glyph_set)
                glyph_set[glyph].draw(pen)
                advance = font["hmtx"][glyph][0]
                if (
                    advance != 1000
                    or not pen.bounds
                    or not 0 <= pen.bounds[0] < pen.bounds[2] <= advance
                ):
                    raise ValueError(
                        f"Rotated punctuation falls outside its cell: {char}"
                    )
                if char in "—―" and (pen.bounds[0], pen.bounds[2]) != (0, advance):
                    raise ValueError(f"Rotated dash does not fill its advance: {char}")
        return len(actual)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cjk", type=Path, required=True)
    parser.add_argument(
        "--cjk-ps", required=True, help="Source GenKiMin2 face PostScript name"
    )
    parser.add_argument("--cjk-license", type=Path, required=True)
    parser.add_argument("--latin", type=Path, required=True)
    parser.add_argument("--family", required=True, help="New typographic family name")
    parser.add_argument("--style", choices=STYLES, required=True)
    parser.add_argument(
        "--output-dir", type=Path, required=True, help="Existing output directory"
    )
    parser.add_argument(
        "--koreader",
        action="store_true",
        help="Pre-rotate CJK for the page-rotation patch",
    )
    args = parser.parse_args()
    if not re.fullmatch(r"GenKiMin2(?:TW|TC)-(?:R|M|B)", args.cjk_ps):
        parser.error("provide a GenKiMin2 TW or TC Regular, Medium, or Bold face")
    if not re.fullmatch(r"[A-Za-z0-9]+(?: [A-Za-z0-9]+)*", args.family):
        parser.error(
            "use an ASCII family name made of words separated by single spaces"
        )
    if args.koreader and not args.family.endswith(" Vertical"):
        parser.error("give the KOReader family a distinct Vertical suffix")
    postscript = f"{args.family.replace(' ', '')}-{args.style.replace(' ', '')}"
    if len(postscript) > 63:
        parser.error("the filename stem and PostScript name must fit in 63 characters")

    target = args.output_dir / f"{postscript}.ttf"
    try:
        if target.exists() or target.is_symlink():
            raise FileExistsError(target)
        with (
            open_cjk(args.cjk, args.cjk_ps) as cjk,
            TTFont(args.latin, recalcTimestamp=False) as latin,
            TTFont(args.latin, recalcTimestamp=False) as donor,
        ):
            font, expected = build(cjk, latin, donor, args, postscript)
        with TemporaryDirectory(
            prefix=".font-build-", dir=args.output_dir
        ) as directory:
            staged = Path(directory) / target.name
            font.save(staged)
            count = verify(staged, expected, args)
            target.hardlink_to(staged)
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")
    print(f"{target}: verified {count} Unicode mappings")


if __name__ == "__main__":
    main()
