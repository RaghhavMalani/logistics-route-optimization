# Read the guide

- [User guide](USER_GUIDE.md): the complete source-linked Markdown reference.
- [PDF](PortWatchX_User_Guide.pdf): 132 pages, with chapter bookmarks and 64 large landscape figure pages. The one-page panel quick reference is page 68; the two-page underneath explanation is pages 66–67.
- [Capture inventory](screenshots/CAPTURE_INVENTORY.json): 109 annotated 1440 × 900 localhost captures, their callout keys, visible text and controls.
- [Golden-path receipt](LOCAL_GOLDEN_PATH.json): eight passing local beats, no console/API errors.
- [Runtime receipt](LOCAL_RUNTIME.json): frontend and backend both frozen `3aa2859`, localhost only.
- [Content checks](CONTENT_CHECK.json) and [export checks](EXPORT_CHECK.json): links, dimensions, page count and SHA-256.

All 132 final PDF pages were rendered with Poppler and visually inspected. Embedded Segoe UI Symbol covers Command, Shift and triangle glyphs. The introduction fits one page, the pipeline explanation two pages, and the quick reference one page. Markdown and PDF retain the same source evidence and figure keys.

The wider screen library records four 503s for the unavailable offline weather-verification product on supporting Port/Admin pages. The guide explicitly documents this limitation. The connected S10 → Company → Port → Vessel → outcome path passed independently. No application logic, data or assertion was changed to manufacture a successful screenshot.

Application source: `3aa285903d795d785b562d44502b6f72d5bf6f8d`. Paper extracts: `92567c527a424c57cc392bc86b175a9a7903299d`. The held weather-release wording is identified as unreleased. R5 remains research-only.

Capture tools are `scripts/capture_user_guide.mjs` and `scripts/capture_guide_library.mjs`; export with `scripts/build_user_guide.py` using Python with ReportLab, Pillow and pypdf. Captures require the existing local panel stack and Playwright dependencies; no Railway or Vercel deployment is involved.
