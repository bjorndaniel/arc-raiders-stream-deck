#!/usr/bin/env python3
"""
Arc Raiders Stream Deck MK2 Icon Pack
Generates 256×256 PNG icons for PvE Arc Raiders gameplay.
Run:  python generate_icons.py
"""
from PIL import Image, ImageDraw, ImageFilter
import math, os

SIZE = 256
H    = SIZE // 2
OUT  = os.path.join(os.path.dirname(__file__), "icons")

# ── Colour palette ─────────────────────────────────────────────────────────────
BG      = (6,  8,  16)       # Deep space dark

# Sci-fi metal / weapon (cool blue-grays)
W_DARK  = (40,  50,  65)
W_MID   = (70,  88, 108)
W_LITE  = (115, 140, 165)
W_SHINE = (175, 205, 235)

# Blade / chrome
K_DARK  = (50,  55,  68)
K_MID   = (95, 102, 118)
K_LITE  = (155, 162, 180)
K_SHINE = (210, 216, 230)

# Medical / bio (olive-green)
M_DARK  = (44,  54,  30)
M_MID   = (80,  94,  58)
M_LITE  = (122, 138,  94)
M_SHINE = (158, 175, 128)

# Arc / electric colors
ARC_DK  = (0,  70, 130)
ARC_MID = (0, 140, 215)
ARC_LT  = (0, 185, 255)
ARC_GLW = (90, 225, 255)

# Danger / warning
RED     = (215,  55,  25)
RED_HI  = (250,  95,  70)
YEL_DK  = (160, 112,   0)
YEL_MID = (215, 160,  10)
YEL_LT  = (245, 190,  20)
YEL_HI  = (255, 225,  70)

# Neutral steel
C_DARK  = (42,  46,  58)
C_MID   = (85,  90, 106)
C_LITE  = (138, 144, 162)
C_SHINE = (205, 212, 228)

# Light beam (cool white-blue for flashlight)
BEAM    = (200, 230, 255)
BEAM_DK = (100, 160, 210)

# Labels
LBL_HI  = (155, 195, 230)
LBL_LO  = (75, 100, 130)


# ── Helpers ────────────────────────────────────────────────────────────────────

def new_canvas():
    img = Image.new("RGB", (SIZE, SIZE), BG)
    d   = ImageDraw.Draw(img)
    # Subtle radial glow (arc blue tint toward center)
    for r in range(100, 0, -1):
        t = r / 100.0
        c = tuple(int(BG[i] + (ARC_DK[i] - BG[i]) * (1 - t) * 0.4) for i in range(3))
        d.ellipse((H-r, H-r, H+r, H+r), fill=c)
    return img, d

def label(img, main_txt, sub=""):
    d = ImageDraw.Draw(img)
    try:
        from PIL import ImageFont
        font  = ImageFont.truetype("C:/Windows/Fonts/consola.ttf", 22)
        sfont = ImageFont.truetype("C:/Windows/Fonts/consola.ttf", 14)
    except Exception:
        font = sfont = None
    d.text((8, 222), main_txt, fill=LBL_HI, font=font)
    if sub:
        d.text((SIZE - 8 - len(sub)*8, 8), sub, fill=LBL_LO, font=sfont)
    return img

def poly(d, pts, fill):      d.polygon(pts, fill=fill)
def rect(d, box, fill):      d.rectangle(box, fill=fill)
def line(d, pts, fill, w=2): d.line(pts, fill=fill, width=w)
def circ(d, cx, cy, r, fill): d.ellipse((cx-r, cy-r, cx+r, cy+r), fill=fill)
def shift(pts, dx=2, dy=2):  return [(x+dx, y+dy) for x, y in pts]


# ── 01  Voice Call ─────────────────────────────────────────────────────────────
def make_voice_call():
    img, d = new_canvas()

    cx = 110

    # Head silhouette - slightly left of center to leave room for radio waves
    # Shadow
    head_shadow = [(cx-28, 48), (cx+28, 48), (cx+34, 62), (cx+34, 100),
                   (cx+44, 110), (cx+44, 135), (cx-44, 135), (cx-44, 110),
                   (cx-34, 100), (cx-34, 62)]
    poly(d, shift(head_shadow, 3, 3), (10, 12, 22))
    # Head
    head = [(cx-28, 48), (cx+28, 48), (cx+34, 62), (cx+34, 100),
            (cx+44, 110), (cx+44, 135), (cx-44, 135), (cx-44, 110),
            (cx-34, 100), (cx-34, 62)]
    poly(d, head, W_MID)
    poly(d, [(cx-27, 49), (cx+27, 49), (cx+33, 63), (cx+33, 85),
             (cx-27, 85), (cx-33, 63)], W_LITE)
    line(d, [(cx-26, 50), (cx+26, 50)], W_SHINE, 2)

    # Headset arc over head (C shape from left ear over top to right ear)
    # Arc band over top of head
    for r_off in range(4, -1, -1):
        col = W_DARK if r_off > 2 else (K_MID if r_off > 0 else K_LITE)
        d.arc((cx-36+r_off, 28+r_off, cx+36-r_off, 100-r_off), start=200, end=340, fill=col, width=6)

    # Left earpiece
    circ(d, cx-42, 105, 14, K_DARK)
    circ(d, cx-42, 105, 11, K_MID)
    circ(d, cx-42, 105,  7, ARC_DK)
    circ(d, cx-42, 105,  4, ARC_MID)

    # Right earpiece
    circ(d, cx+42, 105, 14, K_DARK)
    circ(d, cx+42, 105, 11, K_MID)
    circ(d, cx+42, 105,  7, ARC_DK)
    circ(d, cx+42, 105,  4, ARC_MID)

    # Shoulders
    shoulder = [(cx-60, 135), (cx+60, 135), (cx+70, 160), (cx+70, 195),
                (cx-70, 195), (cx-70, 160)]
    poly(d, shift(shoulder, 3, 3), (10, 12, 22))
    poly(d, shoulder, W_DARK)
    poly(d, [(cx-59, 136), (cx+59, 136), (cx+69, 161), (cx+69, 175),
             (cx-59, 175), (cx-69, 161)], W_MID)

    # Radio waves emanating from mouth area (right side)
    rx = cx + 50
    ry = 118
    for i, rad in enumerate([22, 36, 50]):
        alpha = int(255 - i * 55)
        col = ARC_LT if i < 2 else ARC_MID
        d.arc((rx - rad, ry - rad, rx + rad, ry + rad),
              start=-45, end=45, fill=col, width=3)

    img = img.filter(ImageFilter.SMOOTH)
    return label(img, "COMMS")


# ── 02  Flashlight ─────────────────────────────────────────────────────────────
def make_flashlight():
    img, d = new_canvas()

    # Flashlight body — horizontal, pointing right
    # Rear body cap (left)
    cap = [(38, 108), (52, 100), (52, 156), (38, 148)]
    poly(d, shift(cap, 3, 3), W_DARK)
    poly(d, cap, W_MID)
    poly(d, [(39, 109), (51, 101), (51, 130), (39, 130)], W_LITE)

    # Main body cylinder
    body = [(52, 96), (152, 100), (152, 156), (52, 160)]
    poly(d, shift(body, 3, 3), W_DARK)
    poly(d, body, W_MID)
    poly(d, [(52, 97), (151, 101), (151, 127), (52, 127)], W_LITE)
    line(d, [(52, 99), (151, 103)], W_SHINE, 2)
    # Grip rings on body
    for x in range(70, 150, 14):
        rect(d, [x, 98, x+4, 158], K_DARK)
        rect(d, [x+1, 99, x+3, 130], K_MID)

    # Head / bezel (front, wider)
    head = [(152, 90), (178, 88), (182, 94), (182, 162), (178, 168), (152, 166)]
    poly(d, shift(head, 3, 3), K_DARK)
    poly(d, head, K_MID)
    poly(d, [(153, 91), (177, 89), (181, 95), (181, 130), (153, 130)], K_LITE)

    # Emitter ring
    circ(d, 182, 128, 28, K_DARK)
    circ(d, 182, 128, 24, ARC_DK)
    circ(d, 182, 128, 18, ARC_MID)
    circ(d, 182, 128, 12, ARC_LT)
    circ(d, 182, 128,  6, ARC_GLW)

    # Light beam (trapezoidal spread forward — but we're near edge, fan leftward for visibility)
    # Actually draw beam going right from emitter
    beam_pts = [(182, 128), (256, 60), (256, 196)]
    poly(d, beam_pts, (20, 50, 80))
    beam_pts2 = [(188, 128), (256, 80), (256, 176)]
    poly(d, beam_pts2, (35, 85, 130))
    beam_pts3 = [(192, 128), (256, 100), (256, 156)]
    poly(d, beam_pts3, (60, 130, 190))
    beam_core = [(196, 128), (256, 112), (256, 144)]
    poly(d, beam_core, (120, 195, 240))

    # Redraw emitter on top of beam
    circ(d, 182, 128, 18, ARC_MID)
    circ(d, 182, 128, 12, ARC_LT)
    circ(d, 182, 128,  6, ARC_GLW)

    # Mounting ring on body
    rect(d, [100, 93, 116, 163], K_DARK)
    rect(d, [101, 94, 115, 105], K_MID)
    rect(d, [101, 151, 115, 162], K_MID)

    img = img.filter(ImageFilter.SMOOTH)
    return label(img, "LIGHT")


