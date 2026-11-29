import argparse,importlib.util,json,sys
from pathlib import Path
import numpy as np
S=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location("splices",S/"3f95_strong_99958_native_splice.py");P=importlib.util.module_from_spec(sp);sp.loader.exec_module(P)
p=argparse.ArgumentParser()
for q in ("collar","port","frozen","seed","core","overlay","native","new"):p.add_argument(q,type=Path)
o=p.parse_args();D=P.Data(o)
with np.load(o.new) as z:W=z["overlapC"].copy();newrg=z["window"].copy();m=int(z["modes"])
oldN=len(D.wide[2])+1;n=len(W)+1
half=np.pi/3;mat=D.ends.core.geo
q=P.rp.module("materialc","2ecf-r262-material-curvature-k617-cut.py")
hu=np.unique(np.r_[0.,half,(np.arange(193)+.317)*half/193,half-np.linspace(q.PLATEAU,q.JOINS[1],47)])
u=np.unique(np.concatenate([j*half+(hu if j%2==0 else half-hu) for j in range(6)]))
base_t=np.unique(np.r_[0,1,.095,np.linspace(0,1,D.seed[1]+1),np.linspace(0,1,D.frozen[1]+1),(np.arange(481)+.413)/481,.0001*np.linspace(0,1,25),1-.0001*np.linspace(0,1,25),
    np.linspace(*D.core[0],len(D.core[2])+2),np.linspace(*D.wide[0],oldN+1)])
t=np.unique(np.r_[base_t,np.linspace(*newrg,n+1)])
g=np.concatenate([P.chart.fixed_metric(D.ref,D.frozen,t[i:i+8]) for i in range(0,len(t),8)])
base_ids=np.searchsorted(t,base_t);rows=[dict(),dict()];prior=[-1.,-1.]
for h in range(0,len(u),96):
    us=u[h:h+96]
    replay=P.rp.Replay(D.br,D.ends,us)
    for j in range(0,len(t),12):
        ts=t[j:j+12];g0=g[j:j+12];keys=[(1,0),(0,1)];a=replay.jets(D.seed,ts,keys)
        c=P.loc.extension(D.br,*D.core,ts,us,keys,D.L);z=[v+w for v,w in zip(a,c)]
        for ix,state in enumerate((D.wide,(newrg,m,W))):
            vl=P.loc.extension(D.br,*state,ts,us,keys,D.L);v,w=[a+b for a,b in zip(z,vl)];e=P.norm(v,w,g0)
            for name,mask in (("whole",np.ones(len(ts),bool)),("original",np.isin(np.arange(j,j+len(ts)),base_ids)),("inlet",ts<=.13),("exterior",ts>.13),("first",ts<=.0255)):
                if not mask.any():continue
                box=e[mask];ii,jj=np.unravel_index(box.argmax(),box.shape);pk=float(box[ii,jj]);r=rows[ix].get(name,[-1])
                if pk>r[0]:rows[ix][name]=[pk,float(ts[mask][ii]),float(us[jj])]
print(json.dumps(dict(base=[len(base_t),len(u)],matched=[len(t),len(u)],rows=rows,physical=[P.st.digest(o.overlay),P.st.digest(o.new)])),flush=True)
