# Build the CityUHK academic presentation

The primary deliverable is `../../CityUHK_Wireless_Academic_Template.pptx`.
This source recreates all 24 filled-in slides with native text, Office Math,
PowerPoint scatter charts (embedded Excel workbooks), vector schematics and notes.

```bash
python -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
python data/generate_data.py
python build_template.py
```

The output is `build/CityUHK_Wireless_Academic_Template.pptx`. The chart data
and fixed seed are in `data/`; generated chart workbooks are embedded in the PPTX.
`slide_index.json` lists the Chinese slide recipes.

For PDF export, install LibreOffice and render all slides, including the hidden
sizing guide. The following also generates contact sheets with PyMuPDF:

```bash
soffice --headless --convert-to 'pdf:impress_pdf_Export:{"ExportHiddenSlides":{"type":"boolean","value":"true"}}' --outdir build build/CityUHK_Wireless_Academic_Template.pptx
python render.py
```

Rendering was checked with LibreOfficeDev 26.8. Formula layout boxes use
MathText metrics to keep the native math's visual proportions in this renderer.
The `a14:m` objects remain editable Office Math. The converter's overbar close-tag
and hat-accent structure are normalized in `build_template.py`.

Arial and Cambria Math are the intended Office fonts; LibreOffice may substitute
fonts. Install Noto Sans CJK SC or choose a suitable CJK font for the Chinese slide.
No fonts are redistributed.

Logo source and original-artwork SHA-256 are recorded in
`assets/logo_provenance.json`. The logo was cropped from authentic CityUHK
January 2025 PPT artwork; it was not redrawn or recolored.
