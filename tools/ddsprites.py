# Copyright (C) 2026 YuLiangSun
# SPDX-License-Identifier: GPL-3.0-only (with attribution term, see NOTICE)
"""Authentic Double Dragon (NES) fighter sprites, ripped from the original ROM.

Each sprite is a small indexed PNG (0 transparent, 1 outline, 2 hair/cloth, 3 skin).
These were taken only from frames where the fighter stands clear of the others, so every
image is a single, clean character (no doubled/overlapping figures).
"""
import pathlib
from PIL import Image

ASSETS = pathlib.Path(__file__).resolve().parent / 'assets' / 'fighters'

def _load(name):
    im = Image.open(ASSETS / (name + '.png'))
    w, h = im.size
    rows = list(im.getdata())
    return w, h, [rows[y*w:(y+1)*w] for y in range(h)]

# BILLY: 4 clean poses (idle + walk).  PUNK (Williams): 2 clean poses.
BILLY = [_load(n) for n in ('billy_idle', 'billy_a', 'billy_b', 'billy_c')]
PUNK = [_load(n) for n in ('williams_idle', 'williams_a')]

# per-character sprite rig (Billy body for the Lee brothers, punk body for the enemies)
SETS = [BILLY, BILLY, PUNK, PUNK]

# engine pose (0..16) -> sprite slot within the rig (wrapped to the rig length)
POSEMAP = [0, 1, 2, 0, 3, 1, 2, 0, 1, 0, 0, 2, 1, 0, 2, 3, 0]

def metasprite(which, pose):
    """Return list of (dx, dy, region, grid8x8). region 0 = head/torso, 1 = legs."""
    rig = SETS[which]
    w, h, grid = rig[POSEMAP[pose] % len(rig)]
    out = []
    cx = w // 2
    split = h * 0.55
    for ty in range(0, h, 8):
        region = 0 if ty < split else 1
        for tx in range(0, w, 8):
            t = [[0]*8 for _ in range(8)]
            for y in range(8):
                for x in range(8):
                    sy, sx = ty+y, tx+x
                    if sy < h and sx < w:
                        t[y][x] = grid[sy][sx]
            if any(any(r) for r in t):
                out.append((tx - cx, ty - h, region, t))
    return out

def idle_grid(which):
    w, h, grid = SETS[which][0]
    return w, h, grid
