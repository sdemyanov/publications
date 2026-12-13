"""Size inputs from TWWF 3ec6aed. Private firms in IRS Integrated Business Data 2003
and IRS partnership/corporate tables 2022. Only the data and size fits are reused.
See README for units and references. Normalize quadrature to exact class counts."""
import numpy as np
from functools import lru_cache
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


@lru_cache(None)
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
        w[[0,-1]] *= .5
        w *= n / w.sum()
        if cap_sales:
            w = np.where(x * SCALE <= cap_sales, w, 0.0)
        values.append(margin * x * multiple * SCALE / 1e6)
        counts.append(w)
    return np.concatenate(values), np.concatenate(counts)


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
        a = fit_exponent(lo, hi, sj / nj)
        x = np.exp(np.linspace(np.log(lo), np.log(hi), 4001))
        lx = np.log(x)
        w = x ** (-a)
        w = w / np.trapezoid(w, lx) * nj * np.gradient(lx)
        w[[0,-1]] *= .5
        w *= nj / w.sum()
        xs.append(x)
        ws.append(w)
        cls.append(np.full(x.size, j))
    return np.concatenate(xs), np.concatenate(ws), np.concatenate(cls)


def tail(d, key):
    return [v * K for v in d[key][1:]]
