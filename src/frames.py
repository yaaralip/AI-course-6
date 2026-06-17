"""Frame renderer — draws each scene frame with Pillow.

This is the Python equivalent of a Remotion <Composition>: given a scene and a
local time, it paints one frame. Animations are driven by eased interpolation
of the local progress, mirroring Remotion's interpolate()/spring() helpers.
"""
from __future__ import annotations

import math

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from . import config
from .scene_model import Meta, Scene, hex_to_rgb

_grad_cache: dict[str, Image.Image] = {}
_font_cache: dict[tuple[str, int], ImageFont.FreeTypeFont] = {}


# --------------------------------------------------------------------------- #
#  easing
# --------------------------------------------------------------------------- #
def ease_out_cubic(p: float) -> float:
    return 1 - (1 - p) ** 3


def ease_in_out(p: float) -> float:
    return 0.5 - 0.5 * math.cos(math.pi * max(0.0, min(1.0, p)))


def ease_out_back(p: float, s: float = 1.70158) -> float:
    p -= 1
    return 1 + (s + 1) * p ** 3 + s * p ** 2


def clamp01(x: float) -> float:
    return 0.0 if x < 0 else 1.0 if x > 1 else x


# --------------------------------------------------------------------------- #
#  primitives
# --------------------------------------------------------------------------- #
def _font(kind: str, size: int) -> ImageFont.FreeTypeFont:
    key = (kind, size)
    if key in _font_cache:
        return _font_cache[key]
    path = {"title": config.TITLE_FONT, "body": config.BODY_FONT,
            "bodyb": config.BODY_BOLD_FONT}.get(kind) or config.BODY_FONT
    f = ImageFont.truetype(path, size) if path else ImageFont.load_default()
    _font_cache[key] = f
    return f


def _gradient(scene: Scene, w: int, h: int) -> Image.Image:
    if scene.id in _grad_cache:
        return _grad_cache[scene.id]
    c1 = np.array(hex_to_rgb(scene.bg[0]), dtype=np.float64)
    c2 = np.array(hex_to_rgb(scene.bg[1]), dtype=np.float64)
    # diagonal gradient for a less flat look
    yy, xx = np.mgrid[0:h, 0:w]
    t = ((xx / w) * 0.45 + (yy / h) * 0.55)
    img = (c1[None, None, :] * (1 - t)[..., None] + c2[None, None, :] * t[..., None])
    # subtle vignette
    cx, cy = w / 2, h / 2
    r = np.sqrt(((xx - cx) / cx) ** 2 + ((yy - cy) / cy) ** 2)
    vig = np.clip(1.0 - 0.18 * r ** 2, 0.6, 1.0)
    img *= vig[..., None]
    im = Image.fromarray(img.clip(0, 255).astype(np.uint8), "RGB")
    _grad_cache[scene.id] = im
    return im


def _wrap(draw, text, font, max_w):
    words, lines, cur = text.split(), [], ""
    for wd in words:
        trial = (cur + " " + wd).strip()
        if draw.textlength(trial, font=font) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines


def _text_block(draw, cx, top, lines, font, fill, line_gap=1.18, alpha=255,
                shadow=True):
    asc, desc = font.getmetrics()
    lh = int((asc + desc) * line_gap)
    y = top
    for ln in lines:
        if shadow:
            draw.text((cx + 2, y + 3), ln, font=font, fill=(3, 8, 20), anchor="ma")
        col = fill if alpha == 255 else fill + (alpha,)
        draw.text((cx, y), ln, font=font, fill=fill, anchor="ma")
        y += lh
    return y


def _motif(draw, scene: Scene, w, h, p, accent):
    """Lightweight animated decoration keyed by scene.motif."""
    a = accent
    m = scene.motif
    if m in ("storm", "overload"):
        for i in range(14):
            x = (i / 14 * w + p * 60) % w
            draw.line([(x, 0), (x - 40, h)], fill=a + (26,), width=2)
    elif m in ("spark",):
        cx, cy = w * 0.5, h * 0.40
        for i in range(16):
            ang = i / 16 * 2 * math.pi + p * 1.2
            rr = 60 + 180 * ease_out_cubic(clamp01(p * 1.4))
            x, y = cx + rr * math.cos(ang), cy + rr * math.sin(ang)
            draw.ellipse([x - 3, y - 3, x + 3, y + 3], fill=a + (90,))
    elif m == "chain":
        cy = h * 0.78
        for i in range(6):
            x = w * (0.12 + i * 0.15) + math.sin(p * 6 + i) * 6
            draw.ellipse([x - 10, cy - 10, x + 10, cy + 10], outline=a + (140,), width=3)
            if i < 5:
                draw.line([(x + 10, cy), (x + w * 0.15 - 10, cy)], fill=a + (90,), width=2)
    elif m == "calendar":
        gx, gy, cell = w * 0.62, h * 0.30, 36
        for r in range(4):
            for c in range(5):
                fill = a + (130,) if (r * 5 + c) == int(p * 19) % 20 else a + (35,)
                x, y = gx + c * cell, gy + r * cell
                draw.rectangle([x, y, x + cell - 6, y + cell - 6], outline=fill, width=2)
    elif m == "crew":
        cx, cy = w * 0.72, h * 0.42
        for i in range(5):
            ang = i / 5 * 2 * math.pi + p
            x, y = cx + 70 * math.cos(ang), cy + 70 * math.sin(ang)
            draw.ellipse([x - 14, y - 14, x + 14, y + 14], fill=a + (70,), outline=a + (160,), width=2)
        draw.ellipse([cx - 18, cy - 18, cx + 18, cy + 18], fill=a + (110,))