# ── 03  Map / Extract ──────────────────────────────────────────────────────────
def make_map_extract():
    img, d = new_canvas()

    # Map background panel
    rect(d, [28, 30, 230, 210], ARC_DK)
    rect(d, [30, 32, 228, 208], (8, 18, 36))

    # Grid lines
    for x in range(50, 228, 20):
        line(d, [(x, 32), (x, 208)], ARC_DK, 1)
    for y in range(52, 208, 20):
        line(d, [(30, y), (228, y)], ARC_DK, 1)

    # Terrain patches (stylized map blobs)
    poly(d, [(40, 60), (80, 45), (120, 55), (130, 80), (100, 95), (50, 85)],
         (12, 30, 22))
    poly(d, [(150, 130), (190, 120), (215, 145), (205, 175), (165, 180), (145, 160)],
         (10, 25, 18))
    poly(d, [(60, 140), (90, 130), (110, 155), (95, 180), (55, 175)],
         (12, 28, 20))

    # Dotted path to extraction
    path_pts = [(70, 170), (95, 155), (120, 140), (145, 118), (165, 98), (182, 78)]
    for i in range(len(path_pts) - 1):
        x0, y0 = path_pts[i]
        x1, y1 = path_pts[i+1]
        steps = 5
        for s in range(steps):
            t0 = s / steps
            t1 = (s + 0.4) / steps
            px0 = int(x0 + (x1-x0)*t0)
            py0 = int(y0 + (y1-y0)*t0)
            px1 = int(x0 + (x1-x0)*t1)
            py1 = int(y0 + (y1-y0)*t1)
            line(d, [(px0, py0), (px1, py1)], YEL_MID, 2)

    # EXF marker (upward triangle) at top-right area of map
    ex, ey = 182, 68
    # Glow behind marker
    for gr in range(20, 4, -4):
        gc = tuple(int(YEL_LT[i] * (1 - gr/25)) for i in range(3))
        circ(d, ex, ey, gr, gc)
    # Triangle arrow
    exf_tri = [(ex, ey-24), (ex-16, ey+12), (ex+16, ey+12)]
    poly(d, shift(exf_tri, 2, 2), YEL_DK)
    poly(d, exf_tri, YEL_LT)
    poly(d, [(ex, ey-20), (ex-12, ey+8), (ex+12, ey+8)], YEL_HI)

    # "EXF" text area highlight box
    rect(d, [ex-20, ey+14, ex+20, ey+26], ARC_DK)
    rect(d, [ex-19, ey+15, ex+19, ey+25], (0, 100, 160))

    # Player position dot
    circ(d, 70, 170, 7, ARC_DK)
    circ(d, 70, 170, 5, ARC_MID)
    circ(d, 70, 170, 3, ARC_LT)

    # Map border frame
    rect(d, [28, 30, 230, 34], ARC_MID)
    rect(d, [28, 206, 230, 210], ARC_MID)
    rect(d, [28, 30, 32, 210], ARC_MID)
    rect(d, [226, 30, 230, 210], ARC_MID)

    img = img.filter(ImageFilter.SMOOTH)
    return label(img, "MAP/EXF")


# ── 04  Scope Mode ─────────────────────────────────────────────────────────────
def make_scope_mode():
    img, d = new_canvas()

    cx, cy = 128, 118

    # Outer bezel rings
    circ(d, cx, cy, 96, K_DARK)
    circ(d, cx, cy, 92, K_MID)
    circ(d, cx, cy, 88, K_DARK)

    # Lens (holographic blue-tinted glass)
    circ(d, cx, cy, 84, (8, 20, 38))
    circ(d, cx, cy, 80, (12, 26, 46))

    # Lens sheen / glare patch
    poly(d, [(cx-55, cy-55), (cx+18, cy-55), (cx-55, cy+12)], (22, 44, 72))
    poly(d, [(cx-50, cy-50), (cx+5, cy-50), (cx-50, cy+5)], (30, 58, 90))

    # Crosshair lines (with gaps in center)
    line(d, [(cx-80, cy), (cx-14, cy)], ARC_LT, 2)
    line(d, [(cx+14, cy), (cx+80, cy)], ARC_LT, 2)
    line(d, [(cx, cy-80), (cx, cy-14)], ARC_LT, 2)
    line(d, [(cx, cy+14), (cx, cy+80)], ARC_LT, 2)

    # Tick marks on crosshairs (mil-dot style)
    for ox in [-60, -44, -28, 28, 44, 60]:
        circ(d, cx+ox, cy, 3, ARC_MID)
    for oy in [-60, -44, 44, 60]:
        circ(d, cx, cy+oy, 2, ARC_MID)

    # Horizontal range lines (short ticks at intervals)
    for ox in [-72, -36, 36, 72]:
        line(d, [(cx+ox, cy-6), (cx+ox, cy+6)], K_LITE, 2)
    for oy in [-72, 72]:
        line(d, [(cx-6, cy+oy), (cx+6, cy+oy)], K_LITE, 2)

    # Inner circle (holographic reticle ring)
    d.arc((cx-30, cy-30, cx+30, cy+30), start=0, end=360, fill=ARC_DK, width=1)

    # Center dot (arc energy color)
    circ(d, cx, cy, 6, ARC_MID)
    circ(d, cx, cy, 3, ARC_LT)
    circ(d, cx, cy, 1, ARC_GLW)

    # Glint on lens
    circ(d, cx-40, cy-38, 10, (28, 54, 88))
    circ(d, cx-38, cy-40,  5, (50, 88, 130))

    # Elevation turret (top)
    rect(d, [114, 26, 142, 42], K_MID)
    rect(d, [116, 28, 140, 40], K_LITE)
    rect(d, [120, 20, 136, 26], K_DARK)
    rect(d, [122, 22, 134, 26], K_MID)

    # Windage turret (right)
    rect(d, [214, 108, 228, 130], K_MID)
    rect(d, [216, 110, 226, 128], K_LITE)
    rect(d, [228, 114, 233, 124], K_DARK)

    img = img.filter(ImageFilter.SMOOTH)
    return label(img, "ADS")


