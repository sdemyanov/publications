"""Rebuild results. Monetary unit inside the model = $ million. See Appendix and README."""
from pathlib import Path
import csv
from functools import lru_cache
import numpy as np
from scipy.special import ndtr as Phi, ndtri as Q
from scipy.optimize import brentq, minimize_scalar
import inputs as I
O=Path(__file__).resolve().parent/'results'; O.mkdir(exist_ok=True)
def save(name,rows):
    with (O/(name+'.csv')).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator="\n"); w.writeheader(); w.writerows(rows)
# Damodaran January 2026, US market capitalization deciles. Aggregate cap ($m), count, median SD.
D=np.array([[5995.70,385,57.37],[13786.80,393,61.27],[29986.20,390,52.86],[67277.30,389,54.49],
 [147949.50,390,43.31],[313608.10,389,42.56],[698237.80,389,37.28],[1559049.50,390,31.26],
 [3958411.20,389,27.70],[53612895.30,390,24.12]])
def vol(v):
    return np.interp(np.log(np.maximum(v,1e-10)),np.log(D[:,0]/D[:,1]),D[:,2]/100)
def home_sd(m=.0722):
    # |estimate/sale - 1| <= m for sale = estimate * X and log X ~ N(-s^2/2,s^2)
    return brentq(lambda s: Phi(-np.log1p(-m)/s+s/2)-Phi(-np.log1p(m)/s+s/2)-.5,.00001,1)
def model(v,s=.10,a=.05,k=.100,h=.012,days=0,r=0.):
    """Return threshold, bid if profitable, and states at reference r. k = $m. s = log SD."""
    v=np.maximum(np.asarray(v,dtype=float),1.e-14)
    s=np.sqrt(s*s+vol(v)**2*days/365) if days else np.asarray(s)
    p=h/(a+h); z=Q(p)
    cutoff=np.exp(s*z-.5*s*s)
    info=1-Phi(z-s)/p
    cost=k/v/(a*p)
    crit=np.maximum(0,1-info-cost)
    b=np.where(r<crit,(1-p)*cutoff+p*r,r)
    accepted=r+a*(b-r); refused=b
    return dict(info=info,fixed=cost,critical=crit,bid=b,accept=accepted,refuse=refused,
        post=p*accepted+(1-p)*refused,p=p,sd=s,cutoff=cutoff)
def quote_for_threshold(v,sd,a,h=.012,k=.1):
    d=model(v,s=sd,a=a,k=k,h=h)
    return (1-d['p'])*d['cutoff']+d['p']*d['critical'] if d['critical']>0 else np.nan
def altcrit(v,s,a,k,h,d):
    """Numerical solution. Owner sells if X <= t=b+d*(b-r)/a. d=h in the benchmark."""
    def neg(z):
        t=np.exp(z*s-.5*s*s); F=Phi(z); M=Phi(z-s)
        A=(h*(1-F)*a*t+a*((a+d)*M-a*t*F))/(a+d)
        B=a*(d*F+h*(1-F))/(a+d)
        return -min(t,(A-k/v)/B)
    z=np.linspace(-8.,5.,2001); vals=np.array([neg(zz) for zz in z]); j=vals.argmin()
    return max(0.,-minimize_scalar(neg,bounds=(z[max(0,j-1)],z[min(j+1,len(z)-1)]),method='bounded').fun)
def scalar(x): return float(np.asarray(x))
def block_choice(k=.1):
    """The bidder picks the block. Entry pays iff the gap exceeds the minimum of the threshold over a;
    for a given starting record r the block chosen maximizes expected profit a*p*(E[X|X<=x_p]-r)-k/v."""
    A=np.exp(np.linspace(np.log(1e-5),0,20001)); rows=[]
    for v in [100,1000,10000]:
        m=model(v,a=A,k=k); j=int(np.argmax(m['critical']))
        rows.append(dict(case='threshold',value_m=v,start='',block=A[j],sale_prob=m['p'][j],entry_gap=1-m['critical'][j],
                 entry_gap_block5=1-scalar(model(v,k=k)['critical']),bid='',record='',record_block5=''))
    for v,r in [(1000,0.),(1000,.5),(1000,.8),(1000,.9),(10000,.95)]:
        m=model(v,a=A,k=k,r=r); profit=A*m['p']*(1-m['info']-r)-k/v; j=int(np.argmax(profit))
        assert profit[j]>0
        rows.append(dict(case='outcome',value_m=v,start=r,block=A[j],sale_prob=m['p'][j],entry_gap='',entry_gap_block5='',
                 bid=m['bid'][j],record=m['post'][j],record_block5=scalar(model(v,k=k,r=r)['post'])))
    save('block_choice',rows)
