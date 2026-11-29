"""Physical total area against the complete frozen material metric on the bridge."""
import argparse, importlib.util, json, os
from pathlib import Path
for k in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):os.environ[k]="1"
import numpy as np
S=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location("splices",S/"3f95_strong_99958_native_splice.py");P=importlib.util.module_from_spec(sp);sp.loader.exec_module(P)
a=argparse.ArgumentParser()
for n in ("collar","port","frozen","seed","core","overlay","native"):a.add_argument(n,type=Path)
a.add_argument("--others",nargs="*",type=Path,default=[]);a.add_argument("--angles",type=int,default=241);a.add_argument("--degree",type=int,default=4)
o=a.parse_args();D=P.Data(o);paths=[o.overlay]+o.others;states=[];knots=[0,.0001/3,.0001,1-.0001,1-.0001/3,1.]
for q in [D.frozen,D.seed]:knots.extend(np.linspace(0,1,q[1]+1))
knots.extend(np.linspace(*D.core[0],len(D.core[2])+2))
for f in paths:
 with np.load(f) as zz:
  C=zz["overlapC"].copy();win=zz["window"].copy();states.append((win,int(zz["modes"]),C));knots.extend(np.linspace(*win,len(C)+2))
p=np.unique(knots);q,w=np.polynomial.legendre.leggauss(o.degree);dh=np.diff(p);t=(p[:-1,None]+dh[:,None]*(q+1)/2).ravel();weights=(dh[:,None]*w/2).ravel()
g=np.concatenate([P.chart.fixed_metric(D.ref,D.frozen,t[i:i+8]) for i in range(0,len(t),8)]);base=np.sqrt(np.prod(g,axis=1))
half=np.pi/3;u=(np.arange(o.angles)+.5)*half/o.angles;rr=P.rp.Replay(D.br,D.ends,u);total=np.zeros((len(states),len(t)));low=np.zeros_like(total);up=np.zeros_like(total)
for j in range(0,len(t),8):
 ts=t[j:j+8];K=[(1,0),(0,1)];x=rr.jets(D.seed,ts,K);c=P.loc.extension(D.br,*D.core,ts,u,K,D.L);v0,u0=[a+b for a,b in zip(x,c)]
 for h,state in enumerate(states):
  dv,du=P.loc.extension(D.br,*state,ts,u,K,D.L);V=v0+dv;U=u0+du
  area=np.linalg.norm(np.cross(V,U),axis=-1);total[h,j:j+len(ts)]=area.mean(axis=1)
  low[h,j:j+len(ts)]=(np.sum(V*V,axis=-1)/area).mean(axis=1);up[h,j:j+len(ts)]=(np.sum(U*U,axis=-1)/area).mean(axis=1)
target=float(weights@base);out=[]
length=np.sum(weights*np.sqrt(g[:,0]/g[:,1]));print(json.dumps(dict(frozen_conformal_length=D.L*length)),flush=True)
for hi,(f,y) in enumerate(zip(paths,total)):
 z=(y-base)*weights;out.append(dict(physical=P.st.digest(f),area_at_original=float(y@weights*D.L*2*np.pi),relative_total=float(z.sum()/target),capacities_over_target=[float(length/(weights@low[hi])),float(weights@(up[hi]*g[:,0]/g[:,1])/length)],weighted_radial=[float(z[(t>lo)&(t<hi)].sum()/target) for lo,hi in ((0,.03),(.03,.13),(.13,.36),(.36,.72),(.72,1))]))
print(json.dumps(dict(nrad=len(t),nang=o.angles,target_area=target*D.L*2*np.pi,fields=out)),flush=True)
