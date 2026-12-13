# Figures 1 to 3 of the paper.
# Figures 1 and 2 are an illustrative simulation with the parameters of Section S5 of the Supplementary
# Appendix: participation premium 3 percent a year, entry cost K = 0.1, convenience of wealth held outside
# omega(n) = 0.02*sqrt(n), holding return y = 7 percent, positions Pareto with tail 1.5 and minimum 1.
#   Figure 1 (Section 5.2): amount held in covered form by position size at two tax rates.
#   Figure 2 (Section 6.2): revenue by tax rate for claims that can leave the tax base, at premiums of 3,
#   4.2 and 6 percent, and for claims that remain covered.
# Figure 3 (Section 7.3) uses the exit condition of that section: the firm value premium that keeps a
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


def rule(tau, d0=D0):
    """Reserve and participation threshold of Theorem 2 for omega(n) = GAM*sqrt(n), premium d0."""
    d = d0 - tau
    nbar = GAM**2 / (4 * d**2)
    wstar = ((GAM + 2 * np.sqrt(K * d)) / (2 * d))**2
    return nbar, wstar


def base(tau, d0=D0):
    """Covered base for Pareto(1.5) positions with minimum 1 (Section S5), premium d0."""
    nbar, wstar = rule(tau, d0)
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

# Figure 2: revenue by rate. Panel A: claims that can leave the tax base, at three participation premiums
# (3 percent, the baseline of Section S5, and 4.2 and 6 percent as sensitivity scenarios), in percent of
# total wealth. Panel B: a claim that remains covered and whose price fully reflects the tax, in percent of
# its value before tax. The dotted line marks the rate of 2.5 percent used in Section 7.
W2, H2 = 2 * W, 2.9                               # Figure 2: two panels, each the size of Figure 1
fig = plt.figure(figsize=(W2, H2))
axA = fig.add_axes([LEFT / W2, 0.165, (W - LEFT - RIGHT) / W2, 0.80 - 0.165])
axB = fig.add_axes([(W + LEFT) / W2, 0.165, (W - LEFT - RIGHT) / W2, 0.80 - 0.165])
TAU_US = 2.5
for ax in (axA, axB):
    ax.axvline(TAU_US, color=GREY, lw=0.8, ls=(0, (1, 2)), zorder=1)
    ax.set_xlim(-0.12, 6.2)
    ax.set_xticks([0, 2, 4, 6])
    ax.set_xlabel("Tax rate (% a year)")
SCEN = ((0.03, BLUE, 1.9, "-"), (0.042, "#3F6F9E", 1.3, (0, (4, 2))), (0.06, "#5E87B0", 1.3, (0, (6, 2, 1, 2))))
LABEL_AT = {0.03: (1.74, 0.015, "center", "bottom"), 0.042: (2.68, 0.88, "left", "bottom"), 0.06: (6.18, 1.76, "right", "top")}
for d0, col, lw, ls in SCEN:
    ts = np.linspace(1e-6, d0 - 1e-6, 3001)
    rev = 100 * ts * base(ts, d0) / 3            # total wealth is 3 for Pareto(1.5) with minimum 1
    i = rev.argmax()
    axA.plot(100 * ts, rev, color=col, lw=lw, ls=ls, zorder=3)
    axA.plot([100 * ts[i]], [rev[i]], marker="o", ms=3.2, color=col, zorder=4)
    x, y, ha, va = LABEL_AT[d0]
    axA.text(x, y, f"premium {100 * d0:g}%\npeak {100 * ts[i]:.1f}%", color=col, fontsize=8, ha=ha, va=va)
    r25 = 100 * 0.025 * base(np.array(0.025), d0) / 3
    print(f"premium {100 * d0:.1f}%: revenue peaks at a rate of {100 * ts[i]:.2f}% ({rev[i]:.3f}% of wealth); "
          f"at 2.5% revenue is {float(r25) / rev[i]:.3f} of the peak")
axA.text(TAU_US - 0.12, 1.74, "rate used in the\nU.S. illustration", color=GREY, fontsize=8, ha="right", va="top")
axA.set_ylim(-0.04, 1.76)
axA.set_yticks([0, 0.5, 1.0, 1.5])
axA.set_ylabel("Annual revenue (% of total wealth)")
axA.set_title("A. Revenue when claims can leave\nthe tax base")
tb = np.linspace(0, 0.06, 601)
axB.plot(100 * tb, 100 * tb * Y / (Y + tb), color=ORANGE, lw=1.5, ls=(0, (5, 2)), zorder=3)
axB.text(TAU_US - 0.12, 3.55, "rate used in the\nU.S. illustration", color=GREY, fontsize=8, ha="right", va="top")
axB.set_ylim(-0.1, 3.6)
axB.set_yticks([0, 1, 2, 3])
axB.set_ylabel("Annual revenue (% of value before tax)")
axB.set_title("B. Revenue when claims remain\ncovered")
fig.savefig(out / "figure2.png")

# Figure 3: the firm value premium that keeps a firm, by the share of its value that can leave (Section 7.3).
# A firm stays if p > m*[(1 - 0.21)*(y - g + tau)/(y - g) - 1], with tau = 2.5 percent.
TAU, KF = 0.025, 0.21


def need(g):
    """Firm value premium that keeps a firm whose whole value can leave."""
    return (1 - KF) * (Y - g + TAU) / (Y - g) - 1


W3 = 3.9
fig, ax = new_axes(W3)
m = np.linspace(0, 1, 101)
for prem, lab in ((16.5, "firm value premium 16.5%"), (37.0, "firm value premium 37%")):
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
ax.set_ylabel("Required premium (% of firm value)")
ax.set_title("A firm that can move only part of its\nvalue needs a smaller premium to stay")
fig.savefig(out / "figure3.png")
print(f"premium that keeps a firm whose whole value can leave: level profit {100 * need(0):.1f}%, "
      f"growth 3% {100 * need(0.03):.1f}%; with half mobile and growth 3%: {50 * need(0.03):.1f}%; "
      f"the growing firm meets a premium of 16.5% at a mobile share of {100 * mx:.1f}%")
print("saved figure1.png, figure2.png and figure3.png in", out)
