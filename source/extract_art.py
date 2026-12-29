"""Cut the illustrations and lettering out of save-the-date.jpg.

Writes transparent WebP drawings to ../site/art. Pieces that belong together
keep the arrangement they have on the card.

    pip install pillow numpy scipy && python3 extract_art.py
"""
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage as ndi

HERE = Path(__file__).parent
OUT = HERE.parent / "site" / "art"
INK = (98, 78, 55)
SCALE = 2  # output pixels per card pixel

rgb = np.asarray(Image.open(HERE / "save-the-date.jpg").convert("RGB")).astype(float)
luma = rgb @ [0.299, 0.587, 0.114]
H, W = luma.shape
paper = np.median(luma[:120])
luma[285:365, 325:747] = paper  # "Save the Date" touches the kelp; drop it
ink = np.dot(INK, [0.299, 0.587, 0.114])
alpha = np.clip(((paper - luma) / (paper - ink) - 0.07) / 0.93, 0, 1)

# Every pixel belongs to whichever substantial ink shape it is nearest to, so
# faint interior lines travel with the outline around them.
labels, n = ndi.label(ndi.binary_dilation(luma < 205, iterations=2), np.ones((3, 3)))
sizes = np.bincount(labels.ravel())
sizes[0] = 0
big = np.isin(labels, np.flatnonzero(sizes >= 900))
dist, idx = ndi.distance_transform_edt(~big, return_indices=True)
owner = labels[idx[0], idx[1]]


def piece(name, *points):
    """Save the shapes nearest to each (x, y) card coordinate as one drawing."""
    ids = {owner[y, x] for x, y in points}
    mask = np.isin(owner, list(ids)) & (dist < 60)
    a = np.where(mask, alpha, 0)
    ys, xs = np.where(a > 0.25)
    x0, x1, y0, y1 = xs.min() - 4, xs.max() + 5, ys.min() - 4, ys.max() + 5
    im = Image.fromarray((a[y0:y1, x0:x1] * 255).astype("uint8"))
    im = im.resize((im.width * SCALE, im.height * SCALE), Image.LANCZOS)
    v = np.asarray(im) / 255
    v = np.clip((v - 0.04) / 0.90, 0, 1)
    out = np.empty((*v.shape, 4), "uint8")
    out[..., :3] = INK
    out[..., 3] = v * 255
    Image.fromarray(out).save(OUT / f"{name}.webp", quality=82, alpha_quality=85, method=6)
    print(f"{name:12} x={x0} y={y0} w={x1 - x0} h={y1 - y0}")


OUT.mkdir(parents=True, exist_ok=True)
piece("top-left", (199, 205), (246, 260), (136, 300), (150, 430), (110, 330), (72, 410), (72, 600), (205, 720), (60, 700))
piece("top-right", (756, 200), (855, 290), (918, 470), (815, 490), (750, 620), (858, 620))
piece("bottom", (655, 1210), (160, 705), (124, 960), (905, 1105), (846, 1115), (440, 1100))
piece("whelks", (124, 960))
piece("periwinkles", (905, 1105), (846, 1115))
piece("scallops", (815, 490), (858, 620))
piece("mussel", (205, 720))
piece("kelp", (756, 200), (855, 290))
piece("sprig", (918, 470))
