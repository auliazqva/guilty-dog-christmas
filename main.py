"""Caught Red-Pawed: a guilty dog beside the ruined Christmas dinner.

Workshop notes (scored against the judge brief: right scene, instant
laugh, story at a glance, feigned-innocence expression, craft):

- The dog owns the centre of the frame, big enough that its wide,
  sideways-glancing eyes and dropped ears read at thumbnail size.
- One paw rests on the escaped roast turkey: the single detail that
  tells the whole story without a caption.
- The table tips toward the viewer, cloth sliding, plates and gravy
  already on the floor; the tree leans the other way for balance.
- Sauce paw prints trail from the table to the dog, and the tilted
  Santa hat says the party was going fine until it was not.
"""

import os

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
INK = (62, 34, 22)
WALL_TOP = (24, 74, 66)
WALL_BOT = (16, 52, 48)
FLOOR = (122, 74, 42)
FLOOR_DARK = (98, 58, 32)
DOG = (214, 156, 92)
DOG_LIGHT = (240, 205, 155)
DOG_DARK = (168, 108, 58)
RED = (196, 44, 44)
GREEN = (34, 110, 58)
GREEN_DARK = (24, 82, 42)
GOLD = (244, 190, 64)
CREAM = (250, 240, 216)
TURKEY = (176, 96, 44)
TURKEY_DARK = (138, 68, 30)


def font(size):
    for path in (
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ):
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def ell(d, box, fill, outline=INK, width=6):
    d.ellipse(box, fill=fill, outline=outline, width=width)


def poly(d, pts, fill, outline=INK, width=6):
    d.polygon(pts, fill=fill)
    d.line(pts + [pts[0]], fill=outline, width=width, joint="curve")


def background(d):
    for y in range(0, 760):
        t = y / 760
        c = tuple(int(WALL_TOP[i] + (WALL_BOT[i] - WALL_TOP[i]) * t) for i in range(3))
        d.line([(0, y), (W, y)], fill=c)
    d.rectangle([0, 760, W, H], fill=FLOOR)
    for x in range(-200, W, 170):
        d.line([(x, 760), (x - 90, H)], fill=FLOOR_DARK, width=5)
    d.line([(0, 760), (W, 760)], fill=INK, width=6)
    # rug under the crime scene
    ell(d, [120, 800, 920, 990], (150, 44, 48), width=5)
    ell(d, [180, 830, 860, 965], (172, 58, 56), outline=(150, 44, 48), width=4)


def string_lights(d):
    import math

    colours = [GOLD, RED, (96, 200, 240), (140, 230, 140), (250, 160, 200)]
    for row, (y0, sag) in enumerate([(30, 90), (95, 70)]):
        pts = []
        for x in range(-20, W + 21, 16):
            y = y0 + sag * math.sin(math.pi * ((x + row * 120) % 360) / 360) ** 2
            pts.append((x, y))
        d.line(pts, fill=(20, 30, 26), width=4)
        for i, (x, y) in enumerate(pts[::3]):
            c = colours[(i + row * 2) % len(colours)]
            ell(d, [x - 13, y + 2, x + 13, y + 30], c, outline=(20, 30, 26), width=3)
            ell(d, [x - 5, y + 7, x + 3, y + 17], (255, 255, 240), outline=None, width=1)


