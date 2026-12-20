#!/usr/bin/env python3
"""Re-chunk the chapters-outline-generator payloads into multi-line base64.

The payload-*.b64 files are single 7928-char lines, which exceeds the
2000-character line limit of file-reading tools, making byte-exact
transport through an agent context impossible. Re-chunking into 1200-char
lines keeps every line readable, and the (patched) bootstrap joins all
whitespace-insensitively, so chunked payloads decode identically.

Also patches generate.py to join payload parts with .split() instead of
.strip() so internal newlines are stripped before base64 decoding.
"""
import os
import sys

HERE = "/home/z/my-project/chapters-outline-generator"
CHUNK = 1200

# 1. Re-chunk payloads
for i in range(1, 7):
    p = os.path.join(HERE, f"payload-{i:02d}.b64")
    s = open(p, encoding="ascii").read().strip()
    lines = [s[j:j + CHUNK] for j in range(0, len(s), CHUNK)]
    assert all(len(l) <= 2000 for l in lines)
    with open(p, "w", encoding="ascii") as f:
        f.write("\n".join(lines) + "\n")
    print(f"{os.path.basename(p)}: {len(s)} chars -> {len(lines)} lines")

# 2. Patch generate.py join to be whitespace-insensitive
gp = os.path.join(HERE, "generate.py")
src = open(gp, encoding="utf-8").read()
old = 'b64 = "".join(open(os.path.join(HERE, p), encoding="ascii").read().strip() for p in parts)'
new = 'b64 = "".join("".join(open(os.path.join(HERE, p), encoding="ascii").read().split()) for p in parts)'
if old in src:
    src = src.replace(old, new)
    with open(gp, "w", encoding="utf-8") as f:
        f.write(src)
    print("generate.py: patched join to whitespace-insensitive form")
elif new in src:
    print("generate.py: already patched")
else:
    print("generate.py: EXPECTED PATTERN NOT FOUND", file=sys.stderr)
    sys.exit(1)

# 3. Verify the re-chunked payloads still decode to the four modules
import base64
import gzip
import io
import tarfile

parts = sorted(p for p in os.listdir(HERE) if p.startswith("payload-") and p.endswith(".b64"))
assert len(parts) == 6, parts
b64 = "".join("".join(open(os.path.join(HERE, p), encoding="ascii").read().split()) for p in parts)
raw = base64.b64decode(b64)
names = sorted(m.name for m in tarfile.open(fileobj=gzip.GzipFile(fileobj=io.BytesIO(raw))).getmembers())
assert names == ["adaptations.py", "builders.py", "generate_pipeline.py", "parsing.py"], names
print("Verification OK: re-chunked payloads decode to the four modules:", ", ".join(names))
