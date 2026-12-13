"""Distribution of realized errors in the one-bid experiment and numerical checks."""
import numpy as np
from scipy.integrate import quad
from scipy.optimize import minimize_scalar
from recalculate import model, Q, Phi, home_sd, save, vol
def errors(V,s,a,k,r,days,fee=.012):
    m=model(V,s,a,k,fee,days,r)
    p=m['p']; sd=m['sd']; z=Q(p)
    ra=m['accept']; rb=m['refuse']
    def cdf(e):
        # Each interval in Z uses its own updated recorded ratio.
        total=0.
        for L,H,R in [(-np.inf,z,ra),(z,np.inf,rb)]:
            if R==0:
                total+=(Phi(H)-Phi(L))*(e>=1)
                continue
            lo=(np.log(R/(1+e))+sd**2/2)/sd
            hi=np.inf if e>=1 else (np.log(R/(1-e))+sd**2/2)/sd
            total+=max(0.,Phi(min(H,hi))-Phi(max(L,lo)))
        return total
    def quant(q):
        l,h=0.,2.
        for _ in range(70):
            mid=(l+h)/2
            if cdf(mid)<q:l=mid
            else:h=mid
        return h
    return dict(value_m=V,block=a,r=r,days=days,logsd=sd,entry=int(m['critical']>r),
        entry_gap=1-m['critical'],bid_if_enter=m['bid'] if m['critical']>r else '',after_sale=ra,
        after_refusal=rb,mean_ratio_to_estimate=m['post'],median_ape=quant(.5),p90_ape=quant(.9),within10=cdf(.10))
def check():
    # Independent integration of unconditional bidder profit (including acquisition losses)
    def ev(b,r,a,h,s):
        f=lambda z: min(a*(np.exp(s*z-s*s/2)-b),h*(b-r))*np.exp(-z*z/2)/np.sqrt(2*np.pi)
        return quad(f,-11,11,points=[np.clip((np.log(b+h*(b-r)/a)+s*s/2)/s,-11,11)],epsabs=1e-12)[0]
    for a,s,k,V in [(.05,.1,.1,1000),(1,home_sd(),.001,1),(.2,.2,.025,100),(.01,.12,.015,10)]:
        crit=model(V,s,a,k)['critical']
        for r in [0.,crit,crit*.8]:
            b=model(V,s,a,k,r=r)
            best=minimize_scalar(lambda x:-ev(x,r,a,.012,s),bounds=(r+1e-10,1.5),method='bounded')
            if r<crit:assert abs(best.x-b['bid'])<1e-5
            if r==crit:assert abs(best.fun+k/V)<1e-8
    assert abs(errors(1,home_sd(),1,.001,1,0)['median_ape']-.0722)<1e-8
    # Numerical check on medians, tails, mean updates and benefit of full vs partial marks
    rng=np.random.default_rng(466)
    for a,s,k,V,r in [(.05,.10,.1,1000,.8),(1,home_sd(),.001,1,.5),(.05,.1,.1,20,0)]:
        m=model(V,s,a,k,r=r); e=errors(V,s,a,k,r,0)
        x=np.exp(rng.normal(-s*s/2,s,size=500000))
        sold=a*(x-m['bid'])<=.012*(m['bid']-r)
        R=np.where(sold,m['accept'],m['refuse'])
        assert abs(R.mean()-m['post'])<.002
        assert np.max(abs(np.quantile(abs(R/x-1),[.5,.9])-[e['median_ape'],e['p90_ape']]))<.003
    print('Numerical integration, optimal bids, 1.5m simulated draws and housing conversion verified.')
if __name__=='__main__':
    check()
    rows=[errors(v,.1,.05,.1,r,d) for v in [10,20,50,100,1000,10000] for r in (0,.5,.7,.8,.9,1.,1.2) for d in (0,30,90)]
    rows+=[errors(v,home_sd(),1,.001,r,0) for v in (.25,.5,1,2,5) for r in (0,.5,.7,.8,.9,1.,1.2)]
    save('errors',rows)
    out=[]
    for a in [.01,.05,.2,1]:
        for k in [0.025,.1,.3]:
            for s in [.05,.1,.2]:
                for h in [.006,.012,.024]:
                    for V in [10,20,50,100,1000,10000]:
                        m=model(V,s,a,k,h)
                        out.append(dict(value_m=V,block=a,cost_m=k,logsd=s,fee_pv=h,entry_gap=1-m['critical'],
                          no_cost_gap=m['info'],min_size_m=k/(a*m['p']*(1-m['info'])),expected_from_zero=m['post']))
    save('grid',out)
    # Nonparametric version of the test. Integrate lower p-quantiles of X.
    from scipy.optimize import brentq

    out=[]
    for a in (.05,1.):
        p=.012/(a+.012)
        for law in ('reference_lognormal','wider_left_tail','narrower_left_tail'):
            # Fixed 10% coefficient of variation in three distributions
            if law=='reference_lognormal':
                floor=1-Phi(Q(p)-np.sqrt(np.log1p(.1**2)))/p
            else:
                # Mean 1 and sd .1. Probability j on low state. Quantile integral handles mass points.
                j=.05 if law=='wider_left_tail' else .8
                low=1-.1*np.sqrt((1-j)/j); high=1+.1*np.sqrt(j/(1-j))
                floor=1-(min(p,j)*low+max(p-j,0)*high)/p
            out.append(dict(block=a,law=law,no_cost_gap=floor))
    save('tail_shape',out)
    out=[]
    for v,t in [(100,.14),(1000,.025),(10000,.004)]:
        s=brentq(lambda x:1-model(v,s=x)['critical']-t,0.,1)
        out.append(dict(value_m=v,target_gap=t,required_logsd=s))
    save('inverse',out)
    out=[]
    # Overassessment: discount rate 7%, annual reduction in tax bill, N years;
    # a cost as fraction of market value, ignoring transfer risk.
    for k in [.001,.005,.01]:
        for n in [1,2,5,10,np.inf]:
            D=(1-1.07**(-n))/.07
            out.append(dict(offer_cost_fraction=k,years=n,min_overassessment=k/(D*.025)))
    save('markdown',out)
