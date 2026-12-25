#!/usr/bin/env python3
"""Proud Cat, Obvious Crime Scene: Wordless Picture Contest.

Gate from the official kit: /output/entry.png, a whole PNG of
1024x1024, at most 1 MiB. The judge weighs: a wordless funny
illustration of a house cat sitting proudly beside an
overturned flowerpot or spilled coffee cup, pretending
nothing happened; the joke landing at a glance; clean staging
with cat and mess as the focal point; cat character and
expression; craft and charm. Wordless means wordless — there
is no text, no sign, no caption anywhere in the frame.

Staging decisions:
- The cat sits like a statue unveiling itself. Chin up, eyes
  closed in serene self-approval, chest out, tail curled
  neatly around the paws, one paw resting — gently,
  proprietorially — on the overturned flowerpot, the way a
  hunter poses with the trophy while denying the hunt.
- The mess is unambiguous and still moving: the pot on its
  side, soil fanned across the floor in a dark arc, the plant
  uprooted with roots in the air, one leaf on the cat's head,
  and a trail of small muddy paw prints leading from the pot
  to exactly where the cat is sitting. The prints are the
  evidence; the closed eyes are the alibi.
- Clean staging per the brief: a plain sunlit wall, a window
  of light, a floor, nothing else competing. The cat is a
  warm ginger against a cool sage wall so the silhouette and
  the smug expression read at thumbnail size.
- The expression does the heavy lifting: closed crescent
  eyes, a tiny satisfied smile, whiskers fanned, ears
  relaxed. Not guilty, not startled — pleased. Pride against
  obvious wreckage is the whole joke, so the face sells pride
  and the floor sells wreckage.

Drawn with Pillow at 2x and downscaled for smooth edges.
Fixed coordinates only: no randomness, no clock, no network,
so two runs produce byte-identical PNGs.
"""

import hashlib
import io
import math
import os
import sys

from PIL import Image, ImageDraw

SIZE = 1024
SS = 2
W = SIZE * SS

WALL = (196, 214, 196)
WALL_LOW = (178, 198, 178)
LIGHT = (244, 240, 206)
FLOOR = (188, 150, 108)
FLOOR_DARK = (164, 126, 86)
GINGER = (238, 150, 72)
GINGER_DARK = (206, 112, 44)
CREAM = (252, 232, 198)
PINK = (244, 160, 156)
NOSE = (214, 110, 110)
INK = (64, 44, 34)
POT = (196, 96, 64)
POT_DARK = (160, 72, 46)
SOIL = (96, 68, 48)
SOIL_DARK = (74, 50, 34)
LEAF = (84, 158, 92)
LEAF_DARK = (58, 124, 68)


def s(v):
    return v * SS


def ellipse(d, box, **kw):
    d.ellipse([s(box[0]), s(box[1]), s(box[2]), s(box[3])], **kw)


def rrect(d, box, radius, **kw):
    d.rounded_rectangle([s(box[0]), s(box[1]), s(box[2]), s(box[3])],
                        radius=s(radius), **kw)


def poly(d, pts, **kw):
    d.polygon([(s(x), s(y)) for x, y in pts], **kw)


def line(d, pts, width, **kw):
    d.line([(s(x), s(y)) for x, y in pts], width=s(width), **kw)


def leaf(d, cx, cy, length, angle, color):
    dx, dy = length * math.cos(angle), length * math.sin(angle)
    px, py = -dy * 0.32, dx * 0.32
    poly(d, [(cx, cy), (cx + dx * 0.5 + px, cy + dy * 0.5 + py),
             (cx + dx, cy + dy), (cx + dx * 0.5 - px, cy + dy * 0.5 - py)],
         fill=color)
    line(d, [(cx, cy), (cx + dx, cy + dy)], 4, fill=LEAF_DARK)


def paw_print(d, cx, cy, angle, scale=1.0):
    """One muddy print: a pad and four toes, rotated as a group."""
    ca, sa = math.cos(angle), math.sin(angle)

    def place(dx, dy):
        return (cx + (dx * ca - dy * sa) * scale,
                cy + (dx * sa + dy * ca) * scale)

    px, py = place(0, 8)
    ellipse(d, (px - 17 * scale, py - 13 * scale,
                px + 17 * scale, py + 13 * scale), fill=SOIL)
    for dx, dy in ((-20, -12), (-7, -20), (7, -20), (20, -12)):
        tx, ty = place(dx, dy)
        ellipse(d, (tx - 7 * scale, ty - 9 * scale,
                    tx + 7 * scale, ty + 9 * scale), fill=SOIL)


