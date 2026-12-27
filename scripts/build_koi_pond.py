#!/usr/bin/env python3
"""Put the day's GitKoi fish into the painted pond: koi/koi.gif -> koi/pond.webp.

The water goes under the fish and the plants go over it, so the koi swims
beneath the lily pads. Both layers are PNG exports of the SVGs beside them.
"""
import math
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageSequence

SIZE = (1536, 512)
EXPORT_SIZE = (1152, 384)  # keeps the nightly file near 2 MB, light enough for phones
FRAME = "#8da697"
SHADOW_OFFSET = (14, 26)
# Rings spread from these points: x, y, largest radius, start within the loop.
RIPPLES = [(300, 390, 46, 0.0), (1010, 120, 38, 0.35), (560, 130, 30, 0.7), (1180, 330, 34, 0.55)]


def fish_shadow(fish):
    """A soft shadow on the pond floor; blurred at quarter size to stay quick."""
    small = fish.getchannel("A").resize((SIZE[0] // 4, SIZE[1] // 4), Image.Resampling.BILINEAR)
    alpha = small.filter(ImageFilter.GaussianBlur(2)).resize(SIZE, Image.Resampling.BILINEAR)
    alpha = ImageChops.offset(alpha, *SHADOW_OFFSET).point(lambda value: value * 38 // 100)
    shadow = Image.new("RGBA", SIZE, "#021a2c")
    shadow.putalpha(alpha)
    return shadow


def draw_ripples(canvas, progress):
    for x, y, radius, start in RIPPLES:
        age = (progress * 2 + start) % 1  # two rings per loop, so the loop has no seam
        reach = 6 + radius * age
        box = [math.floor(x - reach) - 2, math.floor(y - reach / 2) - 2,
               math.ceil(x + reach) + 3, math.ceil(y + reach / 2) + 3]
        ring = Image.new("RGBA", (box[2] - box[0], box[3] - box[1]))
        ImageDraw.Draw(ring).ellipse([2, 2, ring.width - 3, ring.height - 3],
                                     outline=(214, 250, 242, int(120 * (1 - age))), width=2)
        canvas.alpha_composite(ring, (box[0], box[1]))


def main():
    water = Image.open("assets/pond-water.png").convert("RGBA")
    plants = Image.open("assets/pond-plants.png").convert("RGBA")
    ImageDraw.Draw(plants).rounded_rectangle(
        [1, 1, SIZE[0] - 2, SIZE[1] - 2], radius=34, outline=FRAME, width=5)
    corners = Image.new("L", SIZE)
    ImageDraw.Draw(corners).rounded_rectangle([0, 0, SIZE[0] - 1, SIZE[1] - 1], radius=36, fill=255)

    source = Image.open("koi/koi.gif")
    if source.size != SIZE:
        raise SystemExit(f"koi.gif is {source.size}; the pond needs {SIZE} (size 768x256, scale 2)")

    frames, durations = [], []
    for index, frame in enumerate(ImageSequence.Iterator(source)):
        durations.append(frame.info.get("duration", 70))
        fish = frame.convert("RGBA")
        canvas = water.copy()
        draw_ripples(canvas, index / source.n_frames)
        canvas.alpha_composite(fish_shadow(fish))
        canvas.alpha_composite(fish)
        canvas.alpha_composite(plants)
        canvas.putalpha(corners)
        frames.append(canvas.resize(EXPORT_SIZE, Image.Resampling.LANCZOS))

    output = Path("koi/pond.webp")
    frames[0].save(output, save_all=True, append_images=frames[1:], duration=durations,
                   loop=0, quality=40, method=3)
    print(f"{output}: {len(frames)} frames, {output.stat().st_size / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
