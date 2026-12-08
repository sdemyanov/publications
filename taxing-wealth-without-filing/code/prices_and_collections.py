# Numbers for the design in which the value tax covers real property and the equity of corporations
# that pay the corporate income tax, listed or unlisted, and replaces that tax for them.
# Listed real estate investment trusts and publicly traded partnerships pay no corporate income tax
# and are outside the base.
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
print("\nTable 2 (tax added): rate, price change, collection % of value, $T on base, % GDP")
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
loss_re = (t / (y + t)) * RE
print(f"\none-time loss: real property ${loss_re:.1f}T (gross of mortgages ${(t/(y+t))*(RE+MORT):.1f}T); listed household ${-price(k_stat)*EQ:.1f}-{-price(k_eff)*EQ:.1f}T; unlisted ${-price(k_stat)*UC:.1f}-{-price(k_eff)*UC:.1f}T; total ${loss_re - price(k_stat)*(EQ+UC):.1f}-{loss_re - price(k_eff)*(EQ+UC):.1f}T; all listed ${-price(k_stat)*M:.1f}-{-price(k_eff)*M:.1f}T")
print(f"added to the profit tax, all listed: value tax {M*c:.3f} + profit tax {T} = {M*c+T:.3f}")
for g in (0.03, 0.05):
    print(f"growth {g}: replaced {100*((y-g)/((1-k_stat)*(y-g+t))-1):.0f}%, added {100*((y-g)/(y-g+t)-1):.0f}%, share of profit {100*t/(y-g+t):.0f}%")

# Table 5: issuer exit when the tax replaces the corporate income tax (foreign profit tax 21 percent)
print("\nTable 5: growth, premium that keeps the firm at 2.5%, indifference rate at premium 16.5% and 37%; same if the tax is added")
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