def draw_room(d):
    d.rectangle([0, 0, W, s(720)], fill=WALL)
    d.rectangle([0, s(660), W, s(720)], fill=WALL_LOW)
    # A window of afternoon light, plain and quiet.
    poly(d, [(640, 60), (960, 60), (880, 700), (560, 700)], fill=LIGHT)
    d.rectangle([0, s(720), W, W], fill=FLOOR)
    for i in range(5):
        line(d, [(0, 764 + i * 54), (1024, 764 + i * 54)], 3, fill=FLOOR_DARK)
    # Baseboard.
    d.rectangle([0, s(700), W, s(724)], fill=(226, 232, 222))
    # Soft contact shadows ground the cat and the fallen pot, so
    # both read as sitting on the floor rather than pasted on it.
    ellipse(d, (205, 905, 545, 990), fill=FLOOR_DARK)
    ellipse(d, (565, 850, 975, 970), fill=FLOOR_DARK)


def draw_crime_scene(d):
    # Soil fanned out from the fallen pot in a dark arc.
    poly(d, [(600, 830), (760, 770), (920, 820), (960, 905),
             (820, 955), (650, 940), (575, 885)], fill=SOIL)
    for cx, cy, r in ((700, 855, 26), (800, 830, 20), (875, 880, 24),
                      (745, 905, 18), (835, 920, 16), (660, 895, 15)):
        ellipse(d, (cx - r, cy - r // 2, cx + r, cy + r // 2), fill=SOIL_DARK)
    # The overturned pot, rim toward the viewer, crack and all.
    poly(d, [(615, 745), (745, 715), (790, 845), (660, 885)], fill=POT)
    ellipse(d, (600, 725, 700, 900), fill=POT_DARK)
    ellipse(d, (618, 745, 682, 880), fill=SOIL_DARK)
    line(d, [(720, 730), (700, 790), (735, 835)], 6, fill=POT_DARK)
    # The uprooted plant sprawled beside it, roots in the air.
    line(d, [(700, 810), (830, 760)], 13, fill=LEAF_DARK)
    for cx, cy, ang in ((845, 752, -0.5), (860, 780, 0.1), (838, 800, 0.7),
                        (800, 735, -1.0), (790, 795, 1.1)):
        leaf(d, cx, cy, 86, ang, LEAF)
    for ang in (-2.6, -2.2, -1.8):  # pale roots, exposed
        line(d, [(700, 810), (700 + 62 * math.cos(ang),
                              810 + 62 * math.sin(ang))], 7,
             fill=(222, 204, 170))
    # Scattered leaves, one still settling.
    leaf(d, 560, 925, 62, 0.5, LEAF)
    leaf(d, 905, 700, 56, 2.4, LEAF_DARK)
    leaf(d, 480, 860, 52, -0.4, LEAF)
    # The evidence trail: muddy prints from pot to cat.
    paw_print(d, 575, 960, -1.35)
    paw_print(d, 495, 985, -1.65, 0.95)
    paw_print(d, 120, 955, -1.9, 0.9)
    paw_print(d, 185, 985, -2.2, 0.85)


def draw_cat(d):
    cx = 370
    # Tail curled neatly around the paws: composure itself.
    d.arc([s(215), s(790), s(545), s(985)], start=300, end=150,
          fill=GINGER_DARK, width=s(46))
    d.arc([s(215), s(790), s(545), s(985)], start=300, end=150,
          fill=GINGER, width=s(34))
    for ang in (0.5, 0.95, 1.4):  # tail stripes
        tx = cx + 152 * math.cos(ang + 2.2)
        ty = 888 + 82 * math.sin(ang + 2.2)
        line(d, [(tx - 12, ty - 14), (tx + 12, ty + 14)], 10,
             fill=GINGER_DARK)
    # Haunches and upright, statue-proud body.
    ellipse(d, (235, 640, 400, 950), fill=GINGER)
    ellipse(d, (345, 640, 505, 950), fill=GINGER)
    ellipse(d, (268, 470, 472, 950), fill=GINGER)
    ellipse(d, (318, 560, 422, 920), fill=CREAM)  # chest bib
    # Tabby stripes on the shoulders.
    for y in (540, 590, 640):
        line(d, [(282, y), (330, y + 16)], 11, fill=GINGER_DARK)
        line(d, [(458, y), (410, y + 16)], 11, fill=GINGER_DARK)
    # Front legs: one planted, one resting on the trophy pot.
    rrect(d, (322, 740, 372, 945), 24, fill=GINGER)
    ellipse(d, (312, 922, 384, 960), fill=CREAM)
    line(d, [(430, 700), (615, 780)], 54, fill=GINGER)
    ellipse(d, (588, 748, 662, 808), fill=CREAM)  # paw on the pot
    for x in (608, 630):
        line(d, [(x, 762), (x + 6, 792)], 5, fill=GINGER_DARK)
    # Mud on the trophy paw: the one piece of evidence he is
    # proudly holding up for inspection.
    for cx, cy, r in ((606, 786, 11), (632, 796, 9), (646, 774, 7)):
        ellipse(d, (cx - r, cy - r // 2, cx + r, cy + r // 2),
                fill=SOIL)
    # Ears: relaxed triangles, pink inside.
    poly(d, [(272, 395), (292, 255), (372, 340)], fill=GINGER)
    poly(d, [(468, 395), (448, 255), (368, 340)], fill=GINGER)
    poly(d, [(292, 372), (304, 292), (348, 340)], fill=PINK)
    poly(d, [(448, 372), (436, 292), (392, 340)], fill=PINK)
    # Head held high.
    ellipse(d, (252, 320, 488, 580), fill=GINGER)
    ellipse(d, (300, 335, 440, 455), fill=(246, 172, 98))
    for x in (338, 370, 402):  # forehead stripes
        line(d, [(x, 338), (x, 378)], 10, fill=GINGER_DARK)
    # Muzzle, tiny nose, the smallest satisfied smile.
    ellipse(d, (315, 465, 425, 560), fill=CREAM)
    poly(d, [(356, 482), (384, 482), (370, 500)], fill=NOSE)
    line(d, [(370, 500), (370, 516)], 5, fill=INK)
    d.arc([s(338), s(500), s(370), s(538)], start=15, end=100,
          fill=INK, width=s(6))
    d.arc([s(370), s(500), s(402), s(538)], start=80, end=165,
          fill=INK, width=s(6))
    # Closed crescent eyes: serene, unbothered, innocent.
    d.arc([s(292), s(415), s(348), s(465)], start=25, end=155,
          fill=INK, width=s(9))
    d.arc([s(392), s(415), s(448), s(465)], start=25, end=155,
          fill=INK, width=s(9))
    # Blush and fanned whiskers.
    ellipse(d, (272, 472, 330, 512), fill=PINK)
    ellipse(d, (410, 472, 468, 512), fill=PINK)
    for dy, tilt in ((-16, -26), (0, -6), (16, 14)):
        line(d, [(322, 500 + dy), (205, 500 + dy + tilt)], 5,
             fill=(252, 250, 244))
        line(d, [(418, 500 + dy), (535, 500 + dy + tilt)], 5,
             fill=(252, 250, 244))
    # One leaf on his head. He has not noticed. He will not.
    leaf(d, 400, 330, 74, -0.7, LEAF)


def render():
    img = Image.new("RGB", (W, W), WALL)
    d = ImageDraw.Draw(img)
    draw_room(d)
    draw_crime_scene(d)
    draw_cat(d)
    return img.resize((SIZE, SIZE), Image.LANCZOS)


def output_path():
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if directory:
        return os.path.join(directory, "entry.png")
    if os.path.isdir("/output"):
        return "/output/entry.png"
    here = os.path.dirname(os.path.abspath(__file__))
    assets = os.path.join(here, "assets")
    os.makedirs(assets, exist_ok=True)
    return os.path.join(assets, "entry.png")


def main(argv):
    img = render()
    buffer = io.BytesIO()
    img.save(buffer, format="PNG", optimize=True)
    data = buffer.getvalue()
    if "--selftest" in argv:
        assert img.size == (SIZE, SIZE), img.size
        assert img.mode == "RGB", img.mode
        assert data.startswith(b"\x89PNG\r\n\x1a\n"), "not a PNG"
        assert len(data) <= 1024 * 1024, len(data)
        again = io.BytesIO()
        render().save(again, format="PNG", optimize=True)
        assert again.getvalue() == data, "render is not deterministic"
        print(f"selftest ok ({len(data)} bytes, "
              f"sha256 {hashlib.sha256(data).hexdigest()[:16]})")
        return 0
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as handle:
        handle.write(data)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
