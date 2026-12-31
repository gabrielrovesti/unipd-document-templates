#!/usr/bin/env python3
"""Build every example, in parallel, into build/.

    python tools/build.py                 everything the installed tools allow
    python tools/build.py typst thesis    only targets whose name matches a word
    python tools/build.py --strict latex  fail if a needed tool is missing

Tools are looked up on PATH: typst, latexmk or tectonic, pandoc, quarto, marp.
Choose the LaTeX engine with --engine pdf|xe|lua (latexmk only).
"""
import argparse
import os
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "build"
PDF_A = ["--pdf-standard", "a-2b"]  # what Uniweb asks for


def typst(folder, name, *extra, source="main.typ"):
    return name, "typst", folder, ["typst", "compile", "--font-path", str(ROOT / "brand/fonts"), *extra, source, str(OUT / f"{name}.pdf")]


def latex(folder, name, source="main"):
    return name, "latex", folder, [source]


TARGETS = [
    typst("Notes/Typst", "notes-typst"),
    typst("Thesis/Typst", "thesis-typst", *PDF_A),
    typst("Report/Typst", "report-typst"),
    typst("Slides/Typst", "slides-typst"),
    typst("Poster/Typst", "poster-typst"),
    typst("Exam/Typst", "exam-typst"),
    typst("Exam/Typst", "exam-typst-solutions", "--input", "solutions=true"),
    latex("Notes/LaTeX", "notes-latex"),
    latex("Thesis/LaTeX", "thesis-latex"),
    latex("Report/LaTeX", "report-latex"),
    latex("Slides/Beamer", "slides-latex"),
    latex("Slides/Beamer", "thesis-discussion-latex", "thesis-discussion"),
    latex("Poster/LaTeX", "poster-latex"),
    latex("Exam/LaTeX", "exam-latex"),
    ("notes-markdown", "pandoc", "Notes/Markdown", ["pandoc", "-d", "pdf.yaml", "notes.md", "-o", str(OUT / "notes-markdown.pdf")]),
    ("notes-quarto", "quarto", "Notes/Quarto", ["quarto", "render", "--output-dir", str(OUT / "notes-quarto")]),
    ("slides-marp", "marp", "Slides/Marp", ["marp", "--no-stdin", "slides.md", "--pdf", "-o", str(OUT / "slides-marp.pdf")]),
]


def latex_command(name, source, engine):
    work = OUT / "latex" / name
    work.mkdir(parents=True, exist_ok=True)
    if shutil.which("latexmk"):
        flag = {"pdf": "-pdf", "xe": "-pdfxe", "lua": "-pdflua"}[engine]
        return ["latexmk", flag, "-interaction=nonstopmode", "-halt-on-error", f"-outdir={work}", f"{source}.tex"], work
    if shutil.which("tectonic"):
        return ["tectonic", "-X", "compile", f"{source}.tex", "-o", str(work)], work
    return None, work


def run(target, engine):
    name, tool, folder, cmd = target
    cwd, env, work = ROOT / folder, dict(os.environ, TYPST_FONT_PATHS=str(ROOT / "brand/fonts")), None
    if tool == "latex":
        source = cmd[0]
        cmd, work = latex_command(name, source, engine)
        if cmd:  # \include writes next to the chapters, so mirror their folders
            for sub in cwd.rglob("*.tex"):
                (work / sub.parent.relative_to(cwd)).mkdir(parents=True, exist_ok=True)
    if not cmd or not shutil.which(cmd[0]):
        return name, None, f"{tool} not installed"
    cmd = [shutil.which(cmd[0]), *cmd[1:]]
    done = subprocess.run(cmd, cwd=cwd, env=env, capture_output=True, text=True, encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL)
    if done.returncode == 0 and work:
        shutil.copy(work / f"{source}.pdf", OUT / f"{name}.pdf")
    return name, done.returncode == 0, done.stdout + done.stderr


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("words", nargs="*")
    ap.add_argument("--engine", choices=["pdf", "xe", "lua"], default="pdf")
    ap.add_argument("--strict", action="store_true", help="a missing tool is an error")
    args = ap.parse_args()
    chosen = [t for t in TARGETS if not args.words or any(w in t[0] for w in args.words)]
    if not chosen:
        ap.error("no target matches; names are: " + ", ".join(t[0] for t in TARGETS))
    OUT.mkdir(exist_ok=True)
    failed = False
    with ThreadPoolExecutor(max_workers=min(4, os.cpu_count() or 1)) as pool:
        for name, ok, log in pool.map(lambda t: run(t, args.engine), chosen):
            print({True: "ok     ", False: "FAILED ", None: "skipped"}[ok], name, "" if ok else f"({log})" if ok is None else "")
            if ok is False or (ok is None and args.strict):
                failed = True
                lines = [l for l in log.splitlines() if l.strip()]
                # TeX errors start with "!" and are followed by the offending line
                errors = [x for i, l in enumerate(lines) if l.startswith("!") for x in lines[i:i + 5]]
                tail = errors[:25] or lines[-25:]
                print("\n".join("    " + l for l in tail))
                if os.environ.get("GITHUB_ACTIONS"):
                    print(f"::error title={name}::" + "%0A".join(tail)[-3000:])
    sys.exit(failed)


if __name__ == "__main__":
    main()
