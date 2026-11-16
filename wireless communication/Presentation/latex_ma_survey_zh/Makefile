ENGINE ?= xelatex
FLAGS ?= -interaction=nonstopmode -halt-on-error -file-line-error
.PHONY: all slides notes
all: slides
slides:
	$(ENGINE) $(FLAGS) MA_Survey_Beamer_zh.tex
	$(ENGINE) $(FLAGS) MA_Survey_Beamer_zh.tex
notes:
	$(ENGINE) $(FLAGS) -jobname=MA_Survey_Notes_zh '\def\shownotes{1}\input{MA_Survey_Beamer_zh.tex}'
	$(ENGINE) $(FLAGS) -jobname=MA_Survey_Notes_zh '\def\shownotes{1}\input{MA_Survey_Beamer_zh.tex}'
