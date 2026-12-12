import warnings

import numpy as np
from PIL import Image, ImageFilter

warnings.filterwarnings("ignore", category=RuntimeWarning)

CW, CH = 1200, 1500
FILL = 0.84


def poly_terms(x, y, deg=3):
    t = []
    for i in range(deg + 1):
        for j in range(deg + 1 - i):
            t.append((x ** i) * (y ** j))
    return np.stack(t, -1)


def fit_bg(a, s=8):
    H, W = a.shape[:2]
    h8, w8 = H // s, W // s
    small = a[:h8 * s, :w8 * s].reshape(h8, s, w8, s, 3).mean((1, 3))
    L = small.mean(2)
    yy, xx = np.mgrid[0:h8, 0:w8]
    x = (xx / max(1, w8 - 1)) * 2 - 1
    y = (yy / max(1, h8 - 1)) * 2 - 1
    A = poly_terms(x.ravel(), y.ravel())
    Lr = L.ravel()
    inl = Lr >= np.percentile(Lr, 55)
    band = np.zeros((h8, w8), bool)
    b = max(2, int(min(h8, w8) * 0.04))
    band[:b] = band[-b:] = True
    band[:, :b] = band[:, -b:] = True
    inl |= band.ravel() & (Lr >= np.percentile(Lr, 30))
    for _ in range(10):
        coef, *_ = np.linalg.lstsq(A[inl], Lr[inl], rcond=None)
        r = Lr - A @ coef
        new = (r > -3.0) & (r < 14)
        if new.sum() < 300 or (new == inl).all():
            break
        inl = new
    Bs = np.zeros((h8, w8, 3), np.float32)
    for c in range(3):
        v = small[..., c].ravel()
        coef, *_ = np.linalg.lstsq(A[inl], v[inl], rcond=None)
        Bs[..., c] = (A @ coef).reshape(h8, w8)
    Bs = np.clip(Bs, 170, 255)
    return np.stack([np.asarray(Image.fromarray(Bs[..., c], mode="F").resize((W, H), Image.BICUBIC)) for c in range(3)], -1)


def normalize(a_u8, gain=1.02):
    a = a_u8.astype(np.float32)
    return np.clip(a / fit_bg(a) * 255.0 * gain, 0, 255)


def stats(N):
    mn = N.min(2)
    mx = N.max(2)
    return mn, mx - mn, N.mean(2)


def block(m, s, how="mean"):
    H, W = m.shape
    h, w = H // s, W // s
    r = m[:h * s, :w * s].reshape(h, s, w, s)
    if how == "mean":
        return r.mean((1, 3))
    if how == "max":
        return r.max((1, 3))
    return r.min((1, 3))


def components(binm):
    h, w = binm.shape
    cur = 0
    sizes = {}
    bm = binm.tolist()
    labl = [[0] * w for _ in range(h)]
    for y in range(h):
        row = bm[y]
        for x in range(w):
            if row[x] and labl[y][x] == 0:
                cur += 1
                labl[y][x] = cur
                st = [(y, x)]
                n = 0
                while st:
                    py, px = st.pop()
                    n += 1
                    for qy in (py - 1, py, py + 1):
                        if qy < 0 or qy >= h:
                            continue
                        rq = bm[qy]
                        lq = labl[qy]
                        for qx in (px - 1, px, px + 1):
                            if 0 <= qx < w and rq[qx] and lq[qx] == 0:
                                lq[qx] = cur
                                st.append((qy, qx))
                sizes[cur] = n
    return np.array(labl, np.int32), sizes


def upsample(m_small, shape, s):
    H, W = shape
    up = np.repeat(np.repeat(m_small, s, 0), s, 1)
    out = np.zeros((H, W), m_small.dtype)
    h = min(H, up.shape[0])
    w = min(W, up.shape[1])
    out[:h, :w] = up[:h, :w]
    return out


