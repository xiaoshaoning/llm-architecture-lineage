# Build both editions. Requires TeX Live with ctex (xelatex) for the Chinese
# edition, and Python 3 for the ledger generator.
PAPER  := paper
GEN    := $(PAPER)/generated
EN_SRC := llm-architecture-lexicon.en.tex
ZH_SRC := llm-architecture-lexicon.zh.tex
# Probe rather than ask: the Windows Store stub "python3" exists but does not run.
PYTHON := $(shell python3 -c "print(1)" >/dev/null 2>&1 && echo python3 || echo python)
EN_JOB := $(basename $(EN_SRC))
ZH_JOB := $(basename $(ZH_SRC))

.PHONY: all en zh generated clean

all: en zh

# The ledger tables are rendered from data/ledger.csv so that the source,
# date and status of every term exist in exactly one place.
$(GEN)/ledger.en.tex $(GEN)/ledger.zh.tex: data/ledger.csv tools/build_ledger.py
	$(PYTHON) tools/build_ledger.py

generated: $(GEN)/ledger.en.tex $(GEN)/ledger.zh.tex

en: generated
	cd $(PAPER) && pdflatex -interaction=nonstopmode -halt-on-error $(EN_SRC)
	cd $(PAPER) && bibtex $(EN_JOB)
	cd $(PAPER) && pdflatex -interaction=nonstopmode $(EN_SRC)
	cd $(PAPER) && pdflatex -interaction=nonstopmode $(EN_SRC)

zh: generated
	cd $(PAPER) && xelatex -interaction=nonstopmode -halt-on-error $(ZH_SRC)
	cd $(PAPER) && bibtex $(ZH_JOB)
	cd $(PAPER) && xelatex -interaction=nonstopmode $(ZH_SRC)
	cd $(PAPER) && xelatex -interaction=nonstopmode $(ZH_SRC)

clean:
	rm -f $(PAPER)/*.aux $(PAPER)/*.log $(PAPER)/*.out $(PAPER)/*.toc \
	      $(PAPER)/*.bbl $(PAPER)/*.blg $(PAPER)/*.fls $(PAPER)/*.fdb_latexmk \
	      $(PAPER)/*.synctex.gz
	rm -rf $(GEN)
