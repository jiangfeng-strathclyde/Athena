"""
pub_plot_kit.py — Unified Offline Scientific & Identifiability Plotting Kit
=========================================================================
Pure numpy + matplotlib (zero extra dependencies, 100% offline).
Combines publication-grade typography, Crameri & Okabe-Ito colorblind-safe
palettes, identifiability/sensitivity plots, Cleveland dumbbells, and
embedded vector micro-visuals for Athena's `paper-figure` skill.
"""
from __future__ import annotations

import argparse
from pathlib import Path
import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Polygon, PathPatch
from matplotlib.path import Path as MplPath


# ==============================================================================
# 1. Provisional Journal Column Widths (inches) & Colorblind-Safe Palettes
# ==============================================================================
JOURNAL_WIDTHS_IN = {
    "nature":   {"single": 3.50, "mid": 4.72, "double": 7.20},
    "science":  {"single": 2.17, "mid": 4.72, "double": 6.89},
    "cell":     {"single": 3.35, "mid": 4.49, "double": 7.01},
    "elsevier": {"single": 3.54, "mid": 5.51, "double": 7.48},
    "ieee":     {"single": 3.50, "mid": 5.00, "double": 7.16},
}

PALETTE = {
    "ink":       "#18222F",
    "ink_sub":   "#475569",
    "ink_muted": "#64748B",
    "spine":     "#334155",
    "grid":      "#E6ECF2",
    "bg_card":   "#F8FAFC",
    "bg_warm":   "#FBF9F5",
    "border":    "#CBD5E1",
    # Muted semantic accents (print- & colorblind-safe)
    "navy":      "#1D3557",
    "steel":     "#2B6CB0",
    "sky":       "#5FA8D3",
    "teal":      "#1B8A6B",
    "sage":      "#6BB39B",
    "mint":      "#52B788",
    "amber":     "#D4821C",
    "ochre":     "#E6A94C",
    "coral":     "#C94A38",
    "rose":      "#DF7A6B",
    "crimson":   "#9B2226",
    "plum":      "#6D599E",
    "lavender":  "#A393C9",
    "slate":     "#64748B",
    "silver":    "#CBD5E1",
}

# Okabe-Ito colorblind-safe categorical cycle
OKABE_ITO = [
    "#0072B2", "#D55E00", "#009E73", "#CC79A7",
    "#E69F00", "#56B4E9", "#000000", "#F0E442",
]

# Fabio Crameri perceptually uniform colormaps (pure-matplotlib)
CMAPS = {
    "vik": LinearSegmentedColormap.from_list(
        "crameri_vik",
        ["#001260", "#083D7E", "#3B77A8", "#8AB4CC", "#E4ECEE",
         "#F4F3F1", "#E7CDB7", "#CE9268", "#A75126", "#741A07", "#4F0100"],
        N=256,
    ),
    "batlow": LinearSegmentedColormap.from_list(
        "crameri_batlow",
        ["#011959", "#103F60", "#225B5E", "#467054", "#758046",
         "#A78F45", "#DA9C5E", "#F9B08A", "#FACCFA"],
        N=256,
    ),
    "oslo": LinearSegmentedColormap.from_list(
        "crameri_oslo",
        ["#FFFFFF", "#E3ECF5", "#B5CDE5", "#7EA5CC", "#4D7DB2",
         "#2B598C", "#183B64", "#0C223D", "#030D1A"],
        N=256,
    ),
    "lajolla": LinearSegmentedColormap.from_list(
        "crameri_lajolla",
        ["#FFFCEB", "#FDE0A1", "#F4B661", "#E28342", "#C45435",
         "#9A2E2B", "#691922", "#3B0D18", "#19060A"],
        N=256,
    ),
}


