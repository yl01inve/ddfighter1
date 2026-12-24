# Copyright (C) 2026 YuLiangSun
# SPDX-License-Identifier: GPL-3.0-only (with attribution term, see NOTICE)
"""Double-Dragon-style street stages, one per fighter, from a shared 8x8 kit.
Bands: y0-95 sky (palette 0, also the HUD), y96-175 building (palette 1), y176-239 sidewalk (palette 2).
Colours are palette indices: 1 dark, 2 mid, 3 light. 0 = backdrop/black."""
from PIL import Image, ImageDraw

# --- shared tiles ---------------------------------------------------------------
BRICK_A = ['11111111',
           '12222222', '12222222', '12222222',
           '11111111',
           '12222222', '12222222', '12222222']
BRICK_B = ['11111111',
           '22221222', '22221222', '22221222',
           '11111111',
           '22221222', '22221222', '22221222']
SHUTTER = ['11111111', '22222222', '11111111', '22222222',
           '11111111', '22222222', '11111111', '22222222']
SIDEWALK = ['11111111', '22222222', '22222222', '33333333',
            '22222222', '11122222', '22222111', '22222222']
CURB = ['11111111', '33333333', '22222222', '22222111',
        '22222222', '11112222', '22222211', '22222222']
WIN = ['11111111', '13333111', '13333111', '11111111',
       '11111111', '11111111', '11111111', '33333333']   # 8x8 window pane
DOOR = ['11111111', '11113333', '11113333', '11113333',
        '11113333', '11113333', '11113333', '11113333']

def stage_image(who):
    im = Image.new('L', (256, 240), 0); d = ImageDraw.Draw(im)
    def box(c, x0, y0, x1, y1): d.rectangle((x0, y0, x1-1, y1-1), fill=c)
    def stamp(x, y, rows):
        for j, r in enumerate(rows):
            for i, ch in enumerate(r):
                if ch != '.' and 0 <= x+i < 256 and 0 <= y+j < 240: im.putpixel((x+i, y+j), int(ch))
    def brick(x0, y0, x1, y1):
        for ty in range(y0, y1, 8):
            for tx in range(x0, x1, 8):
                stamp(tx, ty, BRICK_A if ((tx//8 + ty//8) & 1) == 0 else BRICK_B)
    def window(x, y):                          # 16x16 framed window
        box(1, x, y, x+16, y+16)
        for yy in range(y+3, y+14, 8):
            for xx in range(x+3, x+14, 8):
                for j in range(7):
                    for i in range(7):
                        if (i+j) % 2: d.point((xx+i, yy+j), fill=1)
        box(1, x, y+8, x+16, y+9); box(1, x+8, y, x+9, y+16)
    def shutter(x, y):                         # roller shutter door 32x48
        for ty in range(y, y+48, 8): stamp(x, ty, SHUTTER); stamp(x+8, ty, SHUTTER)
    def sidewalk():
        box(2, 0, 176, 256, 240)
        for y in (176, 200, 224): box(1, 0, y, 256, y+1); box(3, 0, y+1, 256, y+2)
        for y in (178, 202, 226):
            for x in range(((y//24) % 2) * 24, 256, 48): box(1, x, y, x+1, y+22)
        # a manhole cover
        d.ellipse((104, 204, 135, 231), outline=1)
        d.ellipse((110, 209, 129, 226), outline=3)
    def skyline(base):                          # dark buildings with lit windows over the sky
        prof = [(0, 24), (24, 16), (48, 32), (88, 12), (112, 28), (152, 20), (184, 36), (224, 18)]
        for x, h in prof:
            box(1, x, base-h, x+24, base)
            for wx in range(x+4, x+22, 8):
                for wy in range(base-h+5, base-4, 9):
                    if (wx//4 + wy//6) % 2: box(3, wx, wy, wx+3, wy+3)

    # --- top band (y0-95): sky + skyline, palette 0 (night) ---------------------
    box(1, 0, 32, 256, 96)
    if who == 0:
        d.ellipse((196, 44, 227, 75), fill=3)                 # moon
    skyline(96)
    if who == 1:
        for x, y in ((40, 40), (150, 36), (210, 52), (90, 48)): d.ellipse((x, y, x+1, y+1), fill=3)
    if who == 3:
        d.polygon([(150, 40), (176, 40), (150, 58), (168, 58), (140, 84), (140, 62), (120, 62), (150, 40)], fill=3)
    # a lit sign on the building
    box(2, 16, 60, 72, 72); box(3, 20, 63, 68, 69)

    # --- building band (y96-175): brick, door, windows --------------------------
    brick(0, 96, 256, 176)
    shutter(32, 120)                                          # garage door
    window(96, 104); window(120, 104); window(200, 104); window(224, 104)
    box(2, 0, 168, 256, 176); box(1, 0, 168, 256, 170)        # lintel/base strip
    if who == 2:                                              # extra door + AC box
        shutter(200, 120)
        box(2, 96, 132, 120, 156); box(1, 96, 132, 120, 134)

    # --- sidewalk band (y176-239) ----------------------------------------------
    sidewalk()
    return im
