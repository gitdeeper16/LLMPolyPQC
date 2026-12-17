import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, numpy as np
from matplotlib.patches import Rectangle, RegularPolygon
fig=plt.figure(figsize=(8.27,11.69));fig.patch.set_facecolor("#F6F1FA")
ax=fig.add_axes([0,0,1,1]);ax.set_xlim(0,8.27);ax.set_ylim(0,11.69);ax.axis("off")
rng=np.random.default_rng(25273865)
def hexband(y0,y1,r=0.17):
    dx=r*1.5*1.0; dy=r*np.sqrt(3)
    for i,x in enumerate(np.arange(0.45,7.85,dx)):
        for y in np.arange(y0,y1,dy):
            yy=y+(dy/2 if i%2 else 0)
            if yy>y1: continue
            if rng.random()<0.55:
                ax.add_patch(RegularPolygon((x,yy),6,radius=r*0.92,orientation=0,fc="none",ec=rng.choice(["#CDBEE3","#D9C9A3","#BFD3E8"]),lw=0.8))
hexband(10.95,11.35);hexband(0.33,0.73)
# faint lattice dots across page
for x in np.arange(0.8,7.6,0.55):
    for y in np.arange(1.2,10.6,0.55): ax.plot(x,y,".",c="#E4DBEF",ms=1.6)
ax.add_patch(Rectangle((0.3,0.3),7.67,11.09,fc="none",ec="#8B6FB5",lw=0.8))
ax.add_patch(Rectangle((0.34,0.34),7.59,11.01,fc="none",ec="#C9AF70",lw=0.4))
fig.savefig("bg.png",dpi=110)