def apply_pub_style(venue: str = "elsevier", base_fs: float | None = None):
    """Apply clean publication typography, vector font embedding, and restrained styling."""
    fs_defaults = {"nature": 7.8, "science": 7.8, "cell": 8.0, "elsevier": 8.8, "ieee": 8.5}
    fs = base_fs if base_fs is not None else fs_defaults.get(venue.lower(), 8.8)
    mpl.rcParams.update({
        "font.family": "sans-serif",
        "font.sans-serif": ["DejaVu Sans", "Arial", "Helvetica"],
        "mathtext.fontset": "stixsans",
        "font.size": fs,
        "axes.titlesize": fs + 1.2,
        "axes.titleweight": "bold",
        "axes.titlecolor": PALETTE["ink"],
        "axes.labelsize": fs + 0.3,
        "axes.labelcolor": PALETTE["ink"],
        "axes.edgecolor": PALETTE["spine"],
        "axes.linewidth": 0.75,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "xtick.labelsize": fs - 0.6,
        "ytick.labelsize": fs - 0.6,
        "xtick.color": PALETTE["spine"],
        "ytick.color": PALETTE["spine"],
        "xtick.direction": "out",
        "ytick.direction": "out",
        "xtick.major.width": 0.7,
        "ytick.major.width": 0.7,
        "xtick.major.size": 3.0,
        "ytick.major.size": 3.0,
        "legend.fontsize": fs - 0.8,
        "legend.frameon": True,
        "legend.facecolor": "white",
        "legend.edgecolor": "#E2E8F0",
        "legend.framealpha": 0.94,
        "grid.color": PALETTE["grid"],
        "grid.linewidth": 0.55,
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
        "savefig.dpi": 300,
        "savefig.facecolor": "white",
        "figure.facecolor": "white",
        "axes.facecolor": "white",
    })


def panel_tag(ax, label: str, x: float = -0.10, y: float = 1.05, fs: float = 10.5):
    """Consistently aligned bold panel label outside top-left axes corner."""
    ax.text(x, y, label, transform=ax.transAxes, fontsize=fs, fontweight="bold",
            color=PALETTE["ink"], va="bottom", ha="left")


def style_panel_header(ax, tag: str, title: str, subtitle: str = "", y_pad: float = 8):
    """Consistent bold panel tag + crisp left-aligned title and optional subtitle."""
    ax.set_title(f"{tag}   {title}", loc="left", pad=y_pad,
                 fontsize=10.0, fontweight="bold", color=PALETTE["ink"])
    if subtitle:
        ax.text(0.0, 1.005, subtitle, transform=ax.transAxes,
                fontsize=7.3, color=PALETTE["ink_muted"], va="bottom", ha="left")


# ==============================================================================
# 2. Identifiability & High-Signal Quantitative Plot Helpers
# ==============================================================================
def plot_identification_bounds(
    ax, x, lo, hi,
    ci_lo=None, ci_hi=None, point=None,
    threshold: float | None = 0.0,
    threshold_label: str = "Decision threshold",
    reversal_x: float | None = None,
    reversal_label: str | None = None,
    color_bound: str = PALETTE["steel"],
    color_ci: str = PALETTE["sky"],
    xlabel: str = "Assumption strength / parameter",
    ylabel: str = "Target estimand",
    title: str = "",
):
    """
    Visually separate structural partial-identification bounds [lo, hi]
    from finite-sample statistical uncertainty [ci_lo, ci_hi], marking
    the decision threshold and exact reversal point.
    """
    x = np.asarray(x, dtype=float)
    lo = np.asarray(lo, dtype=float)
    hi = np.asarray(hi, dtype=float)

    if ci_lo is not None and ci_hi is not None:
        ax.fill_between(x, ci_lo, ci_hi, color=color_ci, alpha=0.18, zorder=1,
                        label="Finite-sample 95% CI (outer)")
        ax.plot(x, ci_lo, color=color_ci, lw=0.9, ls=":", zorder=2)
        ax.plot(x, ci_hi, color=color_ci, lw=0.9, ls=":", zorder=2)

    ax.fill_between(x, lo, hi, color=color_bound, alpha=0.28, zorder=3,
                    label="Identified set [lo, hi] (structural)")
    ax.plot(x, lo, color=color_bound, lw=1.8, zorder=4)
    ax.plot(x, hi, color=color_bound, lw=1.8, zorder=4)

    if point is not None:
        ax.plot(x, point, color=PALETTE["navy"], lw=1.6, ls="--", zorder=5,
                label="Point estimate (baseline assumption)")

    if threshold is not None:
        ax.axhline(threshold, color=PALETTE["coral"], lw=1.1, ls="--", zorder=3)
        ax.text(x[-1], threshold, f" {threshold_label}", color=PALETTE["coral"],
                fontsize=7.0, fontweight="bold", va="bottom", ha="right", zorder=6)

    if reversal_x is not None:
        ax.axvline(reversal_x, color=PALETTE["amber"], lw=1.1, ls="-.", zorder=4)
        ax.scatter([reversal_x], [threshold if threshold is not None else 0.0],
                   s=48, color=PALETTE["amber"], edgecolors="white", lw=0.9, zorder=6)
        lbl = reversal_label or f"Breakdown = {reversal_x:.2f}"
        ylo, yhi = ax.get_ylim()
        ax.text(reversal_x, ylo + 0.88 * (yhi - ylo), f"  {lbl}",
                color=PALETTE["amber"], fontsize=7.1, fontweight="bold",
                ha="left", va="top", zorder=6,
                bbox=dict(boxstyle="round,pad=0.18", fc="#FFFDF7", ec="#EED39B", lw=0.7))

    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    if title:
        ax.set_title(title, loc="left", pad=8)
    ax.grid(True, axis="y", lw=0.55)
    ax.legend(loc="best", fontsize=7.0)
    return ax


