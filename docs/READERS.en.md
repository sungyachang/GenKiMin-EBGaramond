# GenKiMin EB Garamond reader guide

[Downloads](../README.en.md#standard) · [繁體中文](READERS.md) · [Decision chart](choose-en.png)

This guide covers **book text** in reflowable formats such as EPUB and TXT. Checked 2026-12-24. Releases, regional editions and forks can differ. Look up the firmware under About or System Information. On Android, check the app that opens the book.

## Witch(hunt) Reader 2.58

**Start with the [compact X3 TTF package](../README.en.md#standard) on X3, X4, X4 Classic and X4 Pro.** For example, choose `GenKiMinEBGaramond-TW-X3.zip`. X3 names the original test device. The TTF files scale independently of screen resolution. For native Latin italics or trouble loading TTF, try a CPFont v4 package. Medium also has its own CPFont package.

| Device | Hardware | What to try |
|---|---|---|
| X3, X4 | ESP32-C3 without PSRAM | These share a firmware image. Start with Regular and Bold to reduce the mapping space needed for a large family. |
| X4 Classic (X4C), X4 Pro | ESP32-S3, 8 MB PSRAM | For all four TTF styles, you can try one family from Emboldened. Loading depends on available font storage and mapping pages. |
| BOOX Picco, Murphy M3, EEGO Reader A4, LilyGo T5S3 Pro | S3 builds with PSRAM | Follow the same advice only when running this firmware. These fonts have not been tested on those devices. |

Across [boards](https://github.com/jpirnay/witchhunt-reader/blob/2.58/docs/contributing/board-support.md), the [scanner](https://github.com/jpirnay/witchhunt-reader/blob/2.58/lib/EpdFont/SdCardFontRegistry.cpp#L131-L145) checks whether the selected styles fit together. The [font store](https://github.com/jpirnay/witchhunt-reader/blob/2.58/lib/hal/FlashArea.cpp) can use a flash partition or a PSRAM image. Free SD space alone cannot guarantee that a family will load. See [host tests and limitations](BUILD.md#mapping-test).

## CrossPoint 2.1.0

- **X3 and X4** need [CPFont](../README.en.md#standard). Try `GenKiMinEBGaramond-TW-K10-CPFont.zip` for heavier text or `GenKiMinEBGaramond-TW-Original-CPFont.zip` for regular text. The standard builds ignore TTF files, including those in the compact X3 ZIP.
- **X4 Classic and X4 Pro** enable external RAM in the standard builds. Try Regular from Original.zip first. Add Bold, Italic and BoldItalic as needed. Choose Emboldened.zip for a heavier TTF family. These builds also accept CPFont v4.
- **Other models and custom builds** depend on the [vector font switch](https://github.com/crosspoint-reader/crosspoint-reader/blob/2.1.0/lib/EpdFont/VectorFontSupport.h). Look for `BOARD_HAS_PSRAM` in the [board configuration](https://github.com/crosspoint-reader/crosspoint-reader/blob/2.1.0/platformio.ini). If disabled, check for [CPFont v4 support](https://github.com/crosspoint-reader/crosspoint-reader/blob/2.1.0/lib/EpdFont/SdCardFont.h#L21-L28).

Use Settings → Reader → Font Family as described in the [installation guide](https://github.com/crosspoint-reader/crosspoint-reader/blob/2.1.0/docs/sd-card-fonts.md). The separate UI font picker requires 8, 10 and 12 pt for CPFont. These packages start at 10 pt.

## Copying files to the card

For either firmware above, extract the ZIP and copy one family folder directly into `/fonts/` at the card root. Pick one of these layouts for TW K10.

- **Compact TTF** · Put `GenKiMinEBGaramondTW-K10-Regular.ttf` and `GenKiMinEBGaramondTW-K10-Bold.ttf` directly inside `/fonts/GenKiMinEBGaramondTW-K10/`.
- **CPFont** · Place `GenKiMinEBGaramondTW-K10_10.cpfont` through `GenKiMinEBGaramondTW-K10_18.cpfont` at that same level. Each size includes four styles.

Restart and select the family in reading settings. If missing, check for an extra directory named after the ZIP. Move old families back to your computer before switching formats to avoid leftover italic files or a CPFont taking precedence. Both readers check `/.fonts/`. [Witch(hunt) checks](https://github.com/jpirnay/witchhunt-reader/blob/2.58/lib/EpdFont/SdCardFontRegistry.h#L51-L59) `/.crosspoint/fonts/` first. Check those hidden folders for duplicates. If Witch(hunt) reports Emergency mode, try CPFont and see [firmware troubleshooting](https://github.com/jpirnay/witchhunt-reader/blob/2.58/docs/user-guide/troubleshooting-and-limitations.md).

<a id="stock"></a>
## Xteink stock firmware

Check [official firmware notes](https://xtcloud.xteink.com/firmware-updates) for your model and version. Older specifications for X4 Classic and X4 Pro can differ from the reading formats supported after an update.

- **TTF supported, including XT Licorice** · Extract `GenKiMinEBGaramondTW-Regular.ttf` from [Original](../README.en.md#standard) and import it as a reading font using your firmware’s method. For K10, use `GenKiMinEBGaramondTW-K10-Regular.ttf` from Emboldened.
- **BIN or XTF only** · You may see this on [X3](https://www.xteink.com/products/xteink-x3), X4 and [older X4 Pro releases](https://www.xteink.com/blogs/product/x4-pro-faq-specs-support). No ZIP here installs directly. Feed the TTF above into [XT-Cloud Font Maker](https://xtcloud.xteink.com/tools/font-maker), select your device’s reading format and sizes, and check Traditional Chinese coverage before importing. Renaming an extension cannot convert a font. XTSF is for the system interface.

## Other firmware and apps

- [CrossMux](https://github.com/ryokun6/crossmux/blob/1532d9af17931c0b4038d82f6e26c2b9fc276580/README.md) for X3 and X4 supports [CPFont v4](https://github.com/ryokun6/crossmux/blob/1532d9af17931c0b4038d82f6e26c2b9fc276580/lib/EpdFont/SdCardFont.h) in `/fonts/`. Only the format version was checked.
- [MicroReader](https://github.com/CidVonHighwind/microreader/blob/a4adfdb9a37b83bcb724cac3dc8990f335b49e8a/README.md) uses `.mfb`. Use its Font Generator with a TTF input. Check the character range for your books. Full CJK conversion is unverified.
- [KOReader](https://koreader.rocks/user_guide/) accepts TTF families in its font directory, typically `koreader/fonts/`. Choose [Vertical TTF](../README.en.md#vertical) only for clockwise page rotation such as the [Vertical Read patch](https://github.com/plateaukao/koreader_patch_vertical_read).
- **Small Android readers** such as BOOX Palma depend on the reading app. [Readest](https://readest.com/docs/customization) imports TTF. Apps limited to built-in fonts cannot use these ZIPs directly. Choose standard files for native vertical layout. Check the app’s publisher font override if the book keeps using its own typeface.
