"""Build plain 2x2 collages (1080x1920). Photos are cropped and gently graded, nothing is redrawn."""
import cv2, numpy as np

P = "public/photos/"
W, H = 540, 960
# tiles in reading order: source, crop (centre x, top y, width; fractions), gamma, saturation, contrast, warmth
COLLAGES = {
    "01/collage.jpg": [
        ("01/3-korop.jpg", (0.50, 0.02, 0.90), 0.92, 1.04, 1.06, -0.01),
        ("01/2-vohon.jpg", (0.56, 0.20, 0.76), 0.85, 1.05, 1.04, 0.0),
        ("01/1-zakhid.jpg", (0.50, 0.15, 0.85), 0.95, 1.15, 1.06, 0.0),
        ("01/4-sitka.jpg", (0.62, 0.10, 0.76), 1.0, 1.15, 1.08, 0.02),
    ],
}


def tile(src, crop, gamma, sat, con, warm):
    im = cv2.imread(P + src)
    h, w = im.shape[:2]
    cx, top, cw = crop
    tw = int(cw * w)
    th = int(tw * H / W)
    x0 = min(max(int(cx * w - tw / 2), 0), w - tw)
    y0 = int(top * h)
    assert y0 + th <= h, f"{src}: crop runs past the bottom"
    im = cv2.resize(im[y0:y0 + th, x0:x0 + tw], (W, H), interpolation=cv2.INTER_LANCZOS4)
    x = (im.astype(np.float32) / 255) ** gamma
    hsv = cv2.cvtColor(x, cv2.COLOR_BGR2HSV)
    hsv[..., 1] = np.clip(hsv[..., 1] * sat, 0, 1)
    x = (cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR) - 0.5) * con + 0.5
    x *= np.array([1 - warm, 1, 1 + warm], np.float32)
    x += 0.25 * (x - cv2.GaussianBlur(x, (0, 0), 1.4))
    return (np.clip(x, 0, 1) * 255).astype(np.uint8)


for dst, jobs in COLLAGES.items():
    a, b, c, d = (tile(*j) for j in jobs)
    cv2.imwrite(P + dst, np.vstack([np.hstack([a, b]), np.hstack([c, d])]), [cv2.IMWRITE_JPEG_QUALITY, 94])


def courses():
    """Whole A4 covers on top, the matching page spreads (9:16) below; the caption goes in between."""
    spreads = [cv2.resize(cv2.imread(P + f"03/{n}.webp"), (W, H), interpolation=cv2.INTER_AREA)
               for n in ("4-upgrade-pages", "3-start-pages")]
    bg = spreads[0][5, 5].astype(np.float32)
    out = np.full((2 * H, 2 * W, 3), bg, np.float32)
    CH = 764  # height of an A4 cover 540 wide
    fade = np.clip((CH - np.arange(CH)) / 40, 0, 1)[:, None, None]
    for i, name in enumerate(("1-upgrade", "2-start")):
        im = cv2.imread(P + f"03/{name}.webp")
        im = im[4:-6, :-6]  # grey edge left by the screenshot
        cover = cv2.resize(im, (W, CH), interpolation=cv2.INTER_AREA).astype(np.float32)
        x = i * W
        out[:CH, x:x + W] = cover * fade + bg * (1 - fade)
        out[H:, x:x + W] = spreads[i]
    cv2.imwrite(P + "03/collage.jpg", out.astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 95])


courses()