def plot_rival_separation(
    ax, conditions, rivals: dict,
    noise_halfwidth: float = 0.0,
    observed=None,
    ylabel: str = "Predicted observable",
    title: str = "",
):
    """
    Compare predicted outcomes across competing explanations under changed
    conditions, shading overlap zones vs. discriminating separation gaps.
    """
    xc = np.arange(len(conditions))
    colors = [PALETTE["steel"], PALETTE["coral"], PALETTE["teal"], PALETTE["plum"], PALETTE["amber"]]
    markers = ["o", "s", "D", "^", "v"]
    all_vals = []

    for i, (name, vals) in enumerate(rivals.items()):
        v = np.asarray(vals, dtype=float)
        all_vals.append(v)
        c = colors[i % len(colors)]
        m = markers[i % len(markers)]
        if noise_halfwidth > 0:
            ax.fill_between(xc, v - noise_halfwidth, v + noise_halfwidth,
                            color=c, alpha=0.13, zorder=1)
        ax.plot(xc, v, color=c, lw=2.0, marker=m, ms=6.0, markeredgecolor="white",
                markeredgewidth=0.8, label=name, zorder=4)

    if len(all_vals) >= 2:
        mat = np.vstack(all_vals)
        spread = mat.max(axis=0) - mat.min(axis=0)
        for j, sp in enumerate(spread):
            if sp <= 2.0 * noise_halfwidth + 1e-9:
                ax.axvspan(j - 0.28, j + 0.28, color="#94A3B8", alpha=0.12, zorder=0)
            else:
                ax.axvspan(j - 0.28, j + 0.28, color=PALETTE["teal"], alpha=0.07, zorder=0)

    if observed is not None:
        obs = np.asarray(observed, dtype=float)
        mask = ~np.isnan(obs)
        ax.scatter(xc[mask], obs[mask], s=72, marker="*", color=PALETTE["ink"],
                   label="Observed", zorder=6)

    ax.set_xticks(xc)
    ax.set_xticklabels(conditions)
    ax.set_ylabel(ylabel)
    if title:
        ax.set_title(title, loc="left", pad=8)
    ax.grid(True, axis="y", lw=0.55)
    ax.legend(loc="best", fontsize=7.0)
    return ax


