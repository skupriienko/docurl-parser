# docurl-parser

![PDF-and-URL-parser.png](PDF-and-URL-parser.png)

Extracting clean training or analytics text from mixed PDFs and web articles usually requires juggling brittle regexes, Java-backed parsers, and top-level scripts that fail on import. `docurl-parser` provides a clean Python 3.11+ pipeline that extracts text from local PDFs (via `pypdf`) and optional web URLs, normalizes line breaks and headers, and exports UTF-8 CSV datasets.

## Quickstart

Run the offline PDF parsing quickstart on the bundled sample PDFs:

```bash
python examples/quickstart.py
```

Run the full directory parser:

```bash
python pdf_parser.py
```

## Programmatic Usage

```python
from pathlib import Path
from pdf_parser import build_corpus_dataframe

df = build_corpus_dataframe(pdf_paths=sorted(Path(".").glob("*.pdf"))[:1])
print(df[["timestamp", "cleaned_body_text"]].head())
```

## Technical Architecture & Specialist Reference

- **PDF & HTML Extraction (`func.py`)**: Uses `pypdf.PdfReader` (with optional `tika` fallback) and `BeautifulSoup` (`lxml`) to strip scripts/styles and extract plain text.
- **Regex Normalization (`pdf_parser.clean_with_regex`)**: Preserves sentence boundaries (`.\n`, `!\n`), collapses wrapped lines, and strips inline URL runs and page-number headers.
- **Timekeeping & Export (`func.create_timestamp`, `func.create_csv`)**: Timestamps records in `Europe/Kyiv` via `zoneinfo` and writes UTF-8 CSVs to `result_csv/`.

## When NOT to Use

- Do not use this lightweight extractor for OCR on scanned image-only PDFs; use Tesseract or a layout-aware OCR pipeline instead.
- Do not call `parse_article_urls()` without installing optional `newspaper3k` dependencies.

## Maintainer

Serhii Kupriienko (@skupriienko) — https://github.com/skupriienko · https://skupriienko.github.io/

## License

See [LICENSE](LICENSE).
