#!/usr/bin/env python3
"""Gera os ícones e o fundo da nova aba do tema Dark Monochrome — Brave Origin."""

from pathlib import Path

import cairo

ROOT = Path(__file__).resolve().parent.parent
ICONS = ROOT / "icons"
IMAGES = ROOT / "images"

BG = (18 / 255, 18 / 255, 18 / 255)        # #121212
SURFACE = (30 / 255, 30 / 255, 30 / 255)   # #1E1E1E
BORDER = (48 / 255, 48 / 255, 48 / 255)    # #303030
TEXT = (203 / 255, 203 / 255, 203 / 255)   # #CBCBCB


def rounded_rect(ctx, x, y, w, h, radius):
    ctx.new_sub_path()
    ctx.arc(x + w - radius, y + radius, radius, -3.14159265 / 2, 0)
    ctx.arc(x + w - radius, y + h - radius, radius, 0, 3.14159265 / 2)
    ctx.arc(x + radius, y + h - radius, radius, 3.14159265 / 2, 3.14159265)
    ctx.arc(x + radius, y + radius, radius, 3.14159265, 3 * 3.14159265 / 2)
    ctx.close_path()


def draw_icon(size: int, out: Path) -> None:
    surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, size, size)
    ctx = cairo.Context(surface)
    ctx.set_antialias(cairo.ANTIALIAS_BEST)

    # Fundo arredondado na cor da toolbar (#1E1E1E) com borda #303030.
    inset = max(0.5, size * 0.035)
    border = max(1.0, size * 0.055)
    radius = size * 0.22
    rounded_rect(ctx, inset, inset, size - 2 * inset, size - 2 * inset, radius)
    ctx.set_source_rgb(*SURFACE)
    ctx.fill_preserve()
    ctx.set_source_rgb(*BORDER)
    ctx.set_line_width(border)
    ctx.stroke()

    # Lua crescente em #CBCBCB, formada por um círculo e um recorte deslocado.
    cx, cy = size * 0.47, size * 0.52
    r = size * 0.255
    ctx.set_source_rgb(*TEXT)
    ctx.arc(cx, cy, r, 0, 6.28318530718)
    ctx.fill()

    ctx.set_source_rgb(*SURFACE)
    ctx.arc(cx + size * 0.105, cy - size * 0.075, r * 0.86, 0, 6.28318530718)
    ctx.fill()

    surface.write_to_png(str(out))


def draw_ntp_background(width: int = 1920, height: int = 1080) -> None:
    surface = cairo.ImageSurface(cairo.FORMAT_RGB24, width, height)
    ctx = cairo.Context(surface)
    ctx.set_source_rgb(*BG)
    ctx.paint()
    surface.write_to_png(str(IMAGES / "ntp_background.png"))


def draw_toolbar_background(width: int = 64, height: int = 64) -> None:
    # Imagem sólida usada para pintar toolbar, aba ativa, favoritos e painéis
    # em #1E1E1E sem depender da cor derivada de `toolbar` pelo Chromium.
    surface = cairo.ImageSurface(cairo.FORMAT_RGB24, width, height)
    ctx = cairo.Context(surface)
    ctx.set_source_rgb(*SURFACE)
    ctx.paint()
    surface.write_to_png(str(IMAGES / "toolbar_background.png"))


def main() -> None:
    ICONS.mkdir(parents=True, exist_ok=True)
    IMAGES.mkdir(parents=True, exist_ok=True)
    for size in (16, 48, 128):
        draw_icon(size, ICONS / f"icon{size}.png")
    draw_toolbar_background()
    draw_ntp_background()
    print("Assets gerados em", ROOT)


if __name__ == "__main__":
    main()
