#!/usr/bin/env python3
"""Check that my-case/ follows docs/FILING-GUIDE.md. Read-only: names problems, never moves or changes a file.

Usage: python3 .claude/scripts/check_folder.py [case folder, default my-case]
"""
import filecmp, os, re, sys

TOP = {"00-inbox", "01-case-file", "02-documents", "03-upload-ready", "04-ircc-letters", "99-archive"}
OLD = re.compile(r"(0[2-9]|10)-")  # layout before 2026-12-19 (02-identity-civil ... 10-upload-ready)
PERSON = re.compile(r"Main-applicant|Spouse|Child-\d+-[A-Za-z0-9-]+")
BOX = re.compile(r"Passport|Language-test|Proof-of-studies|Medical-exam|Proof-of-funds|Marriage-certificate|Common-law-union"
                 r"|Divorce-or-separation|Death-certificate|Birth-certificate|Adoption-certificate|Job-offer|Certificate-of-qualification"
                 r"|Photo|Relative-in-Canada|Other-name|Representative-form|Other-documents|(Work|Police)-[A-Za-z0-9-]+")
NAME = r"[A-Za-z0-9]+(-[A-Za-z0-9]+)+"
ORIGINAL = re.compile(NAME + r"\.(pdf|jpg|jpeg|png|tif|tiff|doc|docx)")
UPLOAD = re.compile(NAME + r"-\d+\.(pdf|jpg|png|doc|tiff)")  # formats of the IRCC secure account
LETTER = re.compile(r"\d{4}-\d{2}-\d{2}-[A-Za-z0-9-]+\.[a-z]+")
EXTRA = re.compile(r"(^|-)(draft|copy|scan)(-|\.)", re.I)
MAX_BYTES = 4_000_000  # "4 MB" for the IRCC secure account
IGNORE = {".keep", ".DS_Store", "README.md"}


def wrong_place(rel):
    """What is wrong with this path inside my-case/ (folder or file name), or None."""
    top, *folders = rel.split(os.sep)
    if top not in TOP or not folders:
        return "not in one of the 6 folders"
    name = folders.pop()
    if top == "02-documents":
        in_box = len(folders) == 2 or (len(folders) == 3 and folders[1].startswith("Work-") and folders[2] == "Pay-stubs")
        if not (in_box and PERSON.fullmatch(folders[0]) and BOX.fullmatch(folders[1])):
            return "not in a person / IRCC box folder"
        if not ORIGINAL.fullmatch(name) or EXTRA.search(name):
            return "file name or type does not follow the guide (Last-First-Document-Detail-Date.pdf)"
    elif top in ("03-upload-ready", "04-ircc-letters") and folders:
        return "no folders inside " + top
    elif top == "03-upload-ready" and (not UPLOAD.fullmatch(name) or EXTRA.search(name)):
        return "file name or type does not follow the guide (Last-First-Box-Detail-1.pdf)"
    elif top == "04-ircc-letters" and not LETTER.fullmatch(name):
        return "name should be YYYY-MM-DD-What.pdf"
    return None


def problems(case):
    """Return a list of "path: what is wrong". Empty list = tidy."""
    found, by_size = [], {}
    old = sorted(d for d in os.listdir(case) if OLD.match(d) and d not in TOP)
    if old:
        found.append(f"{old[0]}/{' …' if len(old) > 1 else ''}: older folder layout, see section 7 of the filing guide")
    found += [f"{x}: not one of the 6 folders" for x in sorted(os.listdir(case)) if x not in TOP | set(old) | IGNORE]
    for top in ("02-documents", "03-upload-ready", "04-ircc-letters"):
        for d, dirs, files in os.walk(os.path.join(case, top)):
            dirs.sort()
            for f in sorted(set(files) - IGNORE):
                path = os.path.join(d, f)
                rel, size = os.path.relpath(path, case), os.path.getsize(path)
                why = wrong_place(rel)
                if top == "02-documents":
                    same = by_size.setdefault(size, [])
                    twin = next((o for o in same if filecmp.cmp(path, o, shallow=False)), None)
                    same.append(path)
                    if twin:
                        why = why or "same file as " + os.path.relpath(twin, case)
                elif top == "03-upload-ready" and size >= MAX_BYTES:
                    why = why or "4 MB or bigger"
                if why:
                    found.append(f"{rel}: {why}")
    return found


if __name__ == "__main__":
    case = sys.argv[1] if len(sys.argv) > 1 else "my-case"
    if not os.path.isdir(case):
        sys.exit(f"{case} was not found. Run this from the helper's folder.")
    bad = problems(case)
    print("\n".join(bad) if bad else "Tidy: every file is in its place.")
    sys.exit(1 if bad else 0)
