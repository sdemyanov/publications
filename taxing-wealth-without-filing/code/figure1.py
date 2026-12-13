# Figures 1 to 3 of the paper.
# Figures 1 and 2 are an illustrative simulation with the parameters of Section S5 of the Supplementary
# Appendix: participation premium 3 percent a year, entry cost K = 0.1, convenience of wealth held outside
# omega(n) = 0.02*sqrt(n), holding return y = 7 percent, positions Pareto with tail 1.5 and minimum 1.
#   Figure 1 (Section 5.2): amount held in covered form by position size at two tax rates.
#   Figure 2 (Section 6.2): revenue by tax rate for claims that can leave the tax base and claims that
#   remain covered.
# Figure 3 (Section 7.3) uses the exit condition of that section: the participation premium that keeps a
# firm when the tax replaces a 21 percent profit tax, by the share of the firm's value that can leave.
#
# Usage: python3 figure1.py [output directory]
import sys
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams.update({
    "font.family": ["sans-serif"], "font.size": 9, "axes.titlesize": 9, "axes.labelsize": 9,
    "legend.fontsize": 8, "xtick.labelsize": 7, "ytick.labelsize": 7,
    "axes.linewidth": 0.6, "axes.spines.right": False, "axes.spines.top": False,
    "axes.titlelocation": "left", "legend.frameon": False, "patch.linewidth": 0.6,
    "xtick.major.size": 3, "xtick.major.width": 0.6, "ytick.major.size": 3, "ytick.major.width": 0.6,
    "xtick.direction": "out", "ytick.direction": "out", "savefig.dpi": 400, "savefig.bbox": "standard",
})

D0, K, GAM, Y = 0.03, 0.1, 0.02, 0.07
GREY, LIGHT, BLACK, BLUE, ORANGE = "#6B6B6B", "#8C8C8C", "#000000", "#1F4E79", "#B45F06"
W, H = 3.13, 2.9                                   # width and height of Figures 1 and 2, inches
LEFT, RIGHT = 0.5525, 0.0975                       # margins left and right of the axes, inches
out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent


def new_axes(width):
    fig, ax = plt.subplots(figsize=(width, H))
    fig.subplots_adjust(left=LEFT / width, right=1 - RIGHT / width, bottom=0.165, top=0.80)
    return fig, ax


def rule(tau):
    """Reserve and participation threshold of Theorem 2 for omega(n) = GAM*sqrt(n)."""
    d = D0 - tau
    nbar = GAM**2 / (4 * d**2)
    wstar = ((GAM + 2 * np.sqrt(K * d)) / (2 * d))**2
    return nbar, wstar


def base(tau):
    """Covered base for Pareto(1.5) positions with minimum 1 (Section S5)."""
    nbar, wstar = rule(tau)
    return 3 * wstar**-0.5 - nbar * wstar**-1.5


# Figure 1: amount in covered form by position size at two rates
fig, ax = new_axes(W)
wmax = 60
ax.plot([0, wmax], [0, wmax], ls=(0, (3, 3)), lw=0.8, color=LIGHT, zorder=1)
for tau, col, lw in ((0.015, GREY, 1.4), (0.025, BLACK, 1.9)):
    nbar, wstar = rule(tau)
    ax.plot([0, wstar], [0, 0], color=col, lw=lw, solid_capstyle="butt", zorder=3 if tau > 0.02 else 4)
    ax.plot([wstar, wmax], [wstar - nbar, wmax - nbar], color=col, lw=lw, solid_capstyle="butt", zorder=3)
    ax.plot([wstar, wstar], [0, wstar - nbar], color=col, lw=0.7, ls=(0, (1, 2)), zorder=2)
    reg30 = 30 - nbar if 30 > wstar else 0.0
    print(f"rate {tau:.3f}: reserve {nbar:.2f}, participation threshold {wstar:.2f}; "
          f"in covered form at a position of 30: {reg30:.2f}, at 60: {60 - nbar:.2f}")
n15, w15 = rule(0.015)
n25, w25 = rule(0.025)
ax.text(0.5, 21.5, f"rate 1.5%:\nenters at {w15:.1f}", color=GREY, fontsize=8, va="bottom", ha="left")
ax.text(w25 - 1.8, 10.5, f"rate 2.5%:\nenters at {w25:.1f}", color=BLACK, fontsize=8, va="center", ha="right")
ax.text(36.5, 46.5, "full coverage", color=GREY, fontsize=8, rotation=41.5, rotation_mode="anchor",
        ha="center", va="bottom")
ax.plot([57, 57], [57 - n25, 57], color=BLACK, lw=0.9, solid_capstyle="butt", zorder=5)
ax.annotate(f"reserve {n25:.1f}", xy=(57, 57 - n25 / 2), xytext=(60.5, 36), color=BLACK, fontsize=8,
            ha="right", va="top", arrowprops=dict(arrowstyle="-", lw=0.6, color=BLACK, shrinkA=1, shrinkB=1))
