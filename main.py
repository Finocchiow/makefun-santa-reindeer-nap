import os, math
from PIL import Image, ImageDraw

S = 2
W = 1024 * S
img = Image.new('RGB', (W, W), (24, 38, 84))
d = ImageDraw.Draw(img, 'RGBA')
def sc(v): return [x * S for x in v]
def ell(b, **k): d.ellipse(sc(b), **k)
def rect(b, **k): d.rounded_rectangle(sc(b), radius=k.pop('r', 0) * S, **k)
def poly(p, **k): d.polygon([(x * S, y * S) for x, y in p], **k)
def line(p, w=6, **k): d.line([(x * S, y * S) for x, y in p], width=w * S, joint='curve', **k)
def arc(b, a1, a2, w=6, **k): d.arc(sc(b), a1, a2, width=w * S, **k)
INK = (38, 30, 46)
BROWN = (166, 106, 66)
DARKB = (122, 74, 44)
CREAM = (255, 238, 210)
RED = (205, 48, 52)
GOLD = (255, 199, 64)

# night sky, moon, stars, falling snow
ell([796, 56, 952, 212], fill=(255, 240, 178))
ell([850, 40, 990, 196], fill=(24, 38, 84))
for cx, cy, r in [(120, 110, 16), (300, 70, 12), (520, 130, 14), (680, 70, 11), (210, 250, 10), (620, 250, 10)]:
    poly([(cx, cy - r), (cx + r * .3, cy - r * .3), (cx + r, cy), (cx + r * .3, cy + r * .3),
          (cx, cy + r), (cx - r * .3, cy + r * .3), (cx - r, cy), (cx - r * .3, cy - r * .3)], fill=(255, 240, 180))
for cx, cy in [(80, 330), (420, 300), (760, 330), (950, 300), (560, 60), (60, 520), (970, 520)]:
    ell([cx - 7, cy - 7, cx + 7, cy + 7], fill=(235, 244, 255))

# pine trees silhouettes
for x, h in [(40, 300), (150, 220), (880, 260), (960, 330)]:
    poly([(x, 640 - h), (x - 62, 640), (x + 62, 640)], fill=(26, 84, 70))
    poly([(x, 560 - h), (x - 46, 560), (x + 46, 560)], fill=(32, 104, 84))
    ell([x - 55, 600, x + 55, 660], fill=(240, 248, 255))

# snow ground
ell([-220, 600, 700, 1120], fill=(238, 246, 255))
ell([420, 640, 1260, 1140], fill=(226, 238, 252))
ell([-100, 800, 1124, 1180], fill=(245, 250, 255))

