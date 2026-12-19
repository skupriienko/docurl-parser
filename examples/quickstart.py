"""Runnable offline quickstart for docurl-parser."""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import pdf_parser


def main() -> None:
    pdfs = sorted(ROOT.glob("*.pdf"))[:1]
    df = pdf_parser.build_corpus_dataframe(pdf_paths=pdfs)
    print(f"Parsed {len(df)} PDF(s). Columns: {list(df.columns)}")
    if not df.empty:
        preview = str(df.loc[0, "cleaned_body_text"])[:160].replace("\n", " ")
        print("Preview:", preview)


if __name__ == "__main__":
    main()
