# Figure 1 of the paper: registration and revenue responses to taxation.
# Illustrative simulation with the parameters of Section S5 of the Supplementary Appendix:
# registration premium 3 percent a year, entry cost K = 0.1, convenience of wealth held outside
# omega(n) = 0.02*sqrt(n), holding return y = 7 percent, positions Pareto with tail 1.5 and minimum 1.
#
# Usage: python3 figure1.py [output.png]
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


def rule(tau):
    """Reserve and entry threshold of Theorem 2 for omega(n) = GAM*sqrt(n)."""
    d = D0 - tau
    nbar = GAM**2 / (4 * d**2)
    wstar = ((GAM + 2 * np.sqrt(K * d)) / (2 * d))**2
    return nbar, wstar


def base(tau):
    """Registered base for Pareto(1.5) positions with minimum 1 (Section S5)."""
    nbar, wstar = rule(tau)
    return 3 * wstar**-0.5 - nbar * wstar**-1.5


fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.5, 2.9))
fig.subplots_adjust(left=0.085, right=0.985, bottom=0.165, top=0.80, wspace=0.36)
GREY, LIGHT, BLACK, BLUE, ORANGE = "#6B6B6B", "#8C8C8C", "#000000", "#1F4E79", "#B45F06"

# Panel a: registered amount by position size at two rates
wmax = 60
ax1.plot([0, wmax], [0, wmax], ls=(0, (3, 3)), lw=0.8, color=LIGHT, zorder=1)
for tau, col, lw in ((0.015, GREY, 1.4), (0.025, BLACK, 1.9)):
    nbar, wstar = rule(tau)
    ax1.plot([0, wstar], [0, 0], color=col, lw=lw, solid_capstyle="butt", zorder=3 if tau > 0.02 else 4)
    ax1.plot([wstar, wmax], [wstar - nbar, wmax - nbar], color=col, lw=lw, solid_capstyle="butt", zorder=3)
    ax1.plot([wstar, wstar], [0, wstar - nbar], color=col, lw=0.7, ls=(0, (1, 2)), zorder=2)
    print(f"rate {tau:.3f}: reserve {nbar:.2f}, entry threshold {wstar:.2f}")
n15, w15 = rule(0.015)
n25, w25 = rule(0.025)
ax1.text(0.5, 21.5, f"rate 1.5%:\nenters at {w15:.1f}", color=GREY, fontsize=8, va="bottom", ha="left")
ax1.text(w25 - 1.8, 10.5, f"rate 2.5%:\nenters at {w25:.1f}", color=BLACK, fontsize=8, va="center", ha="right")
ax1.text(36.5, 46.5, "full registration", color=GREY, fontsize=8, rotation=41.5, rotation_mode="anchor",
         ha="center", va="bottom")
ax1.plot([57, 57], [57 - n25, 57], color=BLACK, lw=0.9, solid_capstyle="butt", zorder=5)
ax1.annotate(f"reserve {n25:.1f}", xy=(57, 57 - n25 / 2), xytext=(60.5, 36), color=BLACK, fontsize=8,
             ha="right", va="top", arrowprops=dict(arrowstyle="-", lw=0.6, color=BLACK, shrinkA=1, shrinkB=1))
ax1.set_xlim(-2, 62)
ax1.set_ylim(-3, 62)
ax1.set_xticks([0, 20, 40, 60])
ax1.set_yticks([0, 20, 40, 60])
ax1.set_xlabel("Position size (smallest position = 1)")
ax1.set_ylabel("Registered amount")
ax1.set_title("A higher rate raises the entry\nthreshold and the reserve")
ax1.text(-0.2, 1.12, "a", transform=ax1.transAxes, fontsize=10, fontweight="bold", va="bottom", ha="left")

# Panel b: revenue by rate, each curve divided by its maximum over the range shown
ts = np.linspace(1e-6, D0 - 1e-6, 3001)
rev_leave = ts * base(ts)
rev_leave = rev_leave / rev_leave.max()
rev_stay = ts * Y / (Y + ts)
rev_stay = rev_stay / rev_stay.max()
ipk = rev_leave.argmax()
ax2.plot(100 * ts, rev_stay, color=ORANGE, lw=1.5, ls=(0, (5, 2)), zorder=2)
ax2.plot(100 * ts, rev_leave, color=BLUE, lw=1.9, zorder=3)
ax2.plot([100 * ts[ipk]], [1.0], marker="o", ms=3.5, color=BLUE, zorder=4)
ax2.text(100 * ts[ipk], 1.045, f"peak at {100 * ts[ipk]:.1f}%", color=BLUE, fontsize=8, ha="center", va="bottom")
ax2.text(0.04, 0.99, "claims that\ncan leave", color=BLUE, fontsize=8, ha="left", va="top")
ax2.text(1.22, 0.30, "claims that cannot\nleave: price falls", color=ORANGE, fontsize=8, ha="left", va="top")
ax2.set_xlim(-0.08, 3.12)
ax2.set_ylim(-0.04, 1.17)
ax2.set_xticks([0, 1, 2, 3])
ax2.set_yticks([0, 0.5, 1.0])
ax2.set_yticklabels(["0", "0.5", "1"])
ax2.set_xlabel("Tax rate (% a year)")
ax2.set_ylabel("Revenue (highest in range = 1)")
ax2.set_title("Revenue peaks only where\nclaims can leave the register")
ax2.text(-0.2, 1.12, "b", transform=ax2.transAxes, fontsize=10, fontweight="bold", va="bottom", ha="left")
print(f"revenue from claims that can leave peaks at a rate of {100 * ts[ipk]:.2f}%")

out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("figure1.png")
fig.savefig(out)
print("saved", out)
