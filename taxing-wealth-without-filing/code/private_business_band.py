# Historical calculation through v67. The current Section S6 uses valuation/recalculate.py.
"""How much of the value of private firms a register would carry: the aggregate band.

Reproduces the former Tables S4, S6 and S7 of the Supplementary Appendix to
"Taxing Wealth Without Filing" (Section S6). Requires numpy.

Inputs
  Firm size   IRS Statistics of Income, Integrated Business Data, 2003, Table 1,
              all industries, by size of business receipts
              (Luttrell, Treubert and Parisi, SOI Bulletin, Fall 2006).
  Lower gap   gap = (c + l) / (rho * D_e), Demyanov (2026a), Proposition 10,
              with c + l = $0.3 million and rho = 0.6 percent a year.
  D_e         expected years a bidder collects the charge; interpolated through the
              two points the companion reports: 1-2 years on a correction 1 percent
              of value thick, 3-6 years on one 30 percent thick.
  Value       8 x annual net income: partnership value in Campbell and Robbins (2023),
              $6.5 trillion in 2017, over partnership net income in IRS data, $810 billion.
  Dollars     2003 amounts scaled to 2022 by nominal GDP (BEA): 25.74 / 11.46.
  Weights     shares of private business equity by legal form on the Survey of Consumer
              Finances' concept, which includes real estate and financial assets held by the
              business: S corporations $5.3 trillion and private C corporations $3.0 trillion
              (2017), noncorporate business $20.2 trillion (2018), as reported in Campbell and
              Robbins (2022, Section 5). Sole proprietorships are taken as 7 percent of the total.
"""
import numpy as np

CLASSES = [(0, 25e3), (25e3, 100e3), (100e3, 250e3), (250e3, 500e3), (500e3, 1e6),
           (1e6, 2.5e6), (2.5e6, 5e6), (5e6, 10e6), (10e6, 50e6), (50e6, None)]
# number of returns; business receipts and net income (less deficit) in $ thousands
DATA = {
    "S corporations": dict(
        n=[829112, 561043, 601851, 451424, 375165, 291775, 107685, 60895, 52898, 9757],
        r=[3597273, 33202688, 98279601, 161809980, 266103613, 447091390, 374820065,
           417694515, 1097039336, 1252726641],
        ni=[10414073, 3251698, 9177254, 12154281, 16306001, 25688763, 21831927,
            17631789, 45809116, 51416878]),
    "Partnerships": dict(
        n=[1284396, 397461, 262423, 147948, 110698, 89675, 36829, 20925, 19416, 5603],
        r=[1761470, 10520687, 26204438, 38673350, 63232602, 122900399, 111034012,
           126019219, 352565601, 1692700488],
        ni=[-36718902, 1944464, 11573255, 11790856, 14183975, 21169546, 19915489,
            24962215, 58934127, 173643193]),
}
SCALE = 25.74 / 11.46          # nominal GDP, 2022 over 2003
RMAX = 100e9                   # cap on receipts in the open top class, 2003 dollars
SCF_TOTAL = 5.3 + 3.0 + 20.2
SOLE = 0.07                    # sole proprietorships: on no register (paper, Section 2); assumed share of the total


def weights(sole=SOLE):
    return dict(P=20.2 / SCF_TOTAL - sole, S=5.3 / SCF_TOTAL, C=3.0 / SCF_TOTAL)


WEIGHTS = weights()
GROUPS = [(0, 7.5), (7.5, 20), (20, 63), (63, 1000), (1000, 1e12)]   # firm value, $ million


def trunc_mean(a, lo, hi):
    x = np.exp(np.linspace(np.log(lo), np.log(hi), 4001))
    w = x ** (-a)
    return np.trapezoid(x * w, np.log(x)) / np.trapezoid(w, np.log(x))


def fit_exponent(lo, hi, mean):
    """Power-law exponent on [lo, hi] that matches the class mean."""
    a_lo, a_hi = -8.0, 12.0
    for _ in range(80):
        mid = (a_lo + a_hi) / 2
        if trunc_mean(mid, lo, hi) > mean:
            a_lo = mid
        else:
            a_hi = mid
    return (a_lo + a_hi) / 2


def years(x):
    """Expected years of the charge on a correction x of value thick."""
    return 6.64 * np.maximum(x, 1e-9) ** 0.323


def gap(value, cost=0.3, rho=0.006):
    """Lower gap in $ million for a firm worth `value` $ million; the whole value if no bid pays."""
    g = np.minimum(value, 15.0)
    for _ in range(200):
        g = np.minimum(value, cost / (rho * years(g / value)))
    return g


def firms(form, multiple, cap_sales=None):
    """Grid of firm values ($ million, 2022 dollars) with the number of firms at each point."""
    d = DATA[form]
    values, counts = [], []
    for (lo, hi), n, r, ni in zip(CLASSES, d["n"], d["r"], d["ni"]):
        mean = r * 1e3 / n
        margin = max(ni / r, 0.0)
        lo2, hi2 = max(lo, 1.0), (hi if hi else RMAX)
        a = fit_exponent(lo2, hi2, mean)
        x = np.exp(np.linspace(np.log(lo2), np.log(hi2), 8001))
        lx = np.log(x)
        w = x ** (-a)
        w = w / np.trapezoid(w, lx) * n * np.gradient(lx)
        if cap_sales:
            w = np.where(x * SCALE <= cap_sales, w, 0.0)
        values.append(margin * x * multiple * SCALE / 1e6)
        counts.append(w)
    return np.concatenate(values), np.concatenate(counts)


