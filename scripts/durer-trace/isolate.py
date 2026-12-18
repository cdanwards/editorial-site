"""Isolate the roundel and top-left corner ornament from one Dürer knot
print, and write each as a 1-bit PBM ready for potrace."""
import json, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageOps

Image.MAX_IMAGE_PIXELS = None
src, name, outdir = sys.argv[1], sys.argv[2], sys.argv[3]

full = ImageOps.grayscale(Image.open(src))
W, H = full.size
s = 800 / max(W, H)
sm = full.resize((round(W * s), round(H * s)), Image.LANCZOS)
h, w = sm.size[1], sm.size[0]

# Disc: blur the line work into solid dark, then erode until thin stems and
# corner leaves are gone. What survives near the centre is the disc.
dark = sm.filter(ImageFilter.GaussianBlur(3)).point(lambda v: 255 if v < 140 else 0)
er = dark.filter(ImageFilter.MinFilter(41))
a = np.array(er)
ys, xs = np.nonzero(a)
assert len(xs), "no disc found"
i = np.argmin((ys - h / 2) ** 2 + (xs - w / 2) ** 2)
ImageDraw.floodfill(er, (int(xs[i]), int(ys[i])), 128)
ys, xs = np.nonzero(np.array(er) == 128)
cx, cy = (xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2
r = ((xs.max() - xs.min()) + (ys.max() - ys.min())) / 4 + 20  # undo erosion
assert 0.3 * w < 2 * r < 1.0 * w, f"disc size looks wrong: r={r:.0f} w={w}"

def save_pbm(img, mask, path, max_side=None):
    """Threshold img, keep only pixels inside mask, save as 1-bit PBM."""
    g = np.array(img.filter(ImageFilter.GaussianBlur(0.6)))
    ink = (g < 128) & mask
    out = Image.fromarray(np.where(ink, 0, 255).astype(np.uint8))
    if max_side and max(out.size) > max_side:
        k = max_side / max(out.size)
        out = out.resize((round(out.size[0] * k), round(out.size[1] * k)), Image.LANCZOS)
    out.point(lambda v: 0 if v < 128 else 255).convert("1").save(path)
    return out.size

# Roundel: square crop around the disc, everything outside the circle cleared.
CX, CY, R = cx / s, cy / s, r / s * 1.004
x0, y0 = int(max(CX - R - 4, 0)), int(max(CY - R - 4, 0))
x1, y1 = int(min(CX + R + 4, W)), int(min(CY + R + 4, H))
crop = full.crop((x0, y0, x1, y1))
yy, xx = np.mgrid[y0:y1, x0:x1]
inside = (xx - CX) ** 2 + (yy - CY) ** 2 <= R ** 2
roundel_size = save_pbm(crop, inside, f"{outdir}/{name}-roundel.pbm", max_side=1800)

# Frame lines: remove long straight ink runs (an opening with a 1xL line).
# Only the printed frame runs straight for this long; vines and leaves don't.
ink_sm = np.array(sm) < 128
def long_runs(m, L):
    """Pixels of m that sit inside a horizontal run of at least L pixels."""
    cs = np.concatenate([np.zeros((m.shape[0], 1), int), np.cumsum(m, axis=1)], axis=1)
    full = (cs[:, L:] - cs[:, :-L]) == L          # window starting at x is all ink
    hit = np.zeros(m.shape, bool)
    for d in range(L):                            # dilate the starts back over the window
        hit[:, d:d + full.shape[1]] |= full
    return hit
# A frame line runs the full length of the print, so once any part of a row
# or column near the edge qualifies, clear that whole row or column. That
# also catches the faint, broken stretches. Runs are measured outside the
# disc, whose solid black would otherwise count.
yy, xx = np.mgrid[0:h, 0:w]
m = ink_sm & ((xx - cx) ** 2 + (yy - cy) ** 2 > (r + 8) ** 2)
rows = np.nonzero(long_runs(m, int(w * 0.15)).any(axis=1))[0]
cols = np.nonzero(long_runs(m.T, int(h * 0.15)).T.any(axis=0))[0]
rows = rows[(rows < h * 0.12) | (rows > h * 0.88)]
cols = cols[(cols < w * 0.12) | (cols > w * 0.88)]
frame = np.zeros_like(ink_sm)
for y in rows:
    frame[max(y - 5, 0):y + 6, :] = True
for x in cols:
    frame[:, max(x - 5, 0):x + 6] = True

# Corner ornament (top left): ink in the corner quadrant, minus the disc and
# the frame, then the connected piece around the darkest spot (the leaf).
yy, xx = np.mgrid[0:h, 0:w]
region = (xx < cx) & (yy < cy) & ~frame \
    & ((xx - cx) ** 2 + (yy - cy) ** 2 > (r + 6) ** 2)
heavy = np.array(sm.filter(ImageFilter.GaussianBlur(8))).astype(float)
heavy[~region] = 255
sy, sx = np.unravel_index(np.argmin(heavy), heavy.shape)
conn = Image.fromarray(np.where(ink_sm & region, 255, 0).astype(np.uint8)).filter(ImageFilter.MaxFilter(5))
ImageDraw.floodfill(conn, (int(sx), int(sy)), 128)
comp = np.array(conn) == 128
ys, xs = np.nonzero(comp)
bx0, by0, bx1, by1 = xs.min() - 3, ys.min() - 3, xs.max() + 4, ys.max() + 4
X0, Y0, X1, Y1 = int(bx0 / s), int(by0 / s), int(bx1 / s), int(by1 / s)
compf = Image.fromarray((comp * 255).astype(np.uint8)).crop((bx0, by0, bx1, by1)) \
    .filter(ImageFilter.MaxFilter(3)).resize((X1 - X0, Y1 - Y0), Image.NEAREST)
corner_size = save_pbm(full.crop((X0, Y0, X1, Y1)), np.array(compf) > 0, f"{outdir}/{name}-corner.pbm")

print(json.dumps({"name": name, "disc_r_px": round(R), "roundel": roundel_size, "corner": corner_size,
                  "corner_box": [X0, Y0, X1, Y1]}))
