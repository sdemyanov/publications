# Numbers for the three classes of Table 2 of the paper: real property, where the existing property
# tax is credited, and the equity of corporations that pay the corporate income tax, listed or
# unlisted, for which the value tax replaces that tax.
# Businesses taxed through their owners are in the base as well, with their owners' income tax
# credited; what they owe after the credit is computed in valuation/recalculate.py. Listed real
# estate investment trusts and publicly traded partnerships are among them and are left out here.
y, t = 0.07, 0.025
c = t * y / (y + t)                      # collection per dollar of pre-tax value when the tax is added
RE, EQ, BUS, FUND, MORT = 40.16, 11.04, 30.77, 14.46, 13.16
NW, ASSETS, GDP = 139.11, 155.77, 25.74
share_C = 3.0 / (5.3 + 3.0 + 20.2)       # private C corporations in SCF private business equity
UC = share_C * BUS
M_ALL, T = 40.3, 0.425                   # listed domestic companies, end of 2022 (World Bank); corporate income tax receipts, FY2022 (CBO)
REIT = 1.271                             # listed real estate investment trusts, end of 2022 (Nareit 2023)
PTP = 0.35 * 0.56                        # energy infrastructure partnerships, end of 2023 (Morris 2024)
M = M_ALL - REIT - PTP                   # listed corporations that pay the corporate income tax
k_stat = 0.21
k_eff = T / (y * M + T)
print(f"private C share {share_C:.4f}; unlisted corporations ${UC:.2f}T; effective corporate rate {k_eff:.4f}")
print(f"listed corporations ${M:.2f}T = ${M_ALL}T - REITs ${REIT}T - partnerships ${PTP:.3f}T; left out {100*(REIT+PTP)/M_ALL:.1f}% of listed value, REITs alone {100*REIT/M_ALL:.1f}%; collection forgone if added ${(REIT+PTP)*c:.3f}T; household EQ share ${EQ*(REIT+PTP)/M_ALL:.2f}T = {100*EQ*(REIT+PTP)/M_ALL/NW:.2f}% of net worth")
base = RE + EQ + UC
print(f"baseline base ${base:.2f}T = {100*base/NW:.1f}% of net worth, {100*base/ASSETS:.1f}% of assets; lower bound {100*(RE+EQ)/NW:.1f}%; with funds ${base+FUND:.2f}T = {100*(base+FUND)/NW:.1f}% / {100*(base+FUND)/ASSETS:.1f}%")
print("\nTable B3 (tax added): rate, price change, collection % of value, $T on base, % GDP")
for r in (0.005, 0.01, 0.015, 0.02, 0.025, 0.03):
    cr = r * y / (y + r)
    print(f"  {100*r:.1f}  {-100*r/(y+r):6.1f}  {100*cr:.2f}  {cr*base:.2f}  {100*cr*base/GDP:.1f}")
lift = lambda k: 1 / (1 - k)
price = lambda k: y / ((1 - k) * (y + t)) - 1
print(f"\nprice change under replacement: statutory {100*price(k_stat):.1f}%, effective {100*price(k_eff):.1f}%; added {100*(y/(y+t)-1):.1f}%")
rows = {
 "Real property":          (RE * c, RE * c, (RE + MORT) * c, (RE + MORT) * c),
 "Listed corporations":    (EQ * c * lift(k_eff), EQ * c * lift(k_stat), M * c * lift(k_eff), M * c * lift(k_stat)),
 "Unlisted corporations":  (0.0, UC * c * lift(k_stat), 0.0, UC * c * lift(k_stat)),
}
tot = [0, 0, 0, 0]
for n, v in rows.items():
    print(f"  {n:22s} household {v[0]:.3f}-{v[1]:.3f}   all holders {v[2]:.3f}-{v[3]:.3f}")
    tot = [a + b for a, b in zip(tot, v)]
