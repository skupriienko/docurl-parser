# Changelog

All notable changes to this project will be documented in this file.

## [1.0.1] - 2026-12-08

### Fixed
- Replaced `pytz` with stdlib `zoneinfo.ZoneInfo("Europe/Kyiv")`.
- Added native `pypdf` PDF extraction with optional `tika` fallback and lazy `newspaper3k` import.
- Guarded CLI execution under `if __name__ == "__main__":` and fixed regex raw-string escapes.

### Added
- Deterministic offline unit tests in `tests/test_docurl_parser.py`.
- Runnable offline example in `examples/quickstart.py`.
- `docs/spec.md`, `CHANGELOG.md`, and updated `README.md`.