def _dil(g):
    p = np.pad(g, 1)
    o = np.zeros_like(g)
    for dy in (0, 1, 2):
        for dx in (0, 1, 2):
            o |= p[dy:dy + g.shape[0], dx:dx + g.shape[1]]
    return o


def garment_bbox(N):
    mn, ch, _ = stats(N)
    fg = (mn < 225) | (ch > 18)
    s = 8
    keep = block(fg.astype(np.float32), s) > 0.25
    lab, sizes = components(keep)
    if not sizes:
        return None
    big = max(sizes.values())
    g = np.isin(lab, [c for c, n in sizes.items() if n >= 0.03 * big])
    ys, xs = np.where(g)
    x0, y0, x1, y1 = xs.min() * s, ys.min() * s, (xs.max() + 1) * s, (ys.max() + 1) * s
    H, W = fg.shape
    e = 12
    cx0 = max(0, x0 - e)
    cy0 = max(0, y0 - e)
    cx1 = min(W, x1 + e)
    cy1 = min(H, y1 + e)
    sub = fg[cy0:cy1, cx0:cx1] & upsample(_dil(g), fg.shape, s)[cy0:cy1, cx0:cx1]
    rows = np.where(sub.sum(1) >= 4)[0]
    cols = np.where(sub.sum(0) >= 4)[0]
    if len(rows) and len(cols):
        x0, x1 = cx0 + cols[0], cx0 + cols[-1] + 1
        y0, y1 = cy0 + rows[0], cy0 + rows[-1] + 1
    return [int(x0), int(y0), int(x1), int(y1)]


def seam_x(a, expect):
    d = np.abs(a[:, 1:, :].astype(np.int16) - a[:, :-1, :].astype(np.int16)).sum(2)
    lo, hi = expect - 40, expect + 40
    frac = (d[:, lo:hi] > 30).mean(0)
    if frac.max() > 0.35:
        xs = np.where(frac > 0.35)[0]
        return lo + int(xs[0]) + 1, lo + int(xs[-1]) + 1
    return expect, expect


def panels(a, layout):
    W = a.shape[1]
    if layout == "single":
        return {"front": (0, W)}, None
    if layout == "two":
        s0, s1 = seam_x(a, 1920)
        return {"front": (0, s0 - 6)}, s1
    s0, s1 = seam_x(a, 2560)
    return {"front": (0, 1280), "back": (1280, s0 - 6)}, s1


def card_from(N, bbox, fill=FILL):
    H, W = N.shape[:2]
    x0, y0, x1, y1 = bbox
    K = np.zeros((H, W), np.uint8)
    K[y0:y1, x0:x1] = 255
    near = np.asarray(Image.fromarray(K).filter(ImageFilter.GaussianBlur(55))).astype(np.float32) / 255.0
    N = 255.0 - (255.0 - N) * np.clip(near * 12.0, 0, 1)[..., None]
    cw = max((x1 - x0) / fill, ((y1 - y0) / fill) * CW / CH)
    ch = cw * CH / CW
    ox = int(round((x0 + x1) / 2 - cw / 2))
    oy = int(round((y0 + y1) / 2 - ch / 2))
    cwi, chi = int(round(cw)), int(round(ch))
    canvas = np.full((chi, cwi, 3), 255, np.float32)
    sx0 = max(0, ox)
    sy0 = max(0, oy)
    sx1 = min(W, ox + cwi)
    sy1 = min(H, oy + chi)
    canvas[sy0 - oy:sy1 - oy, sx0 - ox:sx1 - ox] = N[sy0:sy1, sx0:sx1]
    return Image.fromarray(canvas.astype(np.uint8)).resize((CW, CH), Image.LANCZOS)


def morph(m, k, grow):
    im = Image.fromarray(m.astype(np.uint8) * 255)
    return np.asarray(im.filter(ImageFilter.MaxFilter(k) if grow else ImageFilter.MinFilter(k))) > 127


