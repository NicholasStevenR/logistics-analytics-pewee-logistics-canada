import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
import os
NAVY,TEAL,AMBER,RED,LGREY,SLATE="#1B3A5C","#00897B","#FF8F00","#C62828","#F5F5F5","#546E7A"
OUT=os.path.join(os.path.dirname(__file__),"chart_p2.png")

# Cargo Insurance & Claims Rate -- Power Generation Equipment
# Seed 1777 | Pewee Logistics Canada | App 629
SEED=1777; BCR=2.8
y1b=[2.92,2.72,2.55,2.75]; y2b=[2.75,2.58,2.42,2.60]
rng=np.random.default_rng(SEED)
q1=(np.array(y1b)+rng.normal(0,0.08,4)).clip(0.3)
q2=(np.array(y2b)+rng.normal(0,0.08,4)).clip(0.3)
quarters=["Q1","Q2","Q3","Q4"]
all_v=list(q1)+list(q2); tv=min(all_v); ti=all_v.index(tv)
yr="Y1" if ti<4 else "Y2"; qn=f"Q{(ti%4)+1}"
print(f"BCR={BCR}%  Y1Q1={q1[0]:.2f}%  trough {yr}{qn}={tv:.2f}%")
fig,ax=plt.subplots(figsize=(11.5,4),dpi=150)
fig.patch.set_facecolor(LGREY); ax.set_facecolor(LGREY)
x=np.arange(4); bw=0.32
ax.bar(x-bw/2,q1,bw,label="Year 1",color=TEAL,edgecolor=NAVY,linewidth=0.6)
ax.bar(x+bw/2,q2,bw,label="Year 2",color=AMBER,edgecolor=NAVY,linewidth=0.6)
ax.axhline(BCR,color=RED,linestyle="--",linewidth=1.4,label=f"Base Claims Rate {BCR}%")
ax.set_xticks(x); ax.set_xticklabels(quarters)
ax.set_title("Pewee Logistics -- Cargo Insurance & Claims Rate",color=NAVY,fontweight="bold",fontsize=11)
ax.set_ylabel("Claims Rate (%)",color=SLATE); ax.legend(fontsize=9)
for i,(a,b) in enumerate(zip(q1,q2)):
    ax.text(i-bw/2,a+BCR*0.015,f"{a:.2f}%",ha="center",fontsize=7.5,color=NAVY)
    ax.text(i+bw/2,b+BCR*0.015,f"{b:.2f}%",ha="center",fontsize=7.5,color=NAVY)
plt.tight_layout(); plt.savefig(OUT,dpi=150,bbox_inches="tight"); plt.close(); print("chart_p2.png saved")
