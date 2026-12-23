import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, glob, os
from matplotlib import font_manager
[font_manager.fontManager.addfont(f) for f in glob.glob(os.path.expanduser("~/.fonts/*.[Tt][Tt][Ff]"))]
from matplotlib.patches import Rectangle, FancyArrowPatch
plt.rcParams.update({"font.family":"Times New Roman","font.size":10,"savefig.dpi":300})
INK="#111111"; FILL="#ececec"; ACC="#2f4f6f"; ACC2="#7a9bb8"; LW=1.0
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"../../manuscript/fig/")
def canvas(w,h):
    fig=plt.figure(figsize=(w,h)); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,w); ax.set_ylim(0,h); ax.axis("off"); return fig,ax
def box(ax,x,y,w,h,text="",fc="white",fs=10,bold=False,ls="-"):
    ax.add_patch(Rectangle((x,y),w,h,fc=fc,ec=INK,lw=LW,ls=ls,zorder=2))
    if text: ax.text(x+w/2,y+h/2,text,ha="center",va="center",fontsize=fs,fontweight="bold" if bold else "normal",color=INK,linespacing=1.2,zorder=3)
def line(ax,pts,color=INK,ls="-"):
    ax.plot([p[0] for p in pts],[p[1] for p in pts],color=color,lw=LW,ls=ls,solid_capstyle="projecting",solid_joinstyle="miter",zorder=1)
def arrow(ax,pts,color=INK,ls="-",both=False):
    """orthogonal polyline whose arrow head(s) touch the box edge"""
    if len(pts)>2: line(ax,pts[:-1],color,ls)
    def head(a,b):
        ax.add_patch(FancyArrowPatch(a,b,arrowstyle="-|>",mutation_scale=10,lw=LW,color=color,ls=ls,shrinkA=0,shrinkB=0,zorder=1.5))
    head(pts[-2],pts[-1])
    if both: head(pts[-1],pts[-2])
def save(fig,n): fig.savefig(OUT+n,facecolor="white"); plt.close(fig)

# Figure 1
def f1():
    W,H=6.3,4.1; fig,ax=canvas(W,H)
    y=3.02; h=0.82
    box(ax,0.02,y,1.85,h,"The ERP system\nshared data, integrated\nprocesses, standard rules,\ncontrols and audit trail")
    box(ax,2.22,y,1.86,h,"ERP-supported\nbusiness process\n(for example,\norder fulfilment)",FILL,bold=True)
    box(ax,4.43,y,1.85,h,"Changing requirements\ncustomer changes,\nsupply disruption,\nregulation, market pressure")
    arrow(ax,[(1.87,y+h/2),(2.22,y+h/2)]); arrow(ax,[(4.43,y+h/2),(4.08,y+h/2)])
    ax.text(0.945,3.95,"gives stability and control",ha="center",style="italic",fontsize=10)
    ax.text(5.355,3.95,"presses for adaptation",ha="center",style="italic",fontsize=10)
    box(ax,1.95,2.34,2.40,0.34,"How far can the process adapt?")
    arrow(ax,[(3.15,3.02),(3.15,2.68)])
    by,bh=1.10,0.86
    box(ax,0.30,by,2.20,bh,"Technological capabilities\nintegration, automation,\nmodularity, orchestration,\nplatform services")
    box(ax,3.80,by,2.20,bh,"Organisational conditions\ngovernance, readiness,\nskills, coordination,\nexternal pressure")
    line(ax,[(3.15,2.34),(3.15,2.16)])
    arrow(ax,[(3.15,2.16),(1.40,2.16),(1.40,1.96)]); arrow(ax,[(3.15,2.16),(4.90,2.16),(4.90,1.96)])
    arrow(ax,[(2.50,1.53),(3.80,1.53)],both=True); ax.text(3.15,1.58,"interact",ha="center",va="bottom",style="italic")
    line(ax,[(1.40,1.10),(1.40,0.86),(4.90,0.86),(4.90,1.10)]); arrow(ax,[(3.15,0.86),(3.15,0.64)])
    box(ax,0.80,0.04,4.70,0.60,"ERP-enabled process agility\nthe ability of the process to adapt while the ERP\nkeeps its data and controls intact",FILL)
    save(fig,"fig1.png")

