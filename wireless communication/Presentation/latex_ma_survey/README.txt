Movable Antennas: Communication, Channel Acquisition, and Sensing/ISAC
===================================================================

EE6603 research survey by Jinrui Hong, Peide Li, and Zhanwen Zhang.
The English and Chinese PDFs each contain 22 slides: 20 main slides and two
reference slides. The bibliography contains all 23 sources and links.
The interleaved presenter-notes PDF has 42 pages.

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
Current deliveries are PDF. The earlier Chinese PPTX remains a historical copy.
Li's supplied PPTX is retained as source material at:
../source/li_communication/Li_Communication_Audience_Friendly.pptx

Slide guide
-----------
1       Cover
2       Position-dependent channel and the course model
3       Communication, spatial CSI/control, and sensing research map
4       Multipath: why moving one antenna can improve reception
5       Link reliability and the SNR-CDF comparison
6       MIMO stream separation: 4.39 versus 6.92 bit/s/Hz equal-power example
7       Joint transmit/receive positioning and signal updates
8       4x4 MIMO evidence: 42.1% more capacity than FPA at 15 dB
9       Multiuser uplink and interference
10      Joint user positions, transmit powers, and BS reception
11      12-user transmit-power comparison and transition to channel acquisition
12      Spatial acquisition: selected measurements and two inference approaches
13      NMSE comparison: 50 measurements per method, fixed Tx and 1D movable Rx
14      Dong prototype and measured spatial power at 27.5 GHz
15      Arrival feedback and the move-then-transmit protocol
16      Sensing aperture, angular ambiguity, and geometry methods
17      ISAC objectives and geometry/signal sharing
18      Ma, Qin, and Peng ISAC designs
19      Full-duplex geometry, beamforming, and self-interference
20      Summary
21-22   References in two columns: 11 entries, then 12 entries

Li communication section
------------------------
Pages 4-11 follow all eight content slides of Li's supplied
Li_Communication_Audience_Friendly.pptx. Its reference page is merged into the
final bibliography. Three original paper-simulation charts are retained.
The 4.39/6.92 comparison is an equal-power teaching example; the 42.1% result
is the cited 4x4 simulation at 15 dB with 15 transmit and receive paths.
Source details and image hashes are in research_maps/li_section_sources.json.

The other presenters' content is retained. The channel-acquisition section is
now on pages 12-15; its source record remains in
research_maps/zhang_section_sources.json.

Speaking plan
-------------
Pages 1-3       Jinrui Hong       60 seconds
Pages 4-11      Peide Li         180 seconds
Pages 12-15     Zhanwen Zhang    150 seconds
Pages 16-19     Jinrui Hong      180 seconds
Page 20         Zhanwen Zhang     30 seconds

The total is 600 seconds. Li's eight slide budgets are 20, 20, 25, 25, 25, 20,
25, and 20 seconds. Slide-level budgets are in talk_plan.json and the presenter
notes. All presenters use the same typography and category colors.

Figures and sources
-------------------
The channel equations, comparison tables, communication and ISAC diagrams,
and control protocol are editable in the main TeX file. The sensing plot uses
six ideal uncoupled far-field elements and normalized steering-vector similarity.

The communication evidence charts come from Li's supplied PPTX. The sampling,
power, NMSE, and prototype images for channel acquisition are in
figures/zhang_*.png. That acquisition example uses 50 measurements per method
at 20 dB SNR, and the prototype scan is at 27.5 GHz.
References and model records are in references.json, research_maps/, and
figures/model_checks.json.

To regenerate the supporting analytical figures, run make figures. This requires
Python 3, NumPy, and Matplotlib. Prebuilt figures are included in the source ZIP.

The CityUHK logo is the existing project asset. Its source record is in:
../source/cityu_academic_template/assets/logo_provenance.json

Writing revision: Humanizer skill (MIT), https://github.com/blader/humanizer/blob/main/SKILL.md
Beamer workflow: https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/scientific-slides/SKILL.md
