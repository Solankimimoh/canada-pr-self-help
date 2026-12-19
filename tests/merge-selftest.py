#!/usr/bin/env python3
"""Self-test for .claude/scripts/merge_pdfs.py. Run from the repo root: python3 tests/merge-selftest.py"""
import os, shutil, subprocess, sys, tempfile

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPT = os.path.join(REPO, ".claude", "scripts", "merge_pdfs.py")


def tiny_pdf(text):
    objs = ["<< /Type /Catalog /Pages 2 0 R >>",
            "<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
            "<< /Type /Page /Parent 2 0 R /MediaBox [0 0 200 200] /Contents 4 0 R >>"]
    stream = f"BT /F1 12 Tf 20 100 Td ({text}) Tj ET"
    objs.append(f"<< /Length {len(stream)} >>\nstream\n{stream}\nendstream")
    out, offs = "%PDF-1.4\n", []
    for i, o in enumerate(objs, 1):
        offs.append(len(out))
        out += f"{i} 0 obj\n{o}\nendobj\n"
    x = len(out)
    out += f"xref\n0 {len(objs)+1}\n0000000000 65535 f \n" + "".join(f"{o:010d} 00000 n \n" for o in offs)
    out += f"trailer\n<< /Size {len(objs)+1} /Root 1 0 R >>\nstartxref\n{x}\n%%EOF\n"
    return out.encode()


def run(cwd, *args):
    return subprocess.run([sys.executable, SCRIPT, *args], cwd=cwd, capture_output=True, text=True)


t = tempfile.mkdtemp()
try:
    work = os.path.join(t, "my-case", "02-documents")
    os.makedirs(work)
    for n in ("a", "b"):
        open(os.path.join(work, f"{n}.pdf"), "wb").write(tiny_pdf(n))
    checks = []
    r = run(t, "my-case/03-upload-ready/ab.pdf", "my-case/02-documents/a.pdf", "my-case/02-documents/b.pdf")
    merged = os.path.join(t, "my-case", "03-upload-ready", "ab.pdf")
    data = open(merged, "rb").read() if os.path.exists(merged) else b""
    checks.append(("merges 2 PDFs", r.returncode == 0 and data.count(b"/Type /Page") - data.count(b"/Type /Pages") >= 2))
    checks.append(("inputs untouched", os.path.getsize(os.path.join(work, "a.pdf")) == len(tiny_pdf("a"))))
    checks.append(("no overwrite", run(t, "my-case/03-upload-ready/ab.pdf", "my-case/02-documents/a.pdf", "my-case/02-documents/b.pdf").returncode == 1))
    open(os.path.join(t, "outside.pdf"), "wb").write(tiny_pdf("x"))
    checks.append(("blocks files outside my-case", run(t, "my-case/03-upload-ready/x.pdf", "outside.pdf", "my-case/02-documents/a.pdf").returncode == 1))
    checks.append(("blocks non-PDF", run(t, "my-case/03-upload-ready/y.pdf", "my-case/02-documents/a.pdf", "my-case/02-documents/a.txt").returncode == 1))
    checks.append(("blocks a joined PDF next to the originals", run(t, "my-case/02-documents/ab.pdf", "my-case/02-documents/a.pdf", "my-case/02-documents/b.pdf").returncode == 1))
    for name, ok in checks:
        print(("PASS " if ok else "FAIL ") + name)
    sys.exit(0 if all(ok for _, ok in checks) else 1)
finally:
    shutil.rmtree(t)
