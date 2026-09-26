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

## 2026-09-25

- Added optional automatic Cockpit Tools import after a successful Codex export; the option is enabled by default and remembered locally.
- Uses Cockpit's supported `cockpit-tools://provider-import` deep link with a random, single-use loopback bundle URL, so account tokens are not embedded in the deep link or browser job response.
- Added per-account Cockpit delivery state and a final batch status in the UI while preserving the selected JSON export format.
- Added Cockpit security/regression tests; verified 14 tests, Python compilation, JavaScript syntax, shell syntax, and the rendered checkbox state.
- Added optional automatic 9Router import through its official Codex bulk-import route (9Router 0.4.80+), using the same machine-local CLI authentication files as the 9Router CLI.
- 9Router import is enabled by default, reports batch and per-account results, keeps token payloads out of browser responses, and never stores or displays the local CLI secret.
- Added `idToken` to the 9Router export payload and 9Router success/error/security tests; the suite now has 18 tests.
- Reduced the visible export formats to sub2api, Cockpit, and 9router; Cockpit is now selected whenever there is no valid saved choice, including after older formats were previously stored.
- Added a UI-format regression test and verified the rendered three-option radio group with Cockpit active; the suite now has 19 tests.
- Expanded the desktop layout from a fixed 1180px container to near full viewport width, widened the sidebar/workspace spacing, and raised the interface type scale for readability while preserving narrow-screen breakpoints.
- Added a full-width/type-size regression test and verified the rendered desktop layout; the suite now has 20 tests.
- Made the selected output format the single source of truth for automatic delivery: Cockpit imports only to Cockpit, 9router imports only to 9Router, and sub2api only writes JSON.
- Removed both auto-import checkboxes and their saved UI state; verified 20 tests, Python compilation, JavaScript syntax, the rendered three-option UI, and zero browser console warnings/errors.
- Increased dark-theme text contrast: primary text is white, secondary/strong text and placeholders are brighter, and the footer now reuses the readable muted token.
- Added a contrast regression test; verified 21 tests and the rendered UI with no browser console warnings/errors.
- Renamed the export actions to `Chạy tool` and `Mở file hệ thống`, replacing both arrow glyphs with inline play/folder SVG icons while preserving button behavior.
- Added a button-content regression test; verified 22 tests and the rendered controls with no browser console warnings/errors.
- Hid the optional Proxy field while retaining its empty DOM input for the existing JavaScript/backend contract, and renamed `Workers` to `Số luồng`.
- Added a hidden-control regression check, including a global `[hidden]` CSS guard; verified 23 tests and the rendered UI with no console warnings/errors.
- Renamed the browser tab to `shoptaikhoan - auto import` and added an embedded mint shopping-bag SVG favicon, avoiding extra asset/server handling.
- Added a browser-branding regression test; verified 24 tests, the live tab title, and no browser console warnings/errors.
- Moved the compact `Số luồng` control into the workspace header beside `READY`, removing the old lower control row while preserving the input ID, value, and limits.
- Added a placement regression test; verified 25 tests plus desktop/mobile rendered layouts with no browser console warnings/errors.
- Added a visible checked destination confirmation that changes with the selected format: sub2api exports JSON, Cockpit imports to Cockpit, and 9router imports to 9Router.
- Kept the confirmation read-only so it cannot reintroduce simultaneous imports; verified all three live states, 26 tests, and zero browser console warnings/errors.
- Removed the token confirmation dialog from `Chạy tool`; clicking now starts the export immediately while preserving format validation, button locking, job polling, and backend token protections.
- Added a no-confirm regression assertion; verified 26 tests and a live empty run with no dialog or browser console warnings/errors.
- Built the Windows x86-64 executable from commit `36d4811` via GitHub Actions and extracted it to `dist/GPT-Tool.exe`.
- Verified the workflow succeeded, the artifact ZIP digest matched GitHub, the archive passed integrity checks, and the output is a non-empty PE32+ Windows GUI executable.
- Rebuilt commit `36d4811` as workflow attempt #2 and replaced `dist/GPT-Tool.exe`; verified the new artifact digest, ZIP integrity, and PE32+ x86-64 output.
- Added a persistent `Tắt tool` action beside the ready status; it calls a same-origin-only shutdown endpoint, shows the stopped state, and cleanly exits the local server.
- Added UI, server-stop, and cross-origin regression coverage; verified the rendered desktop control, live one-click shutdown, Python/JavaScript syntax, and all 29 tests.
- Added a Monitor-level `Dừng tiến trình` action for active export jobs with cooperative cancellation across queued accounts and subsequent HTTP steps; completed accounts remain intact and automatic Cockpit/9Router delivery is skipped after cancellation.
- Added same-origin job-stop API protection, cancelled row/progress states, and cancellation tests; verified the full three-state UI flow (`Dừng` → `Đang dừng` → `Đã dừng`), live server continuity, syntax checks, and all 33 tests.
- Reordered the three destinations to Cockpit → 9router → sub2api while keeping Cockpit as the default; verified the rendered order, selected state, JavaScript/Python syntax, and all 33 tests.
- Moved job cancellation into the primary action: `Chạy tool` now becomes the red `Dừng tiến trình` button while an export is active, shows `Đang dừng...` after cancellation is requested, and returns to its run state when finished; removed the duplicate Monitor stop button and verified all 33 tests plus the live button states.
- Rebuilt desktop artifacts from commit `825cc23`: GitHub Actions Windows and macOS jobs both passed, the Windows PE32+ executable and macOS app/ZIP were saved under `dist/`, archive digests matched GitHub, and the macOS bundle passed a live `/api/health` smoke test plus code-signature verification.

## 2026-09-26

- Packaged the latest Apple Silicon app as `dist/GPT-Tool-macOS.dmg` with a standard `/Applications` drag target; verified the disk image checksum, mounted contents, app signature, bundled UI, and a live `/api/health` response from the app inside the mounted DMG.
- Replaced the Windows folder-based package with a single Nuitka onefile executable after users repeatedly ran an EXE without its `_internal/python311.dll` dependencies. The workflow now smoke-tests and publishes `dist/GPT-Tool.exe` directly; packaging tests enforce the self-contained artifact.
- Fixed the onefile UI returning HTTP 404: Nuitka's `__compiled__.containing_dir` points beside the original EXE, while bundled data is extracted beside `__file__`. The runtime now uses `SOURCE_ROOT` for Nuitka and the Windows smoke test verifies both `/api/health` and the rendered root page.
- The first onefile path fix still failed the new UI smoke test because the compiled entrypoint's `__file__` is already at the extraction root; using `.parent.parent` moved one directory too high. Added a focused module-root regression test and now use one parent for compiled entrypoints, two for source modules.