def bysize():
    out=[]; sH=home_sd()
    for kind,values,ka in [('company',[5,7.5,10,20,50,100,1000,10000],[(.1,.05),(.025,.05),(.3,.05),(.1,.01),(.1,.2)]),
                    ('home',[.25,.5,1,2,5],[(.001,1),(.00025,1),(.005,1)])]:
        for k,a in ka:
            for s,days in ([(.1,0),(.1,30),(.1,90),(.05,0),(.2,0),(0,0)] if kind=='company' else [(sH,0),(.05,0),(.15,0),(0,0)]):
                for v in values:
                    m=model(v,s=s,k=k,a=a,days=days)
                    row=dict(asset=kind,value_m=v,cost_usd=round(k*1e6),block=a,base_logsd=s,days=days,vol_proxy=vol(v) if kind=='company' else 0,
                         **{key:scalar(val) for key,val in m.items()})
                    row.update(entry_gap=1-m['critical'],marginal_bid=quote_for_threshold(v,m['sd'],a,k=k),
                        max_cost_at_zero_usd=v*1e6*a*m['p']*(1-m['info']),
                        max_cost_at_80pct_usd=max(0,v*1e6*a*m['p']*(.2-m['info'])))
                    out.append(row)
    save("entry",out)
    alt=[]
    for v,s,a,k in [(20,.1,.05,.1),(100,.1,.05,.1),(1000,.1,.05,.1),(10000,.1,.05,.1),(1,sH,1,.001)]:
        row=dict(value_m=v,block=a)
        for label,d in [('ignore_fee',0),('fee_only',.012),('fee_plus_tax',.012+.025*2*(1-a)),
                        ('fee_plus_tax_5y',.012+.025*5*(1-a)),('fee_plus_tax_10y',.012+.025*10*(1-a))]:
            row[label]=1-altcrit(v,s,a,k,.012,d)
        assert abs(1-row['fee_only']-model(v,s,a,k)['critical'])<1e-7
        alt.append(row)
    save('owner_choice',alt)
    save('markets',[dict(decile=i+1,mean_cap_m=total/n,n=int(n),median_vol=sd/100,sd30=sd/100*np.sqrt(30/365)) for i,(total,n,sd) in enumerate(D)])
def owner_timing(v=1000.,k=.1,h=.012,tau=.025,rho=.006):
    """Declare now or wait to be found. Waiting defers the tax tau on the gap and, if a refused bid finds the
    whole gap, costs the charge h on it: the owner waits iff the bid is more than h/tau years away (with Poisson
    arrivals, iff the mean wait exceeds h/tau, whatever the discount rate). Second block: a $1bn firm below the
    entry boundary; a bid costs the owner the bidder's gross gain a*p*(E[X|X<=x_p]-r), set against the tax
    saved each year by keeping the record at r instead of at the boundary."""
    rows=[dict(case='charge_years',years=y,h=rho*y,breakeven_months=12*rho*y/tau,value_m='',block_rule='',boundary='',start='',
               block='',sale_prob='',owner_loss_m='',tax_saved_m_per_year='',months='',record_after='') for y in (1,2,3,5,10)]
    lam=tau/h
    rows.append(dict(case='poisson',years='',h=h,breakeven_months=12/lam,value_m='',block_rule='',boundary=1-np.exp(-lam),start='',
               block='',sale_prob='',owner_loss_m='',tax_saved_m_per_year='',months='',record_after=''))
    A=np.exp(np.linspace(np.log(1e-5),0,20001))
    for rule in ('block5','chosen'):
        rb=scalar(model(v,k=k,h=h)['critical']) if rule=='block5' else float(np.max(model(v,a=A,k=k,h=h)['critical']))
        for r in (0.,.5,.8,.9):
            if r>=rb: continue
            if rule=='block5':
                m=model(v,k=k,h=h,r=r); a=.05; p=scalar(m['p']); g=a*p*(1-scalar(m['info'])-r); post=scalar(m['post'])
            else:
                m=model(v,a=A,k=k,h=h,r=r); gross=A*m['p']*(1-m['info']-r); j=int(np.argmax(gross)); a=A[j]; p=m['p'][j]; g=gross[j]; post=m['post'][j]
            saved=tau*(rb-r)*v
            rows.append(dict(case='boundary',years='',h=h,breakeven_months='',value_m=v,block_rule=rule,boundary=rb,start=r,block=a,sale_prob=p,
                       owner_loss_m=g*v,tax_saved_m_per_year=saved,months=12*g*v/saved,record_after=post))
    save('owner_timing',rows)