# ── 05  Night Vision ───────────────────────────────────────────────────────────
def make_night_vision():
    img, d = new_canvas()

    NV_DARK  = (20,  50,  20)
    NV_MID   = (40,  95,  40)
    NV_LITE  = (70, 155,  70)
    NV_GLOW  = (100, 215, 100)
    NV_SHINE = (165, 245, 165)
    HSG      = (35,  44,  58)   # housing polymer

    cx = 128

    # Head-mount bar (top)
    mount_bar = [(cx-80, 36), (cx+80, 36), (cx+84, 44), (cx+84, 58),
                 (cx-84, 58), (cx-80, 44)]
    poly(d, shift(mount_bar, 3, 3), W_DARK)
    poly(d, mount_bar, W_MID)
    poly(d, [(cx-79, 37), (cx+79, 37), (cx+83, 45), (cx+83, 50),
             (cx-79, 50), (cx-83, 45)], W_LITE)
    line(d, [(cx-78, 38), (cx+78, 38)], W_SHINE, 2)

    # Center pivot hinge
    circ(d, cx, 58, 12, K_DARK)
    circ(d, cx, 58,  9, K_MID)
    circ(d, cx, 58,  6, K_LITE)
    circ(d, cx, 58,  3, W_SHINE)

    # Main housing body
    hbody = [(cx-76, 68), (cx+76, 68), (cx+80, 76), (cx+80, 154),
             (cx+76, 160), (cx-76, 160), (cx-80, 154), (cx-80, 76)]
    poly(d, shift(hbody, 3, 3), W_DARK)
    poly(d, hbody, HSG)
    poly(d, [(cx-75, 69), (cx+75, 69), (cx+79, 77), (cx+79, 112),
             (cx-75, 112), (cx-79, 77)], (48, 58, 72))
    line(d, [(cx-74, 70), (cx+74, 70)], (65, 78, 96), 2)

    # Centre bridge divider
    rect(d, [cx-7, 68, cx+7, 160], W_DARK)
    rect(d, [cx-5, 70, cx+5, 158], (22, 28, 38))

    # Green ambient glow behind left lens
    for r in range(42, 18, -4):
        t = (r - 18) / 24.0
        gc = (int(16 + 18*(1-t)), int(65 + 90*(1-t)), int(16 + 18*(1-t)))
        circ(d, cx-44, 114, r+2, gc)
    # Left lens
    circ(d, cx-44, 114, 34, W_DARK)
    circ(d, cx-44, 114, 30, NV_DARK)
    circ(d, cx-44, 114, 25, NV_MID)
    circ(d, cx-44, 114, 19, NV_LITE)
    circ(d, cx-44, 114, 13, NV_GLOW)
    circ(d, cx-44, 114,  7, NV_SHINE)
    circ(d, cx-54, 104,  5, (220, 255, 220))   # glint

    # Green ambient glow behind right lens
    for r in range(42, 18, -4):
        t = (r - 18) / 24.0
        gc = (int(16 + 18*(1-t)), int(65 + 90*(1-t)), int(16 + 18*(1-t)))
        circ(d, cx+44, 114, r+2, gc)
    # Right lens
    circ(d, cx+44, 114, 34, W_DARK)
    circ(d, cx+44, 114, 30, NV_DARK)
    circ(d, cx+44, 114, 25, NV_MID)
    circ(d, cx+44, 114, 19, NV_LITE)
    circ(d, cx+44, 114, 13, NV_GLOW)
    circ(d, cx+44, 114,  7, NV_SHINE)
    circ(d, cx+34, 104,  5, (220, 255, 220))   # glint

    # Battery / control pack on bottom of housing
    batt = [(cx-28, 156), (cx+28, 156), (cx+30, 160), (cx+30, 176),
            (cx-30, 176), (cx-28, 160)]
    poly(d, shift(batt, 2, 2), W_DARK)
    poly(d, batt, W_MID)
    poly(d, [(cx-27, 157), (cx+27, 157), (cx+29, 161), (cx+29, 167),
             (cx-27, 167)], W_LITE)
    # IR indicator LED
    circ(d, cx, 170, 5, (40, 140, 40))
    circ(d, cx, 170, 3, (80, 220, 80))

    img = img.filter(ImageFilter.SMOOTH)
    return label(img, "NVG")


# ── 06  Primary Weapon ─────────────────────────────────────────────────────────
def make_primary():
    img, d = new_canvas()

    # Muzzle brake / suppressor (left end)
    mb = [(22, 110), (40, 106), (42, 112), (42, 120), (40, 126), (22, 122)]
    poly(d, shift(mb), W_DARK)
    poly(d, mb, W_MID)
    rect(d, [24, 112, 40, 122], W_LITE)
    for x in range(26, 40, 5):
        rect(d, [x, 108, x+2, 124], K_DARK)

    # Barrel
    rect(d, [40, 112, 96, 122], W_DARK)
    rect(d, [40, 112, 96, 117], W_LITE)

    # Handguard / foregrip rail
    hg_rail = [(68, 104), (96, 104), (98, 110), (98, 134), (96, 138), (68, 138)]
    poly(d, shift(hg_rail), W_DARK)
    poly(d, hg_rail, W_MID)
    poly(d, [(69, 105), (95, 105), (97, 111), (97, 120), (69, 120)], W_LITE)
    for x in range(73, 97, 7):
        line(d, [(x, 108), (x, 136)], W_DARK, 2)
    # Vertical foregrip
    fg = [(78, 138), (90, 138), (92, 158), (88, 166), (80, 166), (76, 158)]
    poly(d, shift(fg), W_DARK)
    poly(d, fg, K_MID)
    poly(d, [(79, 139), (89, 139), (91, 155), (89, 160), (79, 160)], K_LITE)

    # Receiver body
    rect(d, [96, 96, 182, 136], W_MID)
    rect(d, [96, 96, 182, 116], W_LITE)
    rect(d, [97, 132, 181, 136], W_DARK)
    line(d, [(97, 118), (181, 118)], W_DARK, 2)

    # Top rail (sci-fi flat-top with angular vents)
    rect(d, [96, 88, 180, 96], W_MID)
    rect(d, [97, 88, 179, 92], W_SHINE)
    for x in range(104, 175, 16):
        rect(d, [x, 88, x+6, 92], K_MID)

    # Scope / holographic sight on top rail
    rect(d, [118, 76, 162, 88], K_DARK)
    rect(d, [120, 78, 160, 88], K_MID)
    rect(d, [122, 78, 158, 85], (16, 38, 62))
    # Reticle dot glow
    circ(d, 140, 82, 4, ARC_MID)
    circ(d, 140, 82, 2, ARC_LT)
    # Sight body
    rect(d, [116, 76, 122, 88], K_MID)
    rect(d, [158, 76, 164, 88], K_MID)

    # Pistol grip
    pg = [(148, 136), (144, 178), (156, 182), (168, 182), (172, 178), (170, 136)]
    poly(d, shift(pg), W_DARK)
    poly(d, pg, W_MID)
    poly(d, [(149, 137), (145, 158), (148, 158), (152, 137)], W_LITE)
    for y in range(142, 178, 8):
        line(d, [(146, y), (170, y)], W_DARK, 1)

    # Magazine
    mag = [(112, 136), (108, 200), (120, 204), (140, 204), (148, 200), (144, 136)]
    poly(d, shift(mag), W_DARK)
    poly(d, mag, W_MID)
    poly(d, [(113, 137), (109, 165), (113, 165), (117, 137)], W_LITE)
    # Magazine ribs
    for y in range(145, 195, 10):
        rect(d, [110, y, 146, y+3], K_DARK)
    # Bullet tops
    for bx in range(114, 142, 8):
        circ(d, bx, 204, 4, K_SHINE)

    # Stock (right side)
    stk = [(182, 98), (216, 92), (220, 98), (220, 134), (216, 140), (182, 136)]
    poly(d, shift(stk), W_DARK)
    poly(d, stk, W_MID)
    poly(d, [(183, 99), (215, 93), (219, 99), (219, 116), (183, 116)], W_LITE)
    # Stock end pad
    end_pad = [(216, 95), (226, 99), (228, 132), (216, 137)]
    poly(d, end_pad, K_DARK)
    poly(d, [(217, 97), (225, 100), (225, 130), (217, 135)], K_MID)

    # Trigger guard + trigger
    d.arc((120, 136, 160, 172), start=180, end=0, fill=W_DARK, width=4)
    d.arc((122, 138, 158, 170), start=180, end=0, fill=K_MID, width=2)
    line(d, [(134, 136), (136, 160)], K_LITE, 3)

    # Arc energy cell slot glow (sci-fi detail on receiver)
    rect(d, [165, 100, 178, 128], ARC_DK)
    rect(d, [166, 101, 177, 127], (0, 50, 100))
    line(d, [(171, 102), (171, 126)], ARC_MID, 2)

    img = img.filter(ImageFilter.SMOOTH)
    return label(img, "PRIMARY")


