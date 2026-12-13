import numpy as np
from recalculate import model
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
fig,ax=plt.subplots(figsize=(7.05,2.69))
vs=np.geomspace(10,10000,600)
for s,c,sty in [(0,'#687483','--'),(.05,'#278575','-.'),(.1,'#133e62','-'),(.2,'#bc5126',':')]:
    y=1-model(vs,s=s)['critical']
    ax.plot(vs,y,sty,color=c,lw=2.15,label=f'{s:.0%}')
    ax.text(11100,y[-1],f'{s:.0%} noise',color=c,va='center',fontsize=9)
ax.set(xscale='log',xlim=(10,26000),ylim=(-.04,1.055),yticks=np.arange(0,1.01,.2))
ax.set_xticks([10,20,50,100,300,1000,3000,10000],['$10m','$20m','$50m','$100m','$300m','$1bn','$3bn','$10bn'])
ax.yaxis.set_major_formatter(PercentFormatter(1))
ax.tick_params(axis='both',which='both',labelsize=9,length=0,pad=5,colors='#354962')
ax.spines[:].set_visible(False)
ax.set_axisbelow(True); ax.grid(axis='y',color='#d9e1e7',lw=.55)
ax.set_ylabel("Gap required for entry",fontsize=9.5,labelpad=7,color='#173958')
ax.set_xlabel("Bidder’s estimate of total equity value",fontsize=9.5,labelpad=8,color='#173958')
fig.tight_layout(pad=.3)
fig.savefig('entry.png',dpi=260)
