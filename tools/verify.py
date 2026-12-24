"""Check CPFont v4 slots, character coverage and bitmap bounds; test every ZIP."""

import hashlib
import struct
import zipfile

from fontTools.ttLib import TTFont
from package import BUILD, OUT, ROOT, packages


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check_font(path, codes):
    blob = path.read_bytes()
    require(struct.unpack_from("<8sHHB", blob) == (b"CPFONT\0\0", 4, 1, 4), path)
    end = 160
    for slot in range(4):
        style, ni, ng, _, _, _, kl, kr, l, r, n, start = struct.unpack_from(
            "<B3xIIBhhHHBBBI4x", blob, 32 + slot * 32
        )
        require(
            style == slot
            and ni <= 4096
            and ng <= 65536
            and max(kl, kr) <= 4096
            and start == end,
            path,
        )
        glyphs = start + 12 * ni
        chars = []
        for a, b, i in struct.iter_unpack("<III", blob[start:glyphs]):
            require(i == len(chars) and a <= b <= 0x10FFFF, path)
            chars.extend(range(a, b + 1))
        require(chars == codes[slot // 2] and len(chars) == ng, path)
        tables = glyphs + 16 * ng
        end = tables + 3 * (kl + kr) + l * r + n * 8
        total = 0
        for cp, (w, h, length, offset) in zip(
            chars, struct.iter_unpack("<BB6xH2xI", blob[glyphs:tables]), strict=True
        ):
            if length != (w * h + 3) // 4 or offset != total:
                raise ValueError(f"{path}: invalid glyph U+{cp:04X}")
            if cp in (0x41, 0x9F98, 0x66F8, 0x4E2D, 0x3002) and not any(
                blob[end + offset : end + offset + length]
            ):
                raise ValueError(f"{path}: empty glyph U+{cp:04X}")
            total += length
        end += total
    require(end == len(blob), path)


if __name__ == "__main__":
    codes = []
    for style in ("Regular", "Italic"):
        with TTFont(
            BUILD
            / "fonts"
            / "GenKiMinEBGaramondTW"
            / f"GenKiMinEBGaramondTW-{style}.ttf"
        ) as face:
            codes.append(sorted(face.getBestCmap()))
    ttfs = list((BUILD / "fonts").glob("*/*.ttf"))
    bitmaps = list((BUILD / "cpf").glob("*/*.cpfont"))
    require(len(ttfs) == 72 and len(bitmaps) == 180, "Incomplete font set")
    for p in ttfs:
        with TTFont(p, checkChecksums=2) as face:
            require(sorted(face.getBestCmap()) == codes[int("Italic" in p.name)], p)
            require(face["name"].getDebugName(6) == p.stem, p)
            if "Vertical" in p.name:
                for cp in (0x2014, 0x2015):
                    name = face.getBestCmap()[cp]
                    g = face["glyf"][name]
                    advance = face["hmtx"][name][0]
                    require(
                        g.xMin == 0 and g.xMax == advance, f"Discontinuous dash in {p}"
                    )
            if "-K" in p.name and "Bold" in p.name:
                original = p.parent.name.split("-K")[0]
                style = p.name.rsplit("-", 1)[1]
                with TTFont(BUILD / "fonts" / original / f"{original}-{style}") as base:
                    for tag in ("glyf", "cmap", "hmtx", "GSUB", "GPOS"):
                        require(
                            face.reader[tag] == base.reader[tag],
                            f"Changed {tag} in {p}",
                        )
            for tag in face.reader.tables:
                face.reader[tag]
    for path in bitmaps:
        check_font(path, codes)
    sums = {}
    for name, files, count, _ in packages():
        path = OUT / (name + ".zip")
        with zipfile.ZipFile(path) as z:
            require(
                len(z.infolist()) == count + 2
                and z.read("OFL.txt") == (ROOT / "OFL.txt").read_bytes(),
                path,
            )
            require("README.txt" in z.namelist(), path)
            for file in files:
                require(
                    z.read(f"{file.parent.name}/{file.name}") == file.read_bytes(), file
                )
        with path.open("rb") as src:
            sums[path.name] = hashlib.file_digest(src, "sha256").hexdigest()
    require(
        (OUT / "SHA256SUMS").read_text()
        == "".join(f"{sums[n]}  {n}\n" for n in sorted(sums)),
        "SHA256SUMS",
    )
    print(
        f"Verified {len(sums)} packages, {list(map(len, codes))} upright/italic mappings"
    )
