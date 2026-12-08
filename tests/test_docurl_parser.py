"""Offline unit tests for docurl-parser."""

from __future__ import annotations

from pathlib import Path

import func
import pdf_parser

REPO_ROOT = Path(__file__).resolve().parent.parent


def test_cleaning_raw_text_collapses_newlines_and_dashes() -> None:
    raw = "Header\n\n\nBody---text\n\nEnd"
    cleaned = func.cleaning_raw_text(raw)
    assert "HeaderBody-text\nEnd" == cleaned


def test_clean_with_regex_reflows_paragraphs() -> None:
    sample = ["First sentence.\nSecond line\nThird line.\n01.12.2020 Title 1/3"]
    cleaned = pdf_parser.clean_with_regex(sample)
    assert isinstance(cleaned[0], str)
    assert "First sentence.\nSecond line Third line." in cleaned[0]
    assert "01.12.2020" not in cleaned[0]


def test_html_to_text_strips_scripts() -> None:
    html = "<html><head><style>body{}</style></head><body><script>alert(1)</script><p>Hello</p></body></html>"
    assert func.htmlToText(html).strip() == "Hello"


def test_parse_bundled_pdf_offline() -> None:
    pdfs = sorted(REPO_ROOT.glob("*.pdf"))
    assert pdfs, "Expected bundled sample PDFs in repo root"
    texts, page_counts = pdf_parser.parse_pdf_files([pdfs[0]])
    assert len(texts) == 1
    assert len(texts[0]) > 50
    assert page_counts[0] >= 1


def test_build_corpus_dataframe_offline(tmp_path: Path) -> None:
    pdfs = sorted(REPO_ROOT.glob("*.pdf"))
    df = pdf_parser.build_corpus_dataframe(pdf_paths=[pdfs[0]])
    assert list(df.columns) == ["body_text", "timestamp", "cleaned_body_text"]
    assert len(df) == 1
    out_csv = func.create_csv(df, "test_data", output_dir=tmp_path)
    assert out_csv.exists()
