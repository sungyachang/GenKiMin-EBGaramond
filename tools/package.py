"""Package prebuilt TTF and CPFont families into separate release downloads."""

import hashlib
import zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BUILD = ROOT / "build"
OUT = ROOT / "dist"
STEPS = ["", "-K05", "-K10", "-K15"]


def archive(item):
    name, sources, count, note = item
    if len(sources) != count:
        raise ValueError(f"{name}: expected {count} files, found {len(sources)}")
    out = OUT / (name + ".zip")
    if any("-K" in path.parent.name for path in sources):
        note += "\nK 系列的每種樣式都依級距加粗，包含粗體與包內提供的粗斜體。更新時請整組替換。\nEach included K style is emboldened from its own source, including bold styles. Replace the entire family when upgrading."
    if "Vertical" in name:
        note += "\n預旋轉版本，僅供整頁順時針旋轉 90° 的排版流程。一般直排請選普通版。\nPre-rotated CJK only for clockwise page rotation. For native vertical text use the standard edition."
        if "CPFont" in name or "X3" in name:
            note += "\n實驗版，請先確認閱讀器能旋轉整頁。\nExperimental. KOReader itself does not load CPFont."
    text = f"""{name}

{note}

TW 月版 / TC 丹版 · GenKiMin2 2.000 + EB Garamond 1.003
K05, K10, K15: synthetic +½, +1, +1½ via font-embolden.
Medium uses the original Medium outlines.
Only the Latin letters are italicized.

請保留隨附授權及著作權聲明。請勿單獨販售字型。
Redistribute under the SIL Open Font License 1.1 with the attached notices.
Do not sell the fonts by themselves.

https://github.com/sungyachang/GenKiMin-EBGaramond
https://github.com/ButTaiwan/genyo-font
https://github.com/octaviopardo/EBGaramond12
https://github.com/sungyachang/font-embolden
"""
    with zipfile.ZipFile(out, "w") as z:
        for filename, data in [
            ("OFL.txt", (ROOT / "OFL.txt").read_bytes()),
            ("README.txt", text.encode()),
        ]:
            z.writestr(zipfile.ZipInfo(filename), data)
        for p in sorted(sources):
            z.writestr(
                zipfile.ZipInfo(f"{p.parent.name}/{p.name}"),
                p.read_bytes(),
                zipfile.ZIP_DEFLATED,
                compresslevel=5,
            )
    with out.open("rb") as stream:
        digest = hashlib.file_digest(stream, "sha256").hexdigest()
    print(out.name, out.stat().st_size, flush=True)
    return f"{digest}  {out.name}\n"


def packages():
    for region in ("TW", "TC", "TWVertical", "TCVertical"):
        base = f"GenKiMinEBGaramond{region}"
        prefix = f"GenKiMinEBGaramond-{region}-"
        original = BUILD / "fonts" / base
        variants = [BUILD / "fonts" / (base + s) for s in STEPS[1:]]
        general = "在支援 TTF 的系統安裝所需的字型。\nInstall the desired TTF files on a system that supports custom fonts."
        yield prefix + "Original", list(original.glob("*.ttf")), 6, general
        yield (
            prefix + "Emboldened",
            [p for d in variants for p in d.glob("*.ttf")],
            12,
            general,
        )
        yield (
            prefix + "X3",
            [
                d / f"{d.name}-{s}.ttf"
                for d in [original] + variants
                for s in ("Regular", "Bold")
            ],
            8,
            "Witch(hunt) Reader / X3 · TTF\n請將選用的家族資料夾複製到記憶卡 /fonts/。只含 Regular、Bold。\nCopy selected family folders to /fonts/ on the card. Regular + Bold only.",
        )
        for step in ["", "-Medium"] + STEPS[1:]:
            d = BUILD / "cpf" / (base + step)
            yield (
                prefix + (step[1:] or "Original") + "-CPFont",
                [d / f"{d.name}_{size}.cpfont" for size in range(10, 19)],
                9,
                "CPFont v4 · 10–18 pt\n請將完整字型資料夾複製到記憶卡 /fonts/，同名 TTF 請分開安裝。\nCopy the family folder to /fonts/ on the card. Keep TTF and CPFont variants with the same family name separate.",
            )


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    with ThreadPoolExecutor(4) as pool:
        sums = sorted(pool.map(archive, packages()), key=lambda x: x.split()[1])
    (OUT / "SHA256SUMS").write_text("".join(sums), encoding="ascii")
