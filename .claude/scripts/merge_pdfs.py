#!/usr/bin/env python3
"""Join PDFs, in the order given, into one new PDF inside my-case/03-upload-ready/.

Usage: python3 .claude/scripts/merge_pdfs.py OUTPUT.pdf IN1.pdf IN2.pdf ...
Never changes or deletes the input files. Never overwrites an existing file.
Uses pypdf if installed, else the join tool built into macOS.
"""
import os, subprocess, sys

MAC_JOIN = "/System/Library/Automator/Combine PDF Pages.action/Contents/MacOS/join"


def inside_my_case(path, folder=""):
    root = os.path.realpath(os.path.join("my-case", folder))
    return os.path.realpath(path).startswith(root + os.sep)


def fail(msg):
    print("Not merged: " + msg)
    sys.exit(1)


def main(argv):
    if len(argv) < 3:
        fail("give the output file and at least 2 PDFs.")
    out, inputs = argv[0], argv[1:]
    for p in [out] + inputs:
        if not inside_my_case(p):
            fail(f"{p} is outside my-case/. Only files in your case folder can be merged.")
        if not p.lower().endswith(".pdf"):
            fail(f"{p} is not a .pdf file.")
    if not inside_my_case(out, "03-upload-ready"):
        fail("joined PDFs go in my-case/03-upload-ready/, not next to the originals.")
    for p in inputs:
        if not os.path.isfile(p):
            fail(f"{p} was not found.")
    if os.path.exists(out):
        fail(f"{out} already exists. Pick a new name; nothing was overwritten.")
    if os.path.realpath(out) in {os.path.realpath(p) for p in inputs}:
        fail("the output cannot be one of the inputs.")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)

    try:
        from pypdf import PdfWriter
        w = PdfWriter()
        for p in inputs:
            w.append(p)
        with open(out, "wb") as f:
            w.write(f)
    except ImportError:
        if not os.path.exists(MAC_JOIN):
            fail("no PDF tool found on this computer. Ask before installing pypdf "
                 "(pip install pypdf), or join the files yourself (e.g. Preview on Mac).")
        r = subprocess.run([MAC_JOIN, "-o", out] + inputs, capture_output=True, text=True)
        if r.returncode != 0:
            fail("the join tool reported an error: " + (r.stderr or r.stdout).strip()[:200])

    if not os.path.isfile(out) or os.path.getsize(out) == 0:
        fail("the new file is empty.")
    print(f"Merged {len(inputs)} files into {out} ({os.path.getsize(out) // 1024} KB). "
          "Open it and check every page before you upload.")


if __name__ == "__main__":
    main(sys.argv[1:])
