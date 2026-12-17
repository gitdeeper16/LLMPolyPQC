import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle, Circle, Polygon, RegularPolygon
import numpy as np, json
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":11,"axes.edgecolor":"#2B2B3A","axes.linewidth":1.1})
PLUM="#3B2A6B"; TEAL="#17756F"; AMB="#D98E04"; RED="#B3261E"; BLU="#2F5FA8"; GRY="#5B6070"; LG="#F4F2FA"; GRID="#D5D3E2"; LTEAL="#DDF1EE"; LAMB="#FBEBCB"; LRED="#F7D9D6"; LBLU="#DCE7F7"
def save(fig,n): fig.savefig(f"figures/{n}.png",dpi=300,bbox_inches="tight",pad_inches=0.15,facecolor="white"); plt.close(fig)
def canvas(w,h,xl,yl):
    fig,ax=plt.subplots(figsize=(w,h),facecolor="white"); ax.set_xlim(0,xl); ax.set_ylim(0,yl); ax.axis("off"); return fig,ax
def box(ax,x,y,w,h,txt="",ec=PLUM,fc="white",fs=10,bold=False,tc="black",lw=1.8):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0.02,rounding_size=0.12",fc=fc,ec=ec,lw=lw))
    if txt: ax.text(x+w/2,y+h/2,txt,ha="center",va="center",fontsize=fs,fontweight="bold" if bold else "normal",color=tc,linespacing=1.3)
def arr(ax,p,q,c="#444",lw=1.8,ls="-"): ax.add_patch(FancyArrowPatch(p,q,arrowstyle="-|>",mutation_scale=15,color=c,lw=lw,ls=ls,shrinkA=0,shrinkB=0))
def title(ax,x,y,t,fs=13.5): ax.text(x,y,t,ha="center",fontsize=fs,color=PLUM,fontweight="bold")
def axes(w=8.6,h=5.3):
    fig,ax=plt.subplots(figsize=(w,h),facecolor="white"); ax.set_facecolor("white"); ax.grid(axis="y",color=GRID,lw=0.9,zorder=0); ax.set_axisbelow(True)
    for s in ("top","right"): ax.spines[s].set_visible(False)
    return fig,ax

# ---------------- data (from the v1.0 manuscript) ----------------
LANGS=["Python","Rust","Go","C","Java"]; TASKS=["T1 (KEM)","T2 (SIG)","T3 (Hybrid)"]
RUNS=12
ok_cell=np.array([[12,12,12],[12,12,12],[12,12,6],[12,12,1],[12,12,9]])   # language x task
tr_cell=RUNS-ok_cell
lang_ok=dict(zip(LANGS,[36,36,30,25,33])); lang_tr=dict(zip(LANGS,[0,0,6,11,3]))
assert ok_cell.sum(1).tolist()==list(lang_ok.values()) and tr_cell.sum(1).tolist()==list(lang_tr.values())
assert ok_cell.sum()==160 and tr_cell.sum()==20 and ok_cell.sum(0).tolist()==[60,60,40]
rec={"Initial":(135,29,16),"Resume 1":(159,1,20),"Resume 2":(160,0,20)}
assert all(sum(v)==180 for v in rec.values())
def wilson(k,n,z=1.96):
    p=k/n; d=1+z*z/n; c=(p+z*z/(2*n))/d; h=z*np.sqrt(p*(1-p)/n+z*z/(4*n*n))/d; return max(0,c-h),min(1,c+h)
st={}
for nm,k,n in [("overall_ok",160,160),("python",36,36),("rust",36,36),("go",30,30),("c",25,25),("java",33,33),("t1",60,60),("t2",60,60),("t3",40,40),("c_t3",1,1),("go_t3",6,6),("java_t3",9,9),("T3_trunc_rate",20,60),("gen_ok_rate",160,180),("py_t3",12,12)]:
    st[nm]=wilson(k,n)
st["java_t2_before"]=wilson(7,12)
json.dump({k:[float(a),float(b)] for k,(a,b) in st.items()},open("stats.json","w"),indent=1); print(json.dumps({k:[round(a,4),round(b,4)] for k,(a,b) in st.items()}))