@lru_cache(None)
def grid03(mult):
    return [(name,*I.firms(f,mult,c)) for name,f,c in [('P','Partnerships',None),('S','S corporations',None),('C','S corporations',50e6)]]
def mix03(label,mult=8,weights=I.WEIGHTS,**opt):
    rows=[]; r=opt.get('r',0)
    for name,v,n in grid03(mult):
        w=n*v/(n*v).sum()*weights[name]/sum(weights.values())
        m=model(v,**opt)
        for lo,hi in I.GROUPS:
            mask=(v>=lo)&(v<hi)
            def wc(x): return np.sum(w[mask]*x[mask])
            rows.append(dict(case=label,form=name,low_m=lo,high_m=hi,weight=w[mask].sum(),
               threshold=wc(m['critical']),can_enter=wc(m['critical']>r),post=wc(m['post'])))
    return rows
@lru_cache(None)
def distributions(mult=8,ere=I.E_RE,cap=3e11,op_tax='tot'):
    sets=[]
    def make(name,bs,n,sz,value,inc,limit,extraV=0,extraI=0):
        x,w,c=I.grid(bs,np.array(n),np.array(sz),limit)
        sums=np.bincount(c,weights=w*x)
        v=x*(np.maximum(0,value)/sums)[c]/1e6
        z=x*(np.maximum(0,inc)/sums)[c]/1e6
        assert np.isclose(w@v,np.maximum(0,value).sum()/1e6)
        sets.append((name,v,z,w,extraV/1e6,extraI/1e6))
    u=I.S_CORP
    make('S',I.RECEIPT_BOUNDS,u['n'],np.array(u['receipts'])*1000,np.array(u['ni'])*1000*mult,np.array(u['ni'])*1000,1e11)
    for name,u in [('Op',I.OPERATING),('RE',I.REAL_ESTATE),('Fin',I.FINANCE)]:
        val,inc=('hist',op_tax) if name=='Op' else ('assets','tot')
        k={'Op':mult,'RE':ere,'Fin':1.}[name]
        make(name,I.ASSET_BOUNDS,u['n'][1:],I.tail(u,'assets'),np.array(I.tail(u,val))*k,
             I.tail(u,inc),cap,max(0,u[val][0])*1000*k,max(0,u[inc][0])*1000)
    return sets
def payments(label,mult=8,ere=I.E_RE,cap=3e11,op_tax='tot',tp=.159,ts=.231,**opt):
    # Compute the positive part separately in both outcomes. No bidder in zero-asset cells.
    out=[]
    for name,v,z,w,V0,I0 in distributions(mult,ere,cap,op_tax):
        rate=ts if name=='S' else tp
        den=(w*v).sum()+V0
        def due(c,extra,method):
            top=np.maximum(I.TAU*c*v-rate*z,0)
            keep=I.KEEP if method=='v66' else I.Y/(I.Y+I.TAU*c)
            ex=I.Y/(I.Y+I.TAU*extra) if method!='v66' else I.KEEP
            return ((w*top*keep).sum()+ex*max(I.TAU*extra*V0-rate*I0,0))/1000
        r=opt.get('r',0); b=model(v,**opt); p=b['p']
        row=dict(case=label,group=name,equity_bn=den/1000,register_share=((w*v*b['post']).sum()+r*V0)/den,
                 income_tax_bn=rate*((w*z).sum()+I0)/1000,
                 threshold_ratio=(w*v*b['critical']).sum()/den)
        for method in ['v66','ratio']:
            row[method+'_bn']=p*due(b['accept'],r,method)+(1-p)*due(b['refuse'],r,method)
            row[method+'_full_bn']=due(1,1,method)
            row[method+'_threshold_bn']=due(b['critical'],0,method)
        out.append(row)
    return out
