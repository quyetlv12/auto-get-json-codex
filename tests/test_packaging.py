from pathlib import Path

from gpt_tool import ensure_deps, server


def test_runtime_paths_use_project_out_when_running_from_source(tmp_path) -> None:
    web, out = server._runtime_paths(frozen=False, bundle_root=tmp_path, home=tmp_path / "home")

    assert web == tmp_path / "web"
    assert out == tmp_path / "out"


def test_runtime_paths_use_home_directory_when_frozen(tmp_path) -> None:
    bundle = tmp_path / "bundle"
    home = tmp_path / "home"

    web, out = server._runtime_paths(frozen=True, bundle_root=bundle, home=home)

    assert web == bundle / "web"
    assert out == home / "GPT-Tool" / "out"


def test_frozen_app_never_attempts_runtime_pip_install(monkeypatch) -> None:
    calls: list[tuple[str, ...]] = []
    monkeypatch.setattr(ensure_deps.sys, "frozen", True, raising=False)
    monkeypatch.setattr(ensure_deps, "chrome_supported", lambda: False)
    monkeypatch.setattr(ensure_deps, "_pip", lambda *args: calls.append(args))

    ensure_deps.ensure_deps()

    assert calls == []
