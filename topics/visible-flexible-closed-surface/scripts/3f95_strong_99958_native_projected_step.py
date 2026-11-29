"""Project true native inlet displacements into complete clamped strong-bridge position fields."""
import argparse,importlib.util,json,os,hashlib
from pathlib import Path
from types import SimpleNamespace
for name in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):os.environ[name]="1"
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog
S=Path(__file__).resolve().parent
s=importlib.util.spec_from_file_location("splice",S/"3f95_strong_99958_native_splice.py");P=importlib.util.module_from_spec(s);s.loader.exec_module(P)
def emit(key,**z):print(json.dumps(dict(stage=key,**z),allow_nan=False),flush=True)
def dsc(m):return [(i,3*j) for j in range(m+1) for i in range(3) if i!=1 or j]
def components(V,U,g):
    e,g0=g[:,0,None],g[:,1,None]
    return np.stack((np.sum(V*V,axis=-1)/e-1,np.sum(V*U,axis=-1)/np.sqrt(e*g0),np.sum(U*U,axis=-1)/g0-1),axis=2)
def spectral(q):
    e,f,g=np.moveaxis(q,2,0);return abs(e+g)/2+np.hypot((e-g)/2,f)
def lift(D,n):
    rg,M,W=D.wide;old=len(W)+1
    if n%old:raise ArithmeticError("Nonnested physical radial space")
    knot=lambda n:np.r_[np.zeros(5),np.linspace(0,1,n+1),np.ones(5)]
    b=BSpline(knot(old),np.pad(W,((3,3),(0,0))),5)
    for t in np.linspace(0,1,n+1)[1:-1]:
        if not np.any(b.t==t):b=b.insert_knot(t)
    if not np.array_equal(b.t,knot(n)):raise ArithmeticError("Different literal knots")
    return b.c[3:-3]
def basis(D,n):
    M=D.wide[1];cap=D.wide[0][1];L=D.L;half=np.pi/3;terms=dsc(M)
    ts=np.unique(np.r_[np.linspace(0,.13,263),np.linspace(0,.03,163),D.mesh,np.linspace(0,cap,n+1)[:int(.13*n/cap)+2]])
    u=(np.arange(257)+.5)*half/257
    keys=((0,0),(1,0),(2,0));raw=D.old(ts,u,keys);mask=ts<=D.mesh[-1];nat=D.native(ts[mask],u,keys)
    sd={k:nat[k]-raw[k][mask] for k in keys}
    transforms=[]
    for j in range(3):
        transforms.append(D.br.radial(ts/cap,n,j)/(L*cap)**j)
    free=np.where(np.max(abs(transforms[0]),axis=0)>0)[0];free=free[free<np.floor(.129*n/cap)-4]
    width=L*cap/n;weights=(1.,.7*width,.045*width**2)
    T=np.vstack([r[:,free]*w for r,w in zip(transforms,weights)])
    inverse=np.linalg.pinv(T,rcond=1e-11)
    fdesc=np.array(terms);k=fdesc[:,1];ax=fdesc[:,0]
    trig=np.cos(u[:,None]*k-(ax==1)*np.pi/2)
    avg=(1+(k>0))*trig/len(u)
    basis=[];labels=[]
    for cut in (.0045,.008,.014,.0238):
        if cut>D.mesh[-1]:continue
        p=D.native(np.array([cut]),u,keys);q=D.old(np.array([cut]),u,keys);diff=np.stack([(p[k]-q[k])[0] for k in keys]);within=ts<=cut
        for lens in ((.013,.010,.006),(.026,.017,.007),(.043,.030,.012),(.085,.036,.007)):
            arr=[]
            for a in range(3):
                z=np.zeros_like(raw[a,0]);z[within]=sd[a,0][:int(within.sum())]
                for j,ds in enumerate(lens):
                    ids=(ts>cut)&(ts<cut+ds);tt=(ts[ids]-cut)/ds
                    w=D.br.upper.polynomials(tt,a)[:,j]*(L*ds)**(j-a)
                    z[ids]+=w[:,None,None]*diff[j]
                arr.append(z)
            for harmonic in (0,3,9):
                w=np.cos(harmonic*u)
                fits=[]
                for raw0,cw in zip(arr,weights):
                    proj=np.zeros((len(ts),len(terms)))
                    for b in range(3):
                        ids=ax==b;proj[:,ids]=(raw0[:,:,b]*w)@avg[:,ids]
                    fits.append(cw*proj)
                controls=inverse@np.concatenate(fits)
                for v in (False,True):
                    C=np.zeros((n-1,len(terms)));C[free]=controls*(ax==2 if v else ax!=2)
                    basis.append(C);labels.append([cut,lens,harmonic,"vertical" if v else "horizontal"])
    return np.stack(basis),labels