# Figure 2 PRISMA
def f2():
    W,H=6.3,6.06; fig,ax=canvas(W,H)
    mx,mw,sx,sw,bh=0.42,2.90,3.68,2.30,0.66
    ys=[5.28,4.26,3.24,2.22,1.20]
    main=["Records identified in ScienceDirect\n14 queries, 5 streams (n = 928)","Records screened at title,\nabstract and keywords (n = 540)",
          "Reports sought for retrieval\n(n = 52)","Reports assessed at full text\n(n = 30)","Eligible, appraised full-text studies\n(n = 22)"]
    side=["Duplicates removed (n = 388)\nOther sources (n = 0)","Records excluded at title\nand abstract (n = 488)",
          "Reports not retrieved\n(n = 22)","Full-text exclusions (n = 8)\nF2: insufficient process agility","Supplementary abstract-level\nrecords (n = 22)"]
    for y,m,s in zip(ys,main,side):
        box(ax,mx,y,mw,bh,m,FILL); box(ax,sx,y,sw,bh,s)
    for i in range(4):
        arrow(ax,[(mx+mw/2,ys[i]),(mx+mw/2,ys[i+1]+bh)])
        arrow(ax,[(mx+mw,ys[i]+bh/2),(sx,ys[i]+bh/2)])
    r=sx+sw; arrow(ax,[(r,ys[2]+bh/2),(r+0.22,ys[2]+bh/2),(r+0.22,ys[4]+bh/2),(r,ys[4]+bh/2)])
    a,b=mx+mw/2,sx+sw/2
    line(ax,[(a,ys[4]),(a,0.90),(b,0.90),(b,ys[4])]); c=(a+b)/2
    arrow(ax,[(c,0.90),(c,0.66)])
    box(ax,c-1.7,0.04,3.4,0.62,"Evidence base (n = 44)\n22 appraised + 22 supplementary",FILL,bold=True)
    for y,t in [(5.28+bh/2,"Identification"),(4.26+bh/2,"Screening"),(2.73+bh/2,"Retrieval and eligibility"),(1.20+bh/2,"Included")]:
        ax.text(0.17,y,t,rotation=90,ha="center",va="center",style="italic")
    save(fig,"fig2.png")

# Figure 3 years
def bars_style(ax):
    ax.spines[["top","right"]].set_visible(False); ax.set_axisbelow(True)
def f3():
    fig,ax=plt.subplots(figsize=(6.3,2.8))
    years=["2020","2021","2022","2023","2024","2025","2026"]; v=[1,8,4,7,5,2,17]
    ax.bar(years,v,color=ACC,width=0.62); [ax.text(i,n+0.3,str(n),ha="center") for i,n in enumerate(v)]
    ax.set_ylabel("Included studies"); ax.set_xlabel("Publication year"); ax.set_ylim(0,19); bars_style(ax); ax.grid(axis="y",color="#e2e2e2",lw=0.6)
    fig.tight_layout(); save(fig,"fig3.png")
def f4():
    fig,ax=plt.subplots(figsize=(6.3,3.5))
    s=["S1  ERP and process agility","S2  Technological capability","S3  Cloud and serverless","S4  Agentic AI","S5  Organisational conditions"]
    raw=[422,152,51,131,172]; uq=[372,56,50,131,57]; inc=[30,8,1,14,8]; ft=[13,4,0,9,4]; h=0.27
    y=list(range(5))
    ax.barh([i-h for i in y],raw,h,color="#d9d9d9",label="Raw records")
    ax.barh(y,uq,h,color=ACC2,label="Unique after deduplication")
    ax.barh([i+h for i in y],inc,h,color=ACC,label="Included (read in full)")
    for i in y:
        ax.text(raw[i]+5,i-h,str(raw[i]),va="center",fontsize=9); ax.text(uq[i]+5,i,str(uq[i]),va="center",fontsize=9)
        ax.text(inc[i]+5,i+h,f"{inc[i]} ({ft[i]})",va="center",fontsize=9)
    ax.set_yticks(y); ax.set_yticklabels(s); ax.invert_yaxis(); ax.set_xlim(0,480); ax.set_xlabel("Records"); bars_style(ax); ax.grid(axis="x",color="#e2e2e2",lw=0.6)
    ax.legend(frameon=False,ncol=3,loc="lower center",bbox_to_anchor=(0.3,1.0),fontsize=9.5)
    fig.tight_layout(); save(fig,"fig4.png")
def f5():
    fig,(a,b)=plt.subplots(1,2,figsize=(6.3,2.9),gridspec_kw={"width_ratios":[1.6,1]})
    l=["Enabling","Conditional","Mixed","Neutral","Constraining","Unsupported"]; v=[12,7,2,1,0,0]
    a.bar(l,v,color=ACC,width=0.62); [a.text(i,n+0.2,str(n),ha="center") for i,n in enumerate(v)]
    a.set_ylim(0,16); a.set_ylabel("Studies (n = 22)"); a.set_title("(a) Reported relationship",loc="left",fontsize=10)
    a.tick_params(axis="x",rotation=30); [t.set_ha("right") for t in a.get_xticklabels()]
    b.bar(["Direct","Adjacent"],[14,8],color=[ACC,ACC2],width=0.5); [b.text(i,n+0.2,str(n),ha="center") for i,n in enumerate([14,8])]
    b.set_ylim(0,16); b.set_title("(b) Proximity of evidence",loc="left",fontsize=10)
    for x in (a,b): bars_style(x); x.grid(axis="y",color="#e2e2e2",lw=0.6)
    fig.tight_layout(); save(fig,"fig5.png")

