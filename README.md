# LLM Architecture Lineage — a term-by-term lexicon

[![build-pdf](https://github.com/xiaoshaoning/llm-architecture-lineage/actions/workflows/build-pdf.yml/badge.svg)](https://github.com/xiaoshaoning/llm-architecture-lineage/actions/workflows/build-pdf.yml)

A study of the technical vocabulary behind Sebastian Raschka's timeline chart
*How LLMs build on each other* (Ahead of AI, 12 December 2026): where each mechanism came from,
what it computes, and how the chart claims it travelled between U.S. and Chinese labs.

**English:** `paper/llm-architecture-lexicon.en.pdf` · **中文:** `paper/llm-architecture-lexicon.zh.pdf`

---

## What is in this repository

| Path | Contents |
|---|---|
| `paper/llm-architecture-lexicon.en.tex` / `.pdf` | English paper (pdflatex), 12 pp., 37 references, 47-row term ledger |
| `paper/llm-architecture-lexicon.zh.tex` / `.pdf` | Chinese translation (xelatex + ctex), 13 pp. |
| `paper/figures/raschka-llm-lineage-chart-2026.png` | The source chart, reproduced with attribution |
| `Makefile` | Build both PDFs |
| `.github/workflows/build-pdf.yml` | CI that rebuilds and uploads both PDFs |

## Argument in brief

The chart is organised as a design space, not a list: every mechanism modifies exactly one part of a
pre-norm decoder block — position encoding, attention map, attention output, feed-forward, residual
path, or objective. Read that way, two structural findings emerge:

1. Almost every component is a **post-hoc stabiliser**, added to repair an instability created by the
   previous scale-up (QK-Norm for logit growth, attention sinks for windowed cache, bias-based
   balancing for router collapse, AttnRes for residual magnitude growth).
2. The transfer is **bidirectional**: RoPE, MLA and DSA moved China → U.S.; GQA, MTP, MoE
   specialisation and gated linear attention moved U.S. → China; and the 2026 cluster converges on a
   ~3:1 global-to-local layer ratio across Qwen4, Kimi K3 and MiMo without always citing each other.

## Method and its limits

Every term was traced to a primary source by searching arXiv for the title printed on the chart;
abstract, first-submission date and authors were recorded. Chart dates match arXiv submission dates
to within days, which is evidence the chart was drawn from the papers.

Rows that could be sourced only to model cards, blogs, or the chart itself are marked **†** in the
ledger and are described no further than the chart asserts. Nine such labels exist (e.g. *quantile
balancing*, *Marlin Mochi*, *multi-head hashing*); they are flagged as leads to verify, not as facts.

## Build

Requires TeX Live 2024+ with `ctex` (for the Chinese edition).

```bash
make en     # pdflatex, twice
make zh     # xelatex, twice  (needs CJK fonts: ctex picks Fandol on Linux, SimSun on Windows)
make        # both
make clean  # remove aux/log files
```

## Attribution and licence

- Prose (English original and Chinese translation): **CC BY 4.0** — see `LICENSE`.
- The chart in `paper/figures/` is © Sebastian Raschka and is reproduced at reduced resolution for
  commentary and criticism; it is **not** covered by the CC licence above. Cite the original:
  <https://magazine.sebastianraschka.com/p/how-us-and-chinese-llms-build-on> (paid-subscriber post;
  this repository contains no part of the article's text beyond quoted technical claims).
- All paper titles and arXiv identifiers belong to their respective authors.

## Citation

```bibtex
@misc{llm-architecture-lexicon-2026,
  title  = {A Lexicon of Modern LLM Architecture: History and Mechanics of the Components in
            "How LLMs Build on Each Other"},
  year   = {2026},
  note   = {Compiled from the source chart and primary literature},
  url    = {https://github.com/xiaoshaoning/llm-architecture-lineage}
}
```

---

## 中文说明

本仓库以 Sebastian Raschka 的时间线图《How LLMs build on each other》中的术语为纲，逐条考订每一机制的
源流（论文、日期、作者）、具体计算内容，以及图中主张的其在美中实验室间的流转路径。凡能溯及 arXiv
一手文献者均逐条核校；仅能溯及模型卡、博客或图本身的条目，在台账中标以 **†**，并仅依图所述陈述。

- 英文版：`paper/llm-architecture-lexicon.en.pdf`
- 中文版：`paper/llm-architecture-lexicon.zh.pdf`（xelatex + ctex 编译）
- 源图：`paper/figures/raschka-llm-lineage-chart-2026.png`（版权属原作者，为评述目的转载）

编译：`make en`、`make zh` 或 `make`；需要 TeX Live（含 ctex）。
