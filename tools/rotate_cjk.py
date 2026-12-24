"""Prepare GenKiMin2 outlines for KOReader's clockwise page rotation."""

from types import SimpleNamespace
from unicodedata import category, east_asian_width

from fontTools import unicodedata
from fontTools.misc.roundTools import otRound

PUNCTUATION = "，。、！？；：．・「」『』（）《》〈〉【】〔〕〖〗［］｛｝…⋯—―～"
SIDEWAYS_COMMON = "‘’“”–−"
COLUMN_CENTER = 380


def is_sideways(codepoint):
    char = chr(codepoint)
    return (
        0x20 <= codepoint <= 0x7E
        or char in SIDEWAYS_COMMON
        or 0x0300 <= codepoint <= 0x036F
        or (
            east_asian_width(char) not in ("W", "F")
            and unicodedata.script(char) in ("Latn", "Grek", "Cyrl")
        )
    )


def prepare_for_koreader(font):
    name = font["name"].getDebugName(6)
    if not name or not name.startswith(("GenKiMin2TW-", "GenKiMin2TC-")):
        raise ValueError(
            "KOReader rotation expects an original GenKiMin2 TW or TC face"
        )
    if font["head"].unitsPerEm != 1000 or (
        font["hhea"].ascent,
        font["hhea"].descent,
    ) != (880, -120):
        raise ValueError(
            "Unexpected GenKiMin2 metrics; verify the column center before rotating"
        )

    cmap = font.getBestCmap()
    outlines = font["glyf"]
    horizontal = font["hmtx"].metrics
    vertical = font["vmtx"].metrics
    gsub = font["GSUB"]
    upright = {
        glyph
        for cp, glyph in cmap.items()
        if not is_sideways(cp) and category(chr(cp)) != "Zs"
    }
    sideways = {glyph for cp, glyph in cmap.items() if is_sideways(cp)} - upright
    substitutions = {}
    indices = {
        index
        for record in gsub.table.FeatureList.FeatureRecord
        if record.FeatureTag == "vert"
        for index in record.Feature.LookupListIndex
    }
    for index in sorted(indices):
        lookup = gsub.table.LookupList.Lookup[index]
        if lookup.LookupType != 1:
            raise ValueError("Unexpected vertical substitution lookup type")
        for table in lookup.SubTable:
            substitutions.update(table.mapping)
    if not substitutions:
        raise ValueError("GenKiMin2 vertical substitutions are missing")
    remap = {
        cp: substitutions[glyph]
        for cp, glyph in cmap.items()
        if glyph in substitutions and not is_sideways(cp)
    }
    for char in "—―":
        remap[ord(char)] = cmap[0x2502]
    punctuation = {remap.get(ord(char), cmap[ord(char)]) for char in PUNCTUATION}
    if not sideways.isdisjoint(remap.values()):
        raise ValueError("A vertical substitution shares a sideways glyph")

    for glyph in font.getGlyphOrder():
        outline = outlines[glyph]
        if outline.isComposite():
            raise ValueError("This rotation requires simple GenKiMin2 outlines")
        if not outline.numberOfContours or glyph in sideways:
            continue
        old_advance = horizontal[glyph][0]
        advance, bearing = vertical[glyph]
        if old_advance == 0:
            advance = 0
        origin_y = outline.yMax + bearing
        if glyph in punctuation:
            last_ink = bearing + outline.yMax - outline.yMin
            if last_ink > advance:
                origin_y -= last_ink - advance
            elif bearing < 0:
                origin_y -= bearing
        offset_y = COLUMN_CENTER - otRound(old_advance * 0.5)
        outline.coordinates.transform(((0, 1), (-1, 0)))
        outline.coordinates.translate((origin_y, offset_y))
        horizontal[glyph] = (advance, origin_y - outline.yMax)

    for table in font["cmap"].tables:
        if table.isUnicode() and table.format != 14:
            for codepoint in table.cmap.keys() & remap.keys():
                table.cmap[codepoint] = remap[codepoint]

    features = {record.FeatureTag for record in gsub.table.FeatureList.FeatureRecord}
    gsub.subset_feature_tags(sorted(features - {"vert", "vrt2"}))
    gsub.prune_lookups()
    gpos = font["GPOS"]
    gpos.subset_feature_tags(["kern"])
    gpos.prune_lookups()
    gpos.subset_glyphs(SimpleNamespace(glyphs_gsubed=sideways, used_mark_sets=[]))
    gpos.prune_lookups()
    for tag in ("BASE", "vhea", "vmtx"):
        del font[tag]