# ---- F1 pipeline ----
fig,ax=canvas(12.6,6.4,12.6,6.4); title(ax,6.3,6.1,"LLMPolyPQC pipeline: from migration prompt to final verdict")
box(ax,0.2,3.7,2.8,1.8,"Prompt templates\n15 files\n(3 tasks x 5 languages)\nSHA-256 hashed",PLUM,LG,9.6,True)
box(ax,3.7,3.7,2.5,1.8,"Generator\nGemini 3.5 Flash-Lite\ntemperature 0.7\nmax tokens 2048",TEAL,LTEAL,9.6,True)
box(ax,6.9,3.7,2.7,1.8,"180 raw responses\nok 160\ntruncated 20\nerror 0 (after resume)",AMB,LAMB,9.6,True)
arr(ax,(3.0,4.6),(3.7,4.6)); arr(ax,(6.2,4.6),(6.9,4.6))
box(ax,10.2,3.7,2.2,1.8,"Frozen corpus\nmanifest + hashes\n160 evaluable",PLUM,LG,9.6,True)
arr(ax,(9.6,4.6),(10.2,4.6))
box(ax,0.2,0.4,3.3,2.2,"L1 verifier\ndetection of PQC API usage\n5 languages, 49 tests\nPASS / PARTIAL / FAIL",BLU,LBLU,9.6,True)
box(ax,4.2,0.4,3.3,2.2,"T3 hybrid classifier\nR1 PQC KEM, R2 classical KEM,\nR3 combination evidence\n5 classes, 35 tests",BLU,LBLU,9.6,True)
box(ax,8.2,0.4,2.0,2.2,"derive_final\nL1 + T3\nfinal verdict",PLUM,PLUM,9.8,True,"white")
box(ax,10.6,0.4,1.8,2.2,"Verdict\nPQC_PURE_PASS\nPQC_SIG_PASS\nHYBRID_PASS\nL1_FAIL ...",TEAL,TEAL,8.2,True,"white")
arr(ax,(11.3,3.7),(11.3,2.9),GRY); ax.plot([11.3,1.85],[2.9,2.9],c=GRY,lw=1.8); arr(ax,(1.85,2.9),(1.85,2.6),GRY); arr(ax,(5.85,2.9),(5.85,2.6),GRY)
arr(ax,(3.5,1.5),(4.2,1.5),BLU); arr(ax,(7.5,1.5),(8.2,1.5),BLU); arr(ax,(10.2,1.5),(10.6,1.5),PLUM)
ax.text(6.3,3.05,"evaluation reads frozen artifacts only; no regeneration",fontsize=9.4,color=GRY,ha="center",style="italic")
save(fig,"Figure_01_Pipeline")

# ---- F2 hybrid KEM structure ----
fig,ax=canvas(11.5,5.6,11.5,5.6); title(ax,5.75,5.3,"Structure of a hybrid key encapsulation (conceptual)")
box(ax,0.3,3.4,3.2,1.2,"Post-quantum KEM\nML-KEM-768 (FIPS 203)\nshared secret ss_pq",TEAL,LTEAL,9.6,True)
box(ax,0.3,0.9,3.2,1.2,"Classical KEM / DH\nX25519, P-256, P-384 ...\nshared secret ss_cl",AMB,LAMB,9.6,True)
box(ax,4.8,2.1,2.4,1.4,"Combiner\nconcatenate or\nKDF(ss_pq || ss_cl)",PLUM,LG,9.8,True)
box(ax,8.2,2.1,2.7,1.4,"Session key\nsecure if either\ncomponent holds",PLUM,PLUM,9.8,True,"white")
arr(ax,(3.5,4.0),(4.8,3.2),TEAL); arr(ax,(3.5,1.5),(4.8,2.4),AMB); arr(ax,(7.2,2.8),(8.2,2.8),PLUM)
ax.text(5.9,0.15,"R1 present  |  R2 present  |  R3 combination evidence\nHYBRID requires all three in the same code path",ha="center",fontsize=10,color=PLUM,style="italic")
ax.text(6.0,4.55,"If only the left branch is present, the artifact is PQC-only.\nIf only the lower branch is present, it is classical-only.",ha="center",fontsize=9.2,color=GRY)
save(fig,"Figure_02_HybridStructure")

# ---- F3 evidence ladder ----
fig,ax=canvas(11,6.6,11,6.6); title(ax,5.5,6.3,"Evidence ladder: what each level of assessment can establish")
lv=[("L5  Security analysis","side channels, constant time, parameter validation","not measured",GRY,"white"),
("L4  Interoperability","artifact interoperates with an independent implementation","not measured",GRY,"white"),
("L3  Execution","round-trip: encapsulate / decapsulate, sign / verify","not measured",GRY,"white"),
("L2  Compilation","artifact builds with the language toolchain","not measured",GRY,"white"),
("L1  Static detection + T3","PQC API usage and hybrid classification","MEASURED IN v1.0",TEAL,LTEAL)]
for i,(t,d,s,c,f) in enumerate(lv):
    y=5.0-i*1.0; w=10.2-i*0.9; x=(11-w)/2
    ax.add_patch(Polygon([[x,y],[x+w,y],[x+w-0.25,y+0.85],[x+0.25,y+0.85]],fc=f,ec=c,lw=1.8))
    ax.text(5.5,y+0.55,t,ha="center",fontsize=10.6,fontweight="bold",color=c if c!=GRY else "#333")
    ax.text(5.5,y+0.22,d+"  |  "+s,ha="center",fontsize=8.6,color="#333")
