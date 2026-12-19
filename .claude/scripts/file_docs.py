#!/usr/bin/env python3
"""Move files to their place in my-case/ (docs/FILING-GUIDE.md).

Usage: python3 .claude/scripts/file_docs.py FROM TO [FROM TO ...]
Every move is checked first: if one is wrong, nothing moves. Never overwrites, never deletes a document.
Afterwards it removes folders of the older layout that are empty (also when run without any FROM TO).
"""
import os, shutil, sys

from check_folder import OLD, TOP, wrong_place

CASE = "my-case"


def rel(path):
    """Path inside my-case/, or None when it is somewhere else."""
    r = os.path.relpath(os.path.realpath(path), os.path.realpath(CASE))
    return None if r == "." or r.startswith("..") else r


def main(argv):
    if not os.path.isdir(CASE) or len(argv) % 2:
        sys.exit("Nothing moved: run it from the helper's folder, with pairs of FROM TO.")
    pairs, wrong, taken = list(zip(argv[::2], argv[1::2])), [], set()
    for src, dst in pairs:
        if rel(src) is None or rel(dst) is None:
            why = "only files inside my-case/ can be moved"
        elif not os.path.isfile(src):
            why = "file not found"
        elif os.path.lexists(dst) or dst.lower() in taken:
            why = "the new name is already used"
        else:
            why = wrong_place(rel(dst))
        taken.add(dst.lower())
        if why:
            wrong.append(f"{src} -> {dst}: {why}")
    if wrong:
        sys.exit("Nothing moved. Fix these first:\n" + "\n".join(wrong))
    for src, dst in pairs:
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        os.rename(src, dst)
    print(f"Moved {len(pairs)} file(s).")

    old = [d for d in os.listdir(CASE) if OLD.match(d) and d not in TOP]
    for top in old:
        for d, _, _ in os.walk(os.path.join(CASE, top), topdown=False):
            if set(os.listdir(d)) <= {".keep", ".DS_Store"}:
                shutil.rmtree(d)
    if old:
        for d in TOP:
            os.makedirs(os.path.join(CASE, d), exist_ok=True)
        if not os.path.exists(os.path.join(CASE, "README.md")):
            shutil.copy("templates/my-case/README.md", CASE)


if __name__ == "__main__":
    main(sys.argv[1:])