print(f"  {'Total':22s} household {tot[0]:.3f}-{tot[1]:.3f}   all holders {tot[2]:.3f}-{tot[3]:.3f}")
print(f"  net of corporate tax replaced: {tot[2]-T:.3f}-{tot[3]-T:.3f}; % GDP household {100*tot[0]/GDP:.1f}-{100*tot[1]/GDP:.1f}, all {100*tot[2]/GDP:.1f}-{100*tot[3]/GDP:.1f}, net {100*(tot[2]-T)/GDP:.1f}-{100*(tot[3]-T)/GDP:.1f}")
print(f"  unlisted corporations at effective rate: {UC*c*lift(k_eff):.3f}; without lift {UC*c:.3f}")
loss_re = (t / (y + t)) * (RE + MORT)   # the price falls on the full value; mortgage debt is fixed in dollars
print(f"\none-time loss: real property ${loss_re:.1f}T on full value ${RE+MORT:.2f}T = {100*loss_re/RE:.0f}% of owners' equity ${RE:.2f}T; listed household ${-price(k_stat)*EQ:.1f}-{-price(k_eff)*EQ:.1f}T; unlisted ${-price(k_stat)*UC:.1f}-{-price(k_eff)*UC:.1f}T; corporate stock held directly ${-price(k_stat)*(EQ+UC):.2f}-{-price(k_eff)*(EQ+UC):.2f}T; total ${loss_re - price(k_stat)*(EQ+UC):.1f}-{loss_re - price(k_eff)*(EQ+UC):.1f}T; all listed ${-price(k_stat)*M:.1f}-{-price(k_eff)*M:.1f}T")
# Real property under the minimum: the existing property tax on a parcel counts toward 2.5 percent of its value.
# With an existing rate t0 < t the value becomes V(0)(y+t0)/(y+t): the price falls by (t-t0)/(y+t) and the
# addition to collections is V(0) y (t-t0)/(y+t), the share 1 - t0/t of what the tax collects when added in full.
# 2023 American Community Survey: $352.3 billion of real estate taxes on owner-occupied homes worth $38.8 trillion (Wade 2024).
t0 = 352.3 / 38800.0
cf = y * (t - t0) / (y + t)
fall_f = (t - t0) / (y + t)
corp = [tot[2] - (RE + MORT) * c, tot[3] - (RE + MORT) * c]          # corporate rows, all holders
corp_h = [tot[0] - RE * c, tot[1] - RE * c]                          # corporate rows, household holdings
print(f"\nminimum on real property: existing rate {100*t0:.3f}%, price change -{100*fall_f:.1f}%, addition {100*cf:.3f}% of value (share {cf/c:.3f} of the added tax)")
print(f"  real property: household {RE*cf:.3f}, all holders {(RE+MORT)*cf:.3f}, mortgaged part {MORT*cf:.3f}")
print(f"  total: household {corp_h[0]+RE*cf:.3f}-{corp_h[1]+RE*cf:.3f}, all holders {corp[0]+(RE+MORT)*cf:.3f}-{corp[1]+(RE+MORT)*cf:.3f}")
net_f = [corp[0] + (RE + MORT) * cf - T, corp[1] + (RE + MORT) * cf - T]
print(f"  net addition {net_f[0]:.3f}-{net_f[1]:.3f}; corporate rows less the corporate tax replaced {corp[0]-T:.3f}-{corp[1]-T:.3f}; real property share {100*(RE+MORT)*cf/net_f[1]:.0f}-{100*(RE+MORT)*cf/net_f[0]:.0f}%")
print(f"  % GDP: household {100*(corp_h[0]+RE*cf)/GDP:.1f}-{100*(corp_h[1]+RE*cf)/GDP:.1f}, all holders {100*(corp[0]+(RE+MORT)*cf)/GDP:.1f}-{100*(corp[1]+(RE+MORT)*cf)/GDP:.1f}, net {100*net_f[0]/GDP:.1f}-{100*net_f[1]/GDP:.1f}")
print(f"  real property in the household total: {100*RE*cf/(corp_h[1]+RE*cf):.0f}-{100*RE*cf/(corp_h[0]+RE*cf):.0f}%")
loss_f = fall_f * (RE + MORT)
print(f"  one-time loss on real property ${loss_f:.1f}T = {100*loss_f/RE:.0f}% of owners' equity; total with corporate stock held directly ${loss_f - price(k_stat)*(EQ+UC):.1f}-{loss_f - price(k_eff)*(EQ+UC):.1f}T")
for name, per1000 in (("Illinois", 18.25), ("Hawaii", 3.18), ("Monroe County, New York", 26.27)):
    r0 = per1000 / 1000
    print(f"  {name}: existing rate {100*r0:.2f}%, price change -{100*max(0, t-r0)/(y+t):.1f}%")