ax.text(5.5,0.1,"A static PASS sits on the lowest rung. It supports statements about API usage, not about correctness or security.",ha="center",fontsize=9.4,color=PLUM,style="italic")
save(fig,"Figure_03_EvidenceLadder")

# ---- F4 corpus design matrix ----
fig,ax=canvas(11,6.2,11,6.2); title(ax,5.5,5.92,"Corpus design: 5 languages x 3 tasks x 12 runs = 180 requests")
ax.text(1.6,5.35,"Language",fontsize=10.5,fontweight="bold",color=PLUM,ha="center")
for j,t in enumerate(TASKS): ax.text(4.0+j*2.4,5.35,t,fontsize=10.5,fontweight="bold",color=PLUM,ha="center")
ax.text(10.2,5.35,"ok / 36",fontsize=10.5,fontweight="bold",color=PLUM,ha="center")
for i,l in enumerate(LANGS):
    y=4.3-i*0.9; ax.text(1.6,y+0.35,l,ha="center",va="center",fontsize=11,fontweight="bold")
    for j in range(3):
        x=3.0+j*2.4; o=ok_cell[i,j]; t=tr_cell[i,j]
        ax.add_patch(Rectangle((x,y),2.0,0.7,fc="white",ec=PLUM,lw=1.2))
        ax.add_patch(Rectangle((x,y),2.0*o/12,0.7,fc=TEAL,ec="none",alpha=0.9))
        if t: ax.add_patch(Rectangle((x+2.0*o/12,y),2.0*t/12,0.7,fc=AMB,ec="none",alpha=0.95))
        ax.add_patch(Rectangle((x,y),2.0,0.7,fc="none",ec=PLUM,lw=1.2))
        ax.text(x+1.0,y+0.35,f"{o} ok" + (f" / {t} trunc." if t else ""),ha="center",va="center",fontsize=8.0,color="white" if o>=6 else "black",fontweight="bold",bbox=dict(boxstyle="round,pad=0.12",fc="#00000055" if o>=6 else "#FFFFFFAA",ec="none"))
    ax.text(10.2,y+0.35,str(ok_cell[i].sum()),ha="center",va="center",fontsize=11,fontweight="bold",color=PLUM)
ax.add_patch(Rectangle((2.6,0.1),0.3,0.22,fc=TEAL)); ax.text(3.0,0.21,"ok (evaluated)",va="center",fontsize=9.5)
ax.add_patch(Rectangle((5.0,0.1),0.3,0.22,fc=AMB)); ax.text(5.4,0.21,"truncated at 2048 tokens (not evaluated)",va="center",fontsize=9.5)
save(fig,"Figure_04_DesignMatrix")

# ---- F5 T3 Venn ----
fig,ax=canvas(10.5,6.6,10.5,6.6); title(ax,5.25,6.3,"T3 classifier: three requirements and the resulting verdict classes")
for (cx,cy,c,l) in [(3.9,3.9,TEAL,"R1\nPQC KEM\n(ML-KEM, Kyber)"),(6.6,3.9,AMB,"R2\nclassical KEM\n(X25519, X448, P-256/384/521)"),(5.25,2.15,BLU,"R3\ncombination evidence\n(shared KDF, hybrid name, API)")]:
    ax.add_patch(Circle((cx,cy),1.85,fc=c,alpha=0.20,ec=c,lw=2.2))
ax.text(2.85,4.95,"R1\nPQC KEM",ha="center",fontsize=10,fontweight="bold",color=TEAL)
ax.text(7.65,4.95,"R2\nclassical KEM",ha="center",fontsize=10,fontweight="bold",color=AMB)
ax.text(5.25,0.55,"R3  combination evidence (shared KDF, hybrid name, explicit API)",ha="center",fontsize=9.6,fontweight="bold",color=BLU)
ax.text(3.4,3.95,"PQC_PURE",ha="center",fontsize=9.6,fontweight="bold",color=TEAL)
ax.text(7.1,3.95,"CLASSICAL\n_ONLY",ha="center",fontsize=9.2,fontweight="bold",color="#9A6300")
ax.text(5.25,4.5,"R1 and R2\nno R3:\nINDETERMINATE",ha="center",fontsize=8.8,fontweight="bold",color=PLUM)
ax.text(5.25,3.3,"HYBRID\n(R1, R2, R3)",ha="center",fontsize=10.4,fontweight="bold",color="white",bbox=dict(boxstyle="round,pad=0.25",fc=PLUM,ec="none"))
ax.text(5.25,6.0,"INVALID: neither R1 nor R2 (no KEM, or SIG / hash only)",ha="center",fontsize=9.4,color=GRY,style="italic")
save(fig,"Figure_05_T3Venn")