def plot_sensitivity_curve(
    ax, param_vals, est_vals, lo=None, hi=None,
    zero_line: float = 0.0,
    xlabel: str = "Sensitivity parameter",
    ylabel: str = "Adjusted effect",
    title: str = "",
):
    """Plot sensitivity trajectory with automatic sign-reversal / breakdown annotation."""
    p = np.asarray(param_vals, dtype=float)
    e = np.asarray(est_vals, dtype=float)
    ax.axhline(zero_line, color=PALETTE["coral"], lw=1.0, ls="--", zorder=2)

    if lo is not None and hi is not None:
        lo_a, hi_a = np.asarray(lo, dtype=float), np.asarray(hi, dtype=float)
        ax.fill_between(p, lo_a, hi_a, color=PALETTE["steel"], alpha=0.18, zorder=1, label="95% CI")
        bound_curve = lo_a if e[0] >= zero_line else hi_a
    else:
        bound_curve = e

    ax.plot(p, e, color=PALETTE["navy"], lw=2.1, zorder=4, label="Adjusted estimate")

    diff = bound_curve - zero_line
    crossings = np.where(np.sign(diff[:-1]) * np.sign(diff[1:]) <= 0)[0]
    if len(crossings) > 0:
        idx = int(crossings[0])
        denom = diff[idx] - diff[idx + 1]
        frac = diff[idx] / denom if abs(denom) > 1e-12 else 0.0
        p_rev = p[idx] + frac * (p[idx + 1] - p[idx])
        ax.axvline(p_rev, color=PALETTE["amber"], lw=1.1, ls="-.", zorder=3)
        ax.scatter([p_rev], [zero_line], s=48, color=PALETTE["amber"], edgecolors="white", lw=0.9, zorder=5)
        ax.annotate(
            f"Breakdown = {p_rev:.2f}", xy=(p_rev, zero_line),
            xytext=(p_rev, zero_line + 0.34 * (ax.get_ylim()[1] - ax.get_ylim()[0])),
            arrowprops=dict(arrowstyle="->", color=PALETTE["amber"], lw=0.95),
            fontsize=7.1, fontweight="bold", color=PALETTE["amber"], ha="center", zorder=6,
            bbox=dict(boxstyle="round,pad=0.20", fc="#FFFDF7", ec="#EED39B", lw=0.75),
        )

    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    if title:
        ax.set_title(title, loc="left", pad=8)
    ax.grid(True, axis="y", lw=0.55)
    ax.legend(loc="best", fontsize=7.0)
    return ax


def plot_cleveland_dumbbell(
    ax, labels, v0, v1,
    lbl0: str = "Baseline", lbl1: str = "Method",
    c0: str = PALETTE["slate"], c1: str = PALETTE["navy"],
    xlabel: str = "Score", title: str = "", show_delta: bool = True,
):
    """High-signal horizontal Cleveland dumbbell plot for paired contrast."""
    y = np.arange(len(labels))
    v0, v1 = np.asarray(v0, dtype=float), np.asarray(v1, dtype=float)
    for yi, a, b in zip(y, v0, v1):
        ax.hlines(yi, min(a, b), max(a, b), color="#CBD5E1", lw=3.0, zorder=2)
        if show_delta:
            sign = "+" if (b - a) >= 0 else ""
            ax.text((a + b) / 2.0, yi - 0.18, f"{sign}{b - a:.2f}", ha="center", va="bottom",
                    fontsize=6.8, fontweight="bold", color=PALETTE["steel"])
    ax.scatter(v0, y, s=55, color=c0, edgecolors="white", lw=0.8, label=lbl0, zorder=4)
    ax.scatter(v1, y, s=75, color=c1, edgecolors="white", lw=1.0, label=lbl1, zorder=5)
    ax.invert_yaxis()
    ax.set_yticks(y)
    ax.set_yticklabels(labels)
    ax.set_xlabel(xlabel)
    if title:
        ax.set_title(title, loc="left", pad=8)
    ax.grid(True, axis="x", lw=0.55)
    ax.legend(loc="best", fontsize=7.0)
    return ax


