"""Solve two actual annular invariant equations with the smallest smooth physical strain changes."""
import importlib.util,os,argparse
from pathlib import Path
for k in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):os.environ[k]="1"
import numpy as np
from scipy.linalg import cho_factor,cho_solve
S=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location("capacity_step",S/"capacity_step.py");Q=importlib.util.module_from_spec(sp);sp.loader.exec_module(Q)
N=Q.N;P=Q.P;G=Q.G
def normal(g,C,power):
    t=np.arange(0,len(g.t),3);u=np.arange(0,len(g.u),3);i,j=np.meshgrid(t,u,indexing='ij');ii,jj=i.ravel(),j.ravel()
    q=g.q(C);v=N.spectral(q);wt=(.02+(v[ii,jj]/v.max())**power)/len(ii)
    V0,U0=g.b.delta(C);V=V0+g.V;U=U0+g.U;e0,f0=V[ii,jj],U[ii,jj];e,gg=g.o.g[ii].T;rr=np.sqrt(e*gg);r2=np.sqrt(2.)
    K=C.size;H=np.zeros((K,K));b=np.zeros(K);h=0
    for k in range(0,len(ii),300):
        ix,jx=ii[k:k+300],jj[k:k+300];uu=e0[k:k+300];vv=f0[k:k+300];id=slice(k,k+len(ix));z=np.zeros_like(uu);w=wt[id]
        for l,ps,old in [(0,(2*uu/e[id,None],z),q[ix,jx,0]),(1,(r2*vv/rr[id,None],r2*uu/rr[id,None]),r2*q[ix,jx,1]),(2,(z,2*vv/gg[id,None]),q[ix,jx,2])]:
            M=g.b.rows(ix,jx,((1,0),(0,1)),ps);H+=M.T@(w[:,None]*M);b+=M.T@(w*old)
    return H,b
def run(o):
 D=P.Data(o);n,m=o.spans,o.modes;cap=D.wide[0][1];C=np.zeros((n-1,len(N.dsc(m))));h=np.pi/3
 t=np.unique(np.r_[np.linspace(0,cap,197),(np.arange(489)+.413)*cap/489,[.0050166320166,.0549126819127,.1172827442827,.3542889812889813]]);u=np.unique(np.r_[0,h,(np.arange(163)+.317)*h/163])
 g=Q.Metric(D,n,m,t,u);gt=Q.Metric(D,n,m,cap*(np.arange(423)+.61)/423,np.r_[0,(np.arange(157)+.72)*h/157,h])
 grids=[g,gt];energy=Q.Cap(D,n,m)
 geom=G.Geom(D,len(D.wide[2])+1);gf=Q.Factor(D,n,m,geom.t,geom.u);basK=geom.peak(geom.X)[0];limit=min(8.834,max(8.813,basK+.01))
 initial=[z.peak(z.q(C)) for z in grids];basis=[]
 for iteration in range(o.steps):
  residual=energy.measure(C);J,b,raw=energy.measure(C,True)
  peak=[v.peak(v.q(C)) for v in grids];G0=G.axpy(geom.X,gf.delta(C,geom.keys),1)
  if max(abs(b))<3e-8:break
  dirs=[];src=[]
  for p in (0,3,8,18):
   H,f=normal(g,C,p);diag=np.diag(H);floor=2e-7*diag.max();H.flat[::H.shape[0]+1]+=floor+2e-5*diag;fac=cho_factor(H)
   P0=cho_solve(fac,J.T);co=J@P0
   if np.linalg.cond(co)>1e9:raise ArithmeticError(("Near dependent invariant rows",co))
   part=-P0@np.linalg.solve(co,b);null=cho_solve(fac,-f);null-=P0@np.linalg.solve(co,J@null)
   for scale in (0,.25,.7,1.):
    d=(part+scale*null).reshape(C.shape);dirs.append(d);src.append((p,scale))
  states=[v.q(C) for v in grids];sites=[v.o.sites(q,max(peak)) for v,q in zip(grids,states)]
  ds=np.stack(dirs);best=None
  for exchange in range(6):
   from scipy.optimize import linprog
   A,b0=[],[]
   for v,ss in zip(grids,sites):
    z,zz=v.cuts(ss,C);A.append(z@ds.reshape(len(ds),-1).T);b0.append(zz)
   A=np.vstack(A);b0=np.concatenate(b0);sz=len(ds);pa=max(peak)
   # Each basis column solves both invariant equalities. A convex mixture does so too.
   res=linprog(np.r_[np.zeros(sz),1.],A_ub=np.c_[A/pa,-np.ones(len(A))],b_ub=-b0/pa,A_eq=np.r_[np.ones(sz),0][None],b_eq=[1.],bounds=[(0,1)]*sz+[(0,10)],method="highs")
   candidate=list(zip(dirs,src)) if exchange==0 else []
   if res.success:candidate.append((np.tensordot(res.x[:-1],ds,1),("LP",exchange)))
   if not candidate:break
   for d,label in candidate:
    dg=gf.delta(d,geom.keys)
    for al in (1.,.8,.6,.4,.25,.1,.04):
     pks=[v.peak(v.q(C+al*d)) for v in grids];ar=energy.measure(C+al*d);er=max(abs(ar[0]),abs(ar[2]));shape=geom.peak(G.axpy(G0,dg,al))
     if max(pks)>max(initial)*(1+o.allow) or shape[0]>limit:continue
     score=er+.22*max(0,max(pks)-max(initial))
     if er<max(abs(b))*(1-1e-6) and (best is None or score<best[0]):best=score,al*d,pks,ar,label,al,shape
   if not res.success:break
   d=np.tensordot(res.x[:-1],ds,1)
   for i,v in enumerate(grids):
    sites[i]=list(dict.fromkeys(sites[i]+v.o.sites(v.q(C+d),pa*res.x[-1])))
   N.emit("invariant-smooth-physical-guide",level=iteration,exchange=exchange,at_start=raw,peaks=peak,best=None if best is None else list(best[2:]))
  if best is None:break
  C+=best[1];N.emit("actual-physical-capacity-area-accept",level=iteration+1,which=best[4],alpha=best[5],K=best[6],peaks=best[2],invariants=best[3])
 if not np.any(C):return
 with np.load(o.overlay) as z:tag=str(z['effectiveMouthSHA'])
 with o.out.open("xb") as f:np.savez_compressed(f,overlapC=D.wide[2]+Q.lift(D,C,n,m),window=D.wide[0],modes=D.wide[1],seedSHA=D.ids[3],frozenSHA=D.ids[2],previousSHA=D.ids[4],effectiveMouthSHA=tag,sourceSHA=P.st.digest(Path(__file__)),previousOverlaySHA=D.ids[5])
 N.emit("new-capacity-area-field",sha=P.st.digest(o.out),invariants=energy.measure(C))
if __name__=='__main__':
 p=argparse.ArgumentParser()
 for n in ("collar","port","frozen","seed","core","overlay","native","out"):p.add_argument(n,type=Path)
 p.add_argument("--modes",type=int,default=5);p.add_argument("--spans",type=int,default=12);p.add_argument("--steps",type=int,default=3);p.add_argument("--allow",type=float,default=.12);run(p.parse_args())