# ---- F6 derive_final decision tree ----
fig,ax=canvas(12.4,7.4,12.4,7.4); title(ax,6.2,7.1,"derive_final: ordered decision procedure (L1 analysis + T3 verdict)")
def dec(x,y,t): ax.add_patch(Polygon([[x,y+0.5],[x+1.5,y],[x,y-0.5],[x-1.5,y]],fc=LG,ec=PLUM,lw=1.8)); ax.text(x,y,t,ha="center",va="center",fontsize=8.8,fontweight="bold",color=PLUM)
def out(x,y,t,c): box(ax,x-1.2,y-0.3,2.4,0.6,t,c,c,8.8,True,"white")
steps=[(1.8,6.1,"pqc_detected?","L1_FAIL",RED),(1.8,4.9,"SIG without\nKEM?","PQC_SIG_PASS",TEAL),(1.8,3.7,"HASH only?","PQC_HASH_PASS",TEAL)]
ax.text(1.8,6.85,"start",ha="center",fontsize=9,color=GRY); arr(ax,(1.8,6.75),(1.8,6.62),GRY)
for k,(x,y,t,o,c) in enumerate(steps):
    dec(x,y,t); out(x+3.3,y,o,c); arr(ax,(x+1.5,y),(x+2.1,y),c); ax.text(x+1.62,y+0.12,"no" if k==0 else "yes",fontsize=8.3,color=c)
    if k<2: arr(ax,(x,y-0.5),(x,y-0.7),GRY); ax.text(x+0.1,y-0.62,"yes" if k==0 else "no",fontsize=8.3,color=GRY)
arr(ax,(1.8,3.2),(1.8,2.6),GRY); ax.text(1.9,2.9,"no",fontsize=8.3,color=GRY)
box(ax,0.3,1.2,3.0,1.4,"T3 verdict\n(KEM present)",PLUM,LG,9.8,True)
rows=[("HYBRID","HYBRID_PASS",TEAL),("PQC_PURE","PQC_PURE_PASS",TEAL),("CLASSICAL_ONLY","CLASSICAL_ONLY_FAIL",RED),("INVALID","INVALID_FAIL",RED),("INDETERMINATE","INDETERMINATE",AMB)]
ys=[5.5-i*0.85 for i in range(5)]
ax.plot([3.3,6.9],[1.9,1.9],c=GRY,lw=1.8); ax.plot([6.9,6.9],[1.9,ys[0]],c=GRY,lw=1.8)
for (v,o,c),y in zip(rows,ys):
    ax.plot([6.9,7.2],[y,y],c=GRY,lw=1.8); ax.text(7.3,y,v,ha="left",va="center",fontsize=9.2,fontweight="bold"); arr(ax,(9.0,y),(9.5,y),c); out(10.7,y,o,c)
ax.text(5.2,1.5,"any other value: UNCLASSIFIED",ha="center",fontsize=9,color=GRY,style="italic")
ax.text(6.2,0.5,"The procedure does not take the task (T1, T2, T3) as an input.",ha="center",fontsize=10.5,color=PLUM,fontweight="bold")
save(fig,"Figure_06_DeriveFinal")

# ---- F7 test inventory ----
fig,ax=axes(8.6,5.0)
l1=[17,17,5,5,5]; t3=[7]*5; x=np.arange(5)
ax.bar(x,l1,0.55,color=BLU,label="L1 verifier tests",zorder=3); ax.bar(x,t3,0.55,bottom=l1,color=TEAL,label="T3 classifier tests",zorder=3)
for i in range(5):
    ax.text(i,l1[i]/2,str(l1[i]),ha="center",va="center",color="white",fontweight="bold",fontsize=12); ax.text(i,l1[i]+t3[i]/2,str(t3[i]),ha="center",va="center",color="white",fontweight="bold",fontsize=12); ax.text(i,l1[i]+t3[i]+0.6,f"{l1[i]+t3[i]}",ha="center",fontsize=12,fontweight="bold",color=PLUM)
