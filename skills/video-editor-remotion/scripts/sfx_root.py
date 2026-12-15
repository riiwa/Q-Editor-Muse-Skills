#!/usr/bin/env python3
"""Resolve a raiz do pack de SFX: --sfx-root > env SFX_ROOT > ~/.config/video-editor/sfx.json.

Uso:
    python3 sfx_root.py                 # imprime a raiz resolvida
    python3 sfx_root.py --set PATH      # grava ~/.config/video-editor/sfx.json
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

CONFIG_PATH = Path("~/.config/video-editor/sfx.json").expanduser()


class SfxRootError(RuntimeError):
    pass


def resolve_sfx_root(cli=None, *, env=None, config_path=None) -> Path:
    env = os.environ if env is None else env
    config_path = CONFIG_PATH if config_path is None else Path(config_path)
    candidates: list[tuple[str, str]] = []
    if cli:
        candidates.append(("--sfx-root", str(cli)))
    if env.get("SFX_ROOT"):
        candidates.append(("SFX_ROOT", env["SFX_ROOT"]))
    if config_path.exists():
        try:
            value = json.loads(config_path.read_text(encoding="utf-8")).get("sfx_root")
        except (OSError, ValueError) as exc:
            raise SfxRootError(f"{config_path} ilegível: {exc}") from exc
        if value:
            candidates.append((str(config_path), value))
    for origin, value in candidates:
        path = Path(value).expanduser()
        if path.is_dir():
            return path
        raise SfxRootError(f"{origin} aponta para pasta inexistente: {path}")
    raise SfxRootError(
        "raiz de SFX não definida: use --sfx-root, a variável SFX_ROOT "
        f"ou {CONFIG_PATH} ({{\"sfx_root\": \"/caminho/do/pack\"}})"
    )


def write_config(path, config_path=None) -> Path:
    config_path = CONFIG_PATH if config_path is None else Path(config_path)
    config_path.parent.mkdir(parents=True, exist_ok=True)
    config_path.write_text(json.dumps({"sfx_root": str(path)}, indent=2) + "\n", encoding="utf-8")
    return config_path


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--set", metavar="PATH", help="grava PATH como raiz padrão")
    args = ap.parse_args()
    if args.set:
        print(f"gravado: {write_config(Path(args.set).expanduser())}")
        return
    try:
        print(resolve_sfx_root())
    except SfxRootError as exc:
        sys.exit(f"erro: {exc}")


if __name__ == "__main__":
    main()