class Grid:
    def __init__(self,D,t,u,n):
        self.D,self.t,self.u,self.n=D,t,u,n;self.g=np.concatenate([P.chart.fixed_metric(D.ref,D.frozen,t[i:i+8]) for i in range(0,len(t),8)])
        raw=D.old(t,u,((1,0),(0,1)));self.V,self.U=raw[1,0],raw[0,1]
        self.base=components(self.V,self.U,self.g);cap=D.wide[0][1];M=D.wide[1]
        self.r0=D.br.radial(t/cap,n,0);self.r1=D.br.radial(t/cap,n,1)/(D.L*cap)
        self.a0=D.br.angular(dsc(M),u,0);self.a1=D.br.angular(dsc(M),u,1)
    def delta(self,C):
        return np.einsum("tk,uck->tuc",self.r1@C,self.a0,optimize=True),np.einsum("tk,uck->tuc",self.r0@C,self.a1,optimize=True)
    def observe(self,C):
        p,q=self.delta(C);z=components(self.V+p,self.U+q,self.g);v=spectral(z);i,j=np.unravel_index(v.argmax(),v.shape)
        return float(v[i,j]),[float(self.t[i]),float(self.u[j])],z
    def sites(self,q,current):
        e,f,g=np.moveaxis(q,2,0);m=(e+g)/2;d=np.hypot((e-g)/2,f);ang=.5*np.arctan2(2*f,e-g)
        hits=[]
        for sign in (1.,-1.):
            val=sign*m+d;ix=np.argpartition(val.ravel(),-24)[-24:].tolist()
            for i in range(0,len(self.t),9):
                for j in range(0,len(self.u),17):
                    ss=val[i:i+9,j:j+17];a,b=np.unravel_index(ss.argmax(),ss.shape)
                    if ss[a,b]>.78*current:ix.append((i+a)*val.shape[1]+j+b)
            ix=np.unique(ix);ix=ix[np.argsort(val.ravel()[ix])[-220:]]
            for i,j in zip(*np.unravel_index(ix,val.shape)):
                theta=float(ang[i,j]+(np.pi/2 if sign<0 else 0))
                hits.append((int(i),int(j),sign,theta))
        return hits
    def cuts(self,sites,dirs,V,U):
        ix,jx,sg,th=map(np.array,zip(*sites));c=np.cos(th);s=np.sin(th);e,g=self.g[ix].T
        a=c/np.sqrt(e);b=s/np.sqrt(g);ray=a[:,None]*V[ix,jx]+b[:,None]*U[ix,jx]
        p=(2*sg*a)[:,None]*ray;q=(2*sg*b)[:,None]*ray
        J=np.empty((len(ix),len(dirs)))
        aa=np.empty((len(ix),self.a0.shape[-1]));bb=np.empty_like(aa)
        for start in range(0,len(ix),80):
            z=slice(start,start+80)
            aa[z]=np.einsum("jc,jck->jk",p[z],self.a0[jx[z]]);bb[z]=np.einsum("jc,jck->jk",q[z],self.a1[jx[z]])
        for k,D in enumerate(dirs):
            a,b=self.r1@D,self.r0@D
            for start in range(0,len(ix),128):
                z=slice(start,start+128)
                J[z,k]=np.einsum("ik,ik->i",a[ix[z]],aa[z])+np.einsum("ik,ik->i",b[ix[z]],bb[z])
        return J,sg*(np.sum(ray*ray,axis=1)-1)