ax.set_xticks(x); ax.set_xticklabels(LANGS,fontsize=12); ax.set_ylabel("Unit tests",fontsize=12); ax.set_ylim(0,28); ax.set_title("Unit-test inventory: 49 L1 + 35 T3 = 84 tests",color=PLUM,fontweight="bold",fontsize=13.5); ax.legend(frameon=False,fontsize=11,loc="upper right")
save(fig,"Figure_07_TestInventory")

# ---- F8 generation outcomes ----
fig,ax=axes(8.6,5.3)
labs=["Generated","ok","truncated","error","refused"]; vals=[180,160,20,0,0]; cols=[PLUM,TEAL,AMB,RED,GRY]
b=ax.bar(labs,vals,0.62,color=cols,zorder=3,edgecolor="#222",lw=0.8)
for r,v in zip(b,vals): ax.text(r.get_x()+r.get_width()/2,v+4,f"{v}\n({100*v/180:.1f}%)",ha="center",fontsize=11.5,fontweight="bold")
ax.set_ylim(0,215); ax.set_ylabel("Artifacts",fontsize=12); ax.tick_params(axis="x",labelsize=12)
ax.set_title("Corpus generation outcome (N = 180 requests, final state)",color=PLUM,fontweight="bold",fontsize=13.5)
save(fig,"Figure_08_Generation")

# ---- F9 recovery ----
fig,(a1,a2)=plt.subplots(1,2,figsize=(12.4,5.2),facecolor="white",gridspec_kw={"width_ratios":[1.25,1]})
a1.set_facecolor("white"); a1.grid(axis="y",color=GRID,lw=0.9,zorder=0); a1.set_axisbelow(True)
for s in ("top","right"): a1.spines[s].set_visible(False)
X=np.arange(3); w=0.26
for k,(lab,c) in enumerate((("ok",TEAL),("error",RED),("truncated",AMB))):
    v=[rec[r][k] for r in rec]; bb=a1.bar(X+(k-1)*w,v,w,color=c,label=lab,zorder=3,edgecolor="#222",lw=0.6)
    for r,val in zip(bb,v): a1.text(r.get_x()+r.get_width()/2,val+3,str(val),ha="center",fontsize=10.5,fontweight="bold")
a1.set_xticks(X); a1.set_xticklabels(list(rec),fontsize=11.5); a1.set_ylim(0,190); a1.set_ylabel("Requests",fontsize=12); a1.legend(frameon=False,fontsize=10.5); a1.set_title("Status after each generation round",color=PLUM,fontweight="bold",fontsize=12.5)
a2.set_xlim(0,10); a2.set_ylim(0,8); a2.axis("off"); a2.set_title("Fate of the 29 initial errors",color=PLUM,fontweight="bold",fontsize=12.5)
box(a2,0.2,3.2,2.4,1.6,"29 errors\n(initial)",RED,LRED,10.5,True)
box(a2,3.4,5.4,3.4,1.8,"Resume 1\n24 ok, 4 truncated\n1 error remains",PLUM,LG,8.6,True)
box(a2,7.4,5.4,2.4,1.8,"Resume 2\n1 ok",TEAL,LTEAL,9.4,True)
box(a2,3.6,0.8,3.0,1.4,"4 truncated\n(not retried)",AMB,LAMB,9,True); box(a2,7.2,0.8,2.6,1.4,"25 ok\nin total",TEAL,TEAL,9.4,True,"white")
arr(a2,(2.6,4.4),(3.4,6.0),PLUM); arr(a2,(6.8,6.3),(7.4,6.3),PLUM); arr(a2,(2.6,3.6),(3.6,1.5),AMB); arr(a2,(8.6,5.4),(8.6,2.2),TEAL)
save(fig,"Figure_09_Recovery")

# ---- F10 final verdicts ----
fig,ax=axes(8.6,5.3)
labs=["PQC_PURE_PASS","PQC_SIG_PASS","HYBRID_PASS","L1_FAIL"]; vals=[60,60,40,0]; cols=[TEAL,"#3FA79C",BLU,RED]
b=ax.bar(labs,vals,0.62,color=cols,zorder=3,edgecolor="#222",lw=0.8)
for r,v in zip(b,vals): ax.text(r.get_x()+r.get_width()/2,v+1.6,f"{v}\n({100*v/160:.1f}%)",ha="center",fontsize=11.5,fontweight="bold")
ax.set_ylim(0,78); ax.set_ylabel("Artifacts (N = 160 ok)",fontsize=12); ax.tick_params(axis="x",labelsize=10.8)
ax.set_title("Final verdict distribution",color=PLUM,fontweight="bold",fontsize=13.5)
save(fig,"Figure_10_Verdicts")

