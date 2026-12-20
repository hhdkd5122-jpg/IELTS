# Print production

Markdown masters → designed A4 PDF. Navy `#16263F`, white, light grey `#F4F5F7`,
gold `#B08D3F`.

Requires pandoc, poppler-utils (`pdfunite`) and Playwright's Chromium.

```bash
cd tools/design
python3 build.py      # markdown → cover + body HTML
node topdf.js         # HTML → PDF (Chromium print)
pdfunite v1-cover.pdf v1-body.pdf ../../build/Volume-1-Student-Textbook-Chapter-1.pdf
pdfunite v3-cover.pdf v3-body.pdf ../../build/Volume-3-Teachers-Manual-Chapter-1.pdf
```

The cover is rendered as its own zero-margin document and merged, so that it
bleeds to the page edge and carries no running header or page number.

`build.py` holds the per-volume source list; add chapters there as they are written.