yy = 0.05
print(f"  with a current yield of 5%: added tax price -{100*t/(yy+t):.0f}%, collects {100*t*yy/(yy+t):.2f}%; minimum price -{100*(t-t0)/(yy+t):.0f}%, adds {100*yy*(t-t0)/(yy+t):.2f}%")
print(f"added to the profit tax, all listed: value tax {M*c:.3f} + profit tax {T} = {M*c+T:.3f}")
for g in (0.03, 0.05):
    print(f"growth {g}: replaced {100*((y-g)/((1-k_stat)*(y-g+t))-1):.0f}%, added {100*((y-g)/(y-g+t)-1):.0f}%, share of profit {100*t/(y-g+t):.0f}%")

# Table 4: issuer exit when the tax replaces the corporate income tax (foreign profit tax 21 percent)
print("\nTable 4: growth, premium that keeps the firm at 2.5%, indifference rate at premium 16.5% and 37%; same if the tax is added")
for g in (0.0, 0.03, 0.05):
    need = (1 - k_stat) * (y - g + t) / (y - g) - 1
    ind = [(y - g) * ((1 + p) / (1 - k_stat) - 1) for p in (0.165, 0.37)]
    print(f"  g={g:.2f}: premium {100*need:.1f}%; indifferent at {100*ind[0]:.2f}% / {100*ind[1]:.2f}%;"
          f" added: premium {100*t/(y-g):.1f}%, indifferent at {100*0.165*(y-g):.2f}% / {100*0.37*(y-g):.2f}%")

# unlisted corporations on the Financial Accounts value (L.224, line 53, end of 2022)
UC_FA = 1.9484
print(f"\nunlisted corporations, Financial Accounts ${UC_FA:.2f}T: upper end {UC_FA*c*lift(k_stat):.3f} (survey value {UC*c*lift(k_stat):.3f});"
      f" baseline with it ${RE+EQ+UC_FA:.2f}T = {100*(RE+EQ+UC_FA)/NW:.1f}% of net worth")
print(f"real property share of the net addition: {100*(RE+MORT)*c/(tot[3]-T):.0f}-{100*(RE+MORT)*c/(tot[2]-T):.0f}%")

# partial exit: only the share m of the firm's value changes tax regime, the premium is lost on the whole firm
print("\npartial exit, growth 3%: premium that keeps the firm = m x full threshold")
full = (1 - k_stat) * (y - 0.03 + t) / (y - 0.03) - 1
for m_ in (1.0, 0.5, 0.25):
    print(f"  m={m_:.2f}: {100*m_*full:.1f}%")
print(f"  at a premium of 16.5% the firm leaves only if m > {100*0.165/full:.1f}%")
print(f"  share of profit taken by the value tax: level {100*t/(y+t):.0f}%, growth 3% {100*t/(y-0.03+t):.0f}%")

# Sections 7.2 and 7.3: listed corporations when profit grows, with the assumed corporate rates held fixed,
# and the share of their value that can leave before collections fall to the corporate income tax replaced
print("\nlisted corporations with real profit growth g (corporate rates held at the effective and statutory values):")
for g in (0.0, 0.03):
    vals = [M * (y - g) / ((1 - k) * (y - g + t)) for k in (k_eff, k_stat)]
    cols = [t * v for v in vals]
    print(f"  g={g:.2f}: value ${vals[0]:.1f}-{vals[1]:.1f}T; collection ${cols[0]:.3f}-{cols[1]:.3f}T;"
          f" less the corporate income tax ${cols[0]-T:.3f}-{cols[1]-T:.3f}T;"
          f" share that can leave {100*(1-T/t/vals[0]):.1f}-{100*(1-T/t/vals[1]):.1f}%")
print(f"  break-even base at a rate of {100*t:.1f}%: ${T/t:.1f}T;"
      f" corporate rate implied by the same receipts if profit grows 3%: {T/((y-0.03)*M+T):.3f}")

# Appendix B, Table B1: the scenario that adds businesses taxed through their owners (all of BUS).
all_business = RE + EQ + BUS
print(f"\nall private business: ${all_business:.2f}T, {100*all_business/NW:.1f}% of net worth, {100*all_business/ASSETS:.1f}% of assets")

