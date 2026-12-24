# Copyright (C) 2026 YuLiangSun
# SPDX-License-Identifier: GPL-3.0-only (with attribution term, see NOTICE)
"""Authentic Double Dragon (NES) fighter sprites, ripped from the original ROM.

Each sprite is a small indexed PNG (0 transparent, 1 outline/black, 2 skin, 3 cloth).
Loaded here and re-emitted as engine metasprites whose origin is the centre of the feet.
"""
import pathlib
from PIL import Image

ASSETS = pathlib.Path(__file__).resolve().parent / 'assets' / 'fighters'

def _load(name):
    im = Image.open(ASSETS / (name + '.png'))
    w, h = im.size
    rows = list(im.getdata())
    grid = [rows[y*w:(y+1)*w] for y in range(h)]
    return w, h, grid

# pose slots: 0 idle, 1 walkA, 2 walkB, 3 walkC, 4 attack/extended
BILLY = [_load(n) for n in ('billy_idle', 'billy_a', 'billy_b', 'billy_c', 'billy_d')]
WILLIAMS = [_load(n) for n in ('williams_idle', 'williams_a', 'williams_b', 'williams_c', 'williams_d')]

# per-character sprite set (order: idle, walkA, walkB, walkC, attack)
SETS = [BILLY, BILLY, WILLIAMS, WILLIAMS]

# engine pose index -> sprite slot in the 5-sprite set
POSEMAP = [0, 1, 2, 1, 3, 2, 4, 0, 4, 0, 0, 3, 0, 0, 4, 4, 0]

def metasprite(which, pose):
    """Return list of (dx, dy, palbit, grid8x8) for character `which` at engine `pose`.
    Upper tiles (head/torso) use the 'hair' palette, lower tiles (legs) the 'cloth' palette."""
    w, h, grid = SETS[which][POSEMAP[pose]]
    out = []
    cx = w // 2
    split = h * 0.55
    for ty in range(0, h, 8):
        palbit = 0 if ty < split else 1
        for tx in range(0, w, 8):
            t = [[0]*8 for _ in range(8)]
            for y in range(8):
                for x in range(8):
                    sy, sx = ty+y, tx+x
                    if sy < h and sx < w:
                        t[y][x] = grid[sy][sx]
            if any(any(r) for r in t):
                out.append((tx - cx, ty - h, palbit, t))
    return out

def idle_grid(which):
    w, h, grid = SETS[which][0]
    return w, h, grid