def spread(rgb, known, iters):
    rgb = rgb.copy()
    known = known.copy()
    for _ in range(iters):
        if known.all():
            break
        kf = known.astype(np.float32)
        src = rgb * kf[..., None]
        acc = np.zeros_like(rgb)
        cnt = np.zeros(known.shape, np.float32)
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                if dy or dx:
                    acc += np.roll(src, (dy, dx), (0, 1))
                    cnt += np.roll(kf, (dy, dx), (0, 1))
        new = (~known) & (cnt > 0)
        rgb[new] = acc[new] / cnt[new][:, None]
        known |= new
    return rgb, known


def lv(a, lo, hi):
    return np.clip((a - lo) / (hi - lo), 0, 1)


def refine(C, a0, soft):
    core = a0 > 0.5
    s = 4
    lab, sizes = components(block(core.astype(np.float32), s, "max") > 0)
    if not sizes:
        return None
    big = max(sizes.values())
    keep_ids = [i for i, n in sizes.items() if n >= 0.002 * big]
    kept = core & upsample(np.isin(lab, keep_ids), core.shape, s)
    dropped = int((core & ~kept).sum())
    near = morph(kept, 7, True)
    ghost = int(((a0 > 0.06) & ~near).sum())
    a0 = a0 * near
    solid = a0 > 0.97
    known = solid if soft else morph(solid, 3, False)
    P, reached = spread(C, known, 12)
    if soft:
        a = lv(a0, 0.31, 0.69)
    else:
        w = np.clip((((P - 255.0) ** 2).sum(2) - 2500.0) / 6500.0, 0, 1)
        a = w * lv(a0, 0.10, 0.90) + (1 - w) * lv(a0, 0.28, 0.72)
    a = np.where(reached, a, 0)
    rgb = np.where(known[..., None], C, P)
    out = np.dstack([np.clip(rgb, 0, 255), a * 255.0]).astype(np.uint8)
    return out, {"kept": kept, "dropped_px": dropped, "ghost_px": ghost}


def resize_rgba(rgba_u8, size):
    a = rgba_u8.astype(np.float32)
    al = a[..., 3:4] / 255.0
    pm = np.dstack([a[..., :3] * al, a[..., 3:4]])
    chans = [Image.fromarray(pm[..., i], mode="F").resize(size, Image.LANCZOS) for i in range(4)]
    r = np.stack([np.asarray(c) for c in chans], -1)
    A = np.clip(r[..., 3:4], 0, 255)
    rgb = np.where(A > 0.5, r[..., :3] / np.maximum(A / 255.0, 1e-3), 0)
    return np.dstack([np.clip(rgb, 0, 255), A]).astype(np.uint8)


def alpha_bbox(rgba, thr=6):
    a = rgba[..., 3] > thr
    ys = np.where(a.any(1))[0]
    xs = np.where(a.any(0))[0]
    if len(ys) == 0:
        return None
    return [int(xs[0]), int(ys[0]), int(xs[-1]) + 1, int(ys[-1]) + 1]


def bleed(rgba_u8, iters=16):
    known = rgba_u8[..., 3] >= 24
    if not known.any():
        return rgba_u8
    rgb, reached = spread(rgba_u8[..., :3].astype(np.float32), known, iters)
    rgb[~reached] = rgb[known].mean(0)
    return np.dstack([np.clip(rgb, 0, 255).astype(np.uint8), rgba_u8[..., 3]])


def save_cut(rgba_u8, path, long_side, q):
    h, w = rgba_u8.shape[:2]
    sc = min(1.0, long_side / max(w, h))
    size = (max(1, int(round(w * sc))), max(1, int(round(h * sc))))
    out = rgba_u8 if sc == 1.0 else resize_rgba(rgba_u8, size)
    Image.fromarray(bleed(out)).save(path, "WEBP", quality=q, method=6, alpha_quality=100, exact=True)
    return [size[0], size[1]]
