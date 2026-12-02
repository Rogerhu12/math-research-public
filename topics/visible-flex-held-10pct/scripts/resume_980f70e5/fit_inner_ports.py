"""Fit physical Gram values jointly in Cartesian interior splines and both genuine shape ports."""
import argparse
from fractions import Fraction
import json
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy.linalg import solveh_banded
from arc_port_jet import sha
from geometric_gram_step import strain
from inner_port_basis import InnerPorts


def angles(theta, components, frequency):
    phase = theta[:,None]*frequency
    sine = components == 1
    return (np.where(sine,np.sin(phase),np.cos(phase)),
            np.where(sine,np.cos(phase),-np.sin(phase))*frequency)


def sample_knots(k,e,n,original):
    density = .35 + .65*np.sqrt(e.max(axis=0)/max(e.max(),1e-30))
    length = np.r_[0,np.cumsum((density[1:]+density[:-1])*.5*np.diff(k))]
    initial = np.interp(np.linspace(0,length[-1],n+1),length,k)
    edges = np.array([.001,.002,.004,.008,.016,.032,.065,.12,.20,.36,.55])
    proposed = np.unique(np.r_[initial,k[-1]-edges[edges<k[-1]-k[0]]])
    # All spline breaks are trained. Exact shared Cartesian knots represent every break.
    pos = np.searchsorted(k,proposed).clip(1,len(k)-1)
    nearest = np.where(abs(k[pos]-proposed)<abs(k[pos-1]-proposed),pos,pos-1)
    inner = np.unique(k[nearest])
    orig = original[original<=k[-1]]
    oi = np.searchsorted(orig,inner).clip(1,len(orig)-1)
    oi = np.where(abs(orig[oi]-inner)<abs(orig[oi-1]-inner),oi,oi-1)
    snap = abs(orig[oi]-inner)<2.5e-5
    inner = np.unique(np.where(snap,orig[oi],inner))
    if not np.isin(inner,k).all():
        raise ValueError("The Cartesian sampling grid must contain every original shoulder knot")
    return np.r_[np.repeat(k[0],5),inner,np.repeat(k[-1],5)]


def eig(a):
    half=(a[...,0]+a[...,2])*.5
    gap=np.hypot((a[...,0]-a[...,2])*.5,a[...,1])
    return np.stack([half+gap,half-gap])


def port_columns(ports,z):
    """Cache angular data without the angle/radius/port tensor."""
    values=[]
    for i in range(len(z)):
        position,tangent,p,dz=ports.changes(z,i)
        projected=np.column_stack([ports.a0[c]@p[c] for c in (0,1)])
        derivative=np.column_stack([ports.a1[c]@p[c] for c in (0,1)])
        values.append((projected,position-projected,derivative,tangent-derivative,dz))
    return tuple(np.stack([v[k] for v in values],axis=-1) for k in range(5))