# ── 07  Secondary Weapon ───────────────────────────────────────────────────────
def make_secondary():
    img, d = new_canvas()

    # Muzzle / barrel (shorter)
    barrel = [(32, 114), (78, 112), (78, 122), (32, 124)]
    poly(d, shift(barrel), W_DARK)
    poly(d, barrel, W_MID)
    rect(d, [34, 113, 77, 118], W_LITE)

    # Handguard (compact, boxy)
    hg = [(68, 106), (100, 106), (102, 112), (102, 134), (100, 138), (68, 138)]
    poly(d, shift(hg), W_DARK)
    poly(d, hg, W_MID)
    poly(d, [(69, 107), (99, 107), (101, 113), (101, 120), (69, 120)], W_LITE)
    for x in range(74, 100, 8):
        line(d, [(x, 110), (x, 136)], W_DARK, 2)

    # Compact receiver
    rect(d, [100, 98, 176, 136], W_MID)
    rect(d, [100, 98, 176, 117], W_LITE)
    rect(d, [101, 132, 175, 136], W_DARK)
    line(d, [(101, 120), (175, 120)], W_DARK, 2)

    # Top rail (flat)
    rect(d, [100, 92, 172, 98], W_MID)
    rect(d, [101, 92, 171, 95], W_SHINE)
    for x in range(108, 168, 12):
        rect(d, [x, 92, x+5, 95], K_MID)

    # Red dot sight (compact)
    rect(d, [120, 82, 152, 92], K_DARK)
    rect(d, [122, 84, 150, 92], K_MID)
    rect(d, [124, 84, 148, 90], (14, 32, 55))
    circ(d, 136, 87, 3, RED)
    circ(d, 136, 87, 1, RED_HI)

    # Pistol grip
    pg = [(136, 136), (132, 176), (144, 179), (156, 179), (160, 176), (158, 136)]
    poly(d, shift(pg), W_DARK)
    poly(d, pg, W_MID)
    poly(d, [(137, 137), (133, 156), (137, 156), (141, 137)], W_LITE)
    for y in range(142, 174, 8):
        line(d, [(134, y), (158, y)], W_DARK, 1)

    # Magazine (shorter/stubbier than primary)
    mag = [(110, 136), (107, 190), (118, 193), (136, 193), (143, 190), (140, 136)]
    poly(d, shift(mag), W_DARK)
    poly(d, mag, W_MID)
    poly(d, [(111, 137), (108, 162), (112, 162), (115, 137)], W_LITE)
    for y in range(145, 185, 12):
        rect(d, [109, y, 141, y+2], K_DARK)

    # Folded stock (folded alongside receiver, angled)
    stk_fold = [(176, 104), (210, 110), (212, 120), (208, 130), (176, 132)]
    poly(d, shift(stk_fold), W_DARK)
    poly(d, stk_fold, W_MID)
    poly(d, [(177, 105), (209, 111), (211, 121), (177, 120)], W_LITE)
    # Fold hinge
    circ(d, 176, 118, 8, K_DARK)
    circ(d, 176, 118, 5, K_MID)
    circ(d, 176, 118, 3, K_LITE)

    # Trigger guard
    d.arc((114, 136, 148, 168), start=180, end=0, fill=W_DARK, width=4)
    d.arc((116, 138, 146, 166), start=180, end=0, fill=K_MID, width=2)
    line(d, [(126, 136), (128, 156)], K_LITE, 3)

    # Energy cell detail
    rect(d, [155, 102, 166, 126], ARC_DK)
    rect(d, [156, 103, 165, 125], (0, 45, 90))
    line(d, [(160, 104), (160, 124)], ARC_MID, 2)

    img = img.filter(ImageFilter.SMOOTH)
    return label(img, "SECOND")


# ── 08  Pistol ────────────────────────────────────────────────────────────────
def make_pistol():
    img, d = new_canvas()

    # Barrel (pointing right)
    barrel = [(70, 100), (198, 98), (200, 104), (200, 114), (198, 118), (70, 116)]
    poly(d, shift(barrel), K_DARK)
    poly(d, barrel, K_MID)
    rect(d, [72, 101, 197, 109], K_LITE)
    line(d, [(72, 102), (196, 100)], K_SHINE, 2)

    # Slide (top block)
    slide = [(88, 88), (196, 86), (202, 92), (202, 120), (196, 126), (88, 126)]
    poly(d, shift(slide), K_DARK)
    poly(d, slide, K_MID)
    poly(d, [(89, 89), (195, 87), (201, 93), (201, 107), (89, 107)], K_LITE)
    line(d, [(90, 90), (194, 88)], K_SHINE, 2)
    # Slide serrations (rear)
    for x in range(174, 196, 6):
        rect(d, [x, 90, x+3, 124], K_DARK)
        line(d, [(x+1, 91), (x+1, 108)], K_MID, 1)

    # Frame / lower receiver
    frame = [(88, 126), (182, 126), (182, 148), (150, 152), (148, 194),
             (130, 200), (112, 200), (96, 194), (90, 158), (86, 148)]
    poly(d, shift(frame), W_DARK)
    poly(d, frame, W_MID)
    poly(d, [(89, 127), (181, 127), (181, 140), (151, 143), (89, 143)], W_LITE)

    # Trigger guard
    d.arc((94, 148, 152, 194), start=180, end=20, fill=W_DARK, width=4)
    d.arc((96, 150, 150, 192), start=180, end=20, fill=K_MID, width=3)
    # Trigger
    line(d, [(118, 152), (120, 178)], K_LITE, 3)

    # Grip panel texture
    for y in range(158, 192, 7):
        line(d, [(97, y), (147, y)], W_DARK, 1)
    for x in range(100, 146, 10):
        line(d, [(x, 158), (x, 192)], W_DARK, 1)

    # Magazine base / slightly protruding
    rect(d, [110, 196, 136, 210], W_DARK)
    rect(d, [111, 197, 135, 210], K_MID)
    rect(d, [112, 197, 134, 204], K_LITE)

    # Ejection port on slide
    rect(d, [130, 90, 162, 108], (12, 18, 30))
    rect(d, [131, 91, 161, 107], (18, 28, 44))

    # Front sight
    rect(d, [82, 85, 90, 94], K_MID)
    rect(d, [83, 86, 89, 93], K_LITE)
    circ(d, 86, 90, 2, ARC_LT)   # tritium dot

    # Rear sight
    rect(d, [186, 84, 202, 93], K_MID)
    rect(d, [187, 85, 201, 92], K_LITE)
    for sx in [190, 198]:
        circ(d, sx, 89, 2, ARC_LT)

    img = img.filter(ImageFilter.SMOOTH)
    return label(img, "PISTOL")