# ---- sleigh waiting, right side, loaded with gifts ----
# gifts pile
for b, c in [([700, 430, 800, 530], (64, 150, 110)), ([790, 400, 900, 520], (120, 90, 200)),
             ([745, 350, 855, 455], RED)]:
    rect(b, r=14, fill=c, outline=INK, width=6 * S)
    mx = (b[0] + b[2]) // 2
    line([(mx, b[1]), (mx, b[3])], 12, fill=GOLD)
    line([(b[0], (b[1] + b[3]) // 2), (b[2], (b[1] + b[3]) // 2)], 12, fill=GOLD)
# sleigh body
poly([(650, 540), (970, 540), (920, 660), (700, 660)], fill=RED, outline=INK)
line([(650, 540), (970, 540)], 16, fill=GOLD)
arc([600, 560, 760, 720], 90, 300, 14, fill=GOLD)          # curled front
line([(690, 700), (950, 700), (990, 660)], 14, fill=(150, 104, 52))  # runner
line([(730, 660), (720, 700)], 12, fill=(150, 104, 52))
line([(900, 660), (905, 700)], 12, fill=(150, 104, 52))

# ---- Santa standing by sleigh, arms crossed, tapping foot ----
# legs + boots (one foot raised mid-tap, motion arcs)
rect([838, 700, 882, 800], r=16, fill=RED, outline=INK, width=6 * S)
rect([888, 700, 932, 782], r=16, fill=RED, outline=INK, width=6 * S)
ell([820, 788, 900, 828], fill=INK)
ell([880, 760, 968, 800], fill=INK)
for r in (34, 56):
    arc([930 - r, 800 - r, 930 + r, 800 + r], 300, 40, 6, fill=(150, 180, 220))
# coat + belt
ell([800, 520, 970, 740], fill=RED, outline=INK, width=7 * S)
rect([806, 640, 964, 682], r=10, fill=INK)
rect([862, 644, 908, 678], r=6, outline=GOLD, width=8 * S)
line([(885, 530), (885, 640)], 14, fill=CREAM)
# crossed arms
line([(818, 566), (954, 632)], 42, fill=(160, 30, 38))
line([(954, 566), (818, 632)], 42, fill=(186, 40, 46))
ell([928, 606, 976, 654], fill=CREAM, outline=INK, width=5 * S)
ell([796, 606, 844, 654], fill=CREAM, outline=INK, width=5 * S)
# head, beard, hat, unimpressed face looking left at reindeer
ell([812, 420, 958, 560], fill=CREAM, outline=INK, width=6 * S)      # beard mass
ell([830, 400, 940, 510], fill=(255, 205, 170), outline=INK, width=6 * S)
ell([848, 478, 922, 545], fill=CREAM)                                 # beard front
ell([862, 462, 892, 486], fill=(240, 150, 140))                       # nose
for x in (848, 898):                                                  # flat unimpressed eyes, glancing left
    line([(x, 448), (x + 26, 448)], 8, fill=INK)
    ell([x + 2, 452, x + 14, 464], fill=INK)
line([(845, 428), (878, 436)], 9, fill=CREAM)                         # raised brow
line([(895, 436), (928, 428)], 9, fill=CREAM)
arc([862, 492, 908, 522], 200, 340, 6, fill=INK)                      # flat frown in beard
poly([(824, 420), (946, 420), (920, 340), (850, 340)], fill=RED, outline=INK)
rect([818, 404, 952, 442], r=18, fill=CREAM, outline=INK, width=5 * S)
line([(920, 350), (978, 410)], 34, fill=RED)
ell([950, 392, 1006, 448], fill=CREAM, outline=INK, width=5 * S)

# ---- reindeer asleep foreground left, head on a gift-box pillow ----
# trailing half-on harness strap from body toward sleigh, bells dangling in snow
line([(470, 720), (600, 790), (690, 760)], 20, fill=(120, 60, 40))
for cx, cy in [(560, 782), (625, 786), (680, 762)]:
    ell([cx - 20, cy - 20, cx + 20, cy + 20], fill=GOLD, outline=INK, width=5 * S)
    line([(cx - 14, cy + 6), (cx + 14, cy + 6)], 5, fill=INK)
# gift pillow under head
rect([120, 740, 360, 880], r=18, fill=(64, 150, 110), outline=INK, width=7 * S)
line([(240, 740), (240, 880)], 16, fill=GOLD)
line([(120, 810), (360, 810)], 16, fill=GOLD)
# body lying on side
ell([300, 620, 700, 900], fill=BROWN, outline=INK, width=8 * S)
ell([400, 710, 640, 880], fill=CREAM)                                 # belly
# tucked legs with hooves sticking out
for x, y in [(430, 850), (560, 860)]:
    line([(x, y), (x + 90, y + 40)], 44, fill=BROWN)
    ell([x + 70, y + 18, x + 140, y + 66], fill=INK)
# tail
ell([636, 612, 700, 676], fill=CREAM, outline=INK, width=6 * S)
# harness half on: one strap buckled round chest, loose strap flopped over back
arc([330, 600, 560, 920], 300, 130, 26, fill=RED)
rect([420, 640, 478, 694], r=8, outline=GOLD, width=10 * S)          # buckle
line([(470, 650), (540, 588), (612, 572), (660, 600)], 20, fill=RED)             # loose strap over back
ell([642, 578, 690, 626], fill=GOLD, outline=INK, width=5 * S)       # bell at loose end
line([(652, 606), (680, 606)], 5, fill=INK)
for cx, cy in [(372, 700), (392, 790)]:                               # bells on buckled strap
    ell([cx - 19, cy - 19, cx + 19, cy + 19], fill=GOLD, outline=INK, width=5 * S)
# neck + head resting sideways on pillow
line([(380, 700), (300, 720)], 110, fill=BROWN)
ell([130, 560, 420, 800], fill=BROWN, outline=INK, width=8 * S)       # head
ell([130, 660, 330, 800], fill=(214, 160, 110))                       # muzzle
ell([128, 682, 212, 756], fill=RED, outline=INK, width=6 * S)         # big red nose
ell([148, 696, 180, 724], fill=(255, 170, 160))                       # nose shine
arc([250, 740, 340, 800], 20, 140, 7, fill=INK)                      # sleepy smile
ell([300, 760, 348, 806], fill=(120, 190, 235, 190), outline=INK, width=4 * S)  # drool bubble
# closed eye with lashes
arc([250, 610, 340, 670], 15, 165, 10, fill=INK)
for x in (262, 292, 322):
    line([(x, 652), (x - 6, 672)], 7, fill=INK)
ell([330, 660, 392, 706], fill=(240, 150, 140, 160))                  # cheek blush
# ear flopped
poly([(380, 590), (470, 540), (452, 640)], fill=DARKB, outline=INK)
poly([(392, 592), (444, 562), (434, 622)], fill=(240, 170, 160))
# antlers: one up, one squashed into pillow side; a bauble + tinsel caught on top antler
def antler(pts, branches):
    line(pts, 20, fill=(216, 178, 120))
    for b in branches:
        line(b, 13, fill=(216, 178, 120))
antler([(330, 580), (310, 440), (330, 330)],
       [[(318, 480), (240, 420)], [(322, 400), (410, 340)], [(330, 330), (280, 260)]])
antler([(250, 570), (180, 470), (120, 430)],
       [[(205, 505), (140, 520)], [(150, 448), (120, 380)]])
ell([392, 316, 446, 370], fill=(90, 170, 230), outline=INK, width=5 * S)  # bauble on antler
line([(419, 316), (414, 344)], 5, fill=INK)
# snore rings rising from nose (no letters)
for r in (26, 48, 74):
    arc([170 - r, 640 - r, 170 + r, 640 + r], 200, 320, 7, fill=(190, 220, 250))

img = img.resize((1024, 1024), Image.LANCZOS)
try:
    os.makedirs('/output', exist_ok=True)
    img.save('/output/entry.png', optimize=True)
except OSError:
    img.save(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'entry.png'), optimize=True)
