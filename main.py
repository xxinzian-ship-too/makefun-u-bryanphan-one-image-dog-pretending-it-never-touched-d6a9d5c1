"""One Image: Dog Pretending It Never Touched the Sofa Cushion.

A golden retriever sits very properly in the middle of an exploded
sofa cushion.  White fluff covers the floor, the sofa and the top of
the dog's head, yet the dog stares sideways with wide innocent eyes
as if the cushion had simply detonated on its own.  No lettering
appears anywhere in the picture.  The scene is drawn with PIL shapes
on a 1024x1024 canvas and saved as ``preview.png`` beside this file.
"""

import math
import random
from pathlib import Path

from PIL import Image, ImageDraw

CANVAS = 1024
MAX_BYTES = 1024 * 1024

WALL = (238, 226, 205)
FLOOR = (176, 132, 96)
FLOOR_LINE = (150, 108, 74)
SOFA = (96, 128, 150)
SOFA_DARK = (72, 100, 122)
SOFA_LIGHT = (122, 156, 180)
FLUFF = (252, 250, 244)
FLUFF_SHADE = (228, 224, 210)
GOLD = (222, 170, 92)
GOLD_DARK = (190, 134, 62)
GOLD_LIGHT = (240, 198, 128)
CREAM = (248, 226, 182)
NOSE = (52, 40, 38)
EYE_WHITE = (255, 255, 255)
PUPIL = (38, 30, 28)
COLLAR = (178, 62, 58)


def draw_room(draw: ImageDraw.ImageDraw) -> None:
    """Paint the wall, the skirting board and the wooden floor."""
    draw.rectangle([0, 0, CANVAS, 660], fill=WALL)
    draw.rectangle([0, 640, CANVAS, 664], fill=(214, 196, 168))
    draw.rectangle([0, 664, CANVAS, CANVAS], fill=FLOOR)
    for y in range(706, CANVAS, 58):
        draw.line([0, y, CANVAS, y], fill=FLOOR_LINE, width=3)
    for x in range(80, CANVAS, 190):
        draw.line([x, 664, x - 60, CANVAS], fill=FLOOR_LINE, width=2)


def draw_picture_frame(draw: ImageDraw.ImageDraw) -> None:
    """A small landscape hangs on the wall, slightly crooked."""
    draw.polygon(
        [(118, 128), (330, 108), (342, 268), (130, 290)],
        fill=(120, 88, 58),
    )
    draw.polygon(
        [(136, 146), (314, 128), (324, 252), (146, 272)],
        fill=(178, 210, 222),
    )
    draw.ellipse([238, 150, 286, 198], fill=(250, 214, 120))
    draw.polygon(
        [(146, 272), (220, 196), (282, 258), (324, 252)],
        fill=(120, 168, 118),
    )


def draw_sofa(draw: ImageDraw.ImageDraw) -> None:
    """The sofa behind the dog, one cushion clearly missing."""
    draw.rounded_rectangle([120, 380, 904, 700], 46, fill=SOFA_DARK)
    draw.rounded_rectangle([150, 404, 874, 560], 40, fill=SOFA)
    # Surviving left back cushion.
    draw.rounded_rectangle([176, 424, 452, 556], 30, fill=SOFA_LIGHT)
    # Right side: only a torn cushion shell remains.
    draw.rounded_rectangle([576, 424, 848, 556], 30, fill=SOFA)
    draw.polygon(
        [(640, 470), (700, 438), (742, 492), (800, 452),
         (812, 530), (700, 548), (648, 522)],
        fill=FLUFF,
    )
    # Seat base and arms.
    draw.rounded_rectangle([150, 548, 874, 690], 34, fill=SOFA)
    draw.rounded_rectangle([104, 470, 216, 712], 42, fill=SOFA_DARK)
    draw.rounded_rectangle([808, 470, 920, 712], 42, fill=SOFA_DARK)
    draw.rectangle([180, 690, 220, 742], fill=(90, 64, 44))
    draw.rectangle([804, 690, 844, 742], fill=(90, 64, 44))


def fluff_puff(draw: ImageDraw.ImageDraw, cx: float, cy: float,
               radius: float, rng: random.Random) -> None:
    """Draw one cloud-like puff of cushion stuffing."""
    for _ in range(7):
        angle = rng.uniform(0, math.tau)
        dist = rng.uniform(0, radius * 0.55)
        r = radius * rng.uniform(0.42, 0.72)
        x = cx + math.cos(angle) * dist
        y = cy + math.sin(angle) * dist * 0.62
        shade = FLUFF if rng.random() < 0.75 else FLUFF_SHADE
        draw.ellipse([x - r, y - r * 0.72, x + r, y + r * 0.72],
                     fill=shade)


def scatter_fluff(draw: ImageDraw.ImageDraw) -> None:
    """Stuffing everywhere: sofa, floor, and drifting in the air."""
    rng = random.Random(20261225)
    # Big piles on the seat either side of the dog.
    for cx, cy, r in [(300, 600, 92), (724, 596, 98), (512, 640, 80)]:
        fluff_puff(draw, cx, cy, r, rng)
    # A generous drift across the floorboards.
    for _ in range(46):
        cx = rng.uniform(60, 964)
        cy = rng.uniform(700, 972)
        fluff_puff(draw, cx, cy, rng.uniform(20, 52), rng)
    # A few puffs still floating, as if the explosion just happened.
    for _ in range(14):
        cx = rng.uniform(140, 884)
        cy = rng.uniform(240, 520)
        fluff_puff(draw, cx, cy, rng.uniform(12, 30), rng)


