"""Crop and gently grade photos: colour and light only, nothing is redrawn."""
import cv2, numpy as np

P = "public/photos/"
# source, output, crop (x0, y0, x1, y1 as fractions), output width, gamma, saturation, contrast, warmth
JOBS = [
    ("01/1-zakhid.jpg", "01/a-bg.jpg", (0, 0, 1, 1), 1080, 1.0, 1.15, 1.06, 0.0),
    ("01/3-korop.jpg", "01/b-hero.jpg", (0.09, 0.02, 0.91, 0.56), 1000, 0.92, 1.04, 1.06, -0.01),
    ("01/4-sitka.jpg", "01/c-net.jpg", (0.28, 0.14, 1, 0.56), 800, 1.0, 1.15, 1.08, 0.02),
    ("01/2-vohon.jpg", "01/d-fire.jpg", (0.22, 0.29, 0.96, 0.73), 800, 0.85, 1.05, 1.04, 0.0),
]
for src, dst, (x0, y0, x1, y1), w, gamma, sat, con, warm in JOBS:
    im = cv2.imread(P + src)
    H, W = im.shape[:2]
    im = im[int(y0 * H):int(y1 * H), int(x0 * W):int(x1 * W)]
    im = cv2.resize(im, (w, round(w * im.shape[0] / im.shape[1])), interpolation=cv2.INTER_LANCZOS4)
    x = (im.astype(np.float32) / 255) ** gamma
    hsv = cv2.cvtColor(x, cv2.COLOR_BGR2HSV)
    hsv[..., 1] = np.clip(hsv[..., 1] * sat, 0, 1)
    x = cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)
    x = (x - 0.5) * con + 0.5
    x *= np.array([1 - warm, 1, 1 + warm], np.float32)
    x += 0.3 * (x - cv2.GaussianBlur(x, (0, 0), 1.6))
    cv2.imwrite(P + dst, (np.clip(x, 0, 1) * 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 93])