# Figure 6 framework
def f6():
    W,H=6.3,5.7; fig,ax=canvas(W,H)
    x,w,h=0.08,5.20,1.10
    ys=[4.55,3.08,1.61,0.14]
    layers=[("Layer 1: Anchorage","ERP process model, data model and transactional controls\nwhere process logic resides\nintegrity constraints that any adaptation must respect",FILL),
      ("Layer 2: Capability","Runtime flexibility, event-driven integration\nmodularity, API and service integration\nagent orchestration, cloud and serverless platforms (hypothesis only, P7)","white"),
      ("Layer 3: Conversion","Governance and accountability, explainability\nstaged adoption with prerequisites\nhuman and relational conditions","white"),
      ("Layer 4: Realised agility","Tolerance of deviation, attention to change\nrevision of execution\npreservation of integrity and accountability",FILL)]
    for y,(t,b,fc) in zip(ys,layers):
        box(ax,x,y,w,h,fc=fc); ax.text(x+0.14,y+h-0.20,t,fontweight="bold",fontsize=11,color=ACC,va="center",zorder=3)
        ax.text(x+0.14,y+(h-0.34)/2,b,va="center",linespacing=1.3,zorder=3)
    for i in range(3): arrow(ax,[(x+w/2,ys[i]),(x+w/2,ys[i+1]+h)])
    r=x+w; arrow(ax,[(r,ys[3]+h/2),(r+0.42,ys[3]+h/2),(r+0.42,ys[0]+h/2),(r,ys[0]+h/2)],color=ACC,ls=(0,(5,3)))
    ax.text(r+0.68,(ys[0]+ys[3]+h)/2,"proposed feedback into the process model",rotation=90,ha="center",va="center",color=ACC)
    save(fig,"fig6.png")

# Figure 7 confidence
def f7():
    fig,ax=plt.subplots(figsize=(6.3,3.5))
    p=["P1 Location of process logic","P2 Event-driven separation","P3 Integration, reconfiguration","P4 Governance of autonomy","P5 Explainability","P6 Stalled adoption","P7 Cloud and serverless"]
    lv=[3,2,2,2,2,3,0.5]
    d=["two full-text design families","two design-science, one setting","observed case + expert design","argued consistently, untested","prototype + meta-analysis","two designs, no counter-case","no direct evidence"]
    for i,(n,t) in enumerate(zip(lv,d)):
        ax.barh(i,n,0.55,color=ACC if n==3 else (ACC2 if n==2 else "#cfcfcf")); ax.text(n+0.08,i,t,va="center",fontsize=9.5)
    ax.set_yticks(range(7)); ax.set_yticklabels(p); ax.invert_yaxis(); ax.set_xlim(0,5.3)
    ax.set_xticks([0,1,2,3]); ax.set_xticklabels(["none","very low","low","moderate"]); ax.set_xlabel("Confidence grade")
    bars_style(ax); ax.grid(axis="x",color="#e2e2e2",lw=0.6)
    fig.tight_layout(); save(fig,"fig7.png")

# Figure 8 scenario
def f8():
    W,H=6.3,6.06; fig,ax=canvas(W,H)
    steps=["Sales\norder","Stock\ncheck","Purchas-\ning","Product-\nion plan","Ware-\nhouse","Trans-\nport","Invoic-\ning"]
    steps=["Sales\norder","Stock","Purchasing","Planning","Warehouse","Transport","Invoicing"]
    w=0.74; g=(6.24-7*w)/6
    for i,s in enumerate(steps):
        x=0.03+i*(w+g); box(ax,x,5.38,w,0.56,s,FILL if i==0 else "white",fs=10,bold=(i==0))
        if i<6: arrow(ax,[(x+w,5.66),(x+w+g,5.66)])
    cx=[0.03+i*(w+g)+w/2 for i in range(7)]
    for c in cx: line(ax,[(c,5.38),(c,5.18)])
    line(ax,[(cx[0],5.18),(cx[-1],5.18)])
    rows=[(4.05,0.84,"Layer 1\nAnchorage","One shared data model and rule set: stock, prices,\ncredit limits and audit trail. These stay correct\nwhile the order changes.",FILL),
      (2.70,1.06,"Layer 2\nCapability","Change reaches downstream steps through events\nor interfaces (P2, P3). The order flow can be altered\nwhile running if process logic is separable (P1).\nAn agent could propose a revised plan (P4).","white"),
      (1.45,0.96,"Layer 3\nConversion","Who may approve the change, and who is told.\nWhether it can be explained, traced and reversed\n(P4, P5). Whether people are ready to use the\nnew route (P6).","white"),
      (0.20,0.96,"Layer 4\nRealised agility","The change is absorbed, noticed in time and\ncarried through all steps. Integrity and\naccountability are kept. Remaining workarounds\nfeed back.",FILL)]
    for y,h,t,b,fc in rows:
        box(ax,0.03,y,6.24,h,fc=fc)
        ax.text(0.18,y+h/2,t,fontweight="bold",va="center",fontsize=10.5,zorder=3); ax.text(1.75,y+h/2,b,va="center",linespacing=1.25,zorder=3)
    arrow(ax,[(W/2,5.18),(W/2,rows[0][0]+rows[0][1])])
    for a,b in zip(rows,rows[1:]): arrow(ax,[(W/2,a[0]),(W/2,b[0]+b[1])])
    save(fig,"fig8.png")
for f in (f1,f2,f3,f4,f5,f6,f7,f8): f()
