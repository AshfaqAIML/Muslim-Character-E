#!/usr/bin/env python3
"""Bootstrap for the B03-E07 consolidated chapters-outline generator.

Concatenates the payload-*.b64 parts (payload-01 … payload-06), decodes the
gzip tar archive inside, extracts the four generator modules (parsing.py,
builders.py, adaptations.py, generate_pipeline.py) beside this file, and
runs the pipeline, which:

1. parses the repository's own authoritative sources (Master Curriculum
   Catalogue, course architectures, volume specifications and all 373
   chapter outline files),
2. writes one consolidated chapters_outline.md at each of the 26 course
   roots (B03-E07), and
3. audits the result against the catalogue, exiting non-zero on failure.

The payload packaging follows the repository's own restore-project.yml
convention (split base64 payload files). Stdlib only.
"""
import base64
import gzip
import io
import os
import sys
import tarfile

HERE = os.path.dirname(os.path.abspath(__file__))
EXPECTED = {"parsing.py", "builders.py", "adaptations.py", "generate_pipeline.py"}


def decode_payload():
    parts = sorted(p for p in os.listdir(HERE) if p.startswith("payload-") and p.endswith(".b64"))
    if not parts:
        print("No payload-*.b64 parts found; nothing to decode.")
        return False
    b64 = "".join("".join(open(os.path.join(HERE, p), encoding="ascii").read().split()) for p in parts)
    raw = base64.b64decode(b64)
    with tarfile.open(fileobj=gzip.GzipFile(fileobj=io.BytesIO(raw))) as tf:
        for m in tf.getmembers():
            if m.name not in EXPECTED:
                raise RuntimeError(f"unexpected archive member: {m.name}")
            with open(os.path.join(HERE, m.name), "wb") as f:
                f.write(tf.extractfile(m).read())
    print("Decoded payload modules:", ", ".join(sorted(EXPECTED)))
    return True


def main():
    have_all = all(os.path.exists(os.path.join(HERE, n)) for n in EXPECTED)
    if not have_all:
        if not decode_payload():
            sys.exit(1)
    sys.path.insert(0, HERE)
    import runpy
    runpy.run_path(os.path.join(HERE, "generate_pipeline.py"), run_name="__main__")


if __name__ == "__main__":
    main()
