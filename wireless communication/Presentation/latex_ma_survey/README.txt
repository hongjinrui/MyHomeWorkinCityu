Movable Antennas: Communication, Channel Acquisition, and ISAC
============================================================

English academic Beamer presentation for EE6603. The nine main slides follow
Survey_Outline_v3_zh.tex and share its ten-minute allocation. Two reference
slides follow the main talk. English presenter
notes are embedded in the main source with \note{...}.

Build
-----
Use TeX Live or MiKTeX with Beamer, fontspec, TikZ, fix-cm, and
appendixnumberbeamer. Latin Modern fonts come with standard TeX installations.
Run from this directory:

  xelatex -interaction=nonstopmode -halt-on-error MA_Survey_Beamer.tex
  xelatex -interaction=nonstopmode -halt-on-error MA_Survey_Beamer.tex

Alternatively, run make. On Overleaf, upload the entire directory, select
MA_Survey_Beamer.tex as the main document, and choose XeLaTeX. Keep figures/
alongside the main file. Prebuilt vector figures are included; Python is not
needed to compile the presentation.

To build slides interleaved with English presenter notes, run make notes or:

  xelatex -jobname=MA_Survey_Notes '\def\shownotes{1}\input{MA_Survey_Beamer.tex}'
  xelatex -jobname=MA_Survey_Notes '\def\shownotes{1}\input{MA_Survey_Beamer.tex}'

This produces MA_Survey_Notes.pdf. The normal PDF hides presenter notes.
make clean removes TeX auxiliary files and preserves PDFs and sources.

Timing
------
1  0:00-1:00   Jinrui Hong     Course model, MA mechanism, and roadmap
2  1:00-2:00   Peide Li        Signal enhancement and reliability
3  2:00-3:00   Peide Li        MIMO spatial multiplexing
4  3:00-4:00   Peide Li        Multiuser interference management
5  4:00-5:50   Zhanwen Zhang   Two routes to spatial channel acquisition
6  5:50-7:00   Zhanwen Zhang   Prototypes and the control loop
7  7:00-8:10   Jinrui Hong     Array geometry and sensing
8  8:10-9:15   Jinrui Hong     Integrated sensing and communication
9  9:15-10:00  Jinrui Hong     Summary

Transitions and pauses are included. Timing and speaker assignments appear
only in these instructions and presenter notes, not on the projected slides.
The two reference slides are outside the main talk.

Figures
-------
TikZ diagrams and equations can be edited in MA_Survey_Beamer.tex. The five
PDF plots can be regenerated with python3 generate_figures.py or make figures.
Regeneration needs Python 3, NumPy, and Matplotlib; DejaVu Sans is bundled
with Matplotlib. No CJK fonts, fontconfig, network, or image model are needed.

The channel plots use a static, ideal, narrowband, far-field three-path model.
The acquisition plot shows seven noiseless measurements and no reconstruction.
The MIMO plot compares mode powers for a specified ideal 2-by-2 channel at
two receive spacings; both channels have rank two and equal total energy.
The sensing plot compares six-element steering-vector similarities, not CRB
or estimator MSE. The tradeoff curve is qualitative and has no numerical data.
Assumptions and interpretation are stated in the slides and presenter notes.

Sources and production method
-----------------------------
Content follows the existing v3 outline and S1-S9 source index. The opening
equation is from EE6603 Lecture 2, PDF page 14. Fixed arXiv versions are cited
in the appendix; their version years need not equal journal publication years.

The Beamer and visual-review workflow draws on the scientific-slides skill:
https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/scientific-slides/SKILL.md

Software/method reference:
Timothy Kassis, Vinayak Agarwal, Yuhuan He, Darshil Patel, and
Aubrey M. Brueckner (2026). Scientific Agent Skills: A Library of Procedural
Knowledge for Research Agents. https://doi.org/10.48550/arXiv.2609.00065

The CityUHK logo is the existing project asset, kept at its original aspect
ratio and colors. Its provenance is recorded in:
../source/cityu_academic_template/assets/logo_provenance.json
Source notice: https://github.com/SeanLmax/cityu-slidesgen-skills/blob/main/NOTICE.md
This is a student academic presentation.