# ── 09  Melee ─────────────────────────────────────────────────────────────────
def make_melee():
    img, d = new_canvas()

    # Knife slightly diagonal (tip top-right, handle bottom-left)
    # Shadow
    blade_shad = [(168, 30), (180, 42), (92, 162), (76, 162)]
    poly(d, shift(blade_shad, 4, 4), (8, 10, 20))

    # Main blade body
    blade = [(168, 30), (178, 42), (90, 162), (74, 162)]
    poly(d, blade, K_DARK)
    # Blade face (upper half, lighter)
    blade_face = [(168, 30), (178, 42), (132, 102), (124, 98)]
    poly(d, blade_face, K_MID)
    blade_hi = [(168, 31), (176, 42), (133, 100), (126, 98)]
    poly(d, blade_hi, K_LITE)
    # Spine highlight line
    line(d, [(168, 32), (90, 160)], K_SHINE, 2)

    # Serrated back edge (notches along the spine)
    for i in range(6):
        t = 0.25 + i * 0.08
        nx = int(168 + (74 - 168) * t)
        ny = int(30 + (162 - 30) * t)
        notch = [(nx-4, ny-4), (nx+6, ny-6), (nx+4, ny+4)]
        poly(d, notch, K_DARK)

    # ARC_LT highlight along cutting edge
    line(d, [(174, 42), (82, 160)], ARC_LT, 2)
    line(d, [(172, 41), (80, 158)], ARC_MID, 1)

    # Guard crosspiece
    guard = [(84, 156), (104, 148), (108, 162), (100, 170), (80, 170), (76, 162)]
    poly(d, shift(guard, 2, 2), K_DARK)
    poly(d, guard, K_MID)
    poly(d, [(85, 157), (103, 150), (107, 161), (85, 161)], K_LITE)

    # Handle (wrapped grip)
    handle = [(78, 168), (98, 162), (114, 202), (110, 214), (86, 220), (68, 210), (62, 196)]
    poly(d, shift(handle, 3, 3), W_DARK)
    poly(d, handle, W_DARK)
    # Wrap strips
    for i in range(4):
        t = 0.1 + i * 0.22
        hx1 = int(78 + (68 - 78) * t + 10)
        hy1 = int(168 + (210 - 168) * t)
        hx2 = int(98 + (86 - 98) * t + 8)
        hy2 = int(162 + (220 - 162) * t)
        line(d, [(hx1, hy1), (hx2, hy2)], K_MID, 4)
        line(d, [(hx1+1, hy1), (hx2+1, hy2)], K_LITE, 1)

    # Pommel
    pommel = [(62, 194), (70, 188), (82, 196), (80, 214), (66, 218), (58, 210)]
    poly(d, shift(pommel, 2, 2), K_DARK)
    poly(d, pommel, K_MID)
    poly(d, [(63, 195), (69, 190), (81, 197), (80, 206), (64, 206)], K_LITE)

    img = img.filter(ImageFilter.SMOOTH)
    return label(img, "MELEE")


# ── 10  Reload ────────────────────────────────────────────────────────────────
def make_reload():
    img, d = new_canvas()

    # Box magazine (energy cell style)
    mag = [(80, 50), (176, 50), (180, 56), (180, 196), (176, 202), (80, 202), (76, 196), (76, 56)]
    poly(d, shift(mag, 3, 3), W_DARK)
    poly(d, mag, W_MID)
    poly(d, [(81, 51), (175, 51), (179, 57), (179, 120), (81, 120), (77, 57)], W_LITE)
    line(d, [(82, 52), (174, 52)], W_SHINE, 2)

    # Magazine texture ribs
    for y in range(70, 190, 14):
        rect(d, [78, y, 178, y+4], K_DARK)
        rect(d, [79, y+1, 177, y+3], (55, 65, 80))

    # Energy cell top — cells visible at top
    rect(d, [84, 34, 172, 52], K_DARK)
    rect(d, [85, 36, 171, 52], K_MID)
    # Energy cells showing at top
    cell_colors = [ARC_LT, ARC_LT, ARC_MID, ARC_MID, ARC_DK, ARC_DK]
    for i, cc in enumerate(cell_colors):
        cx = 93 + i * 15
        rect(d, [cx, 38, cx+10, 52], ARC_DK)
        rect(d, [cx+1, 39, cx+9, 52], cc)
        circ(d, cx+5, 39, 4, cc)

    # Mag baseplate
    rect(d, [76, 202, 180, 214], K_DARK)
    rect(d, [78, 203, 178, 212], K_MID)
    rect(d, [80, 204, 176, 208], K_LITE)

    # Reload indicator arc (partial circle) around the mag
    d.arc((54, 38, 202, 218), start=220, end=120, fill=ARC_MID, width=4)
    # Arrow tip at end of arc
    arr_angle = math.radians(120)
    arx = 128 + 74 * math.cos(arr_angle)
    ary = 128 + 90 * math.sin(arr_angle)
    arr_pts = [
        (arx, ary),
        (arx - 10, ary - 16),
        (arx + 6, ary - 12)
    ]
    poly(d, arr_pts, ARC_LT)

    # Mag insertion indicator glow (glowing latch at top)
    rect(d, [110, 44, 146, 56], ARC_DK)
    rect(d, [111, 45, 145, 55], (0, 80, 140))
    line(d, [(128, 45), (128, 55)], ARC_LT, 3)

    img = img.filter(ImageFilter.SMOOTH)
    return label(img, "RELOAD")


# ── 11  Medkit ───────────────────────────────────────────────────────────────
def make_medkit():
    img, d = new_canvas()

    # Box body
    box = [(44, 66), (212, 66), (218, 72), (218, 192), (212, 198), (44, 198), (38, 192), (38, 72)]
    poly(d, shift(box, 3, 3), M_DARK)
    poly(d, box, M_MID)
    poly(d, [(45, 67), (211, 67), (217, 73), (217, 128), (45, 128), (39, 73)], M_LITE)
    line(d, [(46, 68), (210, 68)], M_SHINE, 2)

    # Box lid panel (slightly inset)
    rect(d, [44, 66, 212, 100], M_DARK)
    rect(d, [46, 68, 210, 98], M_MID)
    rect(d, [48, 70, 208, 90], M_LITE)

    # Clasp on lid
    rect(d, [108, 96, 148, 108], K_DARK)
    rect(d, [110, 97, 146, 106], K_MID)
    rect(d, [116, 98, 140, 104], K_LITE)
    circ(d, 128, 102, 4, C_SHINE)

    # Cross symbol on front face
    # Vertical bar
    rect(d, [112, 118, 144, 188], M_DARK)
    rect(d, [114, 120, 142, 186], (230, 235, 225))
    rect(d, [116, 122, 140, 184], (245, 248, 242))
    # Horizontal bar
    rect(d, [58, 140, 198, 166], M_DARK)
    rect(d, [60, 142, 196, 164], (230, 235, 225))
    rect(d, [62, 144, 194, 162], (245, 248, 242))
    # Re-center cross intersection
    rect(d, [114, 142, 142, 164], (245, 248, 242))

    # Handle on top
    handle = [(96, 56), (160, 56), (162, 66), (94, 66)]
    poly(d, shift(handle, 2, 2), M_DARK)
    poly(d, handle, K_MID)
    rect(d, [98, 58, 158, 64], K_LITE)

    # Bottom edge detail
    rect(d, [38, 192, 218, 200], M_DARK)
    rect(d, [40, 193, 216, 198], M_MID)

    img = img.filter(ImageFilter.SMOOTH)
    return label(img, "MEDKIT")