# ==============================================================================
# 3. Editorial Schematic Primitives & Embedded Vector Micro-Visuals
# ==============================================================================
def accent_card(ax, x, y, w, h, title="", sub="", accent="#2B6CB0",
                fc="#FFFFFF", ec="#CBD5E1", title_fs=8.0, sub_fs=6.6,
                bar_w=0.09, rounding=0.10, shadow=True, z=2,
                title_y=0.72, sub_y=0.33, ha="left"):
    """Editorial publication card with soft drop-shadow & left accent stripe."""
    if shadow:
        sh = FancyBboxPatch((x + 0.035, y - 0.04), w, h,
                            boxstyle=f"round,pad=0.015,rounding_size={rounding}",
                            facecolor="#0F172A", edgecolor="none", alpha=0.055, zorder=z - 1)
        ax.add_patch(sh)
    body = FancyBboxPatch((x, y), w, h,
                          boxstyle=f"round,pad=0.015,rounding_size={rounding}",
                          facecolor=fc, edgecolor=ec, linewidth=0.85, zorder=z)
    ax.add_patch(body)
    if accent:
        stripe = FancyBboxPatch((x + 0.02, y + 0.05), bar_w, h - 0.10,
                                boxstyle="round,pad=0.0,rounding_size=0.03",
                                facecolor=accent, edgecolor="none", zorder=z + 2)
        ax.add_patch(stripe)
    pad_x = (x + (bar_w + 0.14 if accent else 0.12)) if ha == "left" else (x + w / 2.0)
    if title and sub:
        ax.text(pad_x, y + h * title_y, title, ha=ha, va="center",
                fontsize=title_fs, fontweight="bold", color=PALETTE["ink"], zorder=z + 3)
        ax.text(pad_x, y + h * sub_y, sub, ha=ha, va="center",
                fontsize=sub_fs, color=PALETTE["ink_sub"], linespacing=1.28, zorder=z + 3)
    elif title:
        ax.text(pad_x, y + h * 0.50, title, ha=ha, va="center",
                fontsize=title_fs, fontweight="bold", color=PALETTE["ink"], zorder=z + 3)
    return body


def pill_badge(ax, x, y, w, h, text, fc, tc="white", fs=6.8, z=5):
    p = FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0.01,rounding_size={h / 2}",
                       facecolor=fc, edgecolor="none", zorder=z)
    ax.add_patch(p)
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center",
            fontsize=fs, fontweight="bold", color=tc, zorder=z + 1)
    return p


def flow_arrow(ax, x0, y0, x1, y1, color="#475569", lw=1.35, ls="-", rad=0.0, ms=10, z=4):
    arr = FancyArrowPatch((x0, y0), (x1, y1), arrowstyle="-|>", mutation_scale=ms,
                          linewidth=lw, linestyle=ls, color=color,
                          connectionstyle=f"arc3,rad={rad}", zorder=z)
    ax.add_patch(arr)
    return arr


def draw_bezier_ribbon(ax, x0, y0_lo, y0_hi, x1, y1_lo, y1_hi, color, alpha=0.28, z=1):
    xm = (x0 + x1) / 2.0
    verts = [
        (x0, y0_hi), (xm, y0_hi), (xm, y1_hi), (x1, y1_hi),
        (x1, y1_lo), (xm, y1_lo), (xm, y0_lo), (x0, y0_lo), (x0, y0_hi),
    ]
    codes = [
        MplPath.MOVETO, MplPath.CURVE4, MplPath.CURVE4, MplPath.CURVE4,
        MplPath.LINETO, MplPath.CURVE4, MplPath.CURVE4, MplPath.CURVE4, MplPath.CLOSEPOLY,
    ]
    patch = PathPatch(MplPath(verts, codes), facecolor=color, edgecolor="none", alpha=alpha, zorder=z)
    ax.add_patch(patch)
    return patch


def draw_progress_ring(ax, cx, cy, r_out, r_in, frac, color, bg="#E2E8F0",
                       label="", val_txt="", z=4):
    """Aspect-compensated true circular radial ring gauge."""
    fig = ax.figure
    fw, fh = fig.get_size_inches()
    pos = ax.get_position()
    x0, x1 = ax.get_xlim()
    y0, y1 = ax.get_ylim()
    in_per_x = (pos.width * fw) / max(abs(x1 - x0), 1e-9)
    in_per_y = (pos.height * fh) / max(abs(y1 - y0), 1e-9)
    sx = in_per_y / max(in_per_x, 1e-9)

    def _ring_poly(t0, t1, n=90):
        th = np.deg2rad(np.linspace(t0, t1, n))
        xo, yo = cx + r_out * sx * np.cos(th), cy + r_out * np.sin(th)
        xi, yi = cx + r_in * sx * np.cos(th[::-1]), cy + r_in * np.sin(th[::-1])
        return np.column_stack([np.concatenate([xo, xi]), np.concatenate([yo, yi])])

    ax.add_patch(Polygon(_ring_poly(0, 360, 120), closed=True, facecolor=bg, edgecolor="none", zorder=z))
    theta1 = 90.0 - max(frac, 0.018) * 360.0
    ax.add_patch(Polygon(_ring_poly(theta1, 90.0, 48), closed=True, facecolor=color, edgecolor="none", zorder=z + 1))
    ax.text(cx, cy, val_txt, ha="center", va="center", fontsize=7.6, fontweight="bold", color=color, zorder=z + 2)
    if label:
        ax.text(cx, cy - r_out - 0.16, label, ha="center", va="top",
                fontsize=6.7, fontweight="bold", color=PALETTE["ink_sub"], zorder=z + 2)


