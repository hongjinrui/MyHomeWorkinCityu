Movable Antennas: Communication, Channel Acquisition, and Sensing/ISAC
===================================================================

English academic research survey for EE6603, presented by Jinrui Hong, Peide Li,
and Zhanwen Zhang. This version balances a broad, logically connected literature
review with a ten-minute talk. Each domain connects research questions to method
families and representative studies. Equations, diagrams, and comparisons stay
on the slides as reference material; the notes select the main spoken argument
instead of walking through every algorithm or derivation.

The presentation contains 20 slides: 16 main slides, including the cover, and
four reference slides. The interleaved presenter-notes PDF contains 36 pages.
English presenter notes are embedded with \note{...}; their target times sum
to 600 seconds. This is a timing plan, not a claim of a completed rehearsal.
No speaker names or time allocations appear in the projected footers. All three
presenter names have identical styling, and research areas use one category
color without assigning a separate color or visual priority to any presenter.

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
1       Cover: title, presenters, affiliation, and larger CityUHK logo
2       Research landscape: tasks, enabling information, and method families
3       Position-dependent mechanism and a representative spatial channel model
4-5     Communication: reliability, MIMO, multiuser QoS, wideband, solution classes
6       Method intuition: a tractable local lower bound within AO/SCA
7       Spatial acquisition: selected measurements and two inference approaches
8       Original NMSE comparison: 50 measurements per method, 1D receive region
9       Dong prototype and measured spatial power at 27.5 GHz
10      Arrival feedback and the move-then-transmit delay tradeoff
11-13   Sensing/ISAC: precision versus ambiguity, geometry questions, shared
        resources, joint objectives, and three representative method comparisons
14      Method intuition: geometry and beamforming in full-duplex MA-ISAC
15-16   Cross-domain method selection and synthesis
17-20   Fixed primary-source references

The communication and ISAC method-intuition pages use editable conceptual
diagrams and focused explanations. The SCA curve illustrates a tight lower
bound, and the ISAC diagram shows both target echoes and direct leakage.
These are explanatory schematics, not numerical results from the cited studies.

Zhanwen Zhang's replacement section
---------------------------------
Pages 7-10 adapt the content of his supplied wirless(1).pptx. Its first three
slides contain presentation material; the fourth contains a Chinese speaking
draft. The dense first source slide is split into acquisition concepts and the
original NMSE comparison. The remaining topics are the hardware prototype and
feedback/movement cost. The draft informs the English presenter notes.

Five original sampling/data/photo images are included without pixel changes.
The source control and movement diagrams are also retained as supporting
assets; their key relationships are adapted into native, editable TikZ diagrams
on page 10 to match the deck's typography and dark text. Figure provenance,
source versions, conditions, and the supplied-file hash are recorded in
research_maps/zhang_section_sources.json.

Private speaking plan
---------------------
Jinrui Hong opens the talk. The technical content assigns 180 seconds to each
presenter; Hong also delivers the 60-second opening. The final method-selection
and synthesis slides are shared between Li and Zhang. Presenter assignments,
slide-level budgets, and main messages are recorded in talk_plan.json and in
the notes, not on the projected slides. The complete spoken notes contain
about 1,000 words, leaving time for figures, transitions, and pauses. The
replacement section keeps a 150-second budget plus the 30-second closing.

Slides 1-3       Jinrui Hong       60 seconds (opening)
Slides 4-6       Peide Li         140 seconds
Slides 7-10      Zhanwen Zhang    150 seconds
Slides 11-14     Jinrui Hong      180 seconds
Slide 15         Peide Li          40 seconds
Slide 16         Zhanwen Zhang     30 seconds
Slides 17-20     References       supporting material, outside the spoken budget

Figures and scientific scope
----------------------------
Equations, comparison tables, and system/algorithm diagrams are editable in the
main TeX file. Five vector plots are supplied in figures/, including supporting
figures retained from the extended research version. To regenerate them,
run python3 generate_figures.py or make figures. Regeneration requires Python3,
NumPy, and Matplotlib; it does not require a network or an image-generation API.

The spatial-power and acquisition plots use a deterministic ideal three-path
field. Seven power samples are shown, with no reconstructed curve. The MIMO
example isolates two receive spacings with equal channel energy and rank two.
The sensing figure shows steering-vector similarity, rather than CRB or MSE.
The tradeoff sketch is qualitative. Model definitions and numerical checks are
recorded in generate_figures.py and figures/model_checks.json; slides state
the relevant limitations of the figures they use. Numerical illustrations
do not replace measured data.

The SCA, ISAC, control, and movement-protocol diagrams are native TikZ inside
the main TeX file. The supplied research images are in figures/zhang_*.png.
They are required for compilation and are included in the source package.

The acquisition comparison is the source's 1D SISO experiment: fixed Tx, one
receive MA, 50 measurements per method, and SNR 20 dB. Its crossover is not a
universal ranking. The simulated field and boundary sampling come from separate
studies. The 23.5 dB measured power span is a scan range, not an optimization or
throughput gain. Wang's move-then-transmit protocol is explicitly model-specific.

Research provenance
-------------------
references.json records 23 course/research sources with fixed versions, author
metadata, links, and verified modeling/method statements. Domain research maps
are retained in research_maps/. The cited studies distinguish analysis,
simulation, and hardware evidence, and distinguish MA/FAS architecture scopes.
The opening course equation comes from EE6603 Lecture2, PDFpage14.

Notable distinctions retained in the presentation and its research records:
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
