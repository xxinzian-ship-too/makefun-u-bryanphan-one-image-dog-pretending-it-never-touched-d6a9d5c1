#!/usr/bin/env python3
"""One Image: Dog Pretending It Never Touched the Sofa Cushion - make.fun program/v1 entry. Draws one 1024x1024 PNG to
/output/entry.png (or $MAKEFUN_OUTPUT_DIR/entry.png locally) with a pure
stdlib rasteriser. No network. No text or lettering in the picture."""

import math, os, struct, zlib
S = 2; W = H = 1024
buf = bytearray(W * S * H * S * 3)
def put(x, y, c):
    if 0 <= x < W * S and 0 <= y < H * S:
        i = (y * W * S + x) * 3; buf[i:i+3] = bytes(c)
def rect(x0, y0, x1, y1, c):
    x0, x1 = max(0, int(x0*S)), min(W*S, int(x1*S))
    if x1 <= x0: return
    row = bytes(c) * (x1 - x0)
    for y in range(max(0, int(y0*S)), min(H*S, int(y1*S))):
        a = (y * W * S + x0) * 3; buf[a:a+len(row)] = row
def ellipse(cx, cy, rx, ry, c):
    for yy in range(int((cy-ry)*S), int((cy+ry)*S)+1):
        t = (yy/S - cy) / ry
        if abs(t) > 1: continue
        dx = rx * math.sqrt(1 - t*t)
        rect(cx-dx, yy/S, cx+dx, yy/S + 1/S, c)
def circle(cx, cy, r, c): ellipse(cx, cy, r, r, c)
def poly(pts, c):
    ys = [p[1] for p in pts]
    for yy in range(int(min(ys)*S), int(max(ys)*S)+1):
        y = yy / S; xs = []
        for (x1, y1), (x2, y2) in zip(pts, pts[1:] + pts[:1]):
            if (y1 <= y < y2) or (y2 <= y < y1):
                xs.append(x1 + (y-y1) * (x2-x1) / (y2-y1))
        xs.sort()
        for a, b in zip(xs[::2], xs[1::2]): rect(a, y, b, y + 1/S, c)
def line(x1, y1, x2, y2, w, c):
    n = max(2, int(math.hypot(x2-x1, y2-y1) * 2))
    for i in range(n+1):
        t = i / n; circle(x1+(x2-x1)*t, y1+(y2-y1)*t, w/2, c)
def paw(x, y, s, c, ang=0):
    ellipse(x, y, 16*s, 13*s, c)
    for dx, dy in ((-20,-16),(-7,-24),(7,-24),(20,-16)):
        ca, sa = math.cos(ang), math.sin(ang)
        ellipse(x+(dx*ca-dy*sa)*s, y+(dx*sa+dy*ca)*s, 7*s, 9*s, c)
def heart(cx, cy, s, c):
    circle(cx-14*s, cy-8*s, 16*s, c); circle(cx+14*s, cy-8*s, 16*s, c)
    poly([(cx-28*s, cy-2*s), (cx+28*s, cy-2*s), (cx, cy+34*s)], c)
def save():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"); os.makedirs(out, exist_ok=True)
    raw = bytearray()
    for y in range(H):
        raw.append(0)
        for x in range(W):
            acc = [0, 0, 0]
            for dy in range(S):
                base = ((y*S+dy) * W * S + x*S) * 3
                for dx in range(S):
                    i = base + dx*3
                    acc[0] += buf[i]; acc[1] += buf[i+1]; acc[2] += buf[i+2]
            raw += bytes(v // (S*S) for v in acc)
    def chunk(tag, data):
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag+data) & 0xffffffff)
    png = (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
           + chunk(b"IDAT", zlib.compress(bytes(raw), 6)) + chunk(b"IEND", b""))
    p = os.path.join(out, "entry.png"); tmp = p + ".tmp"
    with open(tmp, "wb") as f: f.write(png)
    os.chmod(tmp, 0o644); os.replace(tmp, p)
    print(f"wrote {p} ({len(png)} bytes, {W}x{H})")