ax.set_xlim(-2, 62)
ax.set_ylim(-3, 62)
ax.set_xticks([0, 20, 40, 60])
ax.set_yticks([0, 20, 40, 60])
ax.set_xlabel("Position size (smallest position = 1)")
ax.set_ylabel("Amount in covered form")
ax.set_title("A higher rate raises both\nthe threshold and the reserve")
fig.savefig(out / "figure1.png")

# Figure 2: revenue by rate, each curve divided by its maximum over the range shown
fig, ax = new_axes(W)
ts = np.linspace(1e-6, D0 - 1e-6, 3001)
rev_leave = ts * base(ts)
rev_leave = rev_leave / rev_leave.max()
rev_stay = ts * Y / (Y + ts)
rev_stay = rev_stay / rev_stay.max()
ipk = rev_leave.argmax()
ax.plot(100 * ts, rev_stay, color=ORANGE, lw=1.5, ls=(0, (5, 2)), zorder=2)
ax.plot(100 * ts, rev_leave, color=BLUE, lw=1.9, zorder=3)
ax.plot([100 * ts[ipk]], [1.0], marker="o", ms=3.5, color=BLUE, zorder=4)
ax.text(100 * ts[ipk], 1.045, f"peak at {100 * ts[ipk]:.1f}%", color=BLUE, fontsize=8, ha="center", va="bottom")
ax.text(0.04, 1.10, "claims that\ncan leave the\ntax base", color=BLUE, fontsize=8, ha="left", va="top")
ax.text(1.22, 0.30, "claims that\nremain covered", color=ORANGE, fontsize=8, ha="left", va="top")
ax.set_xlim(-0.08, 3.12)
ax.set_ylim(-0.04, 1.17)
ax.set_xticks([0, 1, 2, 3])
ax.set_yticks([0, 0.5, 1.0])
ax.set_yticklabels(["0", "0.5", "1"])
ax.set_xlabel("Tax rate (% a year)")
ax.set_ylabel("Revenue (highest in range = 1)")
ax.set_title("Revenue peaks only where\nclaims can leave the tax base")
fig.savefig(out / "figure2.png")
print(f"revenue from claims that can leave the tax base peaks at a rate of {100 * ts[ipk]:.2f}%")

# Figure 3: the premium that keeps a firm, by the share of its value that can leave (Section 7.3).
# A firm stays if p > m*[(1 - 0.21)*(y - g + tau)/(y - g) - 1], with tau = 2.5 percent.
TAU, KF = 0.025, 0.21


def need(g):
    """Premium that keeps a firm whose whole value can leave."""
    return (1 - KF) * (Y - g + TAU) / (Y - g) - 1


W3 = 3.9
fig, ax = new_axes(W3)
m = np.linspace(0, 1, 101)
for prem, lab in ((16.5, "premium 16.5%"), (37.0, "premium 37%")):
    ax.plot([0, 100], [prem, prem], color=LIGHT, lw=0.8, ls=(0, (3, 3)), zorder=1)
    ax.text(1.5, prem + 0.8, lab, color=GREY, fontsize=8, ha="left", va="bottom")
ax.plot(100 * m, 100 * m * need(0.00), color=GREY, lw=1.4, solid_capstyle="butt", zorder=3)
ax.plot(100 * m, 100 * m * need(0.03), color=BLACK, lw=1.9, solid_capstyle="butt", zorder=4)
mx = 16.5 / (100 * need(0.03))
ax.plot([100 * mx], [16.5], marker="o", ms=3.5, color=BLACK, zorder=5)
ax.plot([100 * mx, 100 * mx], [0, 16.5], color=BLACK, lw=0.7, ls=(0, (1, 2)), zorder=2)
ax.text(100 * mx + 1.8, 0.6, f"{100 * mx:.0f}%", color=BLACK, fontsize=8, ha="left", va="bottom")
ax.text(99, 100 * need(0.03) + 1.2, "profit grows\n3% a year", color=BLACK, fontsize=8, ha="right", va="bottom")
ax.text(99, 100 * need(0.00) + 1.0, "level profit", color=GREY, fontsize=8, ha="right", va="bottom")
ax.text(3, 30.5, "a firm stays if its premium\nis above its line", color=GREY, fontsize=8, ha="left", va="top")
ax.set_xlim(-3, 103)
ax.set_ylim(-2, 41)
ax.set_xticks([0, 25, 50, 75, 100])
ax.set_yticks([0, 10, 20, 30, 40])
ax.set_xlabel("Share of the firm's value that can leave (%)")
ax.set_ylabel("Premium that keeps the firm (%)")
ax.set_title("A firm that can move only part of its\nvalue needs a smaller premium to stay")
fig.savefig(out / "figure3.png")
print(f"premium that keeps a firm whose whole value can leave: level profit {100 * need(0):.1f}%, "
      f"growth 3% {100 * need(0.03):.1f}%; with half mobile and growth 3%: {50 * need(0.03):.1f}%; "
      f"the growing firm meets a premium of 16.5% at a mobile share of {100 * mx:.1f}%")
print("saved figure1.png, figure2.png and figure3.png in", out)
