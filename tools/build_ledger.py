#!/usr/bin/env python3
r"""Render the term ledger from data/ledger.csv into the two LaTeX fragments.

Reads:  data/ledger.csv   (one row per term: both languages, source, status)
Writes: paper/generated/ledger.en.tex
        paper/generated/ledger.zh.tex

Each output file is a complete `longtable` block (caption, headers, rows,
footer) so that the two editions \input it and carry no table data of their
own. The generated files are build artefacts: they are gitignored and rebuilt
by `make` and by CI, so they cannot drift from the CSV.

Status column: `arxiv` -> arXiv, `blog` -> official announcement only,
`chart` -> \unver (present in the chart, no primary source found).
"""
import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
CSV_PATH = os.path.join(ROOT, "data", "ledger.csv")
OUT_DIR = os.path.join(ROOT, "paper", "generated")

# Column widths are shared: the two renderings differ only in wording.
COLS = r"@{}p{4.3cm}p{2.0cm}p{1.35cm}p{6.2cm}@{}"

LABELS = {
    "en": {
        "caption": (
            "Term ledger. ``arXiv'' = primary source located and read; ``blog'' = official\n"
            "announcement only; \\unver{} = chart-only, no primary source found. Dates are first arXiv\n"
            "submission where applicable."
        ),
        "continued": "Table 1, continued",
        "header": ["Term", "Origin", "Src", "Note"],
        "status": {"arxiv": "arXiv", "blog": "blog", "chart": "\\unver"},
        "term_key": "term_en", "note_key": "note_en",
    },
    "zh": {
        "caption": (
            "术语台账。“arXiv”指已查得并阅读一手文献；“博客”指仅有官方发布；\\unver{} 指仅有图中\n"
            "信息、未查得一手文献。日期为首次 arXiv 提交日期（若有）。"
        ),
        "continued": "表 1（续）",
        "header": ["术语", "出处", "来源", "备注"],
        "status": {"arxiv": "arXiv", "blog": "博客", "chart": "\\unver"},
        "term_key": "term_zh", "note_key": "note_zh",
    },
}

# Characters that would silently break a p{}-column table cell.
FORBIDDEN = {"&": "unescaped ampersand", "%": "unescaped percent sign"}


def origin(cell):
    arxiv, date = cell["arxiv"], cell["date"]
    if arxiv and date:
        return f"{arxiv}, {date}"
    return arxiv or date or "---"


def check(text, row_no, column):
    for ch, why in FORBIDDEN.items():
        if ch in text:
            sys.exit(f"ledger.csv row {row_no}, column {column}: {why} in {text!r}")


def render(lang, rows):
    lab = LABELS[lang]
    out = [
        "{\\small",
        f"\\begin{{longtable}}{{{COLS}}}",
        f"\\caption{{{lab['caption']}}}\\label{{tab:ledger}}\\\\[2pt]",
        "\\toprule",
        " & ".join(lab["header"]) + " \\\\",
        "\\midrule",
        "\\endfirsthead",
        f"\\multicolumn{{4}}{{@{{}}l}}{{\\small\\emph{{{lab['continued']}}}}}\\\\",
        "\\toprule",
        " & ".join(lab["header"]) + " \\\\",
        "\\midrule",
        "\\endhead",
        "\\bottomrule",
        "\\endlastfoot",
    ]
    for i, row in enumerate(rows, start=2):  # 1 = header line in the CSV
        term, note = row[lab["term_key"]], row[lab["note_key"]]
        check(term, i, "term")
        check(note, i, "note")
        status = lab["status"][row["status"]]
        out.append(f"{term} & {origin(row)} & {status} & {note} \\\\")
    out += ["\\end{longtable}", "}"]
    return "\n".join(out) + "\n"


def main():
    with open(CSV_PATH, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    bad = [r["status"] for r in rows if r["status"] not in ("arxiv", "blog", "chart")]
    if bad:
        sys.exit(f"ledger.csv: unknown status value(s) {sorted(set(bad))}")
    os.makedirs(OUT_DIR, exist_ok=True)
    for lang in ("en", "zh"):
        path = os.path.join(OUT_DIR, f"ledger.{lang}.tex")
        with open(path, "w", encoding="utf-8") as f:
            f.write(render(lang, rows))
        print(f"wrote {os.path.relpath(path, ROOT)}  ({len(rows)} rows)")


if __name__ == "__main__":
    main()
