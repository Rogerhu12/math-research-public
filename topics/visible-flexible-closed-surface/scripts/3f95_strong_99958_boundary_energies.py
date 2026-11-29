"""Physical two-rim Dirichlet energies bracketed by reference harmonic and dual flux trials."""
import argparse,hashlib,importlib.util,json,os
from pathlib import Path
from types import SimpleNamespace
for k in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):os.environ[k]="1"
import numpy as np
from scipy.linalg import solve_triangular
S=Path(__file__).resolve().parent
def mod(q):
    p=S/(q+".py");s=importlib.util.spec_from_file_location(q,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
canon=mod("3f95_strong_99958_canonical_moments")
def nodes(F,n,nu):
    k=[0,1,.0001/3,.0001,1-.0001,1-.0001/3]
    for q in (F.frozen,F.seed):k.extend(np.linspace(0,1,q[1]+1))
    for a,b,C in (F.core,(F.meta["window"],F.M,F.W)):k.extend(np.linspace(*a,len(C)+2))
    edges=np.unique(k);dt=np.diff(edges);r,w=np.polynomial.legendre.leggauss(n);r=(r+1)/2;w=w/2
    t=(edges[:-1,None]+dt[:,None]*r).ravel();g=np.concatenate([F.chart.fixed_metric(F.ref,F.frozen,t[i:i+8]) for i in range(0,len(t),8)])
    p=np.sqrt(g[:,0]/g[:,1]).reshape(-1,n);mean=p@w;parts=F.L*dt*mean
    # Polynomial Gauss antiderivative within the literal integration subinterval.
    from numpy.polynomial import Polynomial
    B=np.empty((n,n))
    for j in range(n):
        poly=Polynomial.fromroots(np.delete(r,j));poly=(poly/poly(r[j])).integ()
        B[:,j]=poly(r)-poly(0)
    pref=np.r_[0.,np.cumsum(parts)[:-1]]
    x=(pref[:,None]+F.L*dt[:,None]*(p@B.T)).ravel()
    return t,(np.arange(nu)+.371)*2*np.pi/nu,p.ravel(),F.L*(dt[:,None]*w).ravel(),x,float(np.sum(parts))
def basis(x,u,length,modes):
    mats=[];labs=[]
    mats.append((np.ones((len(x),len(u)))/length,np.zeros((len(x),len(u)))));labs.append(("through",0,"constant"))
    for k in modes:
        denominator=-np.expm1(-2*k*length)
        for side in ("left","right"):
            s=(x if side=="left" else length-x)
            e=np.exp(-k*s)/denominator;ee=np.exp(-2*k*(length-s));v=e*(1-ee);d=(-1 if side=="left" else 1)*k*e*(1+ee)
            for trig in ("cos","sin"):
                a,da=(np.cos(k*u),-k*np.sin(k*u)) if trig=="cos" else (np.sin(k*u),k*np.cos(k*u))
                mats.append((d[:,None]*a,v[:,None]*da));labs.append((side,k,trig))
    return np.stack([m[0] for m in mats],axis=-1),np.stack([m[1] for m in mats],axis=-1),labs
def reference(length,modes):
    H=np.zeros((1+4*len(modes),1+4*len(modes)));H[0,0]=1/length
    for j,k in enumerate(modes):
        # Angular integrals below are means over a full circle.
        a=.5*k/np.tanh(k*length);b=-k*np.exp(-k*length)/(-np.expm1(-2*k*length))
        i=1+4*j;H[i:i+4,i:i+4]=np.array([[a,0,b,0],[0,a,0,b],[b,0,a,0],[0,b,0,a]])
    return H
def whiten(H,A):
    L=np.linalg.cholesky(H);z=solve_triangular(L,A,lower=True);z=solve_triangular(L,z.T,lower=True).T
    return (z+z.T)/2,L
def witness(H,L,V,U,D,labels,which):
    val,w=np.linalg.eigh(V);j=(0 if which=="lowest" else -1);v=w[:,j];coef=solve_triangular(L.T,v,lower=False)
    ranks=np.argsort(-abs(coef))[:6]
    return dict(side=which,relative_DN_interval=[float(v@D@v-1),float(v@U@v-1)],coordinates=[(labels[i],float(coef[i])) for i in ranks]),coef
def compute(F,W,nt=6,nu=769,modes=(3,6,9,15,24,36,54,78,108),gradient=False):
    loc=mod("3f95_strong_local_bridge");t,u,p,ds,x,length=nodes(F,nt,nu);H=reference(length,modes)
    # Integrate only perturbations from the identity in the reference isothermal coordinates.
    # The unperturbed energy matrix is exact, including left-right interactions.
    up=np.zeros_like(H);dual=np.zeros_like(H);rows=None
    rr=F.rp.Replay(F.br,F.ends,u);keys=[(1,0),(0,1)];L=F.L;rg=F.meta["window"]
    def jets(start):
        y=t[start:start+5];z=rr.jets(F.seed,y,keys);c=loc.extension(F.br,*F.core,y,u,keys,L);w=loc.extension(F.br,rg,F.M,W,y,u,keys,L)
        return [a+b+d for a,b,d in zip(z,c,w)]
    def mom(A,B,weight):
        return A.T@(weight[:,None]*B)
    I=H.shape[0];labels=None
    for st in range(0,len(t),5):
        V,U=jets(st);n=len(V);o=slice(st,st+n);E,Fm,G=[np.einsum("...i,...i->...",v,w) for v,w in ((V,V),(V,U),(U,U))]
        area=np.linalg.norm(np.cross(V,U),axis=-1);g1=p[o,None]*G/area-1;g2=E/(p[o,None]*area)-1;f=-Fm/area
        z=ds[o,None]*p[o,None]/nu;hx,hu,labels=basis(x[o],u,length,modes);a,b=hx.reshape(-1,I),hu.reshape(-1,I)
        z1=(z*g1).ravel();z2=(z*g2).ravel();zf=(z*f).ravel()
        off=mom(a,b,zf);cross=off+off.T
        up+=mom(a,a,z1)+mom(b,b,z2)+cross
        dual+=mom(a,a,z2)+mom(b,b,z1)-cross
    uw,Lc=whiten(H,H+up);dw,_=whiten(H,H+dual);low=np.linalg.inv(dw);low=(low+low.T)/2
    # A single coefficient vector always labels both sides of the two-trial bound.
    q0,v0=witness(H,Lc,uw,uw,low,labels,"lowest");q1,v1=witness(H,Lc,low,uw,low,labels,"highest")
    data=dict(radial=len(t),angular=nu,conformal_length=length,raw_modes=list(modes),witnesses=[q0,q1],through=[float(low[0,0]-1),float(uw[0,0]-1)],
              complement_gap_norm=float(np.linalg.norm(uw-low,2)),minimum_bracket_gap=float(np.linalg.eigvalsh(uw-low)[0]))
    if not gradient:return data
    # Physical weak derivative of the entire upper energy using the same two fixed boundary combinations.
    desc=F.desc;rr0=F.br.radial(np.clip(t/F.cap,0,1),F.nw,0);rr1=F.br.radial(np.clip(t/F.cap,0,1),F.nw,1)/(F.cap*L)
    rr0[t>F.cap]=0;rr1[t>F.cap]=0;aa=F.br.angular(desc,u,0);ab=F.br.angular(desc,u,1)
    grad=np.zeros((2,*W.shape))
    for st in range(0,len(t),5):
        V,U=jets(st);o=slice(st,st+len(V));E,Fm,G=[np.sum(a*b,axis=-1)[:,:,None] for a,b in ((V,V),(V,U),(U,U))]
        a=np.linalg.norm(np.cross(V,U),axis=-1)[:,:,None];Dx,Du,_=basis(x[o],u,length,modes);av=(G*V-Fm*U)/a;au=(E*U-Fm*V)/a
        for j,cf in enumerate((v0,v1)):
            hs=(Dx@cf)[:,:,None]*p[o,None,None];hu=(Du@cf)[:,:,None]
            en=(G*hs**2-2*Fm*hs*hu+E*hu**2)/a
            pv=(2*hu**2*V-2*hs*hu*U-en*av)/a;pu=(2*hs**2*U-2*hs*hu*V-en*au)/a
            w=ds[o,None,None]/nu
            grad[j]+=rr1[o].T@np.einsum("tuc,uck->tk",w*pv,aa,optimize=True)+rr0[o].T@np.einsum("tuc,uck->tk",w*pu,ab,optimize=True)
    return data,grad
def input_field(o):
    st=mod("3f95_strong_streamed_inlet");chart=mod("3f95_strong_material_warp");rp=chart.rp;br,mat,ends=st.physical_ports(rp,o.collar,o.port,1.55)
    sha=canon.digest;ids=[sha(z) for z in (o.collar,o.port,o.frozen,o.seed,o.core,o.physical)]
    tag=hashlib.sha256(f"{ids[1]}/{1.55.hex()}/{sha(S/'3f95_strong_raised_bridge.py')}".encode()).hexdigest()
    frozen,seed=[rp.read_state(z,ids[0],tag) for z in (o.frozen,o.seed)]
    with np.load(o.core,allow_pickle=False) as z:core=z["region"].copy(),int(z["modes"]),z["C"].copy()
    with np.load(o.physical,allow_pickle=False) as z:
        if str(z["seedSHA"])!=ids[3] or str(z["frozenSHA"])!=ids[2] or str(z["previousSHA"])!=ids[4]:raise ValueError("Field dependencies differ")
        W=z["overlapC"].copy();rg=z["window"].copy();m=int(z["modes"])
    desc=[(i,3*j) for j in range(m+1) for i in range(3) if i!=1 or j]
    return SimpleNamespace(br=br,ends=ends,rp=rp,chart=chart,frozen=frozen,seed=seed,core=core,W=W,M=m,meta={"window":rg},cap=float(rg[1]),nw=len(W)+1,L=seed[0],desc=desc,ref=rp.Replay(br,ends,(np.arange(181)+.5)*np.pi/(3*181))),ids
if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    for name in ("collar","port","frozen","seed","core","physical"):ap.add_argument(name,type=Path)
    ap.add_argument("--radial-degree",type=int,default=6);ap.add_argument("--angles",type=int,default=769)
    ap.add_argument("--modes",type=int,nargs="+",default=[3,6,9,15,24,36,54,78,108])
    o=ap.parse_args();F,ids=input_field(o);print(json.dumps(dict(stage="actual-two-rim-energies",identities=ids,numerical=compute(F,F.W,o.radial_degree,o.angles,tuple(o.modes))),allow_nan=False),flush=True)