def run(multiple=8.0, cost=0.3, rho=0.006, w=None):
    WEIGHTS = w or globals()["WEIGHTS"]
    forms = {}
    for key, form, cap in (("P", "Partnerships", None), ("S", "S corporations", None),
                           ("C", "S corporations", 50e6)):   # C: private C corporations, proxied
        v, n = firms(form, multiple, cap)
        g = np.minimum(gap(np.maximum(v, 1e-9), cost, rho), v)
        forms[key] = dict(v=v, n=n, g=g, total=(n * v).sum(), count=n.sum())
    wsum = sum(WEIGHTS.values())
    rows, tot_gap = [], 0.0
    for lo, hi in GROUPS:
        share = miss = 0.0
        for key, f in forms.items():
            sel = (f["v"] >= lo) & (f["v"] < hi)
            wt = WEIGHTS[key] / wsum / f["total"]
            share += wt * (f["n"] * f["v"])[sel].sum()
            miss += wt * (f["n"] * f["g"])[sel].sum()
        rows.append((lo, hi, share, miss))
        tot_gap += miss
    by_form = {}
    for key, f in forms.items():
        und = np.where(f["v"] > 0, f["g"] / np.maximum(f["v"], 1e-9), 1.0)
        by_form[key] = dict(
            register=1 - (f["n"] * f["g"]).sum() / f["total"],
            firms_bid=(f["n"] * (und < 0.999)).sum() / f["count"],
            firms_20=(f["n"] * (und <= 0.2)).sum() / f["count"],
            value_bid=(f["n"] * f["v"] * (und < 0.999)).sum() / f["total"],
            value_20=(f["n"] * f["v"] * (und <= 0.2)).sum() / f["total"])
    return rows, tot_gap, by_form


if __name__ == "__main__":
    print("Table S4. Lower gap by firm value")
    for v in (5, 7.5, 10, 20, 50, 100, 1000, 10000):
        g = float(gap(np.array([float(v)]))[0])
        print(f"  ${v:>7,}M   gap ${g:5.1f}M   {100 * g / v:5.1f}% of value")

    rows, tot, by_form = run()
    print("\nTable S6. Aggregate lower gap by firm value (registered forms)")
    for lo, hi, share, miss in rows:
        label = f"${lo:g}M to ${hi:g}M" if hi < 1e9 else f"over ${lo:g}M"
        print(f"  {label:18s} share of value {100 * share:5.1f}%   "
              f"gap within group {100 * miss / share:5.1f}%   contributes {100 * miss:5.1f} points")
    print(f"  aggregate lower gap {100 * tot:.1f}%; register carries {100 * (1 - tot):.1f}%")
    reach = [r for r in rows if r[0] >= 7.5]
    big = [r for r in rows if r[0] >= 63]
    print(f"  firms that draw a bid: register carries {100 * (1 - sum(r[3] for r in reach) / sum(r[2] for r in reach)):.0f}%;"
          f" firms over $63M: {100 * (1 - sum(r[3] for r in big) / sum(r[2] for r in big)):.0f}%")
    names = dict(P="Partnerships", S="S corporations", C="Private C corporations (proxy)")
    for key, b in by_form.items():
        print(f"  {names[key]:32s} register {100 * b['register']:3.0f}%   firms drawing a bid {100 * b['firms_bid']:.2f}%"
              f" (value {100 * b['value_bid']:.0f}%)   firms within 20% {100 * b['firms_20']:.2f}% (value {100 * b['value_20']:.0f}%)")
    corp = (WEIGHTS["S"] * by_form["S"]["register"] + WEIGHTS["C"] * by_form["C"]["register"]) / (WEIGHTS["S"] + WEIGHTS["C"])
    print(f"  corporations together: register {100 * corp:.0f}%")

    print("\nTable S7. Sensitivity of the aggregate lower gap")
    for label, kw in (("baseline", {}), ("value = 6 x net income", dict(multiple=6.0)),
                      ("value = 14.3 x net income", dict(multiple=14.3)),
                      ("cost of a bid $0.1 million", dict(cost=0.1)),
                      ("finder's charge 1.2 percent", dict(rho=0.012)),
                      ("sole proprietorships 5 percent", dict(w=weights(0.05))),
                      ("sole proprietorships 10 percent", dict(w=weights(0.10))),
                      ("weights for operating businesses only", dict(w=dict(P=0.478, S=0.345, C=0.147)))):
        print(f"  {label:30s} {100 * run(**kw)[1]:.0f}%")

    bus, rate = 30.77, 0.025 * 0.07 / (0.07 + 0.025)      # SCF business equity ($ trillion); collection per dollar
    reg = sum(WEIGHTS.values())
    for r in (0.05, 0.07):
        print(f"\nupper edge at theta = 2.5%, kappa = 1%, r = {r:.0%}: {100 * np.log(1 + 0.01 * r / 0.025):.1f}%")
    up = np.log(1 + 0.01 * 0.07 / 0.025)
    print(f"a tax of 2.5% added to the income tax of the three forms, with no credit, would collect:"
          f" lower ${reg * (1 - tot) * bus * rate:.3f}T, full value ${reg * bus * rate:.3f}T, upper ${reg * (1 + up) * bus * rate:.3f}T")
    print(f"register share of all private business equity in the worst case: {reg * (1 - tot):.2f}")
    print(f"unlisted corporations, which owe the tax in full: {100 * WEIGHTS['C']:.1f}% of private business equity,"
          f" ${WEIGHTS['C'] * bus:.2f}T; worst-case register share under the proxy {100 * by_form['C']['register']:.0f}%")