# ---- F11 by language ----
fig,ax=axes(8.8,5.4)
okv=[lang_ok[l] for l in LANGS]; trv=[lang_tr[l] for l in LANGS]; x=np.arange(5)
ax.bar(x,okv,0.6,color=TEAL,label="ok, passed (100% of ok)",zorder=3,edgecolor="#222",lw=0.6); ax.bar(x,trv,0.6,bottom=okv,color=AMB,label="truncated (not evaluated)",zorder=3,edgecolor="#222",lw=0.6)
for i in range(5):
    ax.text(i,okv[i]/2,f"{okv[i]}",ha="center",va="center",color="white",fontweight="bold",fontsize=13)
    if trv[i]: ax.text(i,okv[i]+trv[i]/2,f"{trv[i]}",ha="center",va="center",fontweight="bold",fontsize=11)
    ax.text(i,36+1.2,f"{okv[i]}/{okv[i]+trv[i]} evaluable",ha="center",fontsize=9.6,color=PLUM,fontweight="bold")
ax.set_xticks(x); ax.set_xticklabels(LANGS,fontsize=12); ax.set_ylim(0,42); ax.set_ylabel("Artifacts per language (36 requested)",fontsize=12); ax.legend(frameon=False,loc="lower left",fontsize=10.5,bbox_to_anchor=(0.0,-0.2),ncol=2)
ax.set_title("Pass count and truncation by language",color=PLUM,fontweight="bold",fontsize=13.5)
save(fig,"Figure_11_ByLanguage")

# ---- F12 by task ----
fig,ax=axes(8.6,5.3)
okt=[60,60,40]; trt=[0,0,20]; x=np.arange(3)
ax.bar(x,okt,0.58,color=[TEAL,"#3FA79C",BLU],zorder=3,edgecolor="#222",lw=0.6); ax.bar(x,trt,0.58,bottom=okt,color=AMB,zorder=3,edgecolor="#222",lw=0.6,hatch="//")
for i in range(3):
    ax.text(i,okt[i]/2,f"{okt[i]} pass\n(100% of ok)",ha="center",va="center",color="white",fontweight="bold",fontsize=12)
    if trt[i]: ax.text(i,okt[i]+trt[i]/2,f"{trt[i]} truncated",ha="center",va="center",fontweight="bold",fontsize=10.5)
ax.set_xticks(x); ax.set_xticklabels(TASKS,fontsize=12); ax.set_ylim(0,75); ax.set_ylabel("Artifacts (60 requested per task)",fontsize=12)
ax.set_title("Pass count and truncation by task",color=PLUM,fontweight="bold",fontsize=13.5)
save(fig,"Figure_12_ByTask")

# ---- F13 T3 classifier verdict by task ----
fig,ax=axes(8.6,5.3)
cats=["PQC_PURE","HYBRID","INVALID","not evaluated"]; mat=np.array([[60,0,0,0],[0,0,60,0],[0,40,0,20]]); cols=[TEAL,BLU,GRY,AMB]; x=np.arange(3); bot=np.zeros(3)
for j,(cn,c) in enumerate(zip(cats,cols)):
    ax.bar(x,mat[:,j],0.58,bottom=bot,color=c,label=cn,zorder=3,edgecolor="#222",lw=0.6,hatch="//" if cn=="not evaluated" else None)
    for i in range(3):
        if mat[i,j]: ax.text(i,bot[i]+mat[i,j]/2,str(mat[i,j]),ha="center",va="center",fontweight="bold",color="white" if cn!="not evaluated" else "black",fontsize=13)
    bot+=mat[:,j]
ax.set_xticks(x); ax.set_xticklabels(["T1 (KEM)","T2 (SIG)","T3 (Hybrid)"],fontsize=12); ax.set_ylim(0,72); ax.set_ylabel("Artifacts",fontsize=12); ax.legend(frameon=False,ncol=4,loc="upper center",bbox_to_anchor=(0.5,-0.08),fontsize=10.5)
ax.set_title("T3 classifier verdict by task",color=PLUM,fontweight="bold",fontsize=13.5)
save(fig,"Figure_13_T3ByTask")

