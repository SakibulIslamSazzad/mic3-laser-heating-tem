import os
import json
import numpy as np
from scipy import ndimage
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

# --- settings ---
R = "results/"
FIG = "fig/"
NM_PER_PX = 5.0 / 168.0
# per movie: frame file, region box (x0, y0, size), spacing band searched (nm)
REGIONS = {"S1": {"label": "S1 graphene, 9.2 mW (frame 78)", "box": (425, 170, 140),
                  "band": (0.45, 1.0)},
           "S2": {"label": "S2 MoSe2, 9.2 mW (frame 78)", "box": (270, 270, 140),
                  "band": (0.25, 1.0)}}
PROFILE_LEN_NM = 4.0

summary = {}
for mid, cfg in REGIONS.items():
    p = R + "frame78_%s.npy" % mid
    if not os.path.exists(p):
        print("missing frame for", mid)
        continue
    g = np.load(p, allow_pickle=True)
    if g.ndim == 0:
        print("no frame stored for", mid)
        continue
    x0, y0, s = cfg["box"]
    crop = g[y0:y0 + s, x0:x0 + s].astype(np.float64)
    c = (crop - crop.mean()) / crop.std()
    win = np.outer(np.hanning(s), np.hanning(s))
    F = np.fft.fftshift(np.abs(np.fft.fft2(c * win)) ** 2)
    f1 = np.fft.fftshift(np.fft.fftfreq(s)) / NM_PER_PX
    FX, FY = np.meshgrid(f1, f1)
    FR = np.hypot(FX, FY)
    band = (FR >= 1 / cfg["band"][1]) & (FR <= 1 / cfg["band"][0])
    Fm = np.where(band, ndimage.gaussian_filter(F, 1.0), 0)
    iy, ix = np.unravel_index(np.argmax(Fm), Fm.shape)
    # sub-pixel centroid of the peak
    sl = (slice(iy - 2, iy + 3), slice(ix - 2, ix + 3))
    wts = F[sl]
    fxp = float(np.sum(FX[sl] * wts) / wts.sum())
    fyp = float(np.sum(FY[sl] * wts) / wts.sum())
    d_fft = 1.0 / np.hypot(fxp, fyp)
    # line profile along the fringe normal (direction of the FFT peak)
    ux, uy = fxp / np.hypot(fxp, fyp), fyp / np.hypot(fxp, fyp)
    n_px = int(PROFILE_LEN_NM / NM_PER_PX)
    tt = np.arange(n_px) - n_px / 2
    cx, cy = s / 2, s / 2
    xs = cx + tt * ux
    ys = cy + tt * uy
    prof = ndimage.map_coordinates(ndimage.gaussian_filter(crop, 1.5), [ys, xs], order=1)
    # band average across 9 parallel lines to cut noise
    acc = np.zeros_like(prof)
    for o in range(-4, 5):
        acc += ndimage.map_coordinates(ndimage.gaussian_filter(crop, 1.5),
                                       [ys + o * ux, xs - o * uy], order=1)
    prof = acc / 9.0
    pos_nm = tt * NM_PER_PX
    # minima (dark fringes) of the profile
    mins = [i for i in range(2, len(prof) - 2)
            if prof[i] == prof[i - 2:i + 3].min() and prof[i] < np.median(prof)]
    mins_nm = [float(pos_nm[i]) for i in mins]
    gaps = list(np.diff(mins_nm))
    summary[mid] = {"d_fft_nm": float(d_fft), "fringe_minima_nm": mins_nm,
                    "spacings_nm": [float(x) for x in gaps],
                    "mean_spacing_nm": float(np.mean(gaps)) if gaps else None}
    print(mid, "FFT spacing %.3f nm; profile spacings %s" % (d_fft, np.round(gaps, 2)))

    # --- figure ---
    fig, axs = plt.subplots(1, 4, figsize=(20, 5))
    axs[0].imshow(g, cmap="gray")
    axs[0].add_patch(Rectangle((x0, y0), s, s, fill=False, ec="yellow", lw=2))
    axs[0].set_title(cfg["label"])
    axs[0].axis("off")
    axs[1].imshow(crop, cmap="gray", extent=[0, s * NM_PER_PX, s * NM_PER_PX, 0])
    axs[1].plot((xs) * NM_PER_PX, (ys) * NM_PER_PX, "y-", lw=1.5)
    for i in mins:
        axs[1].plot(xs[i] * NM_PER_PX, ys[i] * NM_PER_PX, "r.", ms=8)
    axs[1].set_title("region (%.1f nm), profile line + dark fringes" % (s * NM_PER_PX))
    axs[1].set_xlabel("nm")
    lim = 1 / 0.2
    axs[2].imshow(np.log(F + 1e-3), cmap="magma", extent=[f1[0], f1[-1], f1[-1], f1[0]])
    axs[2].plot([fxp, -fxp], [fyp, -fyp], "co", mfc="none", ms=14, mew=2)
    axs[2].set_xlim(-lim, lim)
    axs[2].set_ylim(lim, -lim)
    axs[2].set_title("local FFT: spot at d = %.2f nm" % d_fft)
    axs[2].set_xlabel("1/nm")
    axs[3].plot(pos_nm, prof, "k-")
    for i in mins:
        axs[3].axvline(pos_nm[i], color="r", lw=0.8, ls=":")
    axs[3].set_xlabel("position along fringe normal (nm)")
    axs[3].set_ylabel("intensity (a.u.)")
    axs[3].set_title("spacings: " + ", ".join("%.2f" % x for x in gaps) + " nm")
    fig.tight_layout()
    fig.savefig(FIG + "f04_region_%s.png" % mid, dpi=85)
    print("saved f04", mid)
json.dump(summary, open(R + "regions.json", "w"), indent=1)
