#!/usr/bin/env python3
"""Render the synthetic studio clip used by the editing bench."""
from math import pi, sin
from pathlib import Path
import subprocess

from PIL import Image, ImageChops, ImageDraw, ImageFilter

WIDTH, HEIGHT, FPS = 960, 540, 30
OUTPUT = Path(__file__).resolve().parents[1] / "exemplos" / "luminaria.mp4"

def frame(t):
    image = Image.new("RGB", (WIDTH, HEIGHT))
    draw = ImageDraw.Draw(image)
    for y in range(HEIGHT):
        wall = y < 356
        intensity = int((13 if wall else 32) + y / 38)
        draw.line((0, y, WIDTH, y), fill=(intensity, intensity + 5, intensity + 16))
    if t < 2:
        return image

    angle = (min(t, 7) - 2) * pi
    scale = 1 + 0.24 * min(max((t - 9) / 3, 0), 1)
    shift = 31 * sin(angle) if t < 7 else 0
    base = 468 + shift
    head = 579 + 1.8 * shift
    neck = (base - 23 * scale, 286 - 35 * (scale - 1))
    shade_y = int(221 - 100 * (scale - 1))
    swivel = (head - 36 * scale, shade_y - 1)
    shade = (head - 36 * scale, shade_y - 24 * scale, head + 46 * scale, shade_y + 20 * scale)
    lit = max(0, min(1, (t - 7) * 7))

    if lit:
        glow = Image.new("RGB", image.size)
        light = ImageDraw.Draw(glow)
        light.polygon([(head - 17, shade_y), (head + 24, shade_y), (head + 158, 424), (head - 108, 424)], fill=(33, 20, 7))
        light.ellipse((head - 140, 373, head + 170, 448), fill=(59, 31, 5))
        softened = glow.filter(ImageFilter.GaussianBlur(28))
        image = ImageChops.add(image, Image.blend(Image.new("RGB", image.size), softened, lit))
        draw = ImageDraw.Draw(image)

    draw.ellipse((base - 82, 395, base + 87, 420), fill=(15, 17, 25))
    draw.ellipse((base - 61, 381, base + 61, 411), fill=(14, 33, 93), outline=(65, 103, 194), width=2)
    for start, end in [((base, 392), neck), (neck, swivel)]:
        draw.line((start, end), fill=(7, 25, 72), width=int(19 * scale))
        draw.line(((start[0] - 3, start[1]), (end[0] - 3, end[1])), fill=(81, 123, 204), width=3)
        x, y = end
        draw.ellipse((x - 10, y - 10, x + 10, y + 10), fill=(162, 107, 48), outline=(255, 211, 122), width=2)
    draw.ellipse(shade, fill=(28, 77, 175), outline=(97, 158, 253), width=2)
    draw.ellipse((head - 28 * scale, shade_y + 6, head + 40 * scale, shade_y + 22 * scale),
                 fill=(int(18 + 225 * lit), int(30 + 167 * lit), int(58 + 55 * lit)))
    draw.arc(shade, 210, 310, fill=(174, 200, 248), width=3)
    return image

def main():
    command = [
        "ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "rawvideo",
        "-pix_fmt", "rgb24", "-s", f"{WIDTH}x{HEIGHT}", "-r", str(FPS), "-i", "-",
        "-c:v", "libx264", "-preset", "fast", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(OUTPUT),
    ]
    with subprocess.Popen(command, stdin=subprocess.PIPE) as encoder:
        for index in range(12 * FPS):
            encoder.stdin.write(frame(index / FPS).tobytes())
        encoder.stdin.close()
        if encoder.wait():
            raise SystemExit("Falha ao gerar luminaria.mp4")
    subprocess.run([
        "ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", str(OUTPUT),
        "-c:v", "libvpx-vp9", "-crf", "31", "-b:v", "0", "-threads", "2", str(OUTPUT.with_suffix(".webm")),
    ], check=True)

if __name__ == "__main__":
    main()