def port_gram_columns(cache,ports,j,vx,tx,h,r,ga):
    P,R,DP,DR,dz=cache
    ds=np.zeros((len(P),3,len(dz)));dt=np.zeros_like(ds)
    ds[:,:2]=P*ports.B[1][j]+R*ports.H[1][j]
    ds[:,2]=-ports.B[1][j]*dz
    dt[:,:2]=DP*ports.B[0][j]+DR*ports.H[0][j]
    ss=(ds-ga[:,None,None]*dt)/h[:,None,None]
    tt=dt/r[:,None,None]
    dot=lambda a,b:np.einsum('na,nap->np',a,b)
    return np.stack((2*dot(vx,ss),dot(vx,tt)+dot(tx,ss),2*dot(tx,tt)),axis=1)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ("grid","shoulder","out"):
        p.add_argument("--"+name,type=Path,required=True)
    p.add_argument("--end",type=float,default=1.5949426040405668)
    p.add_argument("--radial",type=int,default=125)
    p.add_argument("--modes",type=int,default=12)
    p.add_argument("--rounds",type=int,default=24)
    p.add_argument("--ridge",type=float,default=5e-11)
    p.add_argument("--min-material-gap",type=float,help="Design lower bound for the actual equatorial half-chord gap; the final diameter must be certified separately")
    selection=p.add_mutually_exclusive_group()
    selection.add_argument("--tied",action="store_true")
    selection.add_argument("--core-modes",nargs="+",help="Independent even support modes (space- or comma-separated), or all stored modes")
    a=p.parse_args()
    rec=json.loads(a.grid.with_suffix(".json").read_bytes())
    assert rec["arrays"]==sha(a.grid) and rec["tensor"]==sha(a.shoulder)
    with np.load(a.grid) as g:
        th=g["theta"]
        if th.max()>np.pi/2+1e-12:th=th[th<=np.pi/2+1e-12]
        keep=g["knots"]<=a.end
        k=g["knots"][keep];n=len(th);nr=len(k)
        V0,T0,G=[g[key][:n,keep,:].copy() for key in ("source_s","source_theta","target_Gram")]
    assert k[0]==0 and k[-1]==a.end and min(np.diff(k))>0
    h=np.sqrt(G[...,0]-G[...,1]**2/G[...,2]);r=np.sqrt(G[...,2]);ga=G[...,1]/G[...,2]
    del G
    with np.load(a.shoulder) as raw:
        original=raw["knots"].copy()
        assert a.end in original
        ports=InnerPorts(raw,a.end,th,k,a.tied,core_modes=a.core_modes)
        pairs=[(c,2*i+(c!=2)) for c in (0,1,2) for i in range(a.modes+1)]
        comp,freq=np.array(pairs).T
        assert all(j in raw["odd"] for j in freq[comp!=2])
        assert all(j==0 or j in raw["even"] for j in freq[comp==2])
    m=len(comp);pcount=len(ports.labels)
    gap_weights=2*(ports.freq%4==2)
    gap_sign=1. if float(ports.base@gap_weights)>=0 else -1.
    gap=lambda z:gap_sign*float(ports.coefficients(z)@gap_weights)
    gap_gradient=np.r_[gap_sign*(ports.basis@gap_weights),0.]
    def rho_lower(z):
        coeff=ports.coefficients(z)
        return Fraction(1)-sum(abs((1-int(k)**2)*Fraction.from_float(float(c))) for k,c in zip(ports.freq,coeff))
    if rho_lower(np.zeros(pcount))<=0:
        raise ValueError('The initial exact support bound does not certify a regular equator')
    if a.min_material_gap is not None:
        if not 0<a.min_material_gap<gap(np.zeros(pcount)):
            raise ValueError("The initial actual half-chord gap must exceed the positive design bound")
    A,At=angles(th,comp,freq)
    _,initial=strain(V0,T0,h,r,ga)
    knots=sample_knots(k,initial,a.radial,original)
    spl=BSpline(knots,np.eye(len(knots)-6),5)
    B=spl(k)[:,3:-3];D=spl(k,1)[:,3:-3]
    nb=B.shape[1];nv=nb*m
    q=np.zeros((nb,m));z=np.zeros(pcount)
    best=float(initial.max());bq=q.copy();bz=z.copy();records=[]
    tau=1.3*best*1e6+.001
    def evaluate(q,z):
        vs,ts=ports.first_jet(z)
        for c in (0,1,2):
            ix=comp==c
            vs[:,:,c] += A[:,ix]@(D@q[:,ix]).T
            ts[:,:,c] += At[:,ix]@(B@q[:,ix]).T
        V=V0+vs;T=T0+ts
        residual,error=strain(V,T,h,r,ga)
        return V,T,residual,error
    for it in range(a.rounds):
        V,T,res,err=evaluate(q,z)
        val=eig(res*1e6)
        vx=(V-ga[:,:,None]*T)/h[:,:,None];tx=T/r[:,:,None]
        axis=.5*np.arctan2(2*res[...,1],res[...,0]-res[...,2])
        cs=np.cos(axis);sn=np.sin(axis)
        unit=[np.stack(t,-1) for t in ((cs*cs,2*cs*sn,sn*sn),(sn*sn,-2*cs*sn,cs*cs),(-sn*cs,cs*cs-sn*sn,sn*cs))]
        mu=max(2e-8,.01*.68**(it/2))/(n*nr)
        minus=1/(tau-val);plus=1/(tau+val)
        assert min(minus.min(),plus.min())>0
        W=[mu*(minus[i]**2+plus[i]**2) for i in (0,1)]
        W.append(2*mu*(minus[0]*minus[1]+plus[0]*plus[1]))
        gt=mu*(minus-plus);ct=mu*(-minus**2+plus**2)
        grad=np.zeros(nv);cross=np.zeros((nv,pcount+1))
        gb=np.zeros(pcount+1);HH=np.zeros((pcount+1,pcount+1))
        gb[-1]=1-mu*(minus+plus).sum()
        HH[-1,-1]=W[0].sum()+W[1].sum()
        band=np.zeros((6*m,nv),order='F')
        port_cache=port_columns(ports,z)
        for j in range(nr):
            JP=port_gram_columns(port_cache,ports,j,vx[:,j],tx[:,j],h[:,j],r[:,j],ga[:,j])
            active=np.flatnonzero((B[j]!=0)|(D[j]!=0))
            ix=(active[:,None]*m+np.arange(m)).ravel()
            ds=(A[:,None,:]*D[j,active][None,:,None]
                -ga[:,j,None,None]*At[:,None,:]*B[j,active][None,:,None])/h[:,j,None,None]
            dt=At[:,None,:]*B[j,active][None,:,None]/r[:,j,None,None]
            x=vx[:,j,comp][:,None,:];t=tx[:,j,comp][:,None,:]
            JR=np.stack((2*x*ds,x*dt+t*ds,2*t*dt),axis=1).reshape(n,3,len(ix))
            local=np.zeros((len(ix),len(ix)))
            for b in (0,1,2):
                row=np.einsum("ni,nij->nj",unit[b][:,j],JR)
                pr=np.einsum("ni,nij->nj",unit[b][:,j],JP)
                w=W[b][:,j,None]
                pw=w*pr
                local+=row.T@(w*row)
                cross[ix,:pcount]+=row.T@pw
                HH[:pcount,:pcount]+=pr.T@pw
                if b<2:
                    grad[ix]+=row.T@gt[b,:,j]
                    gb[:pcount]+=pr.T@gt[b,:,j]
                    cross[ix,-1]+=row.T@ct[b,:,j]
                    HH[:pcount,-1]+=pr.T@ct[b,:,j]
            for u,col in enumerate(ix):
                band[ix[u:]-col,col]+=local[u:,u]
        HH[-1,:pcount]=HH[:pcount,-1]
        ridge=a.ridge*max(1.,band[0].mean())
        band[0]+=ridge
        HH[:pcount,:pcount]+=ridge*np.eye(pcount)
        rhs=np.empty((nv,pcount+2),order='F')
        rhs[:,0]=grad;rhs[:,1:]=cross
        solved=solveh_banded(band,rhs,lower=True,overwrite_ab=True,overwrite_b=True,check_finite=False)
        del band,rhs
        schur=HH-cross.T@solved[:,1:]
        S=(schur+schur.T)/2
        right=-gb+cross.T@solved[:,0]
        db=np.linalg.solve(S,right)
        active_gap=False
        if a.min_material_gap is not None and gap(z)+1e-6*float(gap_gradient@db)<a.min_material_gap+1e-12:
            # The true axis gap is linear in all support coefficients. Keep
            # every original Gram column and impose only this physical inequality.
            border=np.zeros((pcount+2,pcount+2))
            border[:-1,:-1]=S
            border[-1,:-1]=border[:-1,-1]=gap_gradient
            required=(a.min_material_gap+1e-12-gap(z))*1e6
            db=np.linalg.solve(border,np.r_[right,required])[:-1]
            active_gap=True
        dq=(-solved[:,0]-solved[:,1:]@db).reshape(q.shape)*1e-6
        dz=db[:pcount]*1e-6
        def cost(v,t):
            if np.max(abs(v))>=t:return np.inf
            return t-mu*np.log(t*t-v*v).sum()
        merit=cost(val,tau)
        for step in (1.,.8,.6,.4,.25,.15,.08,.04,.02,.01,.005,.002,.001):
            qt=q+step*dq;zt=z+step*dz;tt=tau+step*db[-1]
            if (a.min_material_gap is not None and gap(zt)<a.min_material_gap) or rho_lower(zt)<=0:
                continue
            _,_,rr,ee=evaluate(qt,zt)
            if ee.max()<best:
                best=float(ee.max());bq=qt.copy();bz=zt.copy()
            if cost(eig(rr*1e6),tt)<merit:
                q=qt;z=zt;tau=tt;break
        records.append([it,float(err.max()),best,tau,bz.tolist(),gap(bz),active_gap])
        print(records[-1],flush=True)
        out=a.out.with_suffix(".npz")
        with out.with_suffix(".partial").open("wb") as f:
            np.savez_compressed(f,coeff=bq,knots=knots,components=comp,frequencies=freq,
                ports=bz,port_labels=ports.labels,core_modes=ports.core_modes,tied=np.array(a.tied),end=a.end,
                shoulder=rec["tensor"],grid=rec["arrays"],best=best,
                minimum_material_gap=-1. if a.min_material_gap is None else a.min_material_gap,
                material_gap=gap(bz))
        out.with_suffix(".partial").replace(out)
    a.out.write_text(json.dumps(dict(source=sha(Path(__file__)),port_source=sha(Path(__file__).with_name("inner_port_basis.py")),
        shape=rec["tensor"],grid=rec["arrays"],initial=float(initial.max()),best=best,
        control=sha(out),radial_samples=nr,quarters=len(th),ports=ports.labels,core_modes=ports.core_modes,
        minimum_material_gap=a.min_material_gap,material_gap=gap(bz),
        core_rho_L1_lower=str(rho_lower(bz)),history=records),indent=2)+"\n")

if __name__=="__main__":
    main()
