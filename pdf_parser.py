"""Extract and clean text from local PDF files and article URLs."""

from __future__ import annotations

import re
from collections.abc import Sequence
from pathlib import Path

import pandas as pd

from func import cleaning_raw_text, create_csv, create_timestamp, read_pdf

DEFAULT_URLS = [
    "https://proglib.io/p/best-format-on-cv/",
    "https://blog.bitsrc.io/15-app-ideas-to-build-and-level-up-your-coding-skills-28612c72a3b1",
    "https://proglib.io/p/python-interview/",
]


def clean_with_regex(texts: Sequence[str]) -> list[str | float]:
    """Reflow line breaks and strip inline URL runs and date/page headers."""
    cleaned_text_list: list[str | float] = []
    for article in texts:
        try:
            clean_endlines = re.sub(r"\.\n", ".+++", str(article))
            clean_endlines = re.sub(r"!\n", "!+++", clean_endlines)
            clean_endlines = re.sub(r":\n", "+++", clean_endlines)
            clean_endlines = re.sub(r"\n", " ", clean_endlines)
            enter_endlines = re.sub(r"\+{3}", "\n", clean_endlines)
            clean_two_http_links = re.sub(
                r"https?://\S+\s+https?://\S+\s+https?://\S+",
                "",
                enter_endlines,
            )
            clean_http_and_pagenumbers = re.sub(
                r"(\d{1,2}\.\d{2}\.\d{4}).+(\d{1,2}/\d{1,2})",
                "",
                clean_two_http_links,
            )
            cleaned_text_list.append(clean_http_and_pagenumbers)
        except Exception:  # noqa: BLE001
            cleaned_text_list.append(float("nan"))
    return cleaned_text_list


def parse_pdf_files(pdf_paths: Sequence[str | Path]) -> tuple[list[str], list[int]]:
    """Extract and clean text plus page counts from local PDF files."""
    texts: list[str] = []
    page_counts: list[int] = []
    for i, file_path in enumerate(pdf_paths):
        try:
            parsed = read_pdf(file_path)
            meta = parsed.get("metadata") or {}
            if isinstance(meta, dict) and "xmpTPg:NPages" in meta:
                page_counts.append(int(meta["xmpTPg:NPages"]))
            else:
                page_counts.append(0)
            content = str(parsed.get("content", ""))
            texts.append(cleaning_raw_text(content))
        except Exception:  # noqa: BLE001
            print(f"Something is wrong with reading PDF file #{i}")
    return texts, page_counts


def parse_article_urls(urls: Sequence[str]) -> tuple[list[str], list[list[object]]]:
    """Download and parse article URLs using ``newspaper3k`` if installed."""
    from newspaper import Article, Config  # type: ignore[import-not-found]

    config = Config()
    config.browser_user_agent = (
        "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    )
    config.memoize_articles = False

    url_texts: list[str] = []
    articles_info: list[list[object]] = []
    for index, article_url in enumerate(urls):
        try:
            article = Article(article_url, config=config)
            article.download()
            article.parse()
            article.nlp()
            print(index, article.url, article.title)
            articles_info.append(
                [
                    article.authors,
                    article.title,
                    article.source_url,
                    article.url,
                    article.keywords,
                    article.movies,
                    article.publish_date,
                ]
            )
            url_texts.append(cleaning_raw_text(str(article.text)))
        except Exception:  # noqa: BLE001
            print("***FAILED TO DOWNLOAD***", article_url)
    return url_texts, articles_info


def build_corpus_dataframe(
    pdf_paths: Sequence[str | Path] = (),
    urls: Sequence[str] = (),
) -> pd.DataFrame:
    """Parse local PDFs and optional URLs into a cleaned DataFrame."""
    pdf_texts, _ = parse_pdf_files(pdf_paths)
    url_texts: list[str] = []
    if urls:
        url_texts, _ = parse_article_urls(urls)
    parsed_data = pdf_texts + url_texts
    df = pd.DataFrame({"body_text": parsed_data, "timestamp": create_timestamp()})
    df["cleaned_body_text"] = clean_with_regex(df["body_text"].tolist())
    return df


def main(
    directory: str | Path = ".",
    urls: Sequence[str] = (),
    output_dir: str | Path = "result_csv",
) -> Path:
    """Parse all PDFs in ``directory`` (and optional ``urls``) and write a CSV."""
    root = Path(directory)
    pdf_files = sorted(
        p for p in root.iterdir() if p.is_file() and p.suffix.lower() == ".pdf"
    )
    df = build_corpus_dataframe(pdf_paths=pdf_files, urls=urls)
    return create_csv(df, "data", output_dir=output_dir)


if __name__ == "__main__":
    main()
