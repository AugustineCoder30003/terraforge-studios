"""Draw the studio covers at 64 pixels, then export crisp 512-pixel PNGs."""

from pathlib import Path
from random import Random

from PIL import Image, ImageDraw

CANVAS_SIZE = 64
EXPORT_SIZE = 512
OUTPUT = Path(__file__).resolve().parent / "assets" / "images"


def rock_collector():
    image = Image.new("RGB", (CANVAS_SIZE, CANVAS_SIZE), "#355a37")
    draw = ImageDraw.Draw(image)
    rng = Random(21)
    for _ in range(150):
        x, y = rng.randrange(64), rng.randrange(64)
        draw.rectangle((x, y, x + 1, y), rng.choice(("#284c31", "#46683d", "#65834a")))

    path = [(0, 51), (14, 49), (23, 41), (29, 32), (36, 23), (47, 17),
            (64, 16), (64, 31), (48, 28), (41, 32), (35, 42), (25, 50),
            (14, 57), (0, 62)]
    draw.polygon(path, "#765138")
    draw.polygon([(0, 54), (15, 52), (29, 42), (37, 30), (47, 23), (64, 22),
                  (64, 27), (48, 26), (39, 32), (32, 43), (17, 54), (0, 59)], "#af7a4c")
    for x, y in ((8, 13), (12, 30), (23, 12), (52, 38), (55, 53), (27, 57)):
        draw.rectangle((x + 2, y + 5, x + 3, y + 8), "#66452f")
        draw.polygon([(x - 3, y + 4), (x - 2, y), (x + 1, y - 4), (x + 4, y - 3),
                      (x + 7, y + 2), (x + 6, y + 5), (x, y + 6)], "#203e2b")
        draw.polygon([(x - 1, y + 2), (x + 1, y - 3), (x + 4, y - 2),
                      (x + 5, y + 1), (x + 3, y + 3)], "#78a453")
    for x, y in ((14, 41), (24, 33), (35, 53), (51, 9), (58, 31), (4, 34)):
        draw.polygon([(x, y + 3), (x + 1, y), (x + 5, y - 1), (x + 8, y + 2),
                      (x + 6, y + 4), (x + 2, y + 4)], "#4b5551")
        draw.polygon([(x + 1, y + 1), (x + 5, y - 1), (x + 7, y + 1),
                      (x + 3, y + 2)], "#a5a69a")

    # The crystals grow from a slate outcrop, with their light faces toward the path.
    draw.ellipse((32, 41, 50, 49), "#284632")
    draw.polygon([(33, 44), (35, 40), (42, 38), (48, 40), (51, 44),
                  (48, 47), (37, 48)], "#555c55", outline="#303b35")
    draw.polygon([(34, 44), (38, 41), (45, 41), (49, 43), (45, 45),
                  (37, 46)], "#888a79")
    draw.line([(37, 47), (42, 46), (46, 46)], "#414940")

    draw.polygon([(37, 44), (34, 37), (35, 34), (38, 35), (41, 42),
                  (40, 44)], "#a27cc8", outline="#493653")
    draw.line([(35, 35), (36, 36), (39, 43)], "#d6addb")
    draw.polygon([(43, 43), (44, 36), (47, 33), (49, 36), (48, 41),
                  (46, 44)], "#8e6ab2", outline="#493653")
    draw.line([(46, 36), (45, 41)], "#d6addb")
    draw.polygon([(39, 44), (37, 35), (39, 30), (42, 28), (45, 32),
                  (45, 41), (43, 45)], "#b58ad5", outline="#493653")
    draw.polygon([(42, 29), (44, 32), (44, 41), (43, 44), (41, 41),
                  (42, 34)], "#77539c")
    draw.line([(39, 34), (40, 32), (41, 31)], "#f0ccea")
    draw.line([(39, 36), (40, 41)], "#d6addb")
    return image


