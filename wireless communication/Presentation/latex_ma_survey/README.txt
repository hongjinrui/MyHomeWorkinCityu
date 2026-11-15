Movable Antennas: Communication, Channel Acquisition, and Sensing/ISAC
===================================================================

Expanded English academic research survey for EE6603, presented by Jinrui Hong,
Peide Li, and Zhanwen Zhang. The earlier v3 outline supplies background; it no
longer limits the number or organization of slides. The cover and field-wide
research map precede domain-specific questions, models, method families,
representative papers, assumptions, and evidence.

The presentation contains 29 slides: 25 cover/content slides and four reference
slides. English presenter notes are embedded with \note{...}. No speaker names
or time allocations appear in the projected footers. Notes explain the content
without enforcing the earlier ten-minute budget.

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

Slide guide
-----------
1       Dedicated cover: title, presenters, affiliation, and larger CityUHK logo
2       Research landscape: tasks, enabling information, and method families
3-6     Position-dependent mechanism, architectures, models, optimization
7-12    Communication: reliability, MIMO, multiuser QoS, wideband, method limits
13-17   Acquisition/control: CS, tensors, Bayesian/hybrid methods, task design,
        statistical CSI, prototypes, and implementation costs
18-23   Sensing/ISAC: questions, precision/ambiguity, static/trajectory/multi-target
        methods, objective/resource choices, and representative algorithm cases
24-25   Cross-domain method selection and synthesis
26-29   Fixed primary-source references

Figures and scientific scope
----------------------------
Equations, comparison tables, and system/algorithm diagrams are editable in the
main TeX file. Five vector plots are supplied in figures/. To regenerate them,
run python3 generate_figures.py or make figures. Regeneration requires Python3,
NumPy, and Matplotlib; it does not require a network or an image-generation API.

The spatial-power and acquisition plots use a deterministic ideal three-path
field. Seven power samples are shown, with no reconstructed curve. The MIMO
example isolates two receive spacings with equal channel energy and rank two.
The sensing figure shows steering-vector similarity, rather than CRB or MSE.
The tradeoff sketch is qualitative. Their models and limitations are stated
on the relevant slides. Numerical illustrations do not replace measured data.

Research provenance
-------------------
references.json records 22 course/research sources with fixed versions, author
metadata, links, and verified modeling/method statements. Domain research maps
are retained in research_maps/. The cited studies distinguish analysis,
simulation, and hardware evidence, and distinguish MA/FAS architecture scopes.
The opening course equation comes from EE6603 Lecture2, PDFpage14.

Notable algorithm distinctions retained in the presentation:
- S4: fixed-geometry water-filling with position AO/SCA.
- S5: receiver-aware ZF/MMSE and multi-directional descent, rather than WMMSE.
- S11: parallel greedy ascent; its tap-energy proxy differs from exact OFDM rate.
- S9: the formal joint problem differs from its proposed ZF-restricted solver.
- ISAC studies can share geometry with separate resources or reuse a data waveform;
  these resource models and their sensing objectives must be compared explicitly.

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
