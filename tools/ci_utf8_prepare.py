# -*- coding: utf-8 -*-
"""CI only: convert GBK/MBCS cpp sources to UTF-8 with BOM so MSVC on an
English-locale runner (codepage 1252) renders Chinese correctly.
Does NOT modify repository sources; run in CI workspace only.
"""
import glob

PATTERNS = [
    "alienrgb-gui/*.cpp",
    "alienfan-tools/alienfan-gui/*.cpp",
    "alien-mon/*.cpp",
]

converted = 0
for pat in PATTERNS:
    for path in glob.glob(pat):
        raw = open(path, "rb").read()
        if raw[:3] == b"\xef\xbb\xbf":
            continue  # already UTF-8 BOM
        # .rc are UTF-16LE, not matched by *.cpp
        text = raw.decode("gbk", errors="strict")
        open(path, "wb").write(b"\xef\xbb\xbf" + text.encode("utf-8"))
        converted += 1
        print("converted:", path)

print("total converted:", converted)