def render_scene_frame(scene: Scene, local_idx: int, local_n: int,
                       global_progress: float, meta: Meta) -> Image.Image:
    w, h = meta.width, meta.height
    p = local_idx / max(1, local_n - 1)
    accent = hex_to_rgb(scene.accent)

    base = _gradient(scene, w, h).copy()
    overlay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    _motif(od, scene, w, h, p, accent)
    base = Image.alpha_composite(base.convert("RGBA"), overlay).convert("RGB")
    draw = ImageDraw.Draw(base)

    # ---- per-anim title placement / reveal -------------------------------
    title_is_brand = scene.type in ("brand", "cta")
    t_size = int(h * (0.13 if title_is_brand else 0.085))
    s_size = int(h * 0.038)
    tfont = _font("title", t_size)
    sfont = _font("body", s_size)

    max_w = int(w * 0.84)
    tlines = _wrap(draw, scene.title, tfont, max_w)
    slines = _wrap(draw, scene.subtitle, sfont, int(w * 0.78))

    dx, dy = 0, 0
    reveal = clamp01(p / 0.45)            # first 45% reveals
    if scene.anim == "slide_in":
        dx = int((1 - ease_out_cubic(reveal)) * -0.18 * w)
    elif scene.anim == "fade_up":
        dy = int((1 - ease_out_cubic(reveal)) * 0.10 * h)
    elif scene.anim == "fade_out":
        reveal = 1.0
        dy = 0
    elif scene.anim == "logo_pop":
        pass  # handled by scale below

    # accent rule above the title
    block_h = len(tlines) * tfont.getmetrics()[0] * 1.2 + len(slines) * sfont.getmetrics()[0] * 1.3
    top = int(h * 0.32) + dy
    rule_y = top - int(h * 0.045)
    rule_w = int(w * 0.10 * ease_out_cubic(reveal))
    draw.rectangle([w // 2 - rule_w + dx, rule_y, w // 2 + rule_w + dx, rule_y + 5],
                   fill=accent)

    if scene.anim == "logo_pop":
        # render brand onto its own layer and scale with overshoot
        scale = 0.6 + 0.4 * ease_out_back(clamp01(p / 0.4))
        ring = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        rd = ImageDraw.Draw(ring)
        rr = int(h * 0.22 * ease_out_cubic(clamp01(p / 0.5)))
        rd.ellipse([w // 2 - rr, int(h * 0.40) - rr, w // 2 + rr, int(h * 0.40) + rr],
                   outline=accent + (120,), width=4)
        base = Image.alpha_composite(base.convert("RGBA"), ring).convert("RGB")
        draw = ImageDraw.Draw(base)
        bfont = _font("title", int(t_size * scale))
        _text_block(draw, w // 2, int(h * 0.40) - int(t_size * scale * 0.6),
                    [scene.title], bfont, config.INK)
        _text_block(draw, w // 2, int(h * 0.56), slines, sfont, config.INK_DIM)
    else:
        y_after = _text_block(draw, w // 2 + dx, top, tlines, tfont, config.INK)
        _text_block(draw, w // 2 + dx, y_after + int(h * 0.02), slines, sfont,
                    config.INK_DIM)

    # ---- persistent chrome ------------------------------------------------
    brand_font = _font("bodyb", int(h * 0.030))
    tag_font = _font("body", int(h * 0.022))
    draw.text((int(w * 0.04), int(h * 0.90)), config.BRAND, font=brand_font,
              fill=accent, anchor="lm")
    draw.text((int(w * 0.96), int(h * 0.90)), config.COURSE_TAG, font=tag_font,
              fill=config.INK_DIM, anchor="rm")
    # overall progress line at the very bottom
    gw = int(w * clamp01(global_progress))
    draw.rectangle([0, h - 5, gw, h], fill=accent)

    return base


def frame_to_rgb_bytes(img: Image.Image) -> bytes:
    return np.asarray(img, dtype=np.uint8).tobytes()
