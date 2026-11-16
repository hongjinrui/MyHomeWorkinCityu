Movable Antennas: Communication, Channel Acquisition, and Sensing/ISAC
===================================================================

EE6603 research survey by Jinrui Hong, Peide Li, and Zhanwen Zhang.
The English and Chinese PDFs each contain 17 slides: 15 main slides and two
reference slides. Each reference section retains all 23 sources and links.
The interleaved presenter-notes PDF has 32 pages.

Build
-----
Use XeLaTeX with Beamer, fontspec, TikZ, fix-cm, and appendixnumberbeamer.
Latin Modern fonts are included in standard TeX installations.
Run from this directory:

  make slides
  make notes

Or compile the slides twice:

  xelatex -interaction=nonstopmode -halt-on-error MA_Survey_Beamer.tex
  xelatex -interaction=nonstopmode -halt-on-error MA_Survey_Beamer.tex

For Overleaf, upload this directory with figures/, select
MA_Survey_Beamer.tex as the main document, and choose XeLaTeX.
The included figure PDFs and PNGs are sufficient for compilation.

Outputs
-------
MA_Survey_Beamer.pdf: presentation slides.
MA_Survey_Notes.pdf: slides interleaved with English presenter notes.
The copies in ../ and the complete source ZIP are updated with these PDFs.
Current deliveries are PDF; the earlier Chinese PPTX remains a historical copy.

Slide guide
-----------
1       Cover
2       Position-dependent channel and the course model
3       Communication, spatial CSI/control, and sensing research map
4-5     Communication objectives and solution methods
6       SCA position updates within alternating optimization
7       Spatial acquisition: selected measurements and two inference approaches
8       NMSE comparison: 50 measurements per method, fixed Tx and 1D movable Rx
9       Dong prototype and measured spatial power at 27.5 GHz
10      Arrival feedback and the move-then-transmit protocol
11      Sensing aperture, angular ambiguity, and geometry methods
12      ISAC objectives and geometry/signal sharing
13      Ma, Qin, and Peng ISAC designs
14      Full-duplex geometry, beamforming, and self-interference
15      Summary
16-17   References in two columns: 11 entries, then 12 entries

Pages 7-10 retain their previous source, figures, wording, and presenter notes.
Their supplied-image provenance is recorded in research_maps/zhang_section_sources.json.

Speaking plan
-------------
Pages 1-3       Jinrui Hong       60 seconds
Pages 4-6       Peide Li         180 seconds
Pages 7-10      Zhanwen Zhang    150 seconds
Pages 11-14     Jinrui Hong      180 seconds
Page 15         Zhanwen Zhang     30 seconds

The total is 600 seconds. Slide-level budgets are in talk_plan.json and in the
presenter notes. All presenters use the same typography and category colors.

Figures and sources
-------------------
The channel equations, comparison tables, SCA diagram, ISAC diagram, and control
protocol are editable in the main TeX file. The sensing plot uses six ideal
uncoupled far-field elements and plots normalized steering-vector similarity.

The sampling, power, NMSE, and prototype images are in figures/zhang_*.png.
The acquisition example uses 50 measurements per method at 20 dB SNR, and the
prototype scan is at 27.5 GHz. References and model records are in references.json,
research_maps/, and figures/model_checks.json.

To regenerate the supporting analytical figures, run make figures. This requires
Python 3, NumPy, and Matplotlib. Prebuilt figures are included in the source ZIP.

The CityUHK logo is the existing project asset. Its source record is in:
../source/cityu_academic_template/assets/logo_provenance.json

Writing revision: Humanizer skill (MIT), https://github.com/blader/humanizer/blob/main/SKILL.md
Beamer workflow: https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/scientific-slides/SKILL.md