def run(o):
    D=P.Data(o);ds,labels=basis(D,o.spans);n=o.spans;O=lift(D,n);cap=D.wide[0][1];half=np.pi/3
    T=np.unique(np.r_[np.linspace(0,.135,233),np.linspace(0,.038,101),D.mesh,[.005016632016632016,.023969620253164556,.08817671517671517,.0871875]])
    U=np.unique(np.r_[0.,half,(np.arange(177)+.37)*half/177,.1021126243,.3607154,.3985659])
    T2=np.unique(np.r_[np.linspace(0,.13,192),.14*(np.arange(231)+.61)/231,.005016632016632016,.023969620253164556,.08817671517671517,.0871875])
    U2=np.unique(np.r_[0.,half,(np.arange(193)+.631)*half/193,.46165010,.2220129,.34809856])
    grids=[Grid(D,t,u,n) for t,u in ((T,U),(T2,U2))]
    C=np.zeros_like(O);x=np.zeros(len(ds));scale=np.ones(len(ds));history=[];base=[g.observe(C)[0] for g in grids]
    emit("native-physical-projection-start",identities=D.ids,native=P.st.digest(o.native),spans=n,directions=len(ds),base=base)
    for level in range(o.steps):
        state0=[g.observe(C) for g in grids];current=max(z[0] for z in state0)
        states=[(g.V+v,g.U+w) for g in grids for v,w in [g.delta(C)]]
        cuts=[g.sites(z[2],current) for g,z in zip(grids,state0)];best=None
        for ex in range(7):
            rows=[g.cuts(s,ds,*v) for g,s,v in zip(grids,cuts,states)];A=np.vstack([b[0] for b in rows]);b=np.concatenate([a[1] for a in rows]);sc=np.minimum(.4,current/np.maximum(np.max(abs(A),axis=0),1e-9))
            lp=linprog(np.r_[np.zeros(len(ds)),1.],A_ub=np.c_[A*sc/current,-np.ones(len(A))],b_ub=-b/current,bounds=[(-1.5,1.5)]*len(ds)+[(0,1.000001)],method="highs")
            if not lp.success:break
            step=lp.x[:-1]*sc;dc=np.tensordot(step,ds,axes=1);raw=[g.observe(C+dc) for g in grids];goal=current*lp.x[-1]
            for a in (1.,.65,.35,.15,.06,.025,.01,.003,.001):
                y=C+a*dc;val=[g.observe(y)[0] for g in grids]
                if all(v<old[0]*(1-1e-8) for v,old in zip(val,state0)) and (best is None or max(val)<max(best[0])):best=(val,a*step,y,ex)
            start=0
            for i,(g,z) in enumerate(zip(grids,raw)):
                count=len(cuts[i]);left=np.asarray(lp.ineqlin.residual[start:start+count]);dual=-np.asarray(lp.ineqlin.marginals[start:start+count]);start+=count
                keep=np.unique(np.r_[np.flatnonzero(dual>1e-9),np.argsort(left)[:140]])
                extra=g.sites(z[2],goal);cuts[i]=list(dict.fromkeys([cuts[i][h] for h in keep]+extra))
            emit("actual-local-exchange",level=level+1,index=ex+1,cuts=[len(x) for x in cuts],guide=[z[0] for z in raw],best=best[0] if best else None)
            if max(z[0] for z in raw)<goal*1.001:break
        if best is None:break
        val,step,C,ex=best;x+=step;history.append(val);emit("native-fixed-metric-true-xyz",level=level+1,peaks=val,exchange=ex+1,delta=float(abs(C).max()))
    out=O+C
    with np.load(o.overlay) as z:tag=str(z["effectiveMouthSHA"])
    with o.out.open("xb") as f:np.savez_compressed(f,overlapC=out,window=D.wide[0],modes=D.wide[1],seedSHA=D.ids[3],frozenSHA=D.ids[2],previousSHA=D.ids[4],
            effectiveMouthSHA=tag,sourceSHA=P.st.digest(Path(__file__)),previousOverlaySHA=D.ids[5],nativeSHA=P.st.digest(o.native))
    emit("native-projected-field",sha=P.st.digest(o.out),history=history,labels=labels,coefficients=x.tolist())
if __name__=="__main__":
    p=argparse.ArgumentParser()
    for z in ("collar","port","frozen","seed","core","overlay","native","out"):p.add_argument(z,type=Path)
    p.add_argument("--spans",type=int,default=192);p.add_argument("--steps",type=int,default=4);run(p.parse_args())