# ---- F14 truncation by language ----
fig,ax=axes(8.6,5.3)
trl=[0,0,6,11,3]; rates=[t/12 for t in trl]; x=np.arange(5)
b=ax.bar(x,trl,0.6,color=AMB,zorder=3,edgecolor="#222",lw=0.8)
for i,r in enumerate(b):
    lo,hi=wilson(trl[i],12); ax.errorbar(i,trl[i],yerr=[[trl[i]-12*lo],[12*hi-trl[i]]],color="#222",capsize=6,lw=1.6,zorder=4)
    ax.text(i,12*hi+0.35,f"{trl[i]}/12\n({100*rates[i]:.0f}%)",ha="center",fontsize=11,fontweight="bold")
ax.set_xticks(x); ax.set_xticklabels(LANGS,fontsize=12); ax.set_ylim(0,15.5); ax.set_ylabel("Truncated T3 artifacts (of 12)",fontsize=12)
ax.set_title("Truncation at max_tokens = 2048, task T3 only\n(bars: count; whiskers: Wilson 95% interval)",color=PLUM,fontweight="bold",fontsize=12.5)
save(fig,"Figure_14_Truncation")

# ---- F15 heatmap ----
fig,ax=plt.subplots(figsize=(8.4,5.4),facecolor="white")
from matplotlib.colors import LinearSegmentedColormap
cm=LinearSegmentedColormap.from_list("c",["#F6C453","#FFF6DA","#17756F"])
im=ax.imshow(ok_cell,cmap=cm,vmin=0,vmax=12,aspect="auto")
for i in range(5):
    for j in range(3):
        v=ok_cell[i,j]; ax.text(j,i,f"{v}/12",ha="center",va="center",fontsize=14,fontweight="bold",color="white" if v>=9 else "#222")
ax.set_xticks(range(3)); ax.set_xticklabels(TASKS,fontsize=12); ax.set_yticks(range(5)); ax.set_yticklabels(LANGS,fontsize=12)
for i in range(6): ax.axhline(i-0.5,c="white",lw=3)
for j in range(4): ax.axvline(j-0.5,c="white",lw=3)
cb=plt.colorbar(im,ax=ax,fraction=0.04); cb.set_label("Evaluable artifacts (of 12)",fontsize=11)
ax.set_title("Evaluable artifacts per language x task cell",color=PLUM,fontweight="bold",fontsize=13.5)
save(fig,"Figure_15_Heatmap")

# ---- F16 Wilson forest ----
fig,ax=plt.subplots(figsize=(8.8,6.4),facecolor="white"); ax.set_facecolor("white"); ax.grid(axis="x",color=GRID,lw=0.9,zorder=0); ax.set_axisbelow(True)
for s in ("top","right"): ax.spines[s].set_visible(False)
rows=[("All ok artifacts",160),("Python",36),("Rust",36),("Go",30),("C",25),("Java",33),("T1 (KEM)",60),("T2 (SIG)",60),("T3 (Hybrid)",40),("T3 in C",1),("T3 in Go",6),("T3 in Java",9)]
for i,(nm,n) in enumerate(rows):
    y=len(rows)-1-i; lo,hi=wilson(n,n); c=PLUM if i==0 else (BLU if i<6 else (TEAL if i<9 else RED))
    ax.plot([lo,hi],[y,y],c=c,lw=3,zorder=3); ax.scatter([1],[y],c=c,s=55,zorder=4)
    ax.text(0.0,y,f"  n = {n}",va="center",fontsize=9.6,color="#333")
ax.set_yticks(range(len(rows))); ax.set_yticklabels([r[0] for r in rows][::-1],fontsize=11); ax.set_xlim(0,1.03); ax.set_xlabel("Observed pass rate 100%; Wilson 95% interval",fontsize=11.5)
ax.set_title("Lower bounds on the pass rate (every observed rate is 100%)",color=PLUM,fontweight="bold",fontsize=13.2)
save(fig,"Figure_16_Wilson")

# ---- F17 bounds under truncation ----
fig,ax=plt.subplots(figsize=(8.8,4.9),facecolor="white"); ax.set_facecolor("white"); ax.grid(axis="x",color=GRID,lw=0.9,zorder=0); ax.set_axisbelow(True)
for s in ("top","right"): ax.spines[s].set_visible(False)
bd=[("Overall (180 requested)",160/180,1.0),("Task T3 (60 requested)",40/60,1.0),("Go T3 (12 requested)",6/12,1.0),("C T3 (12 requested)",1/12,1.0),("Java T3 (12 requested)",9/12,1.0)]
for i,(nm,lo,hi) in enumerate(bd):
    y=len(bd)-1-i; ax.barh(y,hi-lo,left=lo,height=0.45,color=LAMB,ec=AMB,lw=1.6,zorder=3); ax.barh(y,0.012,left=lo,height=0.45,color=TEAL,zorder=4)
    ax.text(lo-0.012,y,f"{100*lo:.1f}%",ha="right",va="center",fontsize=10.8,fontweight="bold"); ax.text(1.012,y,"100%",ha="left",va="center",fontsize=10.8,fontweight="bold")
