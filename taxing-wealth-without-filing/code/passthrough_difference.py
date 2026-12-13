# Historical calculation through v67. The current Section S6 uses valuation/recalculate.py.
"""What partnerships and S corporations would owe after the credit for their owners' income tax.

Reproduces the former Section S6.8 and Tables S9 and S10 of the Supplementary Appendix to
"Taxing Wealth Without Filing". Requires numpy and private_business_band.py (same folder).

The credit (paper, Section 2): a business taxed through its owners is in the base at 2.5 percent,
with the income tax that its owners pay on its profit for the year credited. Where the register
carries an equity value and 2.5 percent of it exceeds that income tax, the business pays the
difference.

Inputs
  Firm size     IRS Statistics of Income, tax year 2022. Partnerships by size of total assets:
                Table 15 (all), Table 16 (finance and insurance), Table 17 (real estate and rental
                and leasing). S corporations by size of business receipts: Corporation Income Tax
                Returns Complete Report, Table 3.2. Money amounts below are in $ thousands.
  Value         Operating partnerships (all sectors less finance and insurance and less real
                estate) and S corporations: 8 x net income, as in Section S6.3. Real estate
                partnerships: total assets times the equity share of real estate of nonfinancial
                noncorporate business in the Financial Accounts, 1 - 5,234.0 / 17,293.6 (table
                B.104, end of 2022). Finance and insurance partnerships are left out (memo line).
  Register      Worst case = value less the lower gap of Section S6.2; full = value.
  Owners' tax   Partnerships: 15.9 percent (Cooper et al. 2016, tax year 2011) of total income
                minus total deductions. S corporations: 23.1 percent (Goodman, White and Whitten
                2024, dollar-weighted, 2018-2021) of total net income.
  Price         The business pays y / (y + tau) of the pre-tax difference (paper, Section 7.1).
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import private_business_band as pb  # noqa: E402

TAU, Y = 0.025, 0.07
KEEP = Y / (Y + TAU)
T_P, T_S = 0.159, 0.231
MULT = 8.0
E_RE = 1 - 5234.0 / 17293.6
K = 1e3                                   # tables are in $ thousands

# Partnerships by size of total assets: zero or less, $1 under $1 million, $1-5 million, $5-10 million,
# $10-25 million, $25-50 million, $50-100 million, $100 million or more.
# n = number of partnerships; hist = historical total net income (loss); tot = total income (loss) minus total deductions.
ALL = {"n": [1157044, 2013279, 835854, 187374, 149998, 61113, 38737, 56787],
       "assets": [-125274057, 550222105, 1870928874, 1315652200, 2343769801, 2164772920, 2730109148, 41679949790],
       "hist": [44976406, 81767543, 90806582, 46260118, 58586095, 43081261, 55446856, 1069103780],
       "tot": [261654883, 216231082, 178861828, 91088440, 134900701, 86635066, 113964130, 1474656593]}
FINANCE = {"n": [68301, 155400, 85206, 35904, 36151, 20493, 16421, 34305],
           "assets": [-28322793, 38919918, 218387275, 261978573, 574495215, 735763599, 1168463495, 27911057228],
           "hist": [19630951, 11419099, 13917442, 11503918, 20809115, 21373107, 30463852, 587027572],
           "tot": [87267486, 42073942, 29388935, 18493278, 61276116, 49034861, 73565964, 1025095709]}
REAL_ESTATE = {"n": [497682, 976424, 561631, 111405, 80893, 28271, 14275, 11657],
               "assets": [-61943401, 347460411, 1244961892, 776693513, 1249808965, 994581500, 992929557, 5784613636],
               "hist": [-3254391, 16816999, 25150158, 10452931, -3980280, -16413692, -16813133, 29409037],
               "tot": [117760620, 91341624, 70523791, 30560730, 15246729, -854772, -869055, 87116736]}
OPERATING = {k: [a - f - r for a, f, r in zip(ALL[k], FINANCE[k], REAL_ESTATE[k])] for k in ALL}
ASSET_BOUNDS = [(1, 1e6), (1e6, 5e6), (5e6, 1e7), (1e7, 2.5e7), (2.5e7, 5e7), (5e7, 1e8), (1e8, None)]

# S corporations by size of business receipts: under $25,000, $25,000-100,000, $100,000-250,000, $250,000-500,000,
# $0.5-1 million, $1-2.5 million, $2.5-5 million, $5-10 million, $10-50 million, $50-250 million, $250 million or more.
# n = number of returns; ni = total net income (less deficit).
S_CORP = {"n": [1063343, 766556, 908665, 709039, 656675, 627774, 249525, 143385, 116110, 22589, 3041],
          "receipts": [4683910, 46785747, 150746595, 253821047, 467240288, 991024387, 859645781, 987262477,
                       2346819331, 2152423735, 2169137632],
          "ni": [37399695, 5424735, 28921571, 37993134, 52139343, 99661495, 81738580, 84838573, 189367455,
                 161160403, 136401564]}
RECEIPT_BOUNDS = [(1, 25e3), (25e3, 100e3), (100e3, 250e3), (250e3, 500e3), (500e3, 1e6), (1e6, 2.5e6),
                  (2.5e6, 5e6), (5e6, 10e6), (10e6, 50e6), (50e6, 250e6), (250e6, None)]


def grid(bounds, n, size, cap):
    """Firms on a grid of the size variable ($): a power law within each class, fitted to the class mean."""
    xs, ws, cls = [], [], []
    for j, ((lo, hi), nj, sj) in enumerate(zip(bounds, n, size)):
        hi = hi or cap
        a = pb.fit_exponent(lo, hi, sj / nj)
        x = np.exp(np.linspace(np.log(lo), np.log(hi), 4001))
        lx = np.log(x)
        w = x ** (-a)
        w = w / np.trapezoid(w, lx) * nj * np.gradient(lx)
        w *= nj / w.sum()
        xs.append(x)
        ws.append(w)
        cls.append(np.full(x.size, j))
    return np.concatenate(xs), np.concatenate(ws), np.concatenate(cls)


def collect(name, bounds, n, size, value, taxinc, rate, cap, cost=0.3, extra_value=0.0, extra_tax=0.0):
    """Class totals in dollars. Value and taxed income are spread within a class in proportion to size.
    extra_value and extra_tax are for the class with zero or negative assets, which has no size: it has no
    register value in the worst case and enters the full-value case as one block. Results in $ trillion."""
    n, size, value, taxinc = (np.asarray(a, float) for a in (n, size, value, taxinc))
    x, w, c = grid(bounds, n, size, cap)
    tot_size = np.array([(w * x)[c == j].sum() for j in range(len(bounds))])
    v = x * (np.maximum(value, 0) / tot_size)[c] / 1e6              # firm value, $ million
    tinc = x * (np.maximum(taxinc, 0) / tot_size)[c] / 1e6          # income taxed to owners, $ million
    g = np.minimum(pb.gap(np.maximum(v, 1e-9), cost), v)
    out = dict(group=name, firms=n.sum(), value=(w * v).sum() / 1e6 + extra_value / 1e12,
               owners_tax=rate * ((w * tinc).sum() / 1e6 + extra_tax / 1e12))
    for edge, r in (("worst", v - g), ("full", v)):
        diff = np.maximum(TAU * r - rate * tinc, 0.0)
        pays = diff > 0
        ex = KEEP * max(TAU * extra_value - rate * extra_tax, 0.0) / 1e12 if edge == "full" else 0.0
        out["register_" + edge] = (w * r).sum() / 1e6 + (extra_value / 1e12 if edge == "full" else 0.0)
        out["topup_" + edge] = KEEP * (w * diff).sum() / 1e6 + ex
        out["paying_" + edge] = w[pays].sum()
    out["bid_value"] = (w * v)[g < v * 0.999].sum() / 1e6
    return out


def tail(d, key):
    return [v * K for v in d[key][1:]]


def run(mult=MULT, e_re=E_RE, cap=3e11, t_p=T_P, t_s=T_S, cost=0.3, op_tax="tot"):
    res = [collect("S corporations", RECEIPT_BOUNDS, S_CORP["n"], [r * K for r in S_CORP["receipts"]],
                   [mult * v * K for v in S_CORP["ni"]], [v * K for v in S_CORP["ni"]], t_s, 1e11, cost)]
    d = OPERATING
    res.append(collect("Operating partnerships", ASSET_BOUNDS, d["n"][1:], tail(d, "assets"),
                       [mult * v for v in tail(d, "hist")], tail(d, op_tax), t_p, cap, cost,
                       extra_value=mult * max(d["hist"][0], 0) * K, extra_tax=max(d[op_tax][0], 0) * K))
    d = REAL_ESTATE
    res.append(collect("Real estate partnerships", ASSET_BOUNDS, d["n"][1:], tail(d, "assets"),
                       [e_re * v for v in tail(d, "assets")], tail(d, "tot"), t_p, cap, cost,
                       extra_tax=max(d["tot"][0], 0) * K))
    return res


def total(res, edge):
    return sum(r["topup_" + edge] for r in res)


if __name__ == "__main__":
    base = run()
    print("Table S9. Payments after the credit for the owners' income tax, tax year 2022 ($ trillion unless noted)")
    print(f"  {'':26s} {'value':>7s} {'register, worst case':>21s} {'owners tax now':>15s} {'pays, worst':>12s} {'pays, full':>11s} {'firms paying, worst':>20s}")
    for r in base:
        print(f"  {r['group']:26s} {r['value']:7.2f} {100 * r['register_worst'] / r['value']:20.0f}% {r['owners_tax']:15.3f} "
              f"{r['topup_worst']:12.3f} {r['topup_full']:11.3f} {r['paying_worst']:20,.0f}")
    print(f"  {'Total':26s} {'':7s} {'':21s} {'':15s} {total(base, 'worst'):12.3f} {total(base, 'full'):11.3f}")
    print(f"  value held by firms that draw a bid: " + ", ".join(f"{r['group']} {100 * r['bid_value'] / r['value']:.0f}%" for r in base))
    print(f"  2.5% of value = {100 * TAU * MULT:.0f}% of net income at a multiple of {MULT:.0f}; owners pay {100 * T_S:.1f}% (S corporations) "
          f"and {100 * T_P:.1f}% (partnerships)")
    re_ = base[2]
    print(f"  real estate partnerships: equity share {E_RE:.3f}; 2.5% of equity ${TAU * re_['value']:.3f}T against owners' tax ${re_['owners_tax']:.3f}T")
    print(f"  share of real estate partnerships in the total: worst {100 * re_['topup_worst'] / total(base, 'worst'):.0f}%, "
          f"full {100 * re_['topup_full'] / total(base, 'full'):.0f}%")
    print(f"  without real estate partnerships: worst ${total(base[:2], 'worst'):.3f}T, full ${total(base[:2], 'full'):.3f}T")

    print("\nTable S10. Sensitivity ($ trillion a year: worst case, full value)")
    for label, kw in (("baseline", {}), ("value = 6 x net income", dict(mult=6.0)), ("value = 10 x net income", dict(mult=10.0)),
                      ("value = 14.3 x net income (a 7 percent return)", dict(mult=14.3)),
                      ("real estate equity = 50 percent of assets", dict(e_re=0.5)),
                      ("real estate equity = 90 percent of assets", dict(e_re=0.9)),
                      ("partnership owners pay 12 percent", dict(t_p=0.12)), ("partnership owners pay 20 percent", dict(t_p=0.20)),
                      ("S corporation owners pay 15.2 percent", dict(t_s=0.152)),
                      ("operating partnerships: tax on historical net income", dict(op_tax="hist")),
                      ("cost of a bid $0.1 million", dict(cost=0.1)),
                      ("largest partnership $100 billion of assets", dict(cap=1e11)),
                      ("largest partnership $1 trillion of assets", dict(cap=1e12))):
        r = run(**kw)
        print(f"  {label:54s} {total(r, 'worst'):.3f}  {total(r, 'full'):.3f}")

    d = FINANCE
    fin = collect("Finance and insurance", ASSET_BOUNDS, d["n"][1:], tail(d, "assets"), tail(d, "assets"), tail(d, "tot"), T_P, 3e11,
                  extra_tax=max(d["tot"][0], 0) * K)
    print(f"\nmemo: finance and insurance partnerships, valued at total assets of ${fin['value']:.1f}T: owners' tax ${fin['owners_tax']:.3f}T, "
          f"would pay ${fin['topup_worst']:.3f}T (worst case) to ${fin['topup_full']:.3f}T (full value)")
    for name, d in (("all partnerships", ALL), ("finance and insurance", FINANCE), ("real estate", REAL_ESTATE), ("operating", OPERATING)):
        print(f"  {name:24s} returns {sum(d['n']):>9,}  assets ${sum(d['assets']) / 1e9:6.2f}T  historical net income ${sum(d['hist']) / 1e9:5.3f}T  "
              f"income minus deductions ${sum(d['tot']) / 1e9:5.3f}T")
    print(f"  S corporations           returns {sum(S_CORP['n']):>9,}  receipts ${sum(S_CORP['receipts']) / 1e9:5.2f}T  total net income ${sum(S_CORP['ni']) / 1e9:5.3f}T")