def run():
    bysize(); block_choice(); owner_timing()
    base_opts=[('reference',{}),('no_noise',dict(s=0)),('sd05',dict(s=.05)),('sd20',dict(s=.20)),('30_days',dict(days=30)),
         ('90_days',dict(days=90)),('cost25k',dict(k=.025)),('cost300k',dict(k=.3)),('cost0',dict(k=0)),('block1',dict(a=.01)),
         ('block20',dict(a=.2)),('h006',dict(h=.006)),('h024',dict(h=.024)),('start50',dict(r=.5)),('start80',dict(r=.8)),
         ('full',dict(r=1)),('mult6',dict(mult=6)),('mult10',dict(mult=10)),('mult14.3',dict(mult=14.3))]
    ptopts=[('re_half',dict(ere=.5)),('re90',dict(ere=.9)),('pt12',dict(tp=.12)),('pt20',dict(tp=.2)),
            ('s152',dict(ts=.152)),('history',dict(op_tax='hist')),('cap100bn',dict(cap=1e11)),('cap1tn',dict(cap=1e12))]
    firms=[]; pts=[]; totals=[]; groups=[]
    for name,kw in base_opts+[('sole5',dict(weights=I.weights(.05))),('sole10',dict(weights=I.weights(.1))),
                              ('operating',dict(weights=dict(P=.478,S=.345,C=.147)))]+ptopts:
        row=dict(case=name,threshold='',eligible='',post='',post_63plus='',C_proxy='',v66_bn='',ratio_bn='',full_bn='',threshold_v66_bn='')
        if (name,kw) not in ptopts:
            a=mix03(name,**kw);firms+=a
            def ag(key,s=a):return sum(x[key] for x in s)/sum(x['weight'] for x in s)
            assert np.isclose(sum(x['weight'] for x in a),1)
            row.update(threshold=ag('threshold'),eligible=ag('can_enter'),post=ag('post'),
                       post_63plus=ag('post',[x for x in a if x['low_m']>=63]),C_proxy=ag('post',[x for x in a if x['form']=='C']))
            for lo,hi in I.GROUPS:
                g=[x for x in a if x['low_m']==lo]
                groups.append(dict(case=name,low_m=lo,high_m=hi,weight=sum(x['weight'] for x in g),
                         threshold=ag('threshold',g),eligible=ag('can_enter',g),post=ag('post',g)))
        if 'weights' not in kw:
            t=payments(name,**kw);pts+=t
            for key in ('v66_bn','ratio_bn','v66_full_bn','v66_threshold_bn'):
                row[{'v66_full_bn':'full_bn','v66_threshold_bn':'threshold_v66_bn'}.get(key,key)]=sum(x[key] for x in t if x['group']!='Fin')
        totals.append(row)
    save('weighted_detail',firms);save('size_groups',groups);save('passthrough',pts);save('scenarios',totals)
    # Direct property and separate corporate scenarios in $bn from TWWF Table 2.
    P=53320; y=.07; t=.025; t0=352.3/38800; M=38833; T=425; UC=30770*3/28.5
    tax=[T/(M*y+T),.21]
    rows=[]
    for g in [0,.03]:
        corp=[M*(y-g)*t/(1-k)/(y-g+t)-T for k in tax]
        high=corp[1]+UC*(y-g)*t/(1-.21)/(y-g+t)
        for q in [0,.5,.6,.7,.75,.8,.85,.9,.95,1,1.05,1.1]:
            prop=P*y*max(0,t*q-t0)/(y+max(t*q,t0))
            rows.append(dict(growth_listed_and_unlisted=g,q=q,net_property_bn=prop,net_listed_low_bn=corp[0],net_listed_high_bn=corp[1],
                     net_corporate_high_bn=high,table2_net_low_bn=corp[0]+prop,table2_net_high_bn=high+prop))
    save('revenue',rows)
    # The 2022 mixture below presumes full-value anchors are independent of firm characteristics.
    t=totals[0]
    save('anchors',[dict(fresh_weight=w,firm_share=w+(1-w)*t['post'],topup_bn=w*t['full_bn']+(1-w)*t['v66_bn'],
                    topup_ratio_bn=w*t['full_bn']+(1-w)*t['ratio_bn']) for w in (0,.25,.5,.75,1.)])
    assert all(0<=x['post']<=1.000001 for x in groups)
    print('Checks passed. Reference:',totals[0])
if __name__=='__main__':run()
