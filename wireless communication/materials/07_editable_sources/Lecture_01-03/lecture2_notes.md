# Lecture 2 transcription and solution checks

All 5 question pages and all 8 annotated/solution pages were visually inspected after rendering. Q2's frequency was additionally enlarged. This set contains six numbered question groups; Q4 has three open subquestions, and the other five questions are multiple choice.

| Question | Question PDF page | Annotated PDF page(s) | Result |
| --- | --- | --- | --- |
| Q1 | 1 | 1 | A, 10 ns |
| Q2 | 1 | 1 | C, -51.9615 Hz ≈ -52 Hz |
| Q3 | 2 | 2 | C, 120 Hz |
| Q4 | 3 | 3–4 | Td = 100 µs; full Doppler width 0.2 Hz; parts (2)(3) undetermined |
| Q5 | 4 | 5–6 | A, flat fading |
| Q6 | 5 | 7–8 | B, frequency-selective and slow fading |

## Material source discrepancy

Q4 gives Doppler support `[-0.1, +0.1] Hz`, but the supplied solution states `Ds = 0.1 Hz`. The main Lecture 2 slide 9 explicitly defines Doppler spread as `D2 - D1 = 2fv/c`, and handwritten Q3 uses the same full-width definition. Therefore the consistent full spread for Q4 is `0.2 Hz`; `0.1 Hz` is the largest absolute Doppler shift / half-width. The body explicitly reports both, identifies the supplied solution's value, and uses the lecture's full-width definition. The conclusions that flat/selective and slow/fast are undetermined are unchanged.

Q4 is interpreted in the standard worksheet sense that the given endpoints specify the extent of support. If “nonzero only when” is read purely as an upper-bound statement without attainment, the stated values are upper bounds on the spreads; the worksheet solution assumes the extents are attained.

## Handwriting and conventions

- Q1's reflected path segments are 6 m and 7 m; direct path 10 m. The requested spread is maximum excess delay, not RMS delay spread (path powers are absent).
- Q2 reads `theta = 150°`, speed `20 m/s`, carrier `900 MHz`, not 800 MHz. `900 MHz` and the motion projection produce -51.9615 Hz, agreeing with circled C (-52 Hz).
- Q3 options read 60, 104, 120, 180 Hz. Different reflected paths may arrive from different angles; their maximum difference is 120 Hz.
- Q5 uses the course's approximate coherence bandwidth `Wc ~ 1/Td`. The official example treats `W = 10 kHz < 50 kHz` as flat fading.
- Q6 uses the same simple two-path Doppler spread `2fcv/c`; converting 64 km/h to m/s gives 118.5185 Hz. The course classifies `Td = 1 µs > 1/W = 0.2 µs` as frequency selective and `Ds << W` as slow fading.
- The imported printed Q4–Q6 pages carry the legacy footer “EE6453 Mobile Communication and Networks”; the current Lecture 2 main slides say “EE6603 Wireless Communication Technologies”. No attempt was made to alter original source PDFs.
