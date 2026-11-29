"""Change only material coordinates in the closed R336 family, on its fixed global target."""
import argparse
import hashlib
import json
import math
import os
from fractions import Fraction as Q
from pathlib import Path
for key in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):
    os.environ[key]="1"
import numpy as np
from scipy.linalg import solveh_banded
import importlib.util
ROOT=Path(__file__).resolve().parent
def module(stem):
    sp=importlib.util.spec_from_file_location(stem,ROOT/(stem+".py"));m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);return m
rp=module("3f95_strong_replay_raised")
step=module("3f95_short_anchored_metric").flat_step
def angular(u,m):
    k=np.r_[np.arange(m+1),np.arange(1,m+1)]*3
    v=np.arange(2*m+1)<=m
    ph=u[:,None]*k-(~v)*np.pi/2
    return v,np.cos(ph),-np.sin(ph)*k
def pair_jets(br,ends,state,t,u):
    """Physical first jets on paired (t_i,u_i), with the exact compact residual."""
    L,n,m,C=state
    dm,dc=ends.incoming_modes(80)
    rates=np.array(dm)[:,1]*.68*L
    arr=np.stack([dc[0],L*dc[1]+rates*dc[0],L*L*dc[2]+2*rates*L*dc[1]+rates*rates*dc[0]])
    desc=[(i,3*j) for j in range(m+1) for i in range(3) if i!=1 or j]
    ret=[[],[]]
    for start in range(0,len(t),128):
        v=t[start:start+128];angle=u[start:start+128]
        active=v<.095
        left=ends.left(angle[active]) if active.any() else None
        for idx,(a,b) in enumerate(((1,0),(0,1))):
            h=br.upper.polynomials(v,a)
            right=(h[:,3:]@(((-L)**np.arange(3))[:,None]*ends.rc))
            P=np.einsum("ni,nci->nc",right,br.angular(ends.rm,angle,b))
            env=sum(math.comb(a,j)*(br.upper.polynomials(v,j)[:,:3]@arr)*(-rates)**(a-j) for j in range(a+1))*np.exp(-v[:,None]*rates)
            if active.any():
                lh=br.upper.polynomials(v[active]/.095,a)[:,:3]*.095**(np.arange(3)-a)*L**np.arange(3)
                P[active]+=np.einsum("nj,jnc->nc",lh,left[:,b])
                env[active]-=lh@dc
            P+=np.einsum("ni,nci->nc",env,br.angular(dm,angle,b))
            P+=np.einsum("ni,nci->nc",br.radial(v,n,a)@C,br.angular(desc,angle,b))
            ret[idx].append(P/L**a)
    return tuple(np.concatenate(x) for x in ret)
def fixed_metric(basis,reference,t):
    v,u=basis.jets(reference,t,[(1,0),(0,1)])
    raw=np.stack([(q*q).sum(axis=-1).mean(axis=1) for q in (v,u)],axis=1)+2.**-60
    L=reference[0];width=.0001
    X=.16+L*t;r=.675+L*(1-t);w=.000055*(r/.5)**(-17)
    left=np.stack((np.ones(len(t)),(1+10*X**4)**2),axis=1);right=np.stack((1+w*w,r*r),axis=1)
    a=1-step((t-width/3)/(2*width/3));b=1-step(((1-t)-width/3)/(2*width/3))
    return raw*(1-a-b)[:,None]+left*a[:,None]+right*b[:,None]
def metric_error(q):
    return abs(q[...,0]+q[...,2])/2+np.hypot((q[...,0]-q[...,2])/2,q[...,1]/np.sqrt(2))
def diffeo(C,n,m,cap,L):
    tau=[Q(0)]*5+[Q(z) for z in np.linspace(0,1,n+1)]+[Q(1)]*5
    vals=np.zeros((n+5,C.shape[1]),dtype=object)+Q(0)
    vals[3:-3]=np.vectorize(Q,otypes=[object])(C)
    dx=np.zeros((n+4,C.shape[1]),dtype=object)+Q(0)
    for i in range(n+4):
        dx[i]=5*(vals[i+1]-vals[i])/(Q(L)*Q(cap)*(tau[i+6]-tau[i+1]))
    modes=np.array([int(z) for z in np.r_[np.arange(m+1),np.arange(1,m+1)]*3],dtype=object)
    bounds=[max(sum(abs(q)) for q in h) for h in (dx[:,:m+1],vals[:,:m+1]*modes[:m+1],dx[:,m+1:],vals[:,m+1:]*modes[m+1:])]
    sq=sum(v*v for v in bounds)
    if sq>=1:raise ValueError("The global contraction bound fails")
    return dict(absoluteJacobianEntryBounds=[math.nextafter(float(y),math.inf) for y in bounds],squaredFrobeniusUpper=math.nextafter(float(sq),math.inf))
