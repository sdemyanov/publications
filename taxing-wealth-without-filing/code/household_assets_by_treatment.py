"""What each class of household assets bears (Table 3 of the paper), and the inflation record.

Sources, all for the end of 2022, $ billion:
  Financial Accounts of the United States (Z.1), Board of Governors of the Federal Reserve System
    table B.101.h, households, release of March 19, 2026 (the vintage of Table B2 of the paper)
    table B.101.e, households and nonprofit organizations, release of January 9, 2026
    table B.104, nonfinancial noncorporate business, release of January 9, 2026
  The January 2026 release is the last that reports 2022 in the two quarterly tables.
Price index: Bureau of Economic Analysis, PCE chain-type price index (FRED series PCEPI, 2017=100).
"""
from math import exp, log

# B.101.h, households
TOTAL = 154102.9
REAL_ESTATE, DURABLES = 41955.9, 7639.3
DEPOSITS = 4285.3 + 9974.1 + 2922.8            # checkable, time and savings, money market funds
DEBT, LOANS, LIFE, MISC = 4208.1, 1143.0, 1987.1, 1525.3
EQUITY_AND_FUNDS = 34192.3                     # corporate equities and mutual fund shares
PENSIONS = 28313.4
NONCORP_EQUITY = 15956.4                       # equity in noncorporate business

# B.101.e, holdings through funds and retirement accounts
FUND_DEBT, FUND_EQUITY = 2728.6, 6754.5        # through mutual funds
RET_EQUITY = 1398.2 + 4858.1 + 402.9 + 98.8    # life insurers, private DC plans, Thrift Savings Plan, state and local
RET_DEBT = 388.8 + 1659.4 + 29.9 + 39.9

# B.104, nonfinancial noncorporate business
NC_ASSETS, NC_REAL_ESTATE, NC_MORTGAGES = 27855.6, 17293.6, 5234.0
NC_TANGIBLE = 1084.8 + 412.9 + 311.0           # equipment, intellectual property products, inventories

nc_real_estate_net = NC_REAL_ESTATE - NC_MORTGAGES
nc_financial_net = NONCORP_EQUITY - nc_real_estate_net - NC_TANGIBLE

rows = [
    ("Real estate owned directly", REAL_ESTATE, "tax on the title, property tax credited"),
    ("Real estate of noncorporate businesses, net of their mortgages", nc_real_estate_net, "tax on the title, property tax credited"),
    ("Corporate stock, direct and through funds and retirement accounts",
     EQUITY_AND_FUNDS - FUND_DEBT + RET_EQUITY, "tax, at the issuer"),
    ("Deposits, bonds, loans and other fixed-dollar claims",
     DEPOSITS + DEBT + LOANS + LIFE + MISC + FUND_DEBT + RET_DEBT + nc_financial_net, "inflation"),
    ("Other pension entitlements", PENSIONS - RET_EQUITY - RET_DEBT, "mixed"),
    ("Equipment, software and inventories of noncorporate businesses", NC_TANGIBLE, "tax on the equity, owners' income tax credited"),
    ("Consumer durables", DURABLES, "tax where independently registered and assessed"),
]

