#!/usr/bin/env python3
"""regenerate_sfx_index.py — regera assets/sfx_index.json (formato legado, caminhos relativos à raiz)
a partir do manifest.json do pack de SFX.

Uso:
    python3 regenerate_sfx_index.py [--sfx-root <path>] [--output <path>]
A raiz vem de --sfx-root, da variável SFX_ROOT ou de ~/.config/video-editor/sfx.json.
"""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sfx_categories as C
from sfx_root import SfxRootError, resolve_sfx_root


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--sfx-root", default=None, help="padrão: SFX_ROOT ou ~/.config/video-editor/sfx.json")
    p.add_argument("--output", default=str(Path(__file__).parent.parent / "assets" / "sfx_index.json"))
    args = p.parse_args()
    try:
        root = resolve_sfx_root(args.sfx_root)
    except SfxRootError as exc:
        sys.exit(f"❌ {exc}")
    manifest_path = root / "manifest.json"
    if not manifest_path.exists():
        sys.exit(f"❌ manifest.json não encontrado em {manifest_path}")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    out = C.build_legacy_index(manifest.get("assets", []))
    Path(args.output).write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"✓ Regenerado: {args.output}")
    print(f"  Categorias: {len(out['categories'])} · Total: {out['total_files']}")
    for code, data in out["categories"].items():
        print(f"  {code}: {data['count']} files")


if __name__ == "__main__":
    main()
