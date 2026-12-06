"""Build PDF versions of the XBRL article with pandoc + xelatex."""

import os
import re
import subprocess
import sys
from pathlib import Path

import pypandoc

BASE = Path(__file__).resolve().parent

DOCUMENTS = {
    "artigo_pt_br": {
        "source": BASE / "Artigo_XBRL_pt-BR.md",
        "output": BASE / "Artigo_XBRL_pt-BR.pdf",
        "vars": {
            "lang": "pt-BR",
            "documentclass": "article",
            "fontsize": "11pt",
            "geometry": "a4paper,margin=2.2cm",
            "mainfont": "Segoe UI",
            "mathfont": "Cambria Math",
        },
    },
    "artigo_en": {
        "source": BASE / "Esqueleto_Artigo_XBRL.md",
        "output": BASE / "Artigo_XBRL_en.pdf",
        "vars": {
            "lang": "en-US",
            "documentclass": "article",
            "fontsize": "11pt",
            "geometry": "a4paper,margin=2.2cm",
            "mainfont": "Segoe UI",
            "mathfont": "Cambria Math",
        },
    },
}

COMMON_ARGS = [
    "--pdf-engine=xelatex",
    "--from=markdown+autolink_bare_uris+raw_tex",
    "-V", "colorlinks=true",
    "-V", "linkcolor=black",
    "-V", "urlcolor=blue",
    "-V", "toccolor=black",
    "-V", "indent=false",
    "-V", "table-use-row-colors=false",
]

TOC_ARGS = ["--toc", "--toc-depth=2", "-V", "toc-title=Sumário"]

TABLE_PATCH = r"""
% Wider table handling and Portuguese hyphenation support
\usepackage{longtable,booktabs,array}
\usepackage{seqsplit}
\usepackage{graphicx}
\usepackage{etoolbox}
\usepackage{xurl}
\AtBeginEnvironment{longtable}{\small}
\setlength{\LTpre}{6pt}
\setlength{\LTpost}{6pt}
\renewcommand{\arraystretch}{1.15}
\setlength{\emergencystretch}{3em}
\newcommand{\codecell}[1]{\texttt{\seqsplit{#1}}}
"""


def split_title(source: Path, workdir: Path) -> tuple[Path, str]:
    """Move the leading '# Title' heading into pandoc metadata.

    Keeps the Markdown title for editors and previews while preventing the
    title from appearing twice (once in the table of contents and once in the
    body).
    """
    text = source.read_text(encoding="utf-8")
    lines = text.splitlines()
    title = ""
    for index, line in enumerate(lines):
        if line.startswith("# "):
            title = line[2:].strip()
            del lines[index]
            break
    body = workdir / f"_body_{source.stem}.md"
    body.write_text("\n".join(lines), encoding="utf-8")
    return body, title


def build(key, spec, with_toc=False):
    source = spec["source"]
    if not source.is_file():
        raise FileNotFoundError(f"Source not found: {source}")

    body, title = split_title(source, BASE)

    header = BASE / f"_header_{key}.tex"
    header.write_text(TABLE_PATCH, encoding="utf-8")

    args = list(COMMON_ARGS) + ["--include-in-header", str(header)]
    if with_toc:
        args += TOC_ARGS
        if spec["vars"].get("lang", "").startswith("en"):
            args[-1] = "toc-title=Contents"
    if title:
        args += ["--metadata", f"title={title}"]
    for name, value in spec["vars"].items():
        args += ["-V", f"{name}={value}"]

    output = spec["output"]
    env = dict(os.environ, MIKTEX_AUTOINSTALL="1")
    command = [
        pypandoc.get_pandoc_path(),
        str(body),
        "-o", str(output),
        *args,
    ]
    result = subprocess.run(command, capture_output=True, text=True, env=env)
    header.unlink(missing_ok=True)
    body.unlink(missing_ok=True)

    if result.returncode != 0:
        print(f"[FAIL] {key}")
        print((result.stderr or result.stdout)[-3000:])
        return False

    pages = count_pages(output)
    print(f"[OK] {output.name} | {output.stat().st_size / 1024:.0f} KB | {pages} pages")
    return True


def count_pages(pdf_path):
    try:
        from pypdf import PdfReader
        return len(PdfReader(str(pdf_path)).pages)
    except Exception:
        return "?"


def main():
    argv = sys.argv[1:]
    with_toc = "--toc" in argv
    targets = [a for a in argv if not a.startswith("--")] or list(DOCUMENTS)
    failures = 0
    for key in targets:
        if key not in DOCUMENTS:
            print(f"Unknown target: {key}")
            failures += 1
            continue
        if not build(key, DOCUMENTS[key], with_toc=with_toc):
            failures += 1
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