# ── 12  Stim ──────────────────────────────────────────────────────────────────
def make_stim():
    img, d = new_canvas()

    cx = 128

    # Auto-injector body (vertical, EpiPen style)
    # Shadow
    body_shad = [(cx-20, 44), (cx+20, 44), (cx+22, 54), (cx+22, 192),
                 (cx+16, 202), (cx-16, 202), (cx-22, 192), (cx-22, 54)]
    poly(d, shift(body_shad, 3, 3), W_DARK)

    # Main body cylinder
    body = [(cx-20, 44), (cx+20, 44), (cx+22, 54), (cx+22, 192),
            (cx+16, 202), (cx-16, 202), (cx-22, 192), (cx-22, 54)]
    poly(d, body, W_MID)
    # Highlight side
    poly(d, [(cx-19, 45), (cx+19, 45), (cx+21, 55), (cx+21, 118),
             (cx-19, 118), (cx-21, 55)], W_LITE)
    line(d, [(cx-18, 46), (cx+18, 46)], W_SHINE, 2)

    # Grip ridges on middle section
    for y in range(110, 175, 10):
        rect(d, [cx-22, y, cx+22, y+5], K_DARK)
        rect(d, [cx-21, y+1, cx+21, y+4], K_MID)

    # Fluid viewing window
    rect(d, [cx-14, 58, cx+14, 108], K_DARK)
    rect(d, [cx-12, 60, cx+12, 106], (30, 20, 10))
    # Amber fluid inside (mostly full)
    rect(d, [cx-11, 65, cx+11, 104], YEL_DK)
    rect(d, [cx-10, 66, cx+10, 88], YEL_MID)
    rect(d, [cx-9, 67, cx+9, 76], YEL_LT)
    # Window frame
    rect(d, [cx-14, 58, cx+14, 62], K_LITE)
    rect(d, [cx-14, 104, cx+14, 108], K_LITE)

    # Plunger / activator top
    plunger = [(cx-16, 36), (cx+16, 36), (cx+20, 44), (cx-20, 44)]
    poly(d, shift(plunger, 2, 2), K_DARK)
    poly(d, plunger, K_MID)
    rect(d, [cx-15, 37, cx+15, 42], K_LITE)
    # Button on top
    rect(d, [cx-10, 26, cx+10, 36], ARC_DK)
    rect(d, [cx-9, 27, cx+9, 35], ARC_MID)
    circ(d, cx, 31, 5, ARC_LT)

    # Needle tip at bottom
    needle = [(cx-6, 200), (cx+6, 200), (cx+4, 214), (cx, 228), (cx-4, 214)]
    poly(d, shift(needle, 2, 2), K_DARK)
    poly(d, needle, K_MID)
    poly(d, [(cx-5, 201), (cx+5, 201), (cx+3, 213), (cx, 224), (cx-3, 213)], K_LITE)
    line(d, [(cx, 214), (cx, 228)], K_SHINE, 2)

    # Needle cap ring
    rect(d, [cx-8, 196, cx+8, 204], W_MID)
    rect(d, [cx-7, 197, cx+7, 203], W_LITE)

    # Label band on body
    rect(d, [cx-19, 174, cx+19, 192], (20, 28, 50))
    rect(d, [cx-18, 175, cx+18, 191], (30, 42, 70))
    # Arc logo line on label
    line(d, [(cx-14, 183), (cx+14, 183)], ARC_MID, 2)

    img = img.filter(ImageFilter.SMOOTH)
    return label(img, "STIM")


# ── 13  Grenade ───────────────────────────────────────────────────────────────
def make_grenade():
    img, d = new_canvas()

    cx, cy = 118, 130

    # Body (egg/oval) shadow
    d.ellipse((cx-48, cy-62, cx+48, cy+58), fill=(8, 14, 8))

    # Main grenade body
    d.ellipse((cx-46, cy-60, cx+46, cy+56), fill=M_DARK)
    d.ellipse((cx-44, cy-58, cx+44, cy+54), fill=M_MID)
    d.ellipse((cx-43, cy-57, cx+43, cy+22), fill=M_LITE)

    # Segmentation lines (grenade pattern)
    # Vertical center
    line(d, [(cx, cy-58), (cx, cy+54)], M_DARK, 3)
    # Horizontal bands
    for offset in [-28, 0, 28]:
        d.arc((cx-44, cy-58+offset+12, cx+44, cy+54-12+offset),
              start=0, end=180, fill=M_DARK, width=3)
        d.arc((cx-44, cy-58+offset+12, cx+44, cy+54-12+offset),
              start=180, end=360, fill=M_DARK, width=3)

    # Dimples on body surface
    for i in range(8):
        ang = math.radians(i * 45)
        dx = int(cx + 28 * math.cos(ang))
        dy = int(cy + 22 * math.sin(ang))
        circ(d, dx, dy, 5, M_DARK)
        circ(d, dx, dy, 3, (60, 72, 40))

    # Top neck of grenade
    neck = [(cx-14, cy-58), (cx+14, cy-58), (cx+16, cy-70), (cx+16, cy-82),
            (cx-16, cy-82), (cx-14, cy-70)]
    poly(d, shift(neck, 2, 2), M_DARK)
    poly(d, neck, K_MID)
    rect(d, [cx-13, cy-80, cx+13, cy-60], K_LITE)

    # Safety spoon / lever on right side
    spoon = [(cx+44, cy-32), (cx+58, cy-38), (cx+64, cy-20), (cx+62, cy+8),
             (cx+54, cy+12), (cx+44, cy+6)]
    poly(d, shift(spoon, 2, 2), K_DARK)
    poly(d, spoon, K_MID)
    poly(d, [(cx+45, cy-31), (cx+57, cy-37), (cx+63, cy-20), (cx+63, cy-4),
             (cx+45, cy-4)], K_LITE)
    # Pin attachment
    line(d, [(cx+16, cy-76), (cx+56, cy-38)], K_MID, 3)

    # Safety ring / pull pin
    ring_cx = cx + 22
    ring_cy = cy - 86
    d.arc((ring_cx-12, ring_cy-12, ring_cx+12, ring_cy+12),
          start=0, end=270, fill=K_SHINE, width=4)
    # Ring tab
    line(d, [(ring_cx+12, ring_cy), (ring_cx+22, ring_cy-8)], K_SHINE, 3)
    circ(d, ring_cx+22, ring_cy-8, 4, K_MID)

    img = img.filter(ImageFilter.SMOOTH)
    return label(img, "GRENADE")


# ── 14  Arc Scan ──────────────────────────────────────────────────────────────
def make_arc_scan():
    img, d = new_canvas()

    cx, cy = 128, 118

    # Outer radar ring
    circ(d, cx, cy, 96, ARC_DK)
    circ(d, cx, cy, 90, (0, 22, 48))
    circ(d, cx, cy, 84, (0, 30, 62))

    # Radar grid circles (range rings)
    for r in [28, 56, 84]:
        d.arc((cx-r, cy-r, cx+r, cy+r), start=0, end=360, fill=ARC_DK, width=1)

    # Radar grid lines (cardinal directions)
    line(d, [(cx-84, cy), (cx+84, cy)], ARC_DK, 1)
    line(d, [(cx, cy-84), (cx, cy+84)], ARC_DK, 1)
    line(d, [(cx-60, cy-60), (cx+60, cy+60)], (0, 50, 90), 1)
    line(d, [(cx+60, cy-60), (cx-60, cy+60)], (0, 50, 90), 1)

    # Sweep sector (rotating pie slice — ARC energy glow)
    sweep_angle = 310   # degrees for sweep tip
    sweep_pts = [
        (cx, cy),
        (cx + int(84 * math.cos(math.radians(sweep_angle - 55))),
         cy + int(84 * math.sin(math.radians(sweep_angle - 55)))),
        (cx + int(84 * math.cos(math.radians(sweep_angle - 40))),
         cy + int(84 * math.sin(math.radians(sweep_angle - 40)))),
        (cx + int(84 * math.cos(math.radians(sweep_angle - 25))),
         cy + int(84 * math.sin(math.radians(sweep_angle - 25)))),
        (cx + int(84 * math.cos(math.radians(sweep_angle - 10))),
         cy + int(84 * math.sin(math.radians(sweep_angle - 10)))),
        (cx + int(84 * math.cos(math.radians(sweep_angle))),
         cy + int(84 * math.sin(math.radians(sweep_angle)))),
    ]
    poly(d, sweep_pts, (0, 60, 110))
    # Brighter sweep leading edge
    lead_pts = [
        (cx, cy),
        (cx + int(84 * math.cos(math.radians(sweep_angle - 8))),
         cy + int(84 * math.sin(math.radians(sweep_angle - 8)))),
        (cx + int(86 * math.cos(math.radians(sweep_angle))),
         cy + int(86 * math.sin(math.radians(sweep_angle)))),
    ]
    poly(d, lead_pts, ARC_MID)
    # Sweep highlight line
    line(d, [(cx, cy),
             (cx + int(84 * math.cos(math.radians(sweep_angle))),
              cy + int(84 * math.sin(math.radians(sweep_angle))))],
         ARC_LT, 3)

    # Arc enemy blips (detected targets)
    blips = [(cx+42, cy-35), (cx-28, cy+50), (cx+58, cy+22)]
    for bx, by in blips:
        circ(d, bx, by, 8, ARC_DK)
        circ(d, bx, by, 5, ARC_MID)
        circ(d, bx, by, 3, ARC_LT)
        circ(d, bx, by, 1, ARC_GLW)
        # Blip ring
        d.arc((bx-10, by-10, bx+10, by+10), start=0, end=360, fill=ARC_MID, width=1)

    # Drone silhouette in scan area (angular mechanical shape)
    # Simple angular drone top-down: X-shape with body center
    drone_x, drone_y = cx - 14, cy - 42
    # Body
    rect(d, [drone_x-6, drone_y-4, drone_x+6, drone_y+4], W_MID)
    # Arms (X pattern)
    line(d, [(drone_x-14, drone_y-10), (drone_x+14, drone_y+10)], W_LITE, 2)
    line(d, [(drone_x-14, drone_y+10), (drone_x+14, drone_y-10)], W_LITE, 2)
    # Rotors
    for rx, ry in [(drone_x-14, drone_y-10), (drone_x+14, drone_y+10),
                   (drone_x-14, drone_y+10), (drone_x+14, drone_y-10)]:
        circ(d, rx, ry, 5, ARC_DK)
        circ(d, rx, ry, 3, ARC_MID)

    # Outer bezel ring border
    d.arc((cx-92, cy-92, cx+92, cy+92), start=0, end=360, fill=ARC_MID, width=3)

    # Center dot
    circ(d, cx, cy, 5, ARC_MID)
    circ(d, cx, cy, 2, ARC_LT)

    img = img.filter(ImageFilter.SMOOTH)
    return label(img, "SCAN")


