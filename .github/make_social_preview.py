"""Draws .github/social-preview.png (1280x640), the image GitHub shows when the repo link is shared.

Needs Pillow and the Windows fonts Segoe UI, Consolas and Segoe UI Emoji.
Usage: python .github/make_social_preview.py
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

S = 2  # draw at 2x, then scale down for smooth edges
W, H = 1280 * S, 640 * S
FONTS = Path("C:/Windows/Fonts")
OUT = Path(__file__).resolve().parent / "social-preview.png"

BG_TOP, BG_BOTTOM = (11, 18, 32), (4, 8, 16)
WHITE, GREY, DIM = (240, 244, 250), (150, 160, 178), (98, 108, 126)
GREEN, RED, AMBER = (63, 220, 110), (255, 82, 82), (255, 190, 70)
CARD, CARD_EDGE = (20, 28, 44), (40, 52, 74)


def font(name, size):
    return ImageFont.truetype(str(FONTS / name), size * S)


bold, regular, semi = "segoeuib.ttf", "segoeui.ttf", "seguisb.ttf"
mono, mono_bold = "consola.ttf", "consolab.ttf"
EMOJI = ImageFont.truetype(str(FONTS / "seguiemj.ttf"), 109)  # Segoe UI Emoji draws in colour at 109 px


def gradient():
    img = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(img)
    for y in range(H):
        t = y / H
        d.line([(0, y), (W, y)], fill=tuple(int(a + (b - a) * t) for a, b in zip(BG_TOP, BG_BOTTOM)))
    return img


def glow(img, box, colour, radius):
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(layer).rounded_rectangle(box, 28 * S, fill=colour + (90,))
    layer = layer.filter(ImageFilter.GaussianBlur(radius * S))
    img.alpha_composite(layer)


def emoji(img, xy, char, size):
    """Paste a colour emoji scaled to `size` px (at 1x) with its top-left at xy."""
    tile = Image.new("RGBA", (140, 140), (0, 0, 0, 0))
    ImageDraw.Draw(tile).text((4, 0), char, font=EMOJI, embedded_color=True)
    tile = tile.crop(tile.getbbox()).resize((size * S, size * S), Image.LANCZOS)
    img.alpha_composite(tile, (int(xy[0]), int(xy[1])))


def card(img, d, box, edge, label, label_colour):
    glow(img, box, edge, 18)
    d.rounded_rectangle(box, 22 * S, fill=CARD, outline=edge, width=2 * S)
    x0, y0, x1, _ = box
    d.rounded_rectangle((x0, y0, x1, y0 + 46 * S), 22 * S, fill=(28, 38, 58))
    d.rectangle((x0, y0 + 24 * S, x1, y0 + 46 * S), fill=(28, 38, 58))
    for i, c in enumerate([(255, 95, 87), (254, 188, 46), (40, 200, 64)]):
        cx = x0 + (24 + i * 22) * S
        d.ellipse((cx - 6 * S, y0 + 17 * S, cx + 6 * S, y0 + 29 * S), fill=c)
    d.rounded_rectangle(box, 22 * S, outline=edge, width=2 * S)  # redraw the edge over the header
    d.text((x0 + 104 * S, y0 + 10 * S), label, font=font(bold, 20), fill=label_colour)


def main():
    img = gradient().convert("RGBA")
    d = ImageDraw.Draw(img)

    # Title and tagline
    d.text((64 * S, 36 * S), "show-me-proof", font=font(bold, 76), fill=WHITE)
    d.text((68 * S, 140 * S), "Don't tell me it works.", font=font(semi, 36), fill=GREY)
    tw = d.textlength("Don't tell me it works. ", font=font(semi, 36))
    d.text((68 * S + tw, 140 * S), "Show me.", font=font(bold, 36), fill=GREEN)

    # Left card: the usual agent reply
    L = (64 * S, 222 * S, 560 * S, 548 * S)
    card(img, d, L, RED, "WITHOUT", RED)
    x, y = L[0] + 36 * S, L[1] + 84 * S
    d.text((x, y), "Fixed!", font=font(bold, 44), fill=WHITE)
    emoji(img, (x + d.textlength("Fixed! ", font=font(bold, 44)), y + 10 * S), "✅", 42)
    d.text((x, y + 66 * S), "All tests pass.", font=font(bold, 44), fill=WHITE)
    d.text((x, y + 140 * S), "No command.", font=font(regular, 24), fill=DIM)
    d.text((x, y + 172 * S), "No output.", font=font(regular, 24), fill=DIM)

    # "NO PROOF" stamp, rotated
    stamp = Image.new("RGBA", (270 * S, 92 * S), (0, 0, 0, 0))
    sd = ImageDraw.Draw(stamp)
    sd.rounded_rectangle((6 * S, 6 * S, 264 * S, 86 * S), 12 * S, outline=RED + (235,), width=7 * S)
    sf = font(bold, 44)
    sw = sd.textlength("NO PROOF", font=sf)
    sd.text(((270 * S - sw) / 2, 14 * S), "NO PROOF", font=sf, fill=RED + (235,))
    stamp = stamp.rotate(10, resample=Image.BICUBIC, expand=True)
    img.alpha_composite(stamp, (268 * S, 420 * S))

    # Right card: the proof block
    R = (600 * S, 222 * S, 1216 * S, 548 * S)
    card(img, d, R, GREEN, "WITH show-me-proof", GREEN)
    x, y = R[0] + 32 * S, R[1] + 70 * S
    d.text((x, y), "Proof", font=font(mono_bold, 28), fill=WHITE)
    rows = [
        ("✅", "before fix  → 1.03", "bug reproduced", WHITE),
        ("✅", "after fix   → 1.04", "", WHITE),
        ("✅", "unittest    → 4 passed", "", WHITE),
        ("⚠️", "not checked: discounts > 100%", "", AMBER),
    ]
    for i, (mark, text, note, colour) in enumerate(rows):
        ry = y + (52 + i * 50) * S
        emoji(img, (x, ry + 2 * S), mark, 28)
        d.text((x + 44 * S, ry), text, font=font(mono, 26), fill=colour)
        if note:
            nx = x + 44 * S + d.textlength(text + "  ", font=font(mono, 26))
            d.text((nx, ry + 3 * S), note, font=font(regular, 22), fill=GREEN)

    # Footer
    foot = "A skill for Claude Code, Codex, Cursor and 35+ agents"
    d.text((64 * S, 578 * S), foot, font=font(regular, 24), fill=GREY)
    url = "github.com/luismgonzalezp/show-me-proof"
    uw = d.textlength(url, font=font(semi, 24))
    d.text((1216 * S - uw, 578 * S), url, font=font(semi, 24), fill=WHITE)

    img.convert("RGB").resize((1280, 640), Image.LANCZOS).save(OUT, optimize=True)
    print(f"wrote {OUT} ({OUT.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
