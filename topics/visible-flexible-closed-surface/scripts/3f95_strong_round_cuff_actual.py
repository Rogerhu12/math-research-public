"""Hold the exact original arithmetic metric and fit the physical bridge to the opposite-slope R329 disk."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
from types import SimpleNamespace as NS

import numpy as np
from scipy.linalg import solve
from scipy.optimize import linprog


ROOT=Path(__file__).resolve().parent


def load(k):
    p=ROOT/(k+".py");spec=importlib.util.spec_from_file_location(k,p)
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m


lat=load("3f95_strong_terminal_latitude_positions")
cap=load("3f95_strong_round_r329_cap")
R,B=lat.R,lat.B
SOURCE=lambda:hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
OUTPUT_CUTS=(.72,.82,.88,.94,.98)


def round_receiver(F,cut):
    old=F.rp.Replay
    ref=F.reference
    end=F.real_ends
    rr,zs,zss=cap.macro(cap.RAD);r=float(cap.RAD)
    disk=np.zeros_like(end.rc)
    for i,(axis,k) in enumerate(end.rm):
        if k==0 and axis==0:disk[:,i]=(r,1.,0.)
        if k==0 and axis==2:disk[:,i]=(float(rr),float(zs),float(zss))
    length=F.L*(1-cut)
    integral=np.array([0.,.019,.74,.9821476091476091,.99993,.99999,1.])
    immutable=F.fixed(ref,F.ref,integral)
    class Replayed:
        def __init__(self,br,ends,u):
            self.raw=old(br,ends,u);self.br=br
            self.physical=ends is end;self.u=np.asarray(u);self.sym={}
        def jets(self,seed,t,orders):
            x=self.raw.jets(seed,t,orders)
            if not self.physical:return x
            t=np.asarray(t);mask=t>=cut
            if not mask.any():return x
            q=(t[mask]-cut)/(1-cut)
            for y,(a,b) in zip(x,orders,strict=True):
                if b not in self.sym:
                    self.sym[b]=np.einsum("uck,ik->iuc",self.br.angular(end.rm,self.u,b),disk-end.rc)
                h=self.br.upper.polynomials(q,a)[:,3:]*((-length)**np.arange(3))/length**a
                y[mask]+=np.einsum("ti,iuc->tuc",h,self.sym[b])
            return x
    F.rp=NS(Replay=Replayed)
    if F.reference is not ref or not np.array_equal(immutable,F.fixed(ref,F.ref,integral)):
        raise ArithmeticError("The physical mouth override modified the reference or its fixed metric")
    endu=np.arange(37)*2*np.pi/37
    endvals=R.Tensor(F,np.array([1.]),endu,R.ALL,False).X
    expected=cap.macro_curve(np.array([r]),endu)
    errors=[]
    for k,q in zip(R.ALL,expected,strict=True):
        v=endvals[k][0];co,si=np.cos(endu),np.sin(endu)
        glob=np.stack((v[:,0]*co-v[:,1]*si,v[:,0]*si+v[:,1]*co,v[:,2]),axis=-1)
        errors.append(float(np.max(abs(glob-q[0]))))
    if max(errors)>2e-10:raise ArithmeticError(("New physical mouth does not meet all six true cap jets",errors))
    B.emit("physical-Hermite-to-opposite-round-cap-same-181-reference",source=SOURCE(),inputs=F.ids,
           retained_reference_file=F.ids[2],baseline_parent=F.parent,cut=cut,two_jet_numerical_comparison=errors,
           true_cap=cap.exact_certificate(),maximum_radial_PVA_changes=list(np.max(abs(disk-end.rc),axis=1)))
    return F


def efirst(F):
    x,left=B.greville(F,F.n)
    sites=np.unique(np.r_[B.SITES,x[x>=.72],np.linspace(.72,1,211),1-np.linspace(0,.0001,37)])
    gl,w=np.polynomial.legendre.leggauss(5)
    t=((sites[:-1,None]+sites[1:,None])/2+np.diff(sites)[:,None]*gl/2).ravel()
    u=(np.arange(181)+.5)*np.pi/(3*181);T=R.Tensor(F,t,u,((1,0),(0,1)))
    V,U=T.X[1,0],T.X[0,1];e=T.g[:,0,None];gap=e-B.dot(V,V)
    modes=R.desc(F.mo);mag=F.L*np.diff(sites)[:,None]*w/2
    for kind in ("circumferential-mean-E","pointwise-E","pointwise-E-and-F"):
        m=V[:,:,0].mean(axis=1)[:,None] if kind.startswith("circum") else V[:,:,0]
        g=gap.mean(axis=1)[:,None] if kind.startswith("circum") else gap
        dv=np.zeros((len(t),len(u),2))
        if kind=="pointwise-E-and-F":
            a=U[:,:,:2];gg=B.dot(a,a);rhs=-V[:,:,2]*U[:,:,2]
            rad=e-V[:,:,2]**2-rhs**2/gg
            if rad.min()<=0 or (V[:,:,0]*a[:,:,1]-V[:,:,1]*a[:,:,0]).max()>=0:continue
            vel=rhs[:,:,None]*a/gg[:,:,None]+np.sqrt(rad/gg)[:,:,None]*np.stack((-a[:,:,1],a[:,:,0]),axis=2)
            dv=vel-V[:,:,:2]
        else:
            if m.max()>=0 or (m*m+g).min()<=0:continue
            dv[:,:,0]=g/(m-np.sqrt(m*m+g))
        amount=np.einsum("tj,tjuk->tuk",mag,dv.reshape(-1,5,len(u),2))
        delta=-np.concatenate((np.cumsum(amount[::-1],axis=0)[::-1],np.zeros((1,len(u),2))))
        for cut,width in ((.72,.055),(.80,.07),(.82,.04),(.88,.06),(.94,.025)):
            use=np.flatnonzero(left>=cut);xx=x[use];j=np.searchsorted(sites,xx)
            rhs=np.zeros((len(xx),len(modes)))
            for k,(a,l) in enumerate(modes):
                if a<2:
                    tr=np.sin(l*u) if a==1 else np.cos(l*u)
                    rhs[:,k]=(2 if l else 1)*(delta[j,:,a]@tr)/len(u)
            rhs*=R.smooth((xx-cut)/width)[:,None]
            C=np.zeros((F.n-1,len(modes)));T0=F.br.radial(xx,F.n,0)[:,use]
            C[use]=solve(T0,rhs,assume_a="gen")
            if np.max(abs(T0@C[use]-rhs))>3e-13:raise ArithmeticError("E-first physical projection failed")
            yield (kind,cut,width),C


def peak(Q):
    eigen=np.linalg.eigvalsh(Q)
    return np.max(abs(eigen),axis=-1)


def gram(V,U,e,g):
    a=B.normalized(V,U,e,g)
    return np.stack((a[:,:,0],a[:,:,1],a[:,:,1],a[:,:,2]),axis=-1).reshape(*a.shape[:2],2,2)


def proposals(F,T):
    e,g=T.g.T;v,u=T.X[1,0],T.X[0,1]
    pool={}
    def consider(key,recipe,C):
        dv,du=T.add(C,1,0),T.add(C,0,1)
        best=min(float(B.spectral(B.normalized(v+a*dv,u+a*du,e,g)).max()) for a in (.03125,.125,.5,1.25))
        old=pool.get(key)
        if old is None or best<old[0]:pool[key]=(best,recipe,C)
    for meta,C in efirst(F):consider(meta[:2],meta,C)
    for meta,C in lat.directions(F):
        cut,width,hr,hz,ax=meta
        if cut not in (.72,.82,.86,.9,.94):continue
        consider(("physical-winding",cut,hr),("physical-winding",*meta),C)
    return [(r,c) for val,r,c in pool.values()]


def nonlinear_fit(F,T,raw):
    e,g=T.g.T;v0,u0=T.X[1,0],T.X[0,1];v=v0.copy();u=u0.copy()
    recipe=[r for r,c in raw];cs=np.stack([c for r,c in raw])
    dV=np.stack([T.add(c,1,0) for c in cs]);dU=np.stack([T.add(c,0,1) for c in cs])
    scale=np.maximum(1.,np.maximum(np.max(abs(dV),axis=(1,2,3)),np.max(abs(dU),axis=(1,2,3)))/.00035)
    dV/=scale[:,None,None,None];dU/=scale[:,None,None,None];k=len(cs)
    coeff=np.zeros(k);history=[];active=set()
    for step in range(8):
        q=gram(v,u,e,g);base=float(peak(q).max())
        if base<=2e-14:break
        dq=np.stack((2*B.dot(dV,v)/e[None,:,None],
                     (B.dot(dV,u)+B.dot(dU,v))/np.sqrt(e*g)[None,:,None],2*B.dot(dU,u)/g[None,:,None]),axis=-1)
        def add(Q):
            mags=peak(Q)
            for part in np.array_split(np.arange(len(T.t)),min(34,len(T.t))):
                ix=np.argpartition(-mags[part].ravel(),min(11,mags[part].size-1))[:12]
                for jt,ju in zip(*np.unravel_index(ix,mags[part].shape)):active.add((int(part[jt]),int(ju)))
        add(q)
        choices=[];rows=[];b=[]
        for rnd in range(5):
            ii,jj=np.array(sorted(active)).T
            use=q[ii,jj] if not choices else choices[-1][1][ii,jj]
            _,rot=np.linalg.eigh(use);M=dq[:,ii,jj]
            # Keep both signs of each sampled Rayleigh direction. A direction
            # that supplied the largest eigenvalue can become the smallest
            # one after a physical step, including on a diagonal fixture.
            for j in (0,1):
                a,z=rot[:,0,j],rot[:,1,j];ray=np.stack((a*a,2*a*z,z*z),axis=1)
                linear=np.einsum("kji,ji->jk",M,ray)
                value=np.einsum("ji,ji->j",q[ii,jj][:,(0,0,1),(0,1,1)],ray)
                rows.extend((linear,-linear));b.extend((-value,value))
            A=np.vstack(rows);rhs=np.concatenate(b)
            ans=linprog(np.r_[np.zeros(k),1.],A_ub=np.column_stack((A/base,-np.ones(len(rhs)))),
                        b_ub=rhs/base,bounds=[(-3,3)]*k+[(0,1.02)],method="highs")
            if not ans.success:break
            delta=ans.x[:-1]
            dv=np.einsum("i,ipqc->pqc",delta,dV);du=np.einsum("i,ipqc->pqc",delta,dU)
            nxt=gram(v+dv,u+du,e,g)
            add(nxt);choices.append((delta,nxt,dv,du))
        best=None
        for d,_,dv,du in choices:
            for a in (1.,.65,.4,.25,.125,.0625,.03125,.015625):
                m=float(B.spectral(B.normalized(v+a*dv,u+a*du,e,g)).max())
                if m<base*(1-1e-8) and (best is None or m<best[0]):best=(m,a,d,dv,du)
        if best is None:break
        m,a,d,dv,du=best;coeff+=a*d/scale;v+=a*dv;u+=a*du
        history.append((m,coeff.copy()))
    return recipe,cs,history


def run(o):
    raw=R.collect(o)
    guard_t=np.unique(np.r_[B.SITES,R.PARTS,.72+.28*(np.arange(701)+.219)/701,1-np.linspace(0,.0001,73)])
    guard_u=np.r_[0.,np.pi/3,2*np.pi*(np.arange(581)+.271)/581]
    oldcap=R.Tensor(raw,guard_t,guard_u,((1,0),(0,1)));ee,gg=oldcap.g.T
    old_sample=R.scores(oldcap,B.normalized(oldcap.X[1,0],oldcap.X[0,1],ee,gg))[0]
    del oldcap
    F=round_receiver(raw,.94)
    t=np.unique(np.r_[B.SITES,R.PARTS,np.linspace(.72,1,293),1-np.linspace(0,.0001,43),
                         .72+.28*(np.arange(277)+.391)/277,.9823490375203915])
    angles=np.r_[0.,np.pi/3,(np.arange(115)+.5)*np.pi/(3*115)]
    T=R.Tensor(F,t,angles,((1,0),(0,1)))
    rr=proposals(F,T);recipes,C,history=nonlinear_fit(F,T,rr)
    val_t=np.unique(np.r_[B.SITES,R.PARTS,.72+.28*(np.arange(701)+.219)/701,1-np.linspace(0,.0001,73)])
    u=np.r_[0.,np.pi/3,2*np.pi*(np.arange(581)+.271)/581]
    val=R.Tensor(F,val_t,u,((1,0),(0,1)));e,g=val.g.T;V,U=val.X[1,0],val.X[0,1]
    original=R.scores(val,B.normalized(V,U,e,g))
    ts=np.unique(np.r_[B.SITES,R.PARTS,np.linspace(.72,1.,401),1-np.linspace(0,.0001,55)])
    geom=R.Tensor(F,ts,np.r_[0,np.pi/3,(np.arange(227)+.3)*np.pi/(3*227)],R.ALL,False)
    B.emit("actual-round-cuff-column-set",scope="real exterior samples with original frozen target",directions=recipes,
           old_M15_parent_peak=old_sample,round_cap_parent_peak=original[0],parent_sampled_geometry=R.geometry(geom,np.zeros_like(C[0])),accepted_training=len(history))
    out=o.work/"round-cap-positions";out.mkdir(exist_ok=False)
    passing=[]
    for j,(m,cf) in enumerate(history,1):
        dc=np.einsum("k,kql->ql",cf,C)
        Q=B.normalized(V+val.add(dc,1,0),U+val.add(dc,0,1),e,g)
        path=out/f"round-cap-actual-{j}.npz"
        np.savez_compressed(path,C=dc,parent=F.parent,frozen=F.ids[2],source=SOURCE(),right_orientation=-1,hermite_cut=.94)
        verified=R.scores(val,Q);geom_sample=R.geometry(geom,dc)
        valid=(geom_sample["curvature"]<9.52 and geom_sample["norm"]<1.737 and geom_sample["support"]>.115
               and geom_sample["mixed"]<3.590 and geom_sample["height"]>.348 and geom_sample["area"]>0)
        if valid and verified[0][0]<min(old_sample[0],original[0][0]):passing.append((verified[0][0],B.digest(path)))
        B.emit("actual-opposite-disk-and-joint-position",step=j,physical=B.digest(path),train_peak=m,
               frozen=F.ids[2],parent=F.parent,verified=verified,sampled_geometry=geom_sample,sample_shape_gates=valid,
               whole_exterior_grid=[len(val_t),len(u)],scope="true cap C2 seam and sampled exterior, full bridge remains open")


    B.emit("actual-same-target-opposite-disk-and-tail-selection",passed=len(passing),selected=min(passing) if passing else None)


def fixture():
    br=load("3f95_short_bridge");modes=R.desc(2)
    length=1.23
    old=np.array([[.675,1.55],[1.,3.4e-7],[0.,-8.4e-6]])
    coef=np.zeros((3,len(modes)));coef[:,:2]=old
    coef[0,2]=1.e-5
    ends=NS(rm=modes,rc=coef)
    class Old:
        def __init__(self,br,e,u):self.u=u;self.e=e
        def jets(self,seed,t,orders):
            out=[]
            for a,b in orders:
                h=br.upper.polynomials(t,a)[:,3:]*((-length)**np.arange(3))/length**a
                z=np.einsum("ti,ij,ucj->tuc",h,self.e.rc,br.angular(modes,self.u,b),optimize=True)
                out.append(z)
            return out
    def constant(unused,ref,t):return np.ones((len(t),2))
    field=NS(rp=NS(Replay=Old),br=br,real_ends=ends,L=length,reference=object(),ref=(),
             fixed=constant,n=12,mo=2,active=[],seed=(),ids=("a","b","unchanged-fixture-g","d"),parent="fixture")
    round_receiver(field,.94)
    class Tiny:
        t=np.linspace(.72,1.,17)
        g=np.ones((17,13,2))[:,0]
        def __init__(self):
            self.X={k:np.zeros((17,13,3)) for k in ((1,0),(0,1))}
            self.X[1,0][:,:,0]=1.0001;self.X[0,1][:,:,1]=.9999
        def add(self,C,a,b):
            vals=np.zeros((17,13,3))
            vals[:,:,0 if a else 1]=(-1 if a else 1)*.00015*C[0,0]
            return vals
    _,_,hist=nonlinear_fit(field,Tiny(),[(("synthetic-coupled-position",),np.ones((1,1)))])
    if not hist or hist[-1][0]>1e-9:raise ArithmeticError(("The coupled spectral exchange failed its sample",hist))
    B.emit("analytic-round-cuff-and-real-position-exchange-fixture",accepted=len(hist),last_peak=hist[-1][0])


if __name__=="__main__":
    a=argparse.ArgumentParser(description=__doc__);a.add_argument("work",nargs="?",type=Path);a.add_argument("--fixture",action="store_true")
    a.add_argument("--manifest",type=Path);a.add_argument("--legacy-source",type=Path)
    o=a.parse_args();fixture()
    if not o.fixture:
        if not o.work or not (o.manifest or o.legacy_source):a.error("Supply the actual physical input or prefix source")
        run(o)
