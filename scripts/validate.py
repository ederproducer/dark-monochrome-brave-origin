#!/usr/bin/env python3
"""Valida o manifesto e os assets do tema Dark Monochrome — Brave Origin."""

from __future__ import annotations

import json
import struct
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

REQUIRED_FILES = [
    "manifest.json",
    "icons/icon16.png",
    "icons/icon48.png",
    "icons/icon128.png",
    "images/toolbar_background.png",
    "images/ntp_background.png",
]

ALLOWED_COLORS = {
    "background_tab",
    "background_tab_inactive",
    "background_tab_incognito",
    "background_tab_incognito_inactive",
    "bookmark_text",
    "button_background",
    "frame",
    "frame_inactive",
    "frame_incognito",
    "frame_incognito_inactive",
    "ntp_background",
    "ntp_header",
    "ntp_link",
    "ntp_text",
    "omnibox_background",
    "omnibox_text",
    "tab_background_text",
    "tab_background_text_inactive",
    "tab_background_text_incognito",
    "tab_background_text_incognito_inactive",
    "tab_text",
    "toolbar",
    "toolbar_button_icon",
    "toolbar_text",
    "ntp_section",
}


def png_size(path: Path) -> tuple[int, int]:
    data = path.read_bytes()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("assinatura PNG inválida")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def fail(message: str) -> None:
    print(f"erro: {message}", file=sys.stderr)
    raise SystemExit(1)


def main() -> None:
    for rel in REQUIRED_FILES:
        if not (ROOT / rel).is_file():
            fail(f"arquivo obrigatório ausente: {rel}")

    manifest = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))

    if manifest.get("manifest_version") != 3:
        fail("manifest_version deve ser 3")

    name = manifest.get("name", "")
    if not name or len(name) > 45:
        fail("name deve ter entre 1 e 45 caracteres")

    description = manifest.get("description", "")
    if not description or len(description) > 132:
        fail("description deve ter entre 1 e 132 caracteres")

    theme = manifest.get("theme")
    if not isinstance(theme, dict):
        fail("objeto theme ausente")

    colors = theme.get("colors", {})
    if not colors:
        fail("theme.colors está vazio")

    for key, value in colors.items():
        if key not in ALLOWED_COLORS:
            fail(f"cor não reconhecida pelo Chromium: {key}")
        if not isinstance(value, list) or len(value) not in (3, 4):
            fail(f"cor {key} deve ser uma lista RGB ou RGBA")
        if not all(isinstance(channel, int) and 0 <= channel <= 255 for channel in value[:3]):
            fail(f"cor {key} contém canal fora de 0–255")

    images = theme.get("images", {})
    for key, rel_path in images.items():
        if not (ROOT / rel_path).is_file():
            fail(f"imagem ausente para {key}: {rel_path}")

    expected_sizes = {
        "icons/icon16.png": (16, 16),
        "icons/icon48.png": (48, 48),
        "icons/icon128.png": (128, 128),
        "images/toolbar_background.png": (64, 64),
        "images/ntp_background.png": (1920, 1080),
    }
    for rel, expected in expected_sizes.items():
        actual = png_size(ROOT / rel)
        if actual != expected:
            fail(f"{rel}: esperado {expected[0]}x{expected[1]}, encontrado {actual[0]}x{actual[1]}")

    print("OK: manifesto, cores e assets validados.")


if __name__ == "__main__":
    main()