def tree(d):
    # leaning tree, left side
    lean = 46
    trunk = [(150, 760), (205, 760), (195, 660), (160, 660)]
    poly(d, trunk, (96, 58, 32))
    layers = [
        (178 + lean, 210, 300, 430),
        (178 + lean // 2, 330, 360, 570),
        (178, 460, 430, 720),
    ]
    for cx, top, width, bottom in layers:
        poly(
            d,
            [(cx, top), (cx - width // 2, bottom), (cx + width // 2, bottom)],
            GREEN,
        )
        poly(
            d,
            [(cx, top + 26), (cx - width // 3, bottom - 26), (cx + width // 6, bottom - 26)],
            GREEN_DARK,
            outline=GREEN_DARK,
            width=2,
        )
    # star, knocked crooked
    sx, sy = 178 + lean, 185
    star = []
    import math

    for i in range(10):
        r = 42 if i % 2 == 0 else 18
        a = -math.pi / 2 + i * math.pi / 5 + 0.35
        star.append((sx + r * math.cos(a), sy + r * math.sin(a)))
    poly(d, star, GOLD, width=4)
    # ornaments on tree + fallen on floor
    spots = [(190, 360), (250, 430), (130, 500), (230, 560), (150, 630), (300, 640), (90, 700)]
    cols = [RED, GOLD, (96, 200, 240), (250, 160, 200)]
    for i, (x, y) in enumerate(spots):
        ell(d, [x - 16, y - 16, x + 16, y + 16], cols[i % 4], width=4)
        ell(d, [x - 6, y - 9, x + 2, y - 1], (255, 255, 255), outline=None, width=1)
    for i, (x, y) in enumerate([(330, 850), (395, 905), (70, 880)]):
        ell(d, [x - 18, y - 18, x + 18, y + 18], cols[(i + 1) % 4], width=4)
    # tinsel strand slipping off
    d.line([(120, 470), (240, 540), (330, 700), (380, 830)], fill=GOLD, width=7)


def table(d):
    # banquet table seen from the front, right side, tilting toward the
    # dog: cloth front hangs in scallops, one corner dragged to the floor
    # legs first (behind cloth), far leg kicked out
    poly(d, [(672, 600), (708, 600), (700, 785), (662, 785)], (110, 64, 36))
    poly(d, [(950, 585), (988, 580), (1024, 760), (986, 775)], (110, 64, 36))
    # tabletop slab, sloping down to the left
    poly(d, [(630, 452), (1024, 402), (1024, 462), (645, 520)], (150, 92, 52))
    # cloth: top surface + hanging front with scalloped hem
    poly(d, [(648, 458), (1010, 410), (1010, 452), (668, 505)], CREAM)
    front = [(668, 505), (1010, 452), (1010, 610),
             (945, 648), (880, 612), (815, 652), (748, 618), (690, 700), (668, 600)]
    poly(d, front, CREAM)
    d.line([(690, 700), (705, 618)], fill=RED, width=8)
    # gravy splat + drips down the cloth front
    ell(d, [722, 505, 800, 560], (140, 82, 36), outline=None, width=1)
    d.line([(748, 545), (742, 632)], fill=(140, 82, 36), width=13)
    d.line([(778, 548), (776, 612)], fill=(140, 82, 36), width=10)
    ell(d, [728, 624, 760, 656], (140, 82, 36), outline=None, width=1)
    ell(d, [700, 712, 815, 762], (140, 82, 36), outline=None, width=1)
    # dishes on top: sprouts, carrots, toppled candle, spilled wine
    ell(d, [720, 420, 845, 478], (240, 240, 235), width=5)
    ell(d, [748, 432, 818, 467], (120, 170, 80), outline=(200, 200, 195), width=3)
    ell(d, [862, 398, 968, 450], (240, 240, 235), width=5)
    ell(d, [885, 408, 945, 441], (210, 120, 60), outline=(200, 200, 195), width=3)
    d.line([(920, 478), (992, 452)], fill=GOLD, width=12)
    ell(d, [972, 428, 1006, 464], CREAM, width=4)
    poly(d, [(800, 472), (845, 462), (836, 502), (808, 506)], (190, 220, 230), width=4)
    ell(d, [788, 488, 855, 514], (150, 30, 50), outline=None, width=1)
    # plate mid-fall off the near corner, motion lines
    ell(d, [618, 585, 712, 632], (240, 240, 235), width=5)
    ell(d, [642, 596, 688, 622], (210, 120, 60), outline=(200, 200, 195), width=3)
    for x in (640, 668, 696):
        d.line([(x, 545), (x - 6, 578)], fill=CREAM, width=5)
    # broken plate + spilled peas + fallen cracker on the floor
    poly(d, [(855, 862), (955, 845), (938, 892), (868, 895)], (240, 240, 235), width=5)
    d.line([(890, 852), (912, 888)], fill=INK, width=4)
    for x, y in [(812, 912), (848, 932), (912, 920), (962, 900)]:
        ell(d, [x - 11, y - 11, x + 11, y + 11], (110, 180, 80), width=3)
    poly(d, [(935, 788), (990, 770), (1000, 800), (947, 820)], RED, width=4)


def turkey(d, cx, cy):
    # the escaped roast on its platter, under the dog's paw
    ell(d, [cx - 155, cy + 42, cx + 155, cy + 105], (215, 220, 225), width=6)
    ell(d, [cx - 132, cy - 72, cx + 132, cy + 82], TURKEY, width=7)
    ell(d, [cx - 98, cy - 64, cx + 42, cy + 18], (196, 118, 58), outline=None, width=1)
    # drumsticks up, bones short so the roast reads at a glance
    for dx, ang in [(-92, -1), (92, 1)]:
        x0, y0 = cx + dx, cy - 38
        x1, y1 = cx + dx + 42 * ang, cy - 108
        d.line([(x0, y0), (x1, y1)], fill=CREAM, width=24)
        ell(d, [x1 - 22, y1 - 22, x1 + 22, y1 + 22], CREAM, width=5)
        ell(d, [x0 - 36, y0 - 36, x0 + 36, y0 + 36], TURKEY_DARK, width=5)
    # scored skin lines so it reads as roast, not a teddy
    for dx in (-55, 0, 55):
        d.arc([cx + dx - 42, cy - 52, cx + dx + 42, cy + 42],
              start=200, end=335, fill=TURKEY_DARK, width=6)


def dog(d):
    # tail thumping behind, guilty wag: thick curve, pale tip
    d.line([(345, 815), (265, 790), (215, 725)], fill=DOG, width=52, joint="curve")
    d.line([(345, 815), (265, 790), (215, 725)], fill=INK, width=2)
    ell(d, [168, 690, 262, 778], DOG_LIGHT, width=6)
    # sitting body
    ell(d, [320, 560, 660, 920], DOG, width=8)
    ell(d, [395, 640, 600, 905], DOG_LIGHT, outline=None, width=1)
    # haunches + back paws
    ell(d, [300, 800, 460, 930], DOG, width=7)
    ell(d, [560, 800, 700, 930], DOG, width=7)
    for x in (345, 600):
        ell(d, [x, 885, x + 105, 940], DOG_LIGHT, width=6)
        for tx in (x + 32, x + 62):
            d.line([(tx, 900), (tx, 930)], fill=INK, width=5)
    # near front leg, planted innocently on the rug
    d.line([(415, 675), (405, 875)], fill=DOG, width=74)
    d.line([(380, 690), (372, 868)], fill=INK, width=5)
    d.line([(450, 690), (440, 868)], fill=INK, width=5)
    ell(d, [352, 862, 462, 925], DOG_LIGHT, width=6)
    for tx in (388, 420):
        d.line([(tx, 882), (tx, 915)], fill=INK, width=5)
    # head
    ell(d, [330, 250, 670, 600], DOG, width=8)
    # dropped ears
    ell(d, [300, 300, 420, 590], DOG_DARK, width=7)
    ell(d, [590, 300, 710, 590], DOG_DARK, width=7)
    ell(d, [335, 360, 395, 540], (140, 84, 44), outline=None, width=1)
    ell(d, [620, 360, 680, 540], (140, 84, 44), outline=None, width=1)
    # muzzle
    ell(d, [415, 440, 595, 590], DOG_LIGHT, width=6)
    ell(d, [465, 448, 545, 505], (52, 36, 34), width=5)
    ell(d, [482, 456, 512, 478], (255, 255, 255), outline=None, width=1)
    # small guilty mouth, gravy smear on one side of the chin
    d.arc([465, 495, 545, 560], start=25, end=155, fill=INK, width=7)
    ell(d, [520, 532, 558, 562], (140, 82, 36), outline=None, width=1)
    # wide eyes glancing sideways (away from the turkey)
    for cx in (435, 575):
        ell(d, [cx - 52, 360, cx + 52, 460], (255, 255, 255), width=6)
        ell(d, [cx - 48, 387, cx - 2, 443], (40, 28, 24), outline=None, width=1)
        ell(d, [cx - 40, 395, cx - 22, 415], (255, 255, 255), outline=None, width=1)
    # blush of shame
    ell(d, [360, 450, 430, 500], (232, 140, 110), outline=None, width=1)
    ell(d, [585, 450, 655, 500], (232, 140, 110), outline=None, width=1)
    # Santa hat, knocked sideways
    poly(d, [(380, 300), (560, 205), (690, 300), (640, 345), (420, 350)], RED, width=7)
    ell(d, [365, 295, 685, 365], CREAM, width=6)
    ell(d, [655, 270, 730, 345], CREAM, width=6)
    # raised innocent brows drawn last so the brim cannot hide them
    d.arc([390, 332, 486, 398], start=205, end=330, fill=INK, width=9)
    d.arc([530, 332, 626, 398], start=210, end=335, fill=INK, width=9)
    # collar with bell
    d.arc([400, 545, 615, 660], start=15, end=165, fill=RED, width=26)
    ell(d, [482, 618, 535, 672], GOLD, width=5)


def front_paw_on_turkey(d):
    # leg from shoulder down to the turkey at right, paw gripping its top
    d.line([(605, 675), (700, 785)], fill=DOG, width=76)
    d.line([(572, 690), (665, 800)], fill=INK, width=5)
    ell(d, [648, 752, 768, 832], DOG_LIGHT, width=7)
    for tx in (672, 705, 738):
        ell(d, [tx - 17, 806, tx + 17, 842], DOG_LIGHT, width=5)
    for tx in (688, 721):
        d.line([(tx, 782), (tx, 812)], fill=INK, width=5)
    # gravy smear on the paw
    ell(d, [672, 788, 725, 824], (140, 82, 36), outline=None, width=1)


def paw_prints(d):
    spots = [(640, 900, 0), (560, 945, 1), (720, 955, 0)]
    for x, y, flip in spots:
        ell(d, [x - 20, y - 14, x + 20, y + 16], (140, 82, 36), outline=None, width=1)
        for dx in (-24, 0, 24):
            ell(d, [x + dx - 8, y - 34, x + dx + 8, y - 16], (140, 82, 36), outline=None, width=1)


def caption(d):
    text = "I was framed."
    f = font(54)
    box = d.textbbox((0, 0), text, font=f)
    tw = box[2] - box[0]
    x = (W - tw) // 2
    y = 952
    d.rounded_rectangle([x - 30, y - 10, x + tw + 30, y + 68], radius=24,
                        fill=(20, 40, 36), outline=GOLD, width=4)
    d.text((x, y), text, font=f, fill=CREAM)


def main():
    img = Image.new("RGB", (W, H), WALL_BOT)
    d = ImageDraw.Draw(img)
    background(d)
    tree(d)
    table(d)
    dog(d)
    turkey(d, 745, 855)
    front_paw_on_turkey(d)
    paw_prints(d)
    string_lights(d)
    caption(d)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    img.save(path, "PNG", optimize=True)
    print(f"wrote {path} ({os.path.getsize(path)} bytes, {W}x{H})")


if __name__ == "__main__":
    main()
