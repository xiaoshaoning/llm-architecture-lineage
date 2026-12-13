# Build both editions. Requires TeX Live with ctex (xelatex) for the Chinese edition.
PAPER  := paper
EN_SRC := llm-architecture-lexicon.en.tex
ZH_SRC := llm-architecture-lexicon.zh.tex

.PHONY: all en zh clean clean-en clean-zh

all: en zh

en:
	cd $(PAPER) && pdflatex -interaction=nonstopmode -halt-on-error $(EN_SRC)
	cd $(PAPER) && pdflatex -interaction=nonstopmode $(EN_SRC)

zh:
	cd $(PAPER) && xelatex -interaction=nonstopmode -halt-on-error $(ZH_SRC)
	cd $(PAPER) && xelatex -interaction=nonstopmode $(ZH_SRC)

clean:
	rm -f $(PAPER)/*.aux $(PAPER)/*.log $(PAPER)/*.out $(PAPER)/*.toc \
	      $(PAPER)/*.fls $(PAPER)/*.fdb_latexmk $(PAPER)/*.synctex.gz