# ── 15  Extract ───────────────────────────────────────────────────────────────
def make_extract():
    img, d = new_canvas()

    cx = 128
    cy = 128

    # Outer dashed circle (extraction zone marker)
    num_dashes = 16
    for i in range(num_dashes):
        start_a = i * (360 / num_dashes)
        end_a = start_a + (360 / num_dashes) * 0.6
        d.arc((cx-96, cy-96, cx+96, cy+96),
              start=int(start_a), end=int(end_a), fill=ARC_MID, width=4)

    # Inner dashed circle (smaller)
    for i in range(12):
        start_a = i * 30
        end_a = start_a + 16
        d.arc((cx-68, cy-68, cx+68, cy+68),
              start=start_a, end=end_a, fill=ARC_DK, width=2)

    # Radiating signal waves from arrow tip
    for r in [38, 52, 66]:
        d.arc((cx-r, cy-96-r+16, cx+r, cy-96+r+16),
              start=270-30, end=270+30, fill=ARC_LT, width=3)

    # Large upward arrow (bold + urgent)
    # Shadow
    arrow_body_shad = [(cx-22, cy+62), (cx+22, cy+62), (cx+22, cy-30), (cx-22, cy-30)]
    poly(d, shift(arrow_body_shad, 4, 4), YEL_DK)
    arrow_head_shad = [(cx-52, cy-30), (cx+52, cy-30), (cx, cy-88)]
    poly(d, shift(arrow_head_shad, 4, 4), YEL_DK)

    # Arrow body (shaft)
    arrow_body = [(cx-22, cy+62), (cx+22, cy+62), (cx+22, cy-30), (cx-22, cy-30)]
    poly(d, arrow_body, YEL_MID)
    poly(d, [(cx-21, cy+62), (cx+21, cy+62), (cx+21, cy-30), (cx-21, cy-5)], YEL_LT)
    line(d, [(cx-20, cy+60), (cx-20, cy-28)], YEL_HI, 2)

    # Arrow head (triangle)
    arrow_head = [(cx-52, cy-30), (cx+52, cy-30), (cx, cy-88)]
    poly(d, arrow_head, YEL_LT)
    poly(d, [(cx-50, cy-32), (cx+50, cy-32), (cx, cy-84)], YEL_HI)

    # Arrow base
    rect(d, [cx-22, cy+62, cx+22, cy+72], YEL_DK)
    rect(d, [cx-20, cy+64, cx+20, cy+70], YEL_MID)

    # Glow effect around arrow
    for r in range(14, 2, -3):
        gc = tuple(int(YEL_LT[i] * (1 - r/18.0) * 0.5) for i in range(3))
        d.arc((cx-22-r, cy-88-r, cx+22+r, cy+62+r),
              start=0, end=360, fill=gc, width=2)

    img = img.filter(ImageFilter.SMOOTH)
    return label(img, "EXTRACT")


# ── 16  Mumble / VOIP ─────────────────────────────────────────────────────────
def make_mumble():
    img, d = new_canvas()

    cx = 100

    # Microphone body (capsule / rounded rectangle)
    # Shadow
    mic_shad = [(cx-22, 50), (cx+22, 50), (cx+26, 58), (cx+26, 148),
                (cx+22, 156), (cx-22, 156), (cx-26, 148), (cx-26, 58)]
    poly(d, shift(mic_shad, 3, 3), K_DARK)
    # Body
    mic_body = [(cx-22, 50), (cx+22, 50), (cx+26, 58), (cx+26, 148),
                (cx+22, 156), (cx-22, 156), (cx-26, 148), (cx-26, 58)]
    poly(d, mic_body, K_MID)
    poly(d, [(cx-21, 51), (cx+21, 51), (cx+25, 59), (cx+25, 100),
             (cx-21, 100), (cx-25, 59)], K_LITE)
    line(d, [(cx-20, 52), (cx+20, 52)], K_SHINE, 2)

    # Microphone grille (horizontal lines on capsule)
    for y in range(62, 148, 8):
        rect(d, [cx-23, y, cx+23, y+3], K_DARK)
        line(d, [(cx-22, y+1), (cx+22, y+1)], C_MID, 1)

    # Top dome of microphone
    d.arc((cx-26, 28, cx+26, 72), start=180, end=360, fill=K_DARK, width=4)
    d.arc((cx-24, 30, cx+24, 70), start=180, end=360, fill=K_MID, width=3)
    d.arc((cx-22, 32, cx+22, 68), start=180, end=360, fill=K_LITE, width=2)

    # Stand / mount arm
    stand_arm = [(cx-8, 156), (cx+8, 156), (cx+12, 170), (cx+16, 194),
                 (cx-16, 194), (cx-12, 170)]
    poly(d, shift(stand_arm, 2, 2), C_DARK)
    poly(d, stand_arm, C_MID)
    poly(d, [(cx-7, 157), (cx+7, 157), (cx+11, 171), (cx+14, 186),
             (cx-14, 186), (cx-11, 171)], C_LITE)
    # Base
    rect(d, [cx-40, 192, cx+40, 206], C_DARK)
    rect(d, [cx-38, 193, cx+38, 204], C_MID)
    rect(d, [cx-36, 194, cx+36, 200], C_LITE)

    # Signal waves (right side, ARC blue)
    wave_x = cx + 38
    wave_y = 100
    for i, r in enumerate([24, 38, 52]):
        col = ARC_LT if i == 0 else (ARC_MID if i == 1 else ARC_DK)
        d.arc((wave_x - r, wave_y - r, wave_x + r, wave_y + r),
              start=-50, end=50, fill=col, width=3)

    # Green status LED (active indicator)
    circ(d, cx+18, 42, 8, (10, 50, 10))
    circ(d, cx+18, 42, 6, (30, 160, 30))
    circ(d, cx+18, 42, 4, (60, 220, 60))
    circ(d, cx+16, 40, 2, (180, 255, 180))

    img = img.filter(ImageFilter.SMOOTH)
    return label(img, "VOIP")