def draw_dog_body(draw: ImageDraw.ImageDraw) -> None:
    """The retriever sitting upright and extremely properly."""
    # Haunches spread either side of the chest.
    draw.ellipse([356, 620, 520, 856], fill=GOLD_DARK)
    draw.ellipse([504, 620, 668, 856], fill=GOLD_DARK)
    # Chest and belly.
    draw.ellipse([396, 520, 628, 860], fill=GOLD)
    draw.ellipse([446, 590, 578, 848], fill=CREAM)
    # Two straight front legs planted side by side.
    draw.rounded_rectangle([448, 664, 500, 876], 24, fill=GOLD)
    draw.rounded_rectangle([524, 664, 576, 876], 24, fill=GOLD)
    # Front paws, neat and parallel.
    draw.ellipse([436, 848, 512, 892], fill=GOLD_LIGHT)
    draw.ellipse([512, 848, 588, 892], fill=GOLD_LIGHT)
    for x in (462, 488, 538, 564):
        draw.line([x, 862, x, 884], fill=GOLD_DARK, width=3)
    # Hind paws peeking out at the sides.
    draw.ellipse([338, 820, 438, 874], fill=GOLD_LIGHT)
    draw.ellipse([586, 820, 686, 874], fill=GOLD_LIGHT)
    # Tail curled around one side, tip resting on the fluff.
    draw.arc([612, 700, 780, 884], start=300, end=120,
             fill=GOLD_DARK, width=34)


def draw_dog_head(draw: ImageDraw.ImageDraw) -> None:
    """Head held high, ears down, eyes sliding sideways."""
    # Floppy ears framing the face.
    draw.ellipse([368, 330, 470, 560], fill=GOLD_DARK)
    draw.ellipse([554, 330, 656, 560], fill=GOLD_DARK)
    # Skull and cheeks.
    draw.ellipse([404, 300, 620, 560], fill=GOLD)
    draw.ellipse([428, 420, 596, 576], fill=GOLD_LIGHT)
    # Muzzle.
    draw.ellipse([456, 452, 568, 566], fill=CREAM)
    draw.ellipse([482, 452, 542, 500], fill=NOSE)
    draw.ellipse([494, 460, 516, 478], fill=(110, 92, 88))
    # Mouth: a small, tight, nothing-to-see-here line.
    draw.line([512, 500, 512, 524], fill=NOSE, width=5)
    draw.arc([478, 496, 512, 540], start=20, end=110,
             fill=NOSE, width=5)
    draw.arc([512, 496, 546, 540], start=70, end=160,
             fill=NOSE, width=5)
    # Wide innocent eyes, pupils pushed hard to the viewer's left.
    for cx in (466, 558):
        draw.ellipse([cx - 30, 392, cx + 30, 448], fill=EYE_WHITE)
        draw.ellipse([cx - 30, 392, cx + 30, 448],
                     outline=GOLD_DARK, width=3)
        draw.ellipse([cx - 27, 406, cx - 3, 438], fill=PUPIL)
        draw.ellipse([cx - 22, 410, cx - 12, 422], fill=EYE_WHITE)
    # Raised eyebrows sell the innocence.
    draw.arc([430, 356, 502, 402], start=200, end=330,
             fill=GOLD_DARK, width=8)
    draw.arc([522, 356, 594, 402], start=210, end=340,
             fill=GOLD_DARK, width=8)
    # Red collar with a round tag.
    draw.arc([428, 500, 596, 616], start=25, end=155,
             fill=COLLAR, width=20)
    draw.ellipse([496, 574, 528, 606], fill=(232, 196, 92),
                 outline=(180, 144, 52), width=3)


def add_head_fluff(draw: ImageDraw.ImageDraw) -> None:
    """The incriminating tuft of stuffing balanced on the head."""
    rng = random.Random(77)
    fluff_puff(draw, 512, 300, 58, rng)
    fluff_puff(draw, 452, 330, 30, rng)
    fluff_puff(draw, 580, 512, 24, rng)


def render() -> Image.Image:
    """Compose the full scene back to front."""
    image = Image.new("RGB", (CANVAS, CANVAS), WALL)
    draw = ImageDraw.Draw(image)
    draw_room(draw)
    draw_picture_frame(draw)
    draw_sofa(draw)
    scatter_fluff(draw)
    draw_dog_body(draw)
    draw_dog_head(draw)
    add_head_fluff(draw)
    return image


def main() -> None:
    image = render()
    target = Path(__file__).resolve().parent / "preview.png"
    image.save(target, format="PNG", optimize=True)
    size = target.stat().st_size
    if image.size != (CANVAS, CANVAS):
        raise ValueError(f"unexpected size {image.size}")
    if size > MAX_BYTES:
        raise ValueError(f"preview is {size} bytes, over 1 MiB")
    print(f"wrote {target} {image.size[0]}x{image.size[1]} PNG, {size} bytes")


if __name__ == "__main__":
    main()
