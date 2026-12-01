"""Earnings tax + family payment, computed on SCF 2025 family-level data.
Usage: python3 scf_model.py SCFP2025.csv roster.csv
roster.csv = y1, x5910 (living children elsewhere), household roster relationship/age (x108..x228) from p25i6.dta"""
import sys, numpy as np, pandas as pd
s = pd.read_csv(sys.argv[1], usecols=['Y1','WGT','AGE','MARRIED','OCCAT1','WAGEINC','BUSSEFARMINC','NETWORTH','RETQLIQ','HOUSES','MRTHEL'])
r = pd.read_csv(sys.argv[2])
rel=['x108','x114','x120','x126','x132','x202','x208','x214','x220','x226']
age=['x110','x116','x122','x128','x134','x204','x210','x216','x222','x228']
R = r[rel].values; A = r[age].values
r['kids_u18'] = ((R==4)&(A<18)).sum(1)
r['kids_home'] = (R==4).sum(1)
r['kids_else'] = r.x5910.clip(lower=0)
d = s.merge(r[['y1','kids_u18','kids_home','kids_else']], left_on='Y1', right_on='y1')
w = d.WGT.values
E = (d.WAGEINC.clip(lower=0)+d.BUSSEFARMINC.clip(lower=0)).values
K = d.kids_u18.values
C = (d.kids_home + d.kids_else).values          # children ever (living), incl. step/adopted
NW = d.NETWORTH.values; RET = d.RETQLIQ.values
tot = np.sum(w*E)
print(f"families {w.sum()/1e6:.1f}M | with kids<18: {w[K>0].sum()/1e6:.1f}M, kids<18: {np.sum(w*K)/1e6:.1f}M | earnings ${tot/1e12:.2f}T")
print(f"  kids<18 =1/2/3+: " + ", ".join(f"{w[m].sum()/1e6:.1f}M" for m in (K==1,K==2,K>=3)))
print(f"  earnings share: never had a child {np.sum(w*E*(C==0))/tot:.3f}, exactly one {np.sum(w*E*(C==1))/tot:.3f}, families w/ kids<18 {np.sum(w*E*(K>0))/tot:.3f}")

t = 0.30 - 0.15*np.minimum(C,2)
pool = np.sum(w*t*E)
print(f"pool ${pool/1e12:.2f}T = {pool/tot:.3f} of earnings")

def wq(x, ww, q):
    o=np.argsort(x); c=np.cumsum(ww[o]); return x[o][np.searchsorted(c, q*c[-1])]

# Earnings counted for the payment: floor = full-time federal minimum wage ($7.25 x 2,080 h),
# cap = 95th percentile of earnings among families not yet retired (SCF OCCAT1 != 3).
FLOOR = 7.25*2080
nr = d.OCCAT1.values != 3
CAP = wq(E[nr], w[nr], 0.95)
B = np.clip(E, FLOOR, CAP)
print(f"counted earnings: floor ${FLOOR:,.0f}, cap ${CAP:,.0f} (p95 of non-retired families); "
      f"kid families floored {w[(K>0)&(E<FLOOR)].sum()/w[K>0].sum():.1%}, capped {w[(K>0)&(E>CAP)].sum()/w[K>0].sum():.1%}")

def run(name, Aq):
    m = K>0
    def total(lam): return np.sum(w[m]*np.minimum(B[m], np.maximum(0, lam*B[m]*K[m]-0.03*Aq[m])))
    lo,hi=0,5
    for _ in range(80):
        mid=(lo+hi)/2; lo,hi=(mid,hi) if total(mid)<pool else (lo,mid)
    lam=lo
    pay = np.where(m, np.minimum(B, np.maximum(0, lam*B*K-0.03*Aq)), 0)
    net = pay - t*E
    print(f"\n== {name}: lambda={lam:.3f} -> $100k, 2 kids, no assets: ${2*lam*1e5:,.0f}; 1 kid: ${lam*1e5:,.0f}; top 1% of payments above ${wq(pay[m],w[m],.99):,.0f}")
    print(f"   families with kids<18 getting $0: {w[m&(pay==0)].sum()/w[m].sum():.0%}; avg payment ${np.sum(w*pay)/w[m].sum():,.0f}")
    for lab,mm in [("2 kids, earn $80-120k", m&(K==2)&(E>=80e3)&(E<=120e3)),
                   ("1 kid,  earn $80-120k", m&(K==1)&(E>=80e3)&(E<=120e3)),
                   ("2 kids, earn $300-500k", m&(K==2)&(E>=300e3)&(E<=500e3)),
                   ("2 kids, no earnings", m&(K==2)&(E==0))]:
        print(f"   {lab}: payment p25/median/p75 = " + "/".join(f"${wq(pay[mm],w[mm],q):,.0f}" for q in (.25,.5,.75))
              + f"; median net worth ${wq(NW[mm],w[mm],.5):,.0f}; n={mm.sum()}")
    return lam
run("no asset deduction", np.zeros_like(NW))
l1 = run("all net worth (floored at 0)", np.maximum(NW,0))
run("net worth excl. retirement accounts", np.maximum(NW-RET,0))