# ── 17  Crouch ────────────────────────────────────────────────────────────────
def make_crouch():
    img, d = new_canvas()

    # Human figure in crouched stance
    # Head
    circ(d, 128, 50, 20, W_DARK)
    circ(d, 128, 50, 17, W_MID)
    circ(d, 128, 50, 14, W_LITE)
    circ(d, 126, 48,  5, W_SHINE)  # glint

    # Torso (bent forward)
    torso = [(108, 68), (148, 64), (155, 78), (152, 100), (105, 104), (102, 88)]
    poly(d, shift(torso, 3, 3), W_DARK)
    poly(d, torso, W_MID)
    poly(d, [(109, 69), (147, 65), (154, 79), (153, 90), (110, 90)], W_LITE)

    # Left arm (forward)
    arm_l = [(108, 74), (90, 72), (78, 86), (72, 106), (82, 110), (88, 92), (104, 88)]
    poly(d, shift(arm_l, 3, 3), W_DARK)
    poly(d, arm_l, W_MID)
    poly(d, [(109, 75), (91, 73), (79, 87), (75, 102), (83, 105), (89, 93)], W_LITE)

    # Right arm (back)
    arm_r = [(148, 70), (166, 72), (178, 88), (172, 106), (162, 104), (168, 88), (152, 76)]
    poly(d, shift(arm_r, 3, 3), W_DARK)
    poly(d, arm_r, W_MID)

    # Left leg (bent, extended)
    leg_l = [(105, 100), (116, 98), (120, 124), (104, 158), (88, 170),
             (78, 166), (84, 154), (98, 150), (110, 122)]
    poly(d, shift(leg_l, 3, 3), W_DARK)
    poly(d, leg_l, W_MID)
    poly(d, [(106, 101), (115, 99), (119, 123), (105, 155), (90, 166), (80, 163)], W_LITE)

    # Right leg (bent under body)
    leg_r = [(140, 100), (152, 100), (164, 120), (168, 150), (158, 162),
             (144, 164), (138, 152), (152, 148), (152, 122)]
    poly(d, shift(leg_r, 3, 3), W_DARK)
    poly(d, leg_r, W_MID)
    poly(d, [(141, 101), (151, 101), (163, 121), (167, 148), (159, 160), (145, 162)], W_LITE)

    # Boots
    foot_l = [(78, 164), (102, 158), (112, 168), (110, 178), (74, 178), (70, 170)]
    poly(d, shift(foot_l, 2, 2), K_DARK)
    poly(d, foot_l, K_MID)
    poly(d, [(79, 165), (101, 159), (111, 167), (110, 172), (79, 172)], K_LITE)

    foot_r = [(140, 162), (162, 158), (172, 166), (170, 178), (138, 178), (136, 170)]
    poly(d, shift(foot_r, 2, 2), K_DARK)
    poly(d, foot_r, K_MID)
    poly(d, [(141, 163), (161, 159), (171, 165), (170, 172), (141, 172)], K_LITE)

    # Downward arrow below figure
    arr_cx = 128
    arr_y = 192
    arrow_pts = [(arr_cx-24, arr_y), (arr_cx+24, arr_y),
                 (arr_cx+24, arr_y+12), (arr_cx+36, arr_y+12),
                 (arr_cx, arr_y+34), (arr_cx-36, arr_y+12),
                 (arr_cx-24, arr_y+12)]
    poly(d, shift(arrow_pts, 2, 2), ARC_DK)
    poly(d, arrow_pts, ARC_MID)
    poly(d, [(arr_cx-22, arr_y+1), (arr_cx+22, arr_y+1),
             (arr_cx+22, arr_y+12), (arr_cx-22, arr_y+12)], ARC_LT)

    img = img.filter(ImageFilter.SMOOTH)
    return label(img, "CROUCH")


# ── 18  Sprint ────────────────────────────────────────────────────────────────
def make_sprint():
    img, d = new_canvas()

    # Running figure silhouette (dynamic pose)
    # Head (slightly forward-tilted)
    circ(d, 118, 42, 19, W_DARK)
    circ(d, 118, 42, 16, W_MID)
    circ(d, 118, 42, 13, W_LITE)
    circ(d, 116, 40,  5, W_SHINE)

    # Torso (leaning forward)
    torso = [(98, 58), (138, 54), (146, 68), (148, 96), (98, 100), (90, 86)]
    poly(d, shift(torso, 3, 3), W_DARK)
    poly(d, torso, W_MID)
    poly(d, [(99, 59), (137, 55), (145, 69), (145, 80), (99, 80)], W_LITE)

    # Left arm (forward-swung, bent at elbow)
    arm_l = [(98, 64), (82, 60), (66, 74), (58, 96), (68, 100),
             (74, 82), (86, 70), (102, 74)]
    poly(d, shift(arm_l, 3, 3), W_DARK)
    poly(d, arm_l, W_MID)
    poly(d, [(99, 65), (83, 61), (67, 75), (61, 92), (69, 96)], W_LITE)

    # Right arm (back-swung)
    arm_r = [(138, 60), (156, 58), (172, 72), (176, 92), (164, 96),
             (162, 78), (152, 66), (140, 68)]
    poly(d, shift(arm_r, 3, 3), W_DARK)
    poly(d, arm_r, W_MID)
    poly(d, [(139, 61), (155, 59), (171, 73), (175, 90), (165, 94)], W_LITE)

    # Left leg (forward-extended — stride)
    leg_l = [(98, 96), (112, 94), (118, 130), (106, 174), (88, 182),
             (78, 176), (86, 168), (100, 166), (114, 128)]
    poly(d, shift(leg_l, 3, 3), W_DARK)
    poly(d, leg_l, W_MID)
    poly(d, [(99, 97), (111, 95), (117, 129), (107, 172), (90, 180)], W_LITE)

    # Right leg (pushing back)
    leg_r = [(136, 96), (148, 94), (162, 112), (174, 148), (172, 176),
             (158, 178), (152, 166), (160, 148), (154, 114), (140, 102)]
    poly(d, shift(leg_r, 3, 3), W_DARK)
    poly(d, leg_r, W_MID)
    poly(d, [(137, 97), (147, 95), (161, 113), (173, 146), (171, 172)], W_LITE)

    # Left boot (forward)
    boot_l = [(78, 174), (102, 166), (114, 174), (114, 186), (76, 186), (72, 178)]
    poly(d, shift(boot_l, 2, 2), K_DARK)
    poly(d, boot_l, K_MID)
    poly(d, [(79, 175), (101, 167), (113, 175), (113, 182), (79, 182)], K_LITE)

    # Right boot (behind)
    boot_r = [(152, 166), (174, 162), (182, 172), (180, 184), (150, 184), (148, 174)]
    poly(d, shift(boot_r, 2, 2), K_DARK)
    poly(d, boot_r, K_MID)
    poly(d, [(153, 167), (173, 163), (181, 171), (180, 180), (153, 180)], K_LITE)

    # Speed lines (to the right of figure)
    for i, (ly, llen) in enumerate([(74, 52), (94, 64), (114, 44)]):
        x_start = 192
        x_end = x_start + llen
        col = ARC_LT if i == 1 else ARC_MID
        line(d, [(x_start, ly), (x_end, ly)], col, 3 if i == 1 else 2)
        # Taper end (brighter tip)
        circ(d, x_end, ly, 3 if i == 1 else 2, ARC_GLW)

    img = img.filter(ImageFilter.SMOOTH)
    return label(img, "SPRINT")


# ── Main ──────────────────────────────────────────────────────────────────────
icons = {
    "01-voice-call.png":   make_voice_call,
    "02-flashlight.png":   make_flashlight,
    "03-map-extract.png":  make_map_extract,
    "04-scope-mode.png":   make_scope_mode,
    "05-night-vision.png": make_night_vision,
    "06-primary.png":      make_primary,
    "07-secondary.png":    make_secondary,
    "08-pistol.png":       make_pistol,
    "09-melee.png":        make_melee,
    "10-reload.png":       make_reload,
    "11-medkit.png":       make_medkit,
    "12-stim.png":         make_stim,
    "13-grenade.png":      make_grenade,
    "14-arc-scan.png":     make_arc_scan,
    "15-extract.png":      make_extract,
    "16-mumble.png":       make_mumble,
    "17-crouch.png":       make_crouch,
    "18-sprint.png":       make_sprint,
}

os.makedirs(OUT, exist_ok=True)
for fname, fn in icons.items():
    img = fn()
    path = os.path.join(OUT, fname)
    img.save(path)
    print(f"  saved {fname}")
print(f"Done — {len(icons)} icons written to {OUT}")