def world_conquest():
    image = Image.new("RGB", (CANVAS_SIZE, CANVAS_SIZE), "#173b60")
    draw = ImageDraw.Draw(image)
    for x, y in ((3, 12), (18, 3), (48, 8), (55, 18), (3, 40), (22, 52),
                 (47, 56), (51, 45), (7, 57), (35, 60), (56, 34)):
        draw.line((x, y, x + 4, y), "#2b577d")
        draw.line((x + 2, y + 2, x + 5, y + 2), "#234c71")

    coast = [(8, 20), (10, 14), (17, 12), (21, 6), (28, 8), (31, 13),
             (37, 12), (41, 16), (48, 15), (54, 21), (50, 26), (53, 31),
             (45, 34), (43, 41), (35, 43), (28, 50), (21, 46), (19, 40),
             (11, 39), (7, 33), (12, 28), (6, 25)]
    draw.polygon([(x + 1, y + 2) for x, y in coast], "#356b83")
    colors = ("#7d9949", "#d5a555", "#bd6962", "#69a39b", "#8879a8")
    territories = [
        [*coast[:6], (31, 22), (24, 25), (17, 26), coast[-2], coast[-1]],
        [*coast[5:11], (41, 27), (35, 25), (31, 22)],
        [*coast[10:15], (33, 34), (35, 25), (41, 27)],
        [*coast[14:19], (23, 33), (29, 33), (33, 34)],
        [*coast[18:], (17, 26), (24, 25), (31, 22), (35, 25), (33, 34),
         (29, 33), (23, 33)],
    ]
    draw.polygon(coast, colors[-1])
    for points, color in zip(territories, colors):
        draw.polygon(points, color, outline="#273d3c")
    draw.line(coast + [coast[0]], "#d1c18e")
    draw.polygon([(48, 44), (54, 41), (58, 46), (57, 51), (52, 52), (49, 49)],
                 "#69a39b", outline="#d1c18e")
    draw.polygon([(9, 46), (12, 45), (15, 49), (13, 52), (8, 50)],
                 "#8879a8", outline="#d1c18e")
    for x, y, color in ((21, 17, "#d4ef91"), (40, 22, "#fff0a3"),
                        (43, 32, "#ffd2a8"), (26, 41, "#c3f7e3"), (20, 30, "#efcef5")):
        draw.line((x, y - 5, x, y + 1), "#233737")
        draw.rectangle((x + 1, y - 5, x + 4, y - 3), color)
        draw.point((x + 1, y + 1), "#263535")
    return image


def biolab():
    image = Image.new("RGB", (CANVAS_SIZE, CANVAS_SIZE), "#102939")
    draw = ImageDraw.Draw(image)
    rng = Random(51)
    for _ in range(105):
        x, y = rng.randrange(64), rng.randrange(64)
        draw.point((x, y), rng.choice(("#214759", "#32626a", "#6eaa79", "#efc671")))

    cells = [((7, 10, 24, 24), "#43ae9b", "#8fe2b0", "#226568"),
             ((42, 11, 55, 23), "#9a71bf", "#d5a4ef", "#563f88"),
             ((8, 40, 20, 53), "#db896f", "#ffbd8b", "#94466d"),
             ((45, 42, 55, 54), "#4facad", "#97e3d1", "#2e637e")]
    for bounds, body, rim, nucleus in cells:
        x, y, right, bottom = bounds
        draw.ellipse((x - 2, y - 2, right + 2, bottom + 2), "#1c3a50")
        draw.ellipse(bounds, body, outline=rim, width=2)
        draw.ellipse((x + 4, y + 4, x + 8, y + 8), nucleus)
        draw.point((x + 5, y + 5), rim)
        draw.line((right - 4, bottom - 4, right - 2, bottom - 4), rim)

    draw.ellipse((19, 23, 38, 43), "#225364")
    draw.ellipse((32, 27, 50, 43), "#225364")
    draw.polygon([(22, 30), (25, 26), (31, 25), (36, 28), (38, 30), (42, 28),
                  (46, 29), (48, 33), (47, 38), (43, 41), (39, 41), (35, 38),
                  (30, 41), (25, 40), (22, 36)], "#508fc5", outline="#b5eff3")
    draw.line([(36, 31), (35, 34), (36, 37)], "#376584")
    draw.ellipse((27, 31, 32, 36), "#553e88")
    draw.ellipse((40, 32, 44, 36), "#553e88")
    draw.point([(28, 32), (41, 33), (26, 37), (44, 37)], "#b5eff3")
    return image


def main():
    OUTPUT.mkdir(parents=True, exist_ok=True)
    for name, draw_cover in (("rock-collector", rock_collector),
                             ("world-conquest", world_conquest), ("biolab", biolab)):
        source = draw_cover()
        path = OUTPUT / f"{name}.png"
        source.resize((EXPORT_SIZE, EXPORT_SIZE), Image.Resampling.NEAREST).save(path)
        with Image.open(path) as exported:
            assert exported.size == (EXPORT_SIZE, EXPORT_SIZE)
            assert exported.tobytes() == exported.resize(
                (CANVAS_SIZE, CANVAS_SIZE), Image.Resampling.NEAREST
            ).resize((EXPORT_SIZE, EXPORT_SIZE), Image.Resampling.NEAREST).tobytes()
            print(f"{path.name}: {exported.width} x {exported.height} (nearest neighbor)")


if __name__ == "__main__":
    main()
