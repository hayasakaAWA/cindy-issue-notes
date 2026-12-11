from PIL import Image, ImageDraw, ImageFont

ROWS = [
    ("_test-1600.png", "window 1598  |  sidebar 446 (27.9%)  |  chat 1152"),
    ("_m-2160.png",    "window 1439  |  sidebar 446 (31.0%)  |  chat  993"),
    ("_m-1920.png",    "window 1279  |  sidebar 446 (34.9%)  |  chat  833"),
    ("_m-1536.png",    "window 1023  |  sidebar 446 (43.6%)  |  chat  577"),
    ("_m-1200.png",    "window  814  |  sidebar 446 (54.8%)  |  chat  368  <- min width"),
]

BAND_TOP, BAND_H = 1380, 130
EDGE_X = 680
PIX_BLOCK = 16


def mosaic(band: Image.Image) -> Image.Image:
    small = band.resize(
        (max(1, band.width // PIX_BLOCK), max(1, band.height // PIX_BLOCK)),
        Image.BILINEAR,
    )
    return small.resize(band.size, Image.NEAREST)


def font(size: int):
    try:
        return ImageFont.load_default(size=size)
    except TypeError:
        return ImageFont.load_default()


F = font(22)
HEAD = font(26)

images = [(Image.open(f"assets/{name}").convert("RGB"), label) for name, label in ROWS]
width = max(im.width for im, _ in images) + 20
row_h = BAND_H + 34
height = 70 + row_h * len(images) + 10

canvas = Image.new("RGB", (width, height), (255, 255, 255))
draw = ImageDraw.Draw(canvas)
draw.text((12, 18), "Cindy sidebar vs window width (150% DPI, logical px)", fill=(20, 20, 20), font=HEAD)

for i, (im, label) in enumerate(images):
    y = 70 + i * row_h
    band = im.crop((0, BAND_TOP, im.width, BAND_TOP + BAND_H))
    band = mosaic(band)
    canvas.paste(band, (10, y))
    # mark the measured boundary
    draw.rectangle([10 + EDGE_X - 2, y, 10 + EDGE_X + 2, y + BAND_H], fill=(220, 30, 30))
    # label chip
    tw = draw.textlength(label, font=F)
    draw.rectangle([22, y + 10, 22 + tw + 16, y + 10 + 30], fill=(255, 255, 255))
    draw.text((30, y + 14), label, fill=(30, 30, 30), font=F)
    # row separator
    draw.line([(0, y + BAND_H + 16), (width, y + BAND_H + 16)], fill=(230, 230, 230), width=1)

canvas.save("assets/14009-measurement.png")
print("saved assets/14009-measurement.png", canvas.size)

# 另存一张整窗马赛克，作为“现场”示意
full = images[0][0]
full_b = mosaic(full)
full_b.save("assets/14009-window-blurred.png")
print("saved assets/14009-window-blurred.png", full_b.size)
