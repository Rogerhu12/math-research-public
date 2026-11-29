"""Small, position-only active-set correction on the registered R338 bridge.

No target components or material coordinates are optimization variables.
The active rows are signed Gram Rayleigh quotients, signed physical principal
curvatures and full-meridian lengths. The normal problem lives in the space
of active inequalities, not that of a global sparse Cartesian Jacobian.
"""
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
for key in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):os.environ[key]="1"
import numpy as np
from scipy.ndimage import maximum_filter
from scipy.optimize import minimize
ROOT=Path(__file__).resolve().parent
def load(stem):
    sp=importlib.util.spec_from_file_location(stem,ROOT/(stem+".py"));m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);return m
rp=load("3f95_strong_replay_raised");stream=load("3f95_strong_streamed_inlet")
loc=load("3f95_strong_local_bridge");shared=load("3f95_short_banded_bridge")
germ=load("3f95_short_anchored_metric")
def run(o):
    br,mat,ends=stream.physical_ports(rp,o.collar,o.port,1.55)
    tag=hashlib.sha256(f"{stream.digest(o.port)}/{float(1.55).hex()}/{stream.digest(ROOT/'3f95_strong_raised_bridge.py')}".encode()).hexdigest()
    ch=stream.digest(o.collar);ref,seed=[rp.read_state(p,ch,tag) for p in (o.frozen,o.seed)]
    with np.load(o.previous,allow_pickle=False) as z:
        if str(z["seedSHA"])!=stream.digest(o.seed) or str(z["frozenSHA"])!=stream.digest(o.frozen):raise ValueError("Different underlying h24 or fixed metric")
        old=z["C"].copy();oldm=int(z["modes"]);a,b=z["region"].copy()
    n=o.spans;M=max(o.bands);L=seed[0];half=np.pi/3
    if (len(old)+1)%n:raise ValueError("The small correction must be representable on the parent grid")
    desc=[(i,3*j) for j in o.bands for i in range(3) if i!=1 or j];channels=len(desc)
    all_desc=[(i,3*j) for j in range(max(M,oldm)+1) for i in range(3) if i!=1 or j]
    slots=[all_desc.index(i) for i in desc]
    reference=rp.Replay(br,ends,(np.arange(181)+.5)*half/181)
    def target(t):
        rows=[]
        for j in range(0,len(t),12):
            v=t[j:j+12];V,U=reference.jets(ref,v,[(1,0),(0,1)])
            raw=np.stack([(q*q).sum(axis=2).mean(axis=1) for q in (V,U)],axis=1)
            rows.append(germ.join_germs(v,raw+2.**-60,L,.0001))
        return np.concatenate(rows)
    def base_jets(t,u,keys):
        fixed=rp.Replay(br,ends,u)
        blocks={key:[] for key in keys}
        for j in range(0,len(t),12):
            v=t[j:j+12];low=fixed.jets(seed,v,keys)
            high=loc.extension(br,[a,b],oldm,old,v,u,keys,L)
            for key,z,w in zip(keys,low,high):blocks[key].append(z+w)
        return {key:np.concatenate(rows) for key,rows in blocks.items()}
    def make(check):
        nt=(172 if check else 133);nu=(157 if check else 119)
        t=np.unique(np.r_[np.linspace(a,b,len(old)+2),np.linspace(a,b,n+1),a+(b-a)*(np.arange(nt)+(.347 if check else .617))/nt,.095])
        u=np.unique(np.r_[0.,half,(np.arange(nu)+(.371 if check else .597))*half/nu,half-np.linspace(mat.PLATEAU,mat.JOINS[1],17 if check else 11)])
        model=br.Field.__new__(br.Field);model.operator=False;model.t=t;model.u=u;model.shape=(len(t),len(u))
        model.base={key:z.reshape(-1,3) for key,z in base_jets(t,u,loc.orders).items()}
        model.factors={key:(br.radial((t-a)/(b-a),n,key[0])/(L*(b-a))**key[0],br.angular(desc,u,key[1])) for key in loc.orders}
        return model,target(t)
    train,tr=make(False);guard,vt=make(True)
    # Seven-point quadrature on all physical knots and both seam transitions.
    knots=np.unique(np.r_[np.linspace(0,1,ref[1]+1),np.linspace(0,1,seed[1]+1),np.linspace(a,b,len(old)+2),
                          np.linspace(a,b,n+1),0.,.095,.0001,.0001/3,1-.0001,1-.0001/3,1.])
    xi,wi=np.polynomial.legendre.leggauss(7)
    qt=((knots[1:,None]+knots[:-1,None])/2+np.diff(knots)[:,None]/2*xi).ravel()
    qw=(np.diff(knots)[:,None]/2*wi*L).ravel()
    qu=np.linspace(0,half,19)
    V0=base_jets(qt,qu,[(1,0)])[1,0];G=br.angular(desc,qu,0)
    rad=np.zeros((len(qt),n-1));mask=(qt>=a)&(qt<=b)
    rad[mask]=br.radial((qt[mask]-a)/(b-a),n,1)/(L*(b-a));l0=qw@np.sqrt(target(qt)[:,0])
    def meridians(x,deriv):
        V=V0+np.einsum("nc,ukc->nuk",rad@x.reshape(n-1,channels),G,optimize=True)
        speed=np.linalg.norm(V,axis=2);error=(qw@speed)/l0-1
        if not deriv:return error
        direction=np.einsum("nij,ijk->nik",V/speed[:,:,None],G,optimize=True)
        jac=np.einsum("n,nr,nuk->urk",qw/l0,rad,direction,optimize=True)
        return error,jac.reshape(len(qu),-1)
    opts=argparse.Namespace(sw=0.,kw=0.,kappa=8.6,support=.15)
    def observe(x):
        return [shared.objective(f,x,g,np.ones(f.shape),opts)[1] for f,g in ((train,tr),(guard,vt))]
    def collect(model,g,x,pk):
        (P,V,U,A,B,D,N,area),q,err,supp,dirs=shared.arrays(model,x,g)
        def basis(vec,key,i,j):
            rr,ang=model.factors[key];return (rr[i,:,None]*(vec@ang[j])[None,:]).ravel()
        def maxima(z,wall,count):
            pts=np.argwhere((z>=maximum_filter(z,size=(3,5),mode="nearest"))&(z>wall))
            return pts[np.argsort(z[pts[:,0],pts[:,1]])[-count:]] if len(pts)>count else pts
        rows=[];offset=[]
        for i,j in maxima(err,.65*pk,130):
            f=q[i,j];ang=.5*np.arctan2(np.sqrt(2)*f[1],f[0]-f[2])+(np.pi/2 if f[0]+f[2]<0 else 0)
            c=np.cos(ang)/np.sqrt(g[i,0]);s=np.sin(ang)/np.sqrt(g[i,1]);v=c*V[i,j]+s*U[i,j]
            rows.append(2*np.sign(f[0]+f[2])*(c*basis(v,(1,0),i,j)+s*basis(v,(0,1),i,j)))
            offset.append(o.factor*pk-err[i,j])
        for y,z,velocity,acc,d2,curv in dirs:
            for i,j in maxima(abs(curv),o.ceiling-.30,36):
                k=curv[i,j];nn=N[i,j];v=velocity[i,j];A0=acc[i,j];p=y[i,j];r=z[i,j]
                tang=(A0-nn*(A0@nn))/area[i,j]
                row=basis(np.cross(U[i,j],tang)-2*k*p*v,(1,0),i,j)+basis(np.cross(tang,V[i,j])-2*k*r*v,(0,1),i,j)
                for c,key in ((p*p,(2,0)),(2*p*r,(1,1)),(r*r,(0,2))):row+=basis(c*nn,key,i,j)
                rows.append(np.sign(k)*row/d2[i,j]);offset.append(o.ceiling-.015-abs(k))
        return rows,offset
    x=np.zeros((n-1)*channels)
    scale=np.tile(1./(1+(np.array(desc)[:,1]/o.freq_scale)**2),n-1)
    history=[]
    for step in range(o.steps+1):
        obs=observe(x);pk=max(y["gram"] for y in obs);le,Jl=meridians(x,True)
        summary=dict(peak=pk,absoluteCurvature=max(y["kappa"] for y in obs),support=min(y["minimumSupport"] for y in obs),
                     meridianMax=float(abs(le).max()),axis=float(le[0]))
        history.append(summary);print(step,json.dumps(summary),flush=True)
        if step==o.steps:break
        packed=[collect(model,g,x,pk) for model,g in ((train,tr),(guard,vt))]
        A=np.array([row for rows,_ in packed for row in rows]);v=np.array([d for _,offs in packed for d in offs])
        if o.length_rows:
            A=np.concatenate([A,np.sign(le[:,None])*Jl]);v=np.r_[v,abs(le).max()*.95-abs(le)]
        A*=scale
        diag=1/np.maximum(np.linalg.norm(A,axis=1),1e-12);A*=diag[:,None];v*=diag
        K=A@A.T
        best=None
        for ridge in (1e-6,.001,.03):
            def objective(alpha):
                z=K@alpha+ridge*alpha
                return .5*alpha@z+v@alpha,z+v
            sol=minimize(objective,np.zeros(len(v)),jac=True,bounds=[(0,None)]*len(v),method="L-BFGS-B",
                         options=dict(maxiter=350,ftol=1e-16,gtol=1e-12,maxls=30))
            dx=-scale*(A.T@sol.x)
            for fraction in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125,.00390625):
                z=x+fraction*dx;observed=observe(z);new=max(y["gram"] for y in observed)
                if new<pk*(1-1e-7) and max(y["kappa"] for y in observed)<o.ceiling and min(y["minimumSupport"] for y in observed)>.14:
                    if best is None or new<best[0]:best=new,z
            if best is not None:break
        if best is None:break
        x=best[1]
    # Lift the accepted smaller spline exactly in real arithmetic. Store the
    # actual rounded combined control vector, which the full replayer consumes.
    t=np.linspace(0,1,8*(len(old)+1)+1)
    lift=np.linalg.lstsq(br.radial(t,len(old)+1,0),br.radial(t,n,0)@x.reshape(n-1,channels),rcond=None)[0]
    out=np.zeros((len(old),len(all_desc)));out[:,:old.shape[1]]=old;out[:,slots]+=lift
    with o.out.with_suffix(".npz").open("xb") as f:
        np.savez_compressed(f,C=out,region=[a,b],modes=max(M,oldm),seedSHA=stream.digest(o.seed),frozenSHA=stream.digest(o.frozen),
                            previousSHA=stream.digest(o.previous),effectiveMouthSHA=tag,sourceSHA=stream.digest(Path(__file__)))
    result=dict(stateSHA=stream.digest(o.out.with_suffix(".npz")),parentSHA=stream.digest(o.previous),sourceSHA=stream.digest(Path(__file__)),
                bands=o.bands,radialSmallSpace=n,meridianLengthTarget=l0,history=history)
    with o.out.open("x") as f:json.dump(result,f,indent=2);f.write("\n")
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("collar","port","frozen","seed","previous","out"):p.add_argument(k,type=Path)
    p.add_argument("--bands",type=int,nargs="+",default=[0,1,2,3,4,5,6,7,8,10,12,14,17,21,25,31,38,46,54])
    p.add_argument("--spans",type=int,default=15);p.add_argument("--steps",type=int,default=18)
    p.add_argument("--ceiling",type=float,default=8.65);p.add_argument("--factor",type=float,default=.94)
    p.add_argument("--freq-scale",type=float,default=18.);p.add_argument("--length-rows",action="store_true")
    run(p.parse_args())