def mini_causal_dag(ax, x, y, w, h, labels=("U", "X", "Y"), node_size=210, z=5):
    """3-node causal DAG (confounder U -> X, Y; treatment X -> Y) with true circular nodes."""
    pts = [(x + 0.50 * w, y + 0.80 * h), (x + 0.16 * w, y + 0.22 * h), (x + 0.84 * w, y + 0.22 * h)]
    cols = [PALETTE["slate"], PALETTE["amber"], PALETTE["teal"]]
    for (u, v), ls in [((0, 1), "--"), ((0, 2), "--"), ((1, 2), "-")]:
        dx, dy = pts[v][0] - pts[u][0], pts[v][1] - pts[u][1]
        L = np.hypot(dx, dy) + 1e-9
        ax.annotate("", xy=(pts[v][0] - 0.17 * w * dx / L, pts[v][1] - 0.17 * h * dy / L),
                    xytext=(pts[u][0] + 0.17 * w * dx / L, pts[u][1] + 0.17 * h * dy / L),
                    arrowprops=dict(arrowstyle="-|>", color=PALETTE["ink_sub"], lw=1.0, ls=ls, mutation_scale=8),
                    zorder=z)
    for (px, py), c, lbl in zip(pts, cols, labels):
        ax.scatter([px], [py], s=node_size, color=c, edgecolors="white", linewidths=1.0, zorder=z + 1)
        ax.text(px, py, lbl, ha="center", va="center", fontsize=6.0, fontweight="bold", color="white", zorder=z + 2)


def mini_waveform(ax, x, y, w, h, color="#2B6CB0", burst=False, z=5):
    t = np.linspace(0, 1, 90)
    if burst:
        sig = 0.08 * np.sin(24 * np.pi * t) + 0.42 * np.exp(-((t - 0.62) / 0.10) ** 2) * np.sin(42 * np.pi * t)
    else:
        sig = 0.25 * np.sin(6 * np.pi * t) + 0.12 * np.cos(15 * np.pi * t) + 0.25 * t ** 2
    sig = (sig - sig.min()) / (sig.max() - sig.min() + 1e-9)
    xs = x + t * w
    ys = y + (0.14 + 0.72 * sig) * h
    ax.plot([x, x + w], [y + 0.1 * h, y + 0.1 * h], color="#CBD5E1", lw=0.5, zorder=z)
    ax.fill_between(xs, y + 0.1 * h, ys, color=color, alpha=0.14, zorder=z)
    ax.plot(xs, ys, color=color, lw=1.05, zorder=z + 1)


def mini_eo_cube(ax, x, y, w, h, colors=("#1B8A6B", "#2B6CB0", "#D4821C"), z=5):
    dx, dy = w * 0.12, h * 0.14
    bw, bh = w * 0.72, h * 0.66
    for idx, col in enumerate(colors):
        ox, oy = x + idx * dx, y + (len(colors) - 1 - idx) * dy
        ax.add_patch(FancyBboxPatch((ox, oy), bw, bh, boxstyle="round,pad=0.0,rounding_size=0.02",
                                    facecolor="white", edgecolor=col, lw=0.9, zorder=z + idx * 2))
        for g in (1 / 3, 2 / 3):
            ax.plot([ox + g * bw, ox + g * bw], [oy, oy + bh], color=col, lw=0.35, alpha=0.45, zorder=z + idx * 2 + 1)
            ax.plot([ox, ox + bw], [oy + g * bh, oy + g * bh], color=col, lw=0.35, alpha=0.45, zorder=z + idx * 2 + 1)
        if idx == len(colors) - 1:
            poly = Polygon([
                (ox + 0.25 * bw, oy + 0.22 * bh), (ox + 0.68 * bw, oy + 0.30 * bh),
                (ox + 0.78 * bw, oy + 0.72 * bh), (ox + 0.38 * bw, oy + 0.76 * bh),
            ], closed=True, facecolor="#C94A38", alpha=0.38, edgecolor="#C94A38", lw=0.8, zorder=z + idx * 2 + 2)
            ax.add_patch(poly)