# Supplementary Appendix S6.9, Table S11: the tax due over T years as a share of the proceeds of a financing
# round in which a fraction d of the equity is sold, tau * T / d. Median fractions sold are from Carta
# (Walker 2026): software companies, more than 1,000 rounds in the six months before July 2026.
T_YEARS = 2
print(f"\nventure financing: the tax over {T_YEARS} years equals the proceeds when d = {100 * t * T_YEARS:.0f}% of the equity is sold")
for stage, d in (("Seed", 0.18), ("Series A", 0.18), ("Series B", 0.12), ("Series C (upper bound on d)", 0.10), ("Series D", 0.08)):
    print(f"  {stage:28s} sells {100 * d:4.0f}%: tax is {100 * t * T_YEARS / d:.1f}% of proceeds")
print(f"  example: $100M raised at $1B post-money, tax over two years ${t * T_YEARS * 1000:.0f}M; raising ${100 + t * T_YEARS * 1000:.0f}M at $1B sells {(100 + t * T_YEARS * 1000) / 10:.0f}%")
print(f"  scale: 2.5% of $9.4T is ${t * 9.4 * 1000:.0f}B a year (PitchBook 2026, first quarter of 2026)")

# Section 7.2, "Capitalization across claims": a charge tau*A on an asset that a corporation holds lowers the
# value of its equity by tau*A/(y-g+tau), so collections rise by tau*A*(y-g)/(y-g+tau). The share of the
# asset-level charge offset by the lower equity tax is tau/(y-g+tau).
print("\ncapitalization across claims: share of an asset-level charge offset by the lower tax on equity")
for g in (0.0, 0.03, 0.05):
    print(f"  growth {100 * g:.0f}%: offset {100 * t / (y - g + t):.1f}%, net addition {100 * t * (y - g) / (y - g + t):.2f}% of the asset's value")

# Introduction: the compliance burden of corporate income tax reporting implied by the IRS estimates in the
# Instructions for Form 1120 (2025), table for taxable corporations: 2.3 million returns, 90 hours,
# $8,600 out of pocket and $15,700 of monetized burden on average.
returns_m, hours, cost, burden = 2.3, 90, 8600, 15700
print(f"\ncorporate income tax compliance burden: {returns_m * hours:.0f} million hours, "
      f"${returns_m * cost / 1000:.1f}B out of pocket, ${returns_m * burden / 1000:.1f}B monetized burden a year")

# Supplement S1.5, scale relative to personal income tax. Table S9 uses the 80% start.
from pathlib import Path
import csv
with (Path(__file__).resolve().parents[1] / "valuation" / "results" / "scenarios.csv").open() as source:
    topup = next(float(row["v66_bn"]) / 1000 for row in csv.DictReader(source) if row["case"] == "start80")
IIT = 2.632
for label, other in [("Corporate replacement", 0), ("With business top-ups", topup),
                     ("Including property minimum", topup + (RE + MORT)*cf)]:
    lo, hi = [x-T+other for x in corp]
    print(f"{label}: ${lo:.3f}-${hi:.3f}T = {100*lo/IIT:.1f}-{100*hi/IIT:.1f}% of individual income tax receipts")

# Unlisted corporations when the register carries no value: the firm pays neither the corporate
# income tax nor the value tax, so its price rises by k/(1-k). Table 2's price column for that row
# runs from the fall at full assessment to this rise.
rise = lambda k: 1 / (1 - k) - 1
print(f"\nunlisted corporations, price change: full assessment {100*price(k_stat):.1f}% to {100*price(k_eff):.1f}%; "
      f"no value on the register +{100*rise(k_eff):.1f}% to +{100*rise(k_stat):.1f}%")
print(f"one-time change in directly held corporate stock: listed -${-price(k_stat)*EQ:.2f}T to -${-price(k_eff)*EQ:.2f}T; "
      f"unlisted at full assessment -${-price(k_stat)*UC:.2f}T to -${-price(k_eff)*UC:.2f}T, "
      f"with no value on the register +${rise(k_eff)*UC:.2f}T to +${rise(k_stat)*UC:.2f}T")
# Lower end of the federal balance when listed corporations pay only part of the corporate income
# tax receipts (nothing collected from unlisted corporations). Illustrative shares, not estimates.
for share in (1.0, 0.8, 0.6):
    print(f"listed corporations pay {100*share:.0f}% of receipts: effective rate {100*share*T/(y*M+share*T):.1f}%, "
          f"net addition ${t*(y*M+share*T)/(y+t)-T:.3f}T")
