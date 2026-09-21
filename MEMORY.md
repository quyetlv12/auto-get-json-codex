# Project Memory

## 2026-09-02

- Fixed `start.sh` on macOS systems where `python3` resolves to Python 3.9.
- The launcher now selects an available Python 3.11+ interpreter and recreates `.venv` if it uses an older Python.
- Added `tests/test_start_script.py`; verified with `pytest` and `bash ./start.command`.
- Updated credential parsing to accept whitespace around `|` delimiters while preserving password characters within the field.
- Added parser regression tests and clarified the accepted input format in the local UI.
- Redesigned the local UI into a compact dark operations console with format sidebar, focused workspace, monitor panel, responsive breakpoints, and clearer tabs/input states.
- Verified rendered localhost UI in the in-app browser, switched Export/Convert tabs successfully, and found no browser console errors.
- Added secure per-account and copy-all JSON actions to the Monitor for both Export and Convert jobs.
- Copy endpoints address artifacts only by job/result index, restrict reads to JSON files inside `out/`, cap artifacts at 5 MB, and omit absolute file paths from browser job responses.
- Verified copy feedback in the rendered UI, individual/all API payloads with synthetic data, JavaScript syntax, Python compilation, and the full 7-test suite.

## 2026-09-21

- Added PyInstaller desktop packaging for a native macOS app and standalone Windows executable.
- Added local build scripts plus a GitHub Actions matrix that publishes Windows and macOS artifacts on pushes to `develop`.
- Frozen builds bundle the web UI and dependencies, skip runtime `pip`, and save generated JSON under `~/GPT-Tool/out` instead of inside the application bundle.
- Added packaging regression tests; verified all 10 tests, Python/JavaScript/shell syntax, the local arm64 macOS build, ZIP integrity, code signature, `/api/health`, bundled static assets, and writable external output storage.
- Fixed Windows `ERR_EMPTY_RESPONSE` in the windowed PyInstaller build: `sys.stderr` is `None` without a console, so HTTP request logging now checks stream availability before writing.
- Added unit and live HTTP regression coverage for no-console mode; the suite now has 12 passing tests.
