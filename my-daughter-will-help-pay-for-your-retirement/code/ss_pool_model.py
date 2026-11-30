"""Social Security pool: share of OASI contributions left undirected if every worker with a living parent aged 65+ directs 90%."""
import numpy as np
from math import erf, sqrt, log, exp

# ---------- Inputs (2025 US data unless noted) ----------
# BLS CPS 2025 employed by age (thousands)
emp = {'16-19':5551,'20-24':14347,'25-34':36276,'35-44':37036,'45-54':32304,'55-64':26605,'65+':11374}
# Relative mean annual earnings per worker by age (assumption; shape of BLS/SSA age-earnings profile)
rel = {'16-19':0.25,'20-24':0.55,'25-34':0.95,'35-44':1.20,'45-54':1.25,'55-64':1.15,'65+':0.85}

def earn_weights(rel=rel):
    tot = sum(emp[b]*rel[b] for b in emp)
    return {b: emp[b]*rel[b]/tot for b in emp}, tot

# ---------- Social Security directed vs pool ----------
# SSA 2023 period life table (2026 TR): lives at exact ages
ages = [30,60,65,70,75,80,85,90,95,100]
lm = [97162,84544,79084,71916,62797,50785,35529,19063,6333,999]
lf = [98513,91080,87399,82374,75248,64606,49469,30504,12612,2758]
def surv(x, l):  # survival from 30 to x, log-linear interp
    if x<=30: return 1.0
    if x>=100: return l[-1]/l[0]*0.5**((x-100)/3)
    return exp(np.interp(x, ages, np.log(l)))/l[0]

def p_eligible(a, elig=65, mu_m=27, sd_m=5.5, mu_f=30, sd_f=6.0):
    gm = np.arange(15,46); wm = np.exp(-0.5*((gm-mu_m)/sd_m)**2); wm/=wm.sum()
    gf = np.arange(15,56); wf = np.exp(-0.5*((gf-mu_f)/sd_f)**2); wf/=wf.sum()
    pm = sum(w*(surv(a+g,lf) if a+g>=elig else 0) for g,w in zip(gm,wm))
    pf = sum(w*(surv(a+g,lm) if a+g>=elig else 0) for g,w in zip(gf,wf))
    return 1-(1-pm)*(1-pf)

bands = {'16-19':range(16,20),'20-24':range(20,25),'25-34':range(25,35),'35-44':range(35,45),
         '45-54':range(45,55),'55-64':range(55,65),'65+':range(65,75)}
def directed_share(elig=65, take=0.90):
    w,_ = earn_weights()
    return take*sum(w[b]*np.mean([p_eligible(a,elig) for a in bands[b]]) for b in bands)

contrib = 1130.729e9  # OASI net payroll contributions 2025
for elig in (62,65,67):
    d = directed_share(elig)
    pool = (1-d)*contrib
    print(f"SS elig age {elig}: directed {d:.1%}, pool {1-d:.1%} = ${pool/1e9:,.0f}B; "
          f"per retired worker (53.6M) ${pool/53.6e6/12:,.0f}/mo; incl. dependents (56.4M) ${pool/56.4e6/12:,.0f}/mo")
print("P(eligible parent) by age:", {a: round(p_eligible(a),2) for a in (30,35,40,45,50,55,60,65)})
print("100k worker directs up to:", 0.9*0.106*100000)