def run(o):
    br,mat,ends=rp.physical_ports(o.collar,o.port,1.55)
    tag=hashlib.sha256(f"{rp.digest(o.port)}/{float(1.55).hex()}/{rp.digest(ROOT/'3f95_strong_raised_bridge.py')}".encode()).hexdigest()
    ch=rp.digest(o.collar)
    ref,seed=[rp.read_state(z,ch,tag) for z in (o.frozen,o.seed)]
    if rp.digest(o.seed)!="34ed75bd1bc650377de8a2d646637a17e6217adc627c74fd03cf5ae4b8cfc859":raise ValueError("Require R336")
    half=np.pi/3;L=seed[0];cap=o.window;m=o.modes;n=o.spans;k=2*m+1
    basis=rp.Replay(br,ends,(np.arange(181)+.5)*half/181)
    def build_grid(check):
        count=(4 if check else 3)*n
        t=np.unique(np.r_[0.,np.linspace(0,cap,n+1),cap*(np.arange(count)+(.34 if check else .62))/count,.095])
        u=np.unique(np.r_[0.,half,(np.arange(4*m+13)+(.31 if check else .62))*half/(4*m+13),half-np.linspace(mat.PLATEAU,mat.JOINS[1],23)])
        v,b,db=angular(u,m)
        rs=[br.radial(t/cap,n,j)/(L*cap)**j for j in range(2)]
        jets=rp.Replay(br,ends,u).jets(seed,t,[(1,0),(0,1),(2,0),(1,1),(0,2)])
        F0=fixed_metric(basis,ref,t)
        V,U,A,B,D=jets
        dot=lambda x,y:(x*y).sum(axis=-1)
        E,F,G=dot(V,V),dot(V,U),dot(U,U)
        Es,Eu,Fs,Fu,Gs,Gu=2*dot(V,A),2*dot(V,B),dot(A,U)+dot(V,B),dot(B,U)+dot(V,D),2*dot(U,B),2*dot(U,D)
        scales=np.stack((1/F0[:,0],np.sqrt(2/(F0[:,0]*F0[:,1])),1/F0[:,1]),axis=1)
        err=np.stack((E-F0[:,0,None],F,G-F0[:,1,None]),axis=2)*scales[:,None,:]
        # coefficients of (v,w), of (v_s,w_s), and of (v_u,w_u)
        zero=np.zeros_like(E)
        coeff=[((Es,Eu),(2*E,2*F),(zero,zero)),((Fs,Fu),(F,G),(E,F)),((Gs,Gu),(zero,zero),(2*F,2*G))]
        def row(i):
            active=np.flatnonzero(abs(rs[0][i])+abs(rs[1][i]))
            ix=(active[:,None]*k+np.arange(k)).ravel()
            rr,dr=[z[i,active] for z in rs]
            blocks=[]
            for j,terms in enumerate(coeff):
                mats=[np.where(v[None,:],a[i,:,None],b0[i,:,None]) for a,b0 in terms]
                J=(mats[0]*b+mats[2]*db)[:,None,:]*rr[None,:,None]+(mats[1]*b)[:,None,:]*dr[None,:,None]
                blocks.append(J.reshape(len(u),len(ix))*scales[i,j])
            return ix,np.stack(blocks,axis=1)
        return t,u,err,row
    source=build_grid(False);guard=build_grid(True)
    N=(n-1)*k;width=min(6,n-1)*k
    x=np.zeros(N)
    def linear(grid,x):
        t,u,e,row=grid
        out=e.copy()
        for i in range(len(t)):
            ix,J=row(i)
            if len(ix):out[i]+=J@x[ix]
        return out
    history=[]
    for it in range(o.steps):
        qq=linear(source,x);pk=metric_error(qq);previous=max(pk.max(),metric_error(linear(guard,x)).max())
        H=np.zeros((width,N));g=np.zeros(N)
        for i in range(len(source[0])):
            ix,J=source[-1](i)
            if not len(ix):continue
            w=1+o.weight*(pk[i]/pk.max())**2
            J=(J*w[:,None,None]).reshape(-1,len(ix));r=(qq[i]*w[:,None]).ravel()
            h=J.T@J;g[ix]+=J.T@r
            for j in range(len(ix)):H[j,ix[:len(ix)-j]]+=h.diagonal(j)
        sc=1/np.sqrt(np.maximum(H[0],1e-12))
        for j in range(len(H)):H[j,:N-j]*=sc[j:]*sc[:N-j]
        diag=H[0].copy();best=None
        for damp in (1e-8,1e-5,.002):
            H[0]=diag+damp
            dx=sc*solveh_banded(H,-sc*g,lower=True,check_finite=False)
            for f in (1.,.5,.25,.125,.0625):
                y=x+f*dx
                peak=max(metric_error(linear(grid,y)).max() for grid in (source,guard))
                if peak<previous and (best is None or peak<best[0]):best=(peak,y)
            if best is not None:break
        if best is None:break
        peak,x=best;history.append(peak);print("linear",it+1,peak,flush=True)
    C=x.reshape(n-1,k)
    cert=diffeo(C,n,m,cap,L)
    with o.out.with_suffix(".npz").open("xb") as f:np.savez_compressed(f,C=C,cap=cap,spans=n,modes=m,seedSHA=rp.digest(o.seed),frozenSHA=rp.digest(o.frozen))
    # The two by two pullback is reevaluated at actual paired material points.
    t=np.unique(np.r_[0.,1.,.095,cap,np.linspace(0,cap,n+1),np.linspace(0,1,seed[1]+1),(np.arange(o.radial)+.413)/o.radial,
                        .0001*np.linspace(0,1,11),1-.0001*np.linspace(0,1,11)])
    hu=np.unique(np.r_[0.,half,(np.arange(o.angles)+.317)*half/o.angles,half-np.linspace(mat.PLATEAU,mat.JOINS[1],29)])
    sections=np.arange(6) if o.full else [0]
    u=np.unique(np.concatenate([j*half+(hu if j%2==0 else half-hu) for j in sections]))
    peaks=np.zeros(2);places=[None,None];v,b,db=angular(u,m)
    B0=np.stack((b*v,b*(~v)),axis=2);B1=np.stack((db*v,db*(~v)),axis=2)
    for start in range(0,len(t),5):
        tt=t[start:start+5];rhs=fixed_metric(basis,ref,tt)
        good=tt<=cap
        off=[]
        for p,ab in ((0,B0),(1,B0),(0,B1)):
            rr=br.radial(np.clip(tt/cap,0,1),n,p)/(L*cap)**p;rr[~good]=0
            off.append(np.einsum("ri,uic->ruc",rr@C,ab))
        delta,dr,du=off
        st=tt[:,None]+delta[:,:,0]/L;ang=u[None,:]+delta[:,:,1]
        for stage in (0,1):
            if stage:
                V,U=pair_jets(br,ends,seed,st.ravel(),ang.ravel())
                V=V.reshape(len(tt),len(u),3);U=U.reshape(V.shape)
                V,U=(1+dr[:,:,0,None])*V+dr[:,:,1,None]*U,du[:,:,0,None]*V+(1+du[:,:,1,None])*U
            else:
                V,U=pair_jets(br,ends,seed,np.repeat(tt,len(u)),np.tile(u,len(tt)))
                V=V.reshape(len(tt),len(u),3);U=U.reshape(V.shape)
            E,F,G=[(y*z).sum(axis=2) for y,z in ((V,V),(V,U),(U,U))]
            q=np.stack((E/rhs[:,0,None]-1,F*np.sqrt(2/(rhs[:,0,None]*rhs[:,1,None])),G/rhs[:,1,None]-1),axis=2)
            err=metric_error(q);i,j=np.unravel_index(err.argmax(),err.shape)
            if err[i,j]>peaks[stage]:peaks[stage]=err[i,j];places[stage]=[float(tt[i]),float(u[j])]
    result=dict(physicalR336=rp.digest(o.seed),frozenSHA=rp.digest(o.frozen),warpSHA=rp.digest(o.out.with_suffix(".npz")),
                sourceSHA=rp.digest(Path(__file__)),window=cap,span=n,modes=m,radial=len(t),angles=len(u),
                history=history,diffeomorphism=cert,independentBeforeAfter=peaks.tolist(),locations=places)
    with o.out.open("x") as f:json.dump(result,f,indent=2);f.write("\n")
    print(json.dumps(result),flush=True)
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for name in ("collar","port","frozen","seed","out"):p.add_argument(name,type=Path)
    p.add_argument("--modes",type=int,default=18);p.add_argument("--spans",type=int,default=24);p.add_argument("--window",type=float,default=.36)
    p.add_argument("--steps",type=int,default=4);p.add_argument("--weight",type=float,default=18.)
    p.add_argument("--angles",type=int,default=103);p.add_argument("--radial",type=int,default=211);p.add_argument("--full",action="store_true")
    run(p.parse_args())
