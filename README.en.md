# GenKiMin EB Garamond

[繁體中文](README.md) · **English** · [Download v1.0.0](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/tag/v1.0.0) · [Build and verification](docs/BUILD.md)

A Traditional Chinese reading family pairing GenKiMin2 with EB Garamond. Names, numbers and italic passages use EB Garamond while Chinese keeps the forms and line metrics of GenKiMin2.

![Letters by the Sea, typeset in Traditional Chinese and English](docs/reading.png)

> **Version note** · Downloads below are for v1.0.0, which keeps the original bold styles. The next build (v1.1.0, unreleased) also emboldens Bold and Bold Italic.

## Which ZIP do I need?

**Check the firmware or reading app first.** An X4 running Witch(hunt) Reader can use the compact X3 ZIP. The same X4 running CrossPoint needs CPFont. X4 Classic is a separate model. Check About or System Information for the name and version.

These links cover horizontal and native vertical layout. Choose **TW** for contemporary Taiwanese forms or **TC** for traditional letterpress forms. [Compare forms](#forms)

| Firmware or app | Device or requirement | TW | TC |
|---|---|---|---|
| Witch(hunt) Reader 2.58 | X3, X4, X4 Classic, X4 Pro | [X3 compact](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TW-X3.zip) | [X3 compact](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TC-X3.zip) |
| Witch(hunt) Reader 2.58 | TTF fails or you need all four styles | [K10 CPFont](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TW-K10-CPFont.zip) | [K10 CPFont](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TC-K10-CPFont.zip) |
| CrossPoint 2.1.0 | X3, X4 or external RAM disabled | [K10 CPFont](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TW-K10-CPFont.zip) | [K10 CPFont](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TC-K10-CPFont.zip) |
| CrossPoint 2.1.0 | X4 Classic or X4 Pro with PSRAM enabled | [Original TTF](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TW-Original.zip) | [Original TTF](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TC-Original.zip) |
| CrossMux (v4 enabled) | X3, X4 | [K10 CPFont](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TW-K10-CPFont.zip) | [K10 CPFont](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TC-K10-CPFont.zip) |
| Xteink stock | TTF reading fonts supported, e.g. Licorice | [Original TTF](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TW-Original.zip) | [Original TTF](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TC-Original.zip) |
| Xteink stock | BIN or XTF only | [Convert](docs/READERS.en.md#stock) | [Convert](docs/READERS.en.md#stock) |
| KOReader, Readest, other TTF apps | Native weights including Medium | [Original TTF](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TW-Original.zip) | [Original TTF](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TC-Original.zip) |
| TTF readers and apps | K05, K10 and K15 with Latin italics | [Heavier TTF](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TW-Emboldened.zip) | [Heavier TTF](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TC-Emboldened.zip) |

**X3 in the filename means compact TTF.** It includes the original and all three heavier families, each with Regular and Bold. The CPFont links suggest K10 as a starting point. See [all weights](#standard) for Original, Medium and other options. Choose [Vertical](#vertical) only for clockwise page rotation such as the KOReader Vertical Read patch.

[Installation, other firmware and troubleshooting](docs/READERS.en.md) · [Open decision chart](docs/choose-en.png)

<details>
<summary>Show the download decision chart</summary>

![Choose compact TTF, CPFont, standard TTF or conversion by firmware and model, then choose forms and layout](docs/choose-en.png)

</details>

<a id="forms"></a>
## Compare character forms

TW uses contemporary Taiwanese forms. TC reflects traditional letterpress practice. Both cover Traditional Chinese. Compare the lower half of 青 and the dot in 者.

![TW and TC forms for eight characters](docs/forms.png)

## Styles and weights

![Regular, three synthetic weights and native Medium](docs/weights.png)

- **Original** includes Regular, Medium, Bold and the three matching Latin italics. Chinese characters stay unslanted.
- **K05, K10 and K15** approximate KOReader +½, +1 and +1½. Each level starts from the original outlines. Wider advances may change line breaks.
- **Medium** uses the native Medium designs of both sources. Compare the counters and spacing with K10 at your usual reading size. Both target weight 500.

**Style weights in the upcoming v1.1.0 build**

![TW styles across Original, K05, K10 and K15](docs/styles.png)

| Styles | Original | K05 | K10 | K15 |
|---|---:|---:|---:|---:|
| Regular / Italic | 400 | 450 | 500 | 550 |
| Bold / Bold Italic | 700 | 750 | 800 | 850 |

Bold starts from the original Bold face, and Bold Italic from the original Bold Italic. The table shows TTF weight values. Full TTF and CPFont include all four styles. Compact X3 TTF includes Regular and Bold. The same rule applies to TW, TC and both Vertical editions. Original and Medium are unchanged. Replace the whole family when upgrading to avoid mixing versions.

<a id="standard"></a>
## Standard downloads

Each link downloads a separate ZIP. For native vertical layout, use standard TTF with an engine that supports vertical features.

| Package | TW | TC |
|---|---|---|
| TTF · Original | [ZIP · 54.8 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TW-Original.zip) | [ZIP · 54.8 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TC-Original.zip) |
| TTF · Emboldened | [ZIP · 110.7 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TW-Emboldened.zip) | [ZIP · 110.8 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TC-Emboldened.zip) |
| TTF · X3 | [ZIP · 73.7 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TW-X3.zip) | [ZIP · 73.7 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TC-X3.zip) |
| CPFont · Original | [ZIP · 138.2 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TW-Original-CPFont.zip) | [ZIP · 138.1 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TC-Original-CPFont.zip) |
| CPFont · Medium | [ZIP · 140.3 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TW-Medium-CPFont.zip) | [ZIP · 140.2 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TC-Medium-CPFont.zip) |
| CPFont · K05 | [ZIP · 141.3 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TW-K05-CPFont.zip) | [ZIP · 141.1 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TC-K05-CPFont.zip) |
| CPFont · K10 | [ZIP · 143.6 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TW-K10-CPFont.zip) | [ZIP · 143.4 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TC-K10-CPFont.zip) |
| CPFont · K15 | [ZIP · 144.2 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TW-K15-CPFont.zip) | [ZIP · 144.0 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TC-K15-CPFont.zip) |

<a id="vertical"></a>
## Vertical editions for rotated pages

The [KOReader Vertical Read patch](https://github.com/plateaukao/koreader_patch_vertical_read) lays out a horizontal page and rotates it clockwise. These editions pre-rotate Chinese glyphs counterclockwise and select vertical punctuation. After rotation the Chinese is upright and Latin runs sideways.

![Simulation of the two Vertical editions after clockwise rotation](docs/vertical.png)

This preview uses actual TTF glyphs in a software simulation. **For KOReader choose TTF.** The X3 and CPFont packages below are experimental. They require an equivalent page rotation workflow. Native vertical text and screen orientation changes alone do not require these editions.

| Package | TW | TC |
|---|---|---|
| TTF · Original | [ZIP · 54.6 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TWVertical-Original.zip) | [ZIP · 54.7 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TCVertical-Original.zip) |
| TTF · Emboldened | [ZIP · 110.5 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TWVertical-Emboldened.zip) | [ZIP · 110.5 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TCVertical-Emboldened.zip) |
| TTF · X3 | [ZIP · 73.5 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TWVertical-X3.zip) | [ZIP · 73.5 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TCVertical-X3.zip) |
| CPFont · Original | [ZIP · 137.5 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TWVertical-Original-CPFont.zip) | [ZIP · 137.3 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TCVertical-Original-CPFont.zip) |
| CPFont · Medium | [ZIP · 139.2 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TWVertical-Medium-CPFont.zip) | [ZIP · 139.0 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TCVertical-Medium-CPFont.zip) |
| CPFont · K05 | [ZIP · 139.9 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TWVertical-K05-CPFont.zip) | [ZIP · 139.7 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TCVertical-K05-CPFont.zip) |
| CPFont · K10 | [ZIP · 141.2 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TWVertical-K10-CPFont.zip) | [ZIP · 141.0 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TCVertical-K10-CPFont.zip) |
| CPFont · K15 | [ZIP · 142.6 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TWVertical-K15-CPFont.zip) | [ZIP · 142.3 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TCVertical-K15-CPFont.zip) |

## Chinese and English on the X3

Compare **Regular, K05, K10 and K15** in a bilingual adaptation of *The Bookshop After the Rain*. Watch where 裡 wraps in the opening sentence, then compare the double *f* in *Coffee* and the spaces inside the letters of *sea*.

Each **528 × 792** page uses the X3 TTFs at 16 pt with two-pass anti-aliasing and Normal darkness. The simulation uses Witch(hunt) Reader’s rasterizer for the text and an X3 screenshot for the footer. Line breaks and gray tones may vary on the device. [Rendering details](docs/BUILD.md#x3-preview)

### TW

![GenKiMin EB Garamond TW full-page comparison at four weights](docs/x3/tw.png)

Native size · [Regular](docs/x3/tw/regular.png) · [K05](docs/x3/tw/k05.png) · [K10](docs/x3/tw/k10.png) · [K15](docs/x3/tw/k15.png)

### TC

![GenKiMin EB Garamond TC full-page comparison at four weights](docs/x3/tc.png)

Native size · [Regular](docs/x3/tc/regular.png) · [K05](docs/x3/tc/k05.png) · [K10](docs/x3/tc/k10.png) · [K15](docs/x3/tc/k15.png)

## Installation and limitations

Extract the ZIP first. The SD paths below apply to Witch(hunt) Reader and CrossPoint. See the [device guide](docs/READERS.en.md) for other systems.

- **TTF** · Install the desired files or import them into your reading app. Some systems list Medium as a separate family. The Emboldened archive contains three four-style families.
- **X3** · Original, K05, K10 and K15 each include Regular and Bold only. Copy selected family folders to `/fonts/` on the card. The reduced style count saves resources without reducing coverage.
- **CPFont v4** · Each archive contains one family at every integer size from 10 through 18 pt with four styles per size. Medium uses Medium and Medium Italic for regular and italic. Keep the directory structure, e.g. `/fonts/GenKiMinEBGaramondTW-K10/GenKiMinEBGaramondTW-K10_16.cpfont`. Use one format per family name. Restart the reader before selecting the family.
- **Compatibility** · The Witch(hunt) Reader host loader supports the X3 pairs and CPFont files tested here. Its TTF rasterizer may skip complex characters such as 龘 in Original. CPFont includes that bitmap but loses some ligatures and OpenType features. CrossPoint guidance is based on firmware source and v4 format checks without device testing. No physical device tests were performed for this release.
- **Integrity** · Compare downloaded ZIPs with [SHA256SUMS](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/SHA256SUMS). GitHub's source archives contain the tools and documentation. Use the links above for fonts.

## Credits and license

[GenKiMin2 2.000 by But Ko](https://github.com/ButTaiwan/genyo-font) and [EB Garamond 1.003](https://github.com/octaviopardo/EBGaramond12), processed with [font-embolden](https://github.com/sungyachang/font-embolden) and the [Witch(hunt) Reader](https://github.com/jpirnay/witchhunt-reader) converter. OpenAI Codex assisted with the merge and validation tools.

Fonts are released under [SIL OFL 1.1](OFL.txt). Keep the copyright and license notices when sharing, respect reserved names and do not sell the fonts by themselves.

[GenKiMin Alegreya](https://github.com/sungyachang/GenKiMin-Alegreya) · [Report an issue](https://github.com/sungyachang/GenKiMin-EBGaramond/issues)
