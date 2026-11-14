# Run in the directory containing MA_Survey_Beamer.tex.
ENGINE ?= xelatex
TEXFLAGS ?= -interaction=nonstopmode -halt-on-error -file-line-error

.PHONY: all slides notes figures clean
all: slides

slides:
	$(ENGINE) $(TEXFLAGS) MA_Survey_Beamer.tex
	$(ENGINE) $(TEXFLAGS) MA_Survey_Beamer.tex

notes:
	$(ENGINE) $(TEXFLAGS) -jobname=MA_Survey_Notes '\def\shownotes{1}\input{MA_Survey_Beamer.tex}'
	$(ENGINE) $(TEXFLAGS) -jobname=MA_Survey_Notes '\def\shownotes{1}\input{MA_Survey_Beamer.tex}'

figures:
	python3 generate_figures.py

clean:
	rm -f MA_Survey_Beamer.aux MA_Survey_Beamer.log MA_Survey_Beamer.nav MA_Survey_Beamer.out MA_Survey_Beamer.snm MA_Survey_Beamer.toc MA_Survey_Beamer.vrb
	rm -f MA_Survey_Notes.aux MA_Survey_Notes.log MA_Survey_Notes.nav MA_Survey_Notes.out MA_Survey_Notes.snm MA_Survey_Notes.toc MA_Survey_Notes.vrb
