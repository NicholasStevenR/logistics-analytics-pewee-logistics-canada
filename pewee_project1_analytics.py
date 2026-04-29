import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
import os
NAVY,TEAL,AMBER,RED,LGREY,SLATE="#1B3A5C","#00897B","#FF8F00","#C62828","#F5F5F5","#546E7A"
OUT=os.path.join(os.path.dirname(__file__),"chart_p1.png")

# Freight Cost & Transit Time -- Power Generation Equipment & Switchgear (Ch.85/84)
# Seed 1776 | Pewee Logistics Canada | App 629
SEED=1776; CT=3500; BTT=32.0
rng=np.random.default_rng(SEED); months=np.arange(1,25)
seasonal=120*np.sin(2*np.pi*(months-1)/12)
cost=(CT+seasonal+rng.normal(0,80,24)).clip(1200)
tt=(BTT+2.5*np.sin(2*np.pi*(months-4)/12)+rng.normal(0,1.2,24)).clip(8)
pk_m=int(np.argmax(cost))+1; pk_c=int(cost[np.argmax(cost)])
tr_m=int(np.argmin(cost))+1; tr_c=int(cost[np.argmin(cost)])
tp_m=int(np.argmax(tt))+1; tp_v=round(float(tt[np.argmax(tt)]),1)
print(f"Contract: ${CT}/TEU  peak: M{pk_m}=${pk_c}  trough: M{tr_m}=${tr_c}  TT peak: M{tp_m}={tp_v}d")
fig,(ax1,ax2)=plt.subplots(2,1,figsize=(11.5,4),dpi=150,sharex=True)
fig.patch.set_facecolor(LGREY); ax1.set_facecolor(LGREY); ax2.set_facecolor(LGREY)
ax1.plot(months,cost,color=TEAL,linewidth=2,marker="o",markersize=3)
ax1.axhline(CT,color=RED,linestyle="--",linewidth=1.2,label=f"Contract ${CT:,}/TEU")
ax1.set_ylabel("Freight Cost (CAD/TEU)",color=SLATE); ax1.legend(fontsize=8)
ax1.set_title("Pewee Logistics -- Freight Cost & Transit Time",color=NAVY,fontweight="bold",fontsize=10)
ax2.plot(months,tt,color=AMBER,linewidth=2,marker="s",markersize=3)
ax2.set_ylabel("Transit Time (days)",color=SLATE); ax2.set_xlabel("Month",color=SLATE)
ax2.axhline(BTT,color=RED,linestyle="--",linewidth=1.2,label=f"Base TT {BTT}d")
ax2.legend(fontsize=8)
plt.tight_layout(); plt.savefig(OUT,dpi=150,bbox_inches="tight"); plt.close(); print("chart_p1.png saved")
