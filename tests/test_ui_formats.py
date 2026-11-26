import re
from pathlib import Path


def test_ui_lists_export_formats_and_defaults_to_cockpit() -> None:
    source = (Path(__file__).parents[1] / "web" / "app.js").read_text(encoding="utf-8")
    html = (Path(__file__).parents[1] / "web" / "index.html").read_text(encoding="utf-8")
    formats_block = source.split("];", 1)[0]

    assert re.findall(r'\["([^"]+)", "([^"]+)"\]', formats_block) == [
        ("cockpit", "Cockpit"),
        ("9router", "9router"),
        ("sub2api", "sub2api"),
        ("codex-json", "Codex JSON"),
    ]
    assert 'const defaultFormat = FORMATS.some(([id]) => id === prefs.format) ? prefs.format : "cockpit";' in source
    assert 'cockpit_import: format === "cockpit" && cockpitImport.checked' in source
    assert "cockpitImport.checked = prefs.cockpitImport !== false;" in source
    assert "cockpitImport: cockpitImport.checked" in source
    assert 'nine_router_import: format === "9router" && nineRouterImport.checked' in source
    assert re.search(r'<input\b(?=[^>]*id="cockpit-import")(?=[^>]*type="checkbox")[^>]*>', html)
    assert re.search(r'<input\b(?=[^>]*id="nine-router-import")(?=[^>]*type="checkbox")[^>]*>', html)
    assert "nineRouterImport.checked = prefs.nineRouterImport !== false;" in source


def test_selected_format_options_change_by_destination() -> None:
    source = (Path(__file__).parents[1] / "web" / "app.js").read_text(encoding="utf-8")
    html = (Path(__file__).parents[1] / "web" / "index.html").read_text(encoding="utf-8")

    assert re.search(r'<input\b(?=[^>]*id="sub2api-export")(?=[^>]*type="checkbox")[^>]*>', html)
    assert "Xuất JSON sub2api" in html
    assert "Tự nhập vào Cockpit" in html
    assert "Tự thêm vào 9Router" in html
    assert 'format === "sub2api" && !sub2apiExport.checked' in source
    assert "updateFormatOptions();" in source
