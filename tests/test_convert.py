import json
from datetime import datetime

from gpt_tool.convert import convert_text
from gpt_tool.jwtutil import encode_b64url_json


def test_codex_json_exports_exact_fields_with_expiry_even_with_refresh_token() -> None:
    payload = encode_b64url_json({
        "exp": int(datetime.fromisoformat("2026-12-05T10:00:00+00:00").timestamp()),
        "https://api.openai.com/auth": {"chatgpt_account_id": "example-account"},
    })
    access_token = f"e30.{payload}.test"
    source = {
        "email": "ten@vidu.com",
        "access_token": access_token,
        "refresh_token": "test-refresh",
        "id_token": "test-id",
        "last_refresh": "2026-11-26T17:00:00+07:00",
        "session_token": "test-session",
    }

    assert convert_text(json.dumps(source), "codex-json") == [
        ("ten@vidu.com", {
            "type": "codex",
            "email": "ten@vidu.com",
            "account_id": "example-account",
            "access_token": access_token,
            "refresh_token": "test-refresh",
            "id_token": "test-id",
            "expired": "2026-12-05T10:00:00Z",
            "last_refresh": "2026-11-26T10:00:00Z",
        }),
    ]