if __name__ == "__main__":
    total = sum(v for _, v, _ in rows)
    for name, v, what in rows:
        print(f"{name:68s} {v / 1000:6.1f}  {100 * v / TOTAL:5.1f}%  {what}")
    print(f"{'Total':68s} {total / 1000:6.1f}  {100 * total / TOTAL:5.1f}%   (table total {TOTAL / 1000:.1f})")

    stock = rows[2][1]
    taxed = REAL_ESTATE + nc_real_estate_net + stock
    print(f"\nreal estate {100 * (REAL_ESTATE + nc_real_estate_net) / TOTAL:.1f}%, stock {100 * stock / TOTAL:.1f}%,"
          f" tax reaches {100 * taxed / TOTAL:.1f}%")
    # Three groups of shares in the stock row differ from the rest: for the first and the third the owners'
    # income tax is credited, and the second is outside the base (Financial Accounts, table L.224,
    # release of January 9, 2026, end of 2022, $ billion):
    #   closely held S corporations, line 52;
    #   shares issued abroad, line 30, as a share of what U.S. residents hold, line 31 less line 49
    #   (the accounts do not give the share for households alone; it is assumed equal);
    #   listed real estate investment trusts and partnerships, 3.6 percent of listed value.
    S_CORP, FOREIGN, ALL_HOLDINGS, HELD_BY_FOREIGNERS = 6253.8, 10132.0, 65308.6, 10801.2
    foreign_share = FOREIGN / (ALL_HOLDINGS - HELD_BY_FOREIGNERS)
    covered_stock = (stock - S_CORP - foreign_share * stock) * (1 - 0.036)
    lower = REAL_ESTATE + nc_real_estate_net + covered_stock
    print(f"shares issued abroad: {100 * foreign_share:.1f}% of ${(ALL_HOLDINGS - HELD_BY_FOREIGNERS) / 1000:.1f}T held by U.S. residents")
    print(f"without S corporations, foreign issuers and listed pass-throughs: {100 * lower / TOTAL:.1f}%")
    print(f"same with S corporations at $5.3T (Survey of Consumer Finances, 2017): "
          f"{100 * (REAL_ESTATE + nc_real_estate_net + (stock - 5300.0 - foreign_share * stock) * (1 - 0.036)) / TOTAL:.1f}%")
    print(f"real estate share of noncorporate business assets: {100 * NC_REAL_ESTATE / NC_ASSETS:.1f}%"
          f" (${NC_REAL_ESTATE / 1000:.1f}T of ${NC_ASSETS / 1000:.1f}T); equity ${NONCORP_EQUITY / 1000:.1f}T")

    # The comparison set of Section 7.1: household assets other than consumer durables (the accounts do not
    # show what part of them is independently registered and assessed) and shares
    # issued abroad (their issuers are taxed by another country). The first lines keep the count of earlier
    # versions, in which businesses taxed through their owners were set apart; the block below gives the count by
    # membership in the base.
    fixed, pensions, tangible, durables = rows[3][1], rows[4][1], rows[5][1], rows[6][1]
    foreign = foreign_share * stock
    listed_pass_through = 0.036 * (stock - S_CORP - foreign)
    reached = lower + listed_pass_through
    through_owners = S_CORP + tangible                      # S corporations; equipment and inventories
    universe = TOTAL - foreign - durables
    print(f"\ncomparison set: ${universe / 1000:.1f}T "
          f"(without foreign shares {100 * foreign / TOTAL:.1f}% and durables {100 * durables / TOTAL:.1f}% of all assets)")
    print(f"  tax {100 * reached / universe:.1f}%, inflation {100 * fixed / universe:.1f}%, pension promises {100 * pensions / universe:.1f}%,"
          f" together {100 * (reached + fixed + pensions) / universe:.1f}%; taxed through owners {100 * through_owners / universe:.1f}%")
    print(f"  listed trusts and partnerships: ${listed_pass_through / 1000:.2f}T; without them tax {100 * lower / universe:.1f}%,"
          f" together {100 * (lower + fixed + pensions) / universe:.1f}%")
    with_foreign = TOTAL - durables
    print(f"  with shares issued abroad kept in the comparison (${with_foreign / 1000:.1f}T): tax {100 * reached / with_foreign:.1f}%,"
          f" together {100 * (reached + fixed + pensions) / with_foreign:.1f}%")

    # The same set by membership in the base (Section 2 of the paper). Every class in the base is taxed at the one
    # statutory rate; the classes differ in the existing tax. Corporations: the tax replaces the corporate income
    # tax. Real property: the property tax on the parcel is credited. Businesses taxed through their owners
    # (S corporations, listed trusts and partnerships, noncorporate businesses): the owners' income tax is credited.
    corporations = covered_stock
    real_property = REAL_ESTATE + nc_real_estate_net
    through_owners_all = S_CORP + listed_pass_through + tangible
    in_base = corporations + real_property + through_owners_all
    print(f"\n  in the base: {100 * in_base / universe:.1f}% "
          f"(corporations {100 * corporations / universe:.1f}%, real property {100 * real_property / universe:.1f}%,"
          f" businesses taxed through owners {100 * through_owners_all / universe:.1f}%);"
          f" with inflation and pension promises {100 * (in_base + fixed + pensions) / universe:.1f}%")
    print(f"  with shares issued abroad kept in the comparison: {100 * (in_base + fixed + pensions) / with_foreign:.1f}%;"
          f" of all household assets: {100 * (in_base + fixed + pensions) / TOTAL:.1f}%")
    # A business that an individual carries on without an entity is in the base but on no register,
    # so it is not covered (Section 2 of the paper). Table B.104 does not separate such businesses from
    # partnerships. Their real estate is taxed on the title either way; their equipment, software and inventories
    # are at most the whole of the noncorporate item, which gives a lower bound on what the base and inflation cover.
    covered_low = in_base + fixed + pensions - tangible
    print(f"  businesses without an entity: at most ${tangible / 1000:.1f}T, {100 * tangible / universe:.1f}% of the set;"
          f" the base and inflation cover {100 * covered_low / universe:.1f}% to {100 * (in_base + fixed + pensions) / universe:.1f}%"
          f" of the set, and {100 * covered_low / with_foreign:.1f}% to {100 * (in_base + fixed + pensions) / with_foreign:.1f}%"
          f" with shares issued abroad kept in")
    # Unlisted businesses are taxed on the value that the register carries under open refusal: closely held
    # C corporations ($1.95T, all holders, table L.224 as cited in Appendix B.1 of the paper), S corporations,
    # and noncorporate businesses apart from their real estate (an upper count, for the reason just given).
    CLOSELY_HELD_C = 1950.0
    unlisted = CLOSELY_HELD_C + S_CORP + tangible
    print(f"  unlisted businesses valued by open refusal: up to ${unlisted / 1000:.1f}T, {100 * unlisted / universe:.1f}% of the set"
          f" (C corporations {100 * CLOSELY_HELD_C / universe:.1f}%, S corporations {100 * S_CORP / universe:.1f}%,"
          f" noncorporate apart from real estate {100 * tangible / universe:.1f}%)")


    pce = {"2012-01": 93.894, "2020-01": 104.490, "2026-10": 132.703}
    rate = lambda a, b, years: 100 * (exp(log(pce[b] / pce[a]) / years) - 1)
    print(f"\nPCE price index, average annual change: Jan 2012 to Oct 2026 {rate('2012-01', '2026-10', 14.75):.1f}%,"
          f" Jan 2012 to Jan 2020 {rate('2012-01', '2020-01', 8):.1f}%, Jan 2020 to Oct 2026 {rate('2020-01', '2026-10', 6.75):.1f}%")