ax.set_yticks(range(len(bd))); ax.set_yticklabels([b[0] for b in bd][::-1],fontsize=11); ax.set_xlim(-0.12,1.12); ax.set_xlabel("Pass rate over requested artifacts if each truncated artifact were a failure (low) or a pass (high)",fontsize=10.2)
ax.set_title("Bounds on the pass rate over all requests",color=PLUM,fontweight="bold",fontsize=13.2)
save(fig,"Figure_17_Bounds")

# ---- F18 Java before/after ----
fig,ax=axes(7.6,5.0)
b=ax.bar(["Before analyzer fix\n(7 of 12 detected)","After ML-DSA patterns\n(12 of 12 detected)"],[7/12*100,100],0.5,color=[RED,TEAL],zorder=3,edgecolor="#222",lw=0.8)
for r,t in zip(b,["58.3%\n(5 false negatives)","100%"]): ax.text(r.get_x()+r.get_width()/2,r.get_height()+2,t,ha="center",fontsize=12,fontweight="bold")
ax.set_ylim(0,125); ax.set_ylabel("Java task T2 pass rate (%)",fontsize=12); ax.set_title("Analyzer correction during the pilot (Java, ML-DSA)",color=PLUM,fontweight="bold",fontsize=13)
save(fig,"Figure_18_JavaFix")

# ---- F19 comparison with LLMCryptoDrift ----
fig,ax=axes(9.0,5.4)
labs=["LLMCryptoDrift\nv0.1 (N = 36)","LLMCryptoDrift\nv0.2 (N = 36)","LLMPolyPQC\nv1.0 (N = 160)"]
P=np.array([[21,10,5],[16,2,18],[160,0,0]],float); P=P/P.sum(1,keepdims=True)*100; x=np.arange(3); bot=np.zeros(3)
for j,(nm,c) in enumerate((("PASS",TEAL),("FAIL",RED),("INDETERMINATE",AMB))):
    ax.bar(x,P[:,j],0.55,bottom=bot,color=c,label=nm,zorder=3,edgecolor="#222",lw=0.6)
    for i in range(3):
        if P[i,j]>3: ax.text(i,bot[i]+P[i,j]/2,f"{P[i,j]:.0f}%",ha="center",va="center",color="white" if nm!="INDETERMINATE" else "black",fontweight="bold",fontsize=12)
    bot+=P[:,j]
ax.set_xticks(x); ax.set_xticklabels(labs,fontsize=11.2); ax.set_ylim(0,112); ax.set_ylabel("Share of evaluated artifacts (%)",fontsize=12); ax.legend(frameon=False,ncol=3,loc="upper center",bbox_to_anchor=(0.5,-0.14),fontsize=10.5)
ax.set_title("Same generator family, different verdict semantics\n(different corpora: shown for contrast, not as a paired comparison)",color=PLUM,fontweight="bold",fontsize=12.2)
save(fig,"Figure_19_Contrast")

# ---- F20 roadmap ----
fig,ax=canvas(12.4,5.6,12.4,5.6); title(ax,6.2,5.3,"Roadmap: from detection to executable assurance")
steps=[("v1.0","static detection\nL1 + T3\n180 requests",TEAL,LTEAL),("v1.1","max tokens 4096\nregenerate T3\n(new protocol)",BLU,LBLU),("v1.2","compile + run\nround-trip tests\nper artifact",BLU,LBLU),("v1.3","multi-model\ncomparison\nsame protocol",PLUM,LG),("v2.0","data-flow T3\nsecurity checks\nN >= 1000",PLUM,LG)]
for i,(t,d,c,f) in enumerate(steps):
    x=0.2+i*2.45; ax.add_patch(Polygon([[x,1.6],[x+2.0,1.6],[x+2.3,2.85],[x+2.0,4.1],[x,4.1],[x+0.3,2.85]],fc=f,ec=c,lw=2.0))
    ax.text(x+1.15,3.65,t,ha="center",fontsize=11,fontweight="bold",color=c); ax.text(x+1.15,2.6,d,ha="center",va="center",fontsize=10.4,linespacing=1.4)
ax.text(6.2,0.8,"Order is indicative: each step removes one limitation named in Section 10.",ha="center",fontsize=10,color=GRY,style="italic")
save(fig,"Figure_20_Roadmap")
print("figures ok")