GLYPH = {
'A':'..#...#.#.#...#######...#',
'B':'####.#...#####.#...#####.',
'C':'.###.#....#....#.....###.',
'D':'####.#...##...##...#####.',
'E':'######....####.#....#####',
'F':'######....####.#....#....',
'G':'.###.#....#.####...#.###.',
'H':'#...##...#######...##...#',
'I':'.###...#....#....#...###.',
'J':'..###....#....##...#.###.',
'K':'#...##..#.###..#..#.#...#',
'L':'#....#....#....#....#####',
'M':'#...###.###.#.##...##...#',
'N':'#...###..##.#.##..###...#',
'O':'.###.#...##...##...#.###.',
'P':'####.#...#####.#....#....',
'Q':'.###.#...##...##.#.#.##.#',
'R':'####.#...#####.#..#.#...#',
'S':'.#####.....###.....#####.',
'T':'#####..#....#....#....#..',
'U':'#...##...##...##...#.###.',
'V':'#...##...##...#.#.#...#..',
'W':'#...##...##.#.###.###...#',
'X':'#...#.#.#...#...#.#.#...#',
'Y':'#...#.#.#...#....#....#..',
'Z':'#####...#...#...#...#####',
'0':'.###.#..###.#.###..#.###.',
'1':'..#...##....#....#...###.',
'2':'.###.#...#...#...#..#####',
'3':'.###.#...#..##.#...#.###.',
'4':'...#...##..#.#.#####...#.',
'5':'######....####.....#####.',
'6':'.###.#....####.#...#.###.',
'7':'#####....#...#...#....#..',
'8':'.###.#...#.###.#...#.###.',
'9':'.###.#...#.####....#.###.',
' ':'.........................',
'.':'......................#..',
',':'.................#...#...',
"'":'..#....#.................',
'-':'..........#####..........',
'/':'....#...#...#...#...#....',
':':'.......#.........#.......',
'!':'..#....#....#.........#..',
'?':'.###.#...#...#........#..',
'&':'.##..#.#...#...#.#.#.##.#',
'(':'...#...#....#....#.....#.',
')':'.#.....#....#....#...#...',
}
def text(x, y, s, px, c, align="left"):
    w = len(s) * 6 * px - px
    if align == "center": x -= w / 2
    if align == "right": x -= w
    for ch in s.upper():
        g = GLYPH.get(ch, GLYPH[" "])
        for i, bit in enumerate(g):
            if bit == "#":
                rect(x + (i % 5) * px, y + (i // 5) * px, x + (i % 5 + 1) * px, y + (i // 5 + 1) * px, c)
        x += 6 * px


rect(0,0,1024,1024,(238,226,204)); rect(0,780,1024,1024,(172,128,88))
for x in range(0,1024,170): rect(x,780,x+5,1024,(152,110,74))
rect(80,80,380,360,(198,222,230)); rect(80,80,380,102,(140,104,70)); rect(80,338,380,360,(140,104,70)); rect(220,80,242,360,(140,104,70))
circle(310,160,40,(250,214,110))
# sofa behind, one cushion exploded
rect(110,430,914,760,(96,128,140)); rect(110,430,914,520,(110,144,156))
rect(80,560,210,800,(86,116,128)); rect(814,560,944,800,(86,116,128))
rect(230,540,500,730,(120,156,168)); rect(524,540,794,730,(70,96,108))
poly([(560,560),(760,545),(790,700),(600,725)],(52,72,84))
for x,y,r in [(600,600,46),(680,575,52),(740,625,44),(640,665,50),(720,690,40),(580,690,36)]:
    circle(x,y,r,(250,246,236))
# fluff everywhere: floor piles, drifting bits, on the dog
for x,y,r in [(180,880,58),(300,930,70),(760,905,76),(880,855,54),(660,955,60),(120,800,40),(930,950,48)]:
    circle(x,y,r,(252,248,240)); circle(x-40,y+18,r*0.6,(244,238,226)); circle(x+42,y+14,r*0.55,(244,238,226))
import random
random.seed(7)
for _ in range(70):
    circle(random.randint(60,970),random.randint(300,960),random.randint(5,15),(252,248,240))
# golden retriever sitting very properly in front, pretending innocence
line(600,920,700,885,46,(214,158,84)); circle(712,882,36,(240,196,128))
ellipse(430,745,205,220,(226,172,96)); ellipse(430,795,122,158,(252,236,204))
rect(340,800,392,960,(226,172,96)); rect(468,800,520,960,(226,172,96))
ellipse(366,962,58,28,(252,236,204)); ellipse(494,962,58,28,(252,236,204))
ellipse(272,430,62,145,(196,138,70)); ellipse(588,430,62,145,(196,138,70))
circle(430,445,172,(236,184,108)); ellipse(430,528,112,76,(252,236,204))
circle(360,438,30,(255,255,255)); circle(500,438,30,(255,255,255))
circle(376,446,15,(44,34,28)); circle(516,446,15,(44,34,28))
circle(381,440,5,(255,255,255)); circle(521,440,5,(255,255,255))
line(312,378,392,362,13,(180,122,62)); line(548,378,468,362,13,(180,122,62))
ellipse(430,508,34,24,(52,38,34)); line(430,532,430,552,7,(150,106,70))
line(388,578,430,566,8,(150,106,70)); line(472,578,430,566,8,(150,106,70))
circle(430,300,34,(252,248,240)); circle(398,318,24,(252,248,240)); circle(462,318,22,(252,248,240))
circle(478,492,20,(252,248,240)); circle(352,660,26,(252,248,240))
save()

