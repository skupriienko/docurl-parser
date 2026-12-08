# Specification: `docurl-parser`

## Purpose
Extract, normalize, and export clean text corpora from local PDF documents and web article URLs into UTF-8 CSV datasets.

## Public API
- `func.py`: `create_timestamp`, `create_csv`, `url_request`, `read_pdf`, `cleaning_raw_text`, `htmlToText`, `read_html`, `read_html_files`
- `pdf_parser.py`: `clean_with_regex`, `parse_pdf_files`, `parse_article_urls`, `build_corpus_dataframe`, `main`

## Invariants
1. Importing `func` or `pdf_parser` performs zero network I/O.
2. Uses `pypdf` natively on Python 3.11+ with optional `tika` fallback, and `zoneinfo` instead of `pytz`.
3. Regexes use raw string literals to avoid Python 3.12+ escape warnings.