def mini_gaussian_fusion(ax, x, y, w, h, z=5):
    t = np.linspace(-3.2, 3.2, 100)
    xs = x + (t + 3.2) / 6.4 * w
    curves = [
        (np.exp(-0.5 * ((t + 0.9) / 1.15) ** 2) * 0.55, "#DF7A6B", "--", 0.9),
        (np.exp(-0.5 * ((t - 0.7) / 0.95) ** 2) * 0.65, "#6D599E", ":", 0.9),
        (np.exp(-0.5 * ((t - 0.1) / 0.52) ** 2) * 0.95, "#1D3557", "-", 1.5),
    ]
    ax.plot([x, x + w], [y + 0.08 * h, y + 0.08 * h], color="#CBD5E1", lw=0.6, zorder=z)
    for g, col, ls, lw in curves:
        ys = y + 0.08 * h + g * 0.84 * h
        if ls == "-":
            ax.fill_between(xs, y + 0.08 * h, ys, color=col, alpha=0.18, zorder=z + 1)
        ax.plot(xs, ys, color=col, ls=ls, lw=lw, zorder=z + 2)


def mini_network_graph(ax, x, y, w, h, highlight_path=True, z=5):
    pts = [(0.12, 0.78), (0.14, 0.24), (0.46, 0.66), (0.50, 0.22), (0.84, 0.72), (0.86, 0.30)]
    edges = [(0, 2), (1, 2), (1, 3), (2, 4), (2, 5), (3, 5), (0, 3)]
    cols = ["#C94A38", "#D4821C", "#2B6CB0", "#1B8A6B", "#6D599E", "#1D3557"]
    for a, b in edges:
        is_hi = highlight_path and (a, b) in {(0, 2), (2, 4)}
        ax.plot([x + pts[a][0] * w, x + pts[b][0] * w],
                [y + pts[a][1] * h, y + pts[b][1] * h],
                color="#C94A38" if is_hi else "#94A3B8",
                lw=1.5 if is_hi else 0.7, alpha=0.95 if is_hi else 0.6, zorder=z)
    for (px, py), c in zip(pts, cols):
        ax.scatter([x + px * w], [y + py * h], s=26, color=c, edgecolors="white", linewidths=0.7, zorder=z + 1)


def mini_uncertainty_fan(ax, x, y, w, h, z=5):
    t = np.linspace(0, 1, 50)
    mu = 0.20 + 0.48 * t ** 1.4
    sd = 0.04 + 0.22 * t ** 1.2
    xs = x + t * w
    ax.fill_between(xs, y + np.clip(mu - 1.6 * sd, 0.05, 0.96) * h,
                    y + np.clip(mu + 1.6 * sd, 0.05, 0.96) * h, color=PALETTE["steel"], alpha=0.16, zorder=z)
    ax.fill_between(xs, y + np.clip(mu - 0.8 * sd, 0.05, 0.96) * h,
                    y + np.clip(mu + 0.8 * sd, 0.05, 0.96) * h, color=PALETTE["steel"], alpha=0.32, zorder=z + 1)
    ax.plot(xs, y + mu * h, color=PALETTE["navy"], lw=1.4, zorder=z + 2)
    ax.plot([x, x + w], [y + 0.76 * h, y + 0.76 * h], color=PALETTE["coral"], lw=0.9, ls="--", zorder=z + 2)


def mini_creep_curve(ax, x, y, w, h, z=5):
    t1 = np.linspace(0, 0.35, 15)
    t2 = np.linspace(0.35, 0.92, 25)
    y1 = 0.82 - 0.25 * t1
    y2 = y1[-1] * (1.0 - (t2 - 0.35) / (0.95 - 0.35))
    ax.plot(x + t1 * w, y + y1 * h, color=PALETTE["navy"], lw=1.4, zorder=z + 1)
    ax.plot(x + t2 * w, y + y2 * h, color=PALETTE["navy"], lw=1.4, zorder=z + 1)
    ax.plot([x + 0.35 * w, x + 0.95 * w], [y + y1[-1] * h, y + 0.02 * h],
            color=PALETTE["coral"], lw=1.1, ls="--", zorder=z + 2)
    ax.scatter([x + 0.95 * w], [y + 0.02 * h], s=22, marker="D", color=PALETTE["coral"], zorder=z + 3)


