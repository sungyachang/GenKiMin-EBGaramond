# Building GenKiMin EB Garamond

[繁體中文](../README.md) · [English](../README.en.md)

This repository includes the merge, layout checks, conversion, specimens and packaging tools. Font binaries are release assets. Allow 12 GB of free space beyond the sources and dependencies. Start in a clean checkout with Python 3.11 or later.

## Inputs

The [input digests](SOURCES.sha256) identify the exact nine files used for v1.0.0.

- [GenKiMin2 2.000](https://github.com/ButTaiwan/genyo-font/releases) · GenKiMin2-R.ttc, GenKiMin2-M.ttc, GenKiMin2-B.ttc and SIL_Open_Font_License_1.1.txt in the same folder.
- [EB Garamond](https://github.com/octaviopardo/EBGaramond12) · six static TTFs, version 1.003, from the [Google Fonts family](https://fonts.google.com/specimen/EB+Garamond). Use the static folder with Regular, Italic, Medium, MediumItalic, Bold and BoldItalic. Check [the license](https://github.com/google/fonts/blob/main/ofl/ebgaramond/OFL.txt) and your input version. Do not substitute the variable files.
- [font-embolden](https://github.com/sungyachang/font-embolden) at [`a742a51`](https://github.com/sungyachang/font-embolden/commit/a742a51bf1c09dc5b3d5b8735cdf8e6545c34dcd). Use a checkout with all-style emboldening enabled by default. The older `bec4d96` revision preserves bold outlines.
- [Witch(hunt) Reader](https://github.com/jpirnay/witchhunt-reader/tree/0bdc113eb81f204570b70dd8109af0cc7a9edaa7/lib/EpdFont/scripts) at 0bdc113eb. Keep fontconvert_sdcard.py, kern_extract.py and kern_reduce.py together.

The included [OFL.txt](../OFL.txt) carries the upstream notices. If changing sources, check the applicable licenses and update the names and notices before distribution.

## Commands

Replace the four paths with your local source directories. Run from the repository root.

```sh
set -e
GENKI=/path/to/GenKiMin2-ttc
LATIN=/path/to/EB_Garamond/static
READER=/path/to/witchhunt-reader
EMBOLDEN=/path/to/font-embolden
python3 -m venv .venv
. .venv/bin/activate
python -m pip install fonttools==4.57.0 freetype-py==2.5.1 Pillow==11.1.0 uharfbuzz==0.57.0
python tools/merge.py "$GENKI" "$LATIN" build/fonts
python tools/check_layout.py "$GENKI" "$LATIN" build/fonts
python -m pip install fonttools==4.69.1 "$EMBOLDEN"
font-embolden build --help | grep -q -- --keep-bold || exit 1
for region in TW TC TWVertical TCVertical; do
  family="GenKiMinEBGaramond${region}"
  font-embolden build "build/fonts/$family" --family "$family" -o build/fonts
done
for d in build/fonts/*-K*; do font-embolden verify "$d"; done
python tools/specimens.py
python tools/cpfont.py build/fonts build/cpf "$READER/lib/EpdFont/scripts" --jobs 2
python tools/package.py
python tools/verify.py
(cd dist && sha256sum -c SHA256SUMS)
```

Build all three K families directly from each original family without `--keep-bold`. The default adds 50, 100 or 150 to each style's weight class, expands advances and applies X3 point reduction. Original and Medium alone share native bold bitmaps. The K converter rasterizes all four matching faces at each size.

`tools/verify.py` checks each K manifest against the source and output hashes, expected weight, changed outlines and preserved cmap, GSUB and GPOS. For each edition, size and style it compares the bitmap data across Original, K05, K10 and K15. Reusing a bold bitmap across these levels fails verification.

The original six styles can also be built individually with `python tools/build_font.py --help`. The merge selects the requested TTC face by PostScript name, preserving the 1,000-unit em and CJK line metrics. Latin letters, supported combining accents and printable ASCII come from EB Garamond. Chinese remains unslanted in italic styles. The two Medium styles share the same typographic family as Regular. They have a separate legacy naming group for older style menus.

The standard families retain native vertical tables. For the [clockwise rotation workflow](https://github.com/plateaukao/koreader_patch_vertical_read), the Vertical editions instead select the upstream vertical substitutions, map long dashes to a continuous rule, fit punctuation and rotate the Chinese outlines before merging the Latin donor. This transformation is already present in the Vertical TTF and its CPFont bitmaps. Avoid a second vertical transformation.

## Release checks

All 48 generated faces passed OpenType Sanitizer with the same layout tag ordering warnings as their sources. In a 36 px unhinted FreeType sample (`AaGgAVToÉoffice123書臺灣明體`), total ink increased from Original through K05, K10 and K15 for each of the four styles in every edition. A mixed Latin and Chinese HarfBuzz sample retained glyph IDs, clusters and offsets. Expanded advances can change line breaks.

- All 24 original faces passed the Unicode mapping check. HarfBuzz matched the donor's Latin clusters, advances and offsets for AV, fi, office, precomposed and decomposed accents in English and Traditional Chinese. The layout check also compares selected Chinese outline coordinates, orientation, weights and slants. The [Vertical preview](vertical.png) rotates rendered lines clockwise in software.
- The 48 generated faces passed font-embolden verification. Each of the 16 Regular/Bold pairs loaded with the [X3 host harness](https://github.com/sungyachang/font-embolden/blob/bec4d96/tools/reader.cpp) at 10, 12, 16 and 18 pt. The sample 龘 failed in Original Regular and Bold and rendered in both styles at all three K levels. Other complex glyphs can also exceed the TTF outline budget.
- The CPFont conversion visits each style's Unicode cmap. Each upright style has 33,593 mappings in 2,071 intervals, each italic style 33,499 in 2,076. The different coverage is inherited from the Latin donors. CPFont preserves only a subset of layout features. The release converter kept five encoded ligature pairs per style where supported. It cannot express all unencoded substitutions.
- All 180 CPFont v4 files have four slots at 2 bits per pixel. The verifier checks the appropriate character map for each slot, metadata counts, bitmap offsets and lengths, selected ink including 龘, packaged contents, OFL notices and archive hashes.
- [SdCardFont](https://github.com/jpirnay/witchhunt-reader/blob/0bdc113eb81f204570b70dd8109af0cc7a9edaa7/lib/EpdFont/SdCardFont.cpp) was exercised with [sd_smoke.cpp](../tools/sd_smoke.cpp), linked against Witch(hunt) Reader's host libraries with its stdio storage shim. Prewarming all four styles produces four missing lookups for the reader's automatically added U+FFFD. A separate replacement-only test produces the same count. U+FFFD is absent from the source coverage.
- [CrossPoint Reader's loader](https://github.com/crosspoint-reader/crosspoint-reader/blob/2.1.0/lib/EpdFont/SdCardFont.cpp) was checked at format level only. The v4 layout has 32-byte style records and limits of 4,096 intervals, 65,536 glyphs and 4,096 kerning entries per side. These tests do not measure device memory or test the KOReader patch on a reader.

## Reproducibility

This is a functional rebuild recipe. FreeType hinting, library versions and timestamps can affect binary hashes. The release used fontTools 4.57.0 for merging, fontTools 4.69.1 with FreeType 2.13.2 for emboldening and FreeType 2.13.3 for CPFont. The upstream Python converter can be slow. For the release run, a local NumPy optimization packed the same high two bits of each 8-bit coverage sample in scan order, high pixel first, with zero padding after the final pixel. The published wrapper calls the upstream reference converter directly.

<a id="x3-preview"></a>
## X3 reading simulations

The [TW](x3/tw.png) and [TC](x3/tc.png) grids use the Regular TTF from each of the four families in the corresponding X3 ZIP. The preview inputs were checked byte for byte against those archives. Open the individual pages from the README for the native 528 × 792 images.

The [X3 captures](https://github.com/sungyachang/font-embolden/blob/bec4d96/VALIDATION.md#physical-device-testing) provided the page geometry and the bottom 47 rows of the Regular screenshot. The first baseline sits at y = 49 px, with 61 px between lines. Each line fits 15 full-width cells of 33 px for Regular or 14 cells of 34 px for the K weights. Paragraphs start one cell in. HarfBuzz shaped the text at 16 pt (2,133/64 pixels per em). Chinese advances were rounded to whole pixels. English words wrap at spaces.

The [Witch(hunt) Reader TTF rasterizer](https://github.com/jpirnay/witchhunt-reader/blob/0bdc113eb81f204570b70dd8109af0cc7a9edaa7/lib/EpdFont/ttf/TtfRasterizer.cpp) used stem fitting. The simulation maps the four coverage levels to 255, 170, 85 and 0 for two-pass anti-aliasing at Normal darkness. The body is typeset on a computer. Mixed-language line breaks, gray levels and physical panel contrast have not been verified on a reader.

<a id="mapping-test"></a>
## Why the compact TTF package is called X3

[繁體中文安裝指南](READERS.md) · [Reader guide](READERS.en.md)

On 2026-12-24 we tested the standard TW and TC families (Original, K05, K10 and K15) using the [host harness](https://github.com/sungyachang/font-embolden/blob/bec4d96/tools/reader.cpp) with Witch(hunt) Reader 0bdc113eb. The [family planner](https://github.com/jpirnay/witchhunt-reader/blob/2.58/lib/EpdFont/ttf/TtfFamily.cpp#L443-L467) and registry source matched release 2.58. The test held the usable store at 3,473,408 bytes and increased the free page count passed to `ttf::fitsStore` from 1 until the first success.

Minimums were 24 pages for both TW and TC with two styles, rising to 40 with four styles. At 32 mapping pages, Regular plus Bold loaded across all eight families and the four-style sets exceeded the budget. At 54 simulated pages all four styles loaded at 10, 12, 16 and 18 pt. The four-style original test excludes Medium and Medium Italic. These are host scenarios. Device builds and available pages vary. We did not measure the mapping budget on an X4, X4 Classic or X4 Pro. CrossPoint recommendations use its published board configuration, format checks and documentation.
