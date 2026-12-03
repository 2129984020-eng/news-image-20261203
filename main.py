"""make.fun bounty: Sum up 3 December's world news in one image.

Writes the entry image to /output/entry.png. Deterministic by
construction: a byte-for-byte copy of the bundled image, no network,
no randomness, no timestamps. Python 3.13, standard library only.
"""
import hashlib
import os
import shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
DST = "/output/entry.png"

os.makedirs(os.path.dirname(DST), exist_ok=True)
shutil.copyfile(SRC, DST)

with open(DST, "rb") as f:
    digest = hashlib.sha256(f.read()).hexdigest()
print(f"wrote {DST} ({os.path.getsize(DST)} bytes, sha256 {digest})")