def mini_cost_matrix(ax, x, y, w, h, z=5):
    cells = [
        (0, 1, "#DCFCE7", "0"), (1, 1, "#FEF3C7", "1×"),
        (0, 0, "#FCA5A5", "50×"), (1, 0, "#DBEAFE", "2×"),
    ]
    cw, ch = w / 2.0, h / 2.0
    for cx, cy, fc, txt in cells:
        ax.add_patch(FancyBboxPatch((x + cx * cw + 0.02, y + cy * ch + 0.02),
                                    cw - 0.04, ch - 0.04,
                                    boxstyle="round,pad=0.0,rounding_size=0.02",
                                    facecolor=fc, edgecolor="white", lw=0.8, zorder=z))
        ax.text(x + (cx + 0.5) * cw, y + (cy + 0.5) * ch, txt,
                ha="center", va="center", fontsize=6.0, fontweight="bold",
                color="#7F1D1D" if txt == "50×" else PALETTE["ink"], zorder=z + 1)


def _run_demo(out_path: Path):
    """Self-test generating a 2x2 showcase of identifiability & publication plots."""
    apply_pub_style("nature", base_fs=8.2)
    fig, axs = plt.subplots(2, 2, figsize=(JOURNAL_WIDTHS_IN["elsevier"]["double"] * 1.4, 6.2))
    ax1, ax2, ax3, ax4 = axs.flat

    alpha = np.linspace(0, 1.0, 40)
    lo = 0.35 - 0.55 * alpha
    hi = 0.35 + 0.45 * alpha
    plot_identification_bounds(
        ax1, alpha, lo, hi, ci_lo=lo - 0.07, ci_hi=hi + 0.07,
        point=np.full_like(alpha, 0.35), threshold=0.0,
        reversal_x=0.35 / 0.55, reversal_label="Breakdown α* = 0.64",
        xlabel="Unobserved selection bound α", ylabel="Average treatment effect",
        title="Partial-identification bounds vs. sampling CI",
    )
    panel_tag(ax1, "(a)", x=-0.12, y=1.05)

    plot_rival_separation(
        ax2, ["Observational", "Placebo", "Randomize X", "Stratum holdout"],
        {"Causal mechanism A": [0.50, 0.02, 0.48, 0.46],
         "Selection rival B":  [0.50, 0.38, 0.02, 0.14]},
        noise_halfwidth=0.06, observed=[0.50, np.nan, np.nan, np.nan],
        ylabel="Predicted contrast", title="Discriminating experiment design",
    )
    panel_tag(ax2, "(b)", x=-0.12, y=1.05)

    gamma = np.linspace(1.0, 3.0, 50)
    est = 0.42 - 0.18 * (gamma - 1.0)
    plot_sensitivity_curve(
        ax3, gamma, est, lo=est - 0.11, hi=est + 0.11, zero_line=0.0,
        xlabel="Confounder odds-ratio Γ", ylabel="Worst-case lower bound",
        title="Confounder sensitivity & breakdown point",
    )
    panel_tag(ax3, "(c)", x=-0.12, y=1.05)

    plot_cleveland_dumbbell(
        ax4, ["Metric 1", "Metric 2", "Metric 3", "Metric 4"],
        [0.42, 0.31, 0.58, 0.19], [0.76, 0.64, 0.72, 0.51],
        lbl0="Baseline", lbl1="Candidate",
        xlabel="Score (0–1)", title="Paired contrast (Cleveland dumbbell)",
    )
    panel_tag(ax4, "(d)", x=-0.12, y=1.05)

    fig.tight_layout(w_pad=2.0, h_pad=2.2)
    fig.savefig(out_path, dpi=220, bbox_inches="tight")
    plt.close(fig)
    print(f"Demo showcase saved to {out_path}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="pub_plot_kit self-test demo")
    parser.add_argument("--demo", type=str, default="", help="Output path for 4-panel demo PNG/PDF")
    args = parser.parse_args()
    if args.demo:
        _run_demo(Path(args.demo))
