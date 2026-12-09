"""Move the corrected physical chiral sphere in its true registered material clock."""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog
from scipy.sparse import bmat, csr_matrix, eye

import r940_install_the_full_nonharmonic_fourth_waist_trace_on_the_actual_restored_chiral_cap as installed
import r940_restore_the_actual_chiral_cap_focal_spectrum_by_exchanging_the_true_cartesian_radius_and_diameter_contacts as physical

chart=installed.chart
model=installed.model
PI=np.pi


class Directions:
    def __init__(self,cfg):
        self.nb=cfg["new_basis_count"];n=self.nb
        k=np.r_[np.zeros(4),np.arange(1,n-3)/(n-3),np.ones(4)]
        self.spline=BSpline(k,np.eye(n),3)
        self.keys=[(j,trig,ax) for j in range(cfg["new_frequency"]+1)
                   for trig in range(2 if j else 1) for ax in ([0,1] if j%2 else [2])]
        self.keys.extend([(7,2,0),(7,3,0),(7,2,1),(7,3,1),(6,4,2)])
        self.axes=np.repeat([a for j,f,a in self.keys],n)
        self.freeze=cfg["merge_tail_y"]

    def basis(self,t,u,world):
        r,rt,rtt,s,st,stt,_,_,_=model.reference(t)
        rad=(r,rt,rtt);sj=(s,st,stt);one=(1-s,-st,-stt)
        B=self.spline(s);dB=self.spline(s,1);d2B=self.spline(s,2)
        bjet=(B,dB*st[:,None],d2B*st[:,None]**2+dB*stt[:,None])
        y=np.cos(t);sy=np.sin(t);width=.13
        g,gy,gyy=installed.step((y-self.freeze)/width)
        cutoff=(g,-sy*gy/width,sy**2*gyy/width**2-y*gy/width)
        radial=model.times(model.power(one,2),cutoff)
        T,k=model.exact_waist(u);wa=world.phase(u);N=np.column_stack((T[:,1],-T[:,0]))
        e=np.column_stack((np.cos(u),np.sin(u)));eu=np.column_stack((-e[:,1],e[:,0]))
        M=(wa-e,T-eu,-k[:,None]*N+e)
        Z=(np.sum(wa*wa,axis=1),2*np.sum(wa*T,axis=1),2*(1-k*np.sum(wa*N,axis=1)))
        value=np.empty((6,len(t),len(self.axes)))
        evs=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
        for i,(j,tag,axis) in enumerate(self.keys):
            if tag<2:
                h=np.sin(j*u) if tag else np.cos(j*u)
                hu=j*np.cos(j*u) if tag else -j*np.sin(j*u)
                ang=(h,hu,-j*j*h)
            elif tag==4: ang=Z
            else: ang=tuple(v[:,tag-2] for v in M)
            w=model.times(model.power(rad,j),radial)
            w=model.times(tuple(x[:,None] for x in w),bjet)
            for k,(d,l) in enumerate(evs):
                value[k,:,i*self.nb:(i+1)*self.nb]=w[d]*ang[l][:,None]
        return value


class Prepared:
    def __init__(self,q,J,sc,shape,name,world,directions):
        self.axes=directions.axes
        self.shape=shape;self.name=name;self.q=q
        self.base=world.jets(q[:,0],q[:,1])
        self.B=directions.basis(q[:,0],q[:,1],world.core)
        self.J=J;self.sc=sc
        self.ids=[np.flatnonzero(self.axes==i) for i in range(3)]
        if name=="geometric":
            factor=np.stack((1+0*sc[:,0],sc[:,0],sc[:,1],sc[:,0]**2,sc.prod(axis=1),sc[:,1]**2))
            self.base/=factor[:,:,None];self.B/=factor[:,:,None]
        else:
            self.t0=(self.B[1]*J[:,0,0,None]+self.B[2]*J[:,1,0,None])/sc[:,0,None]
            self.t1=(self.B[1]*J[:,0,1,None]+self.B[2]*J[:,1,1,None])/sc[:,1,None]
            self.B=self.B[:3].copy();self.base=self.base[:3].copy()
        self.B_axes=[np.ascontiguousarray(self.B[:,:,indices]) for indices in self.ids]

    def state(self,z):
        F=self.base.copy()
        for a,indices in enumerate(self.ids):
            F[:,:,a]+=self.B_axes[a]@z[indices]
        return F

    def metric(self,z,deriv=False):
        F=self.state(z)
        U=(F[1]*self.J[:,0,0,None]+F[2]*self.J[:,1,0,None])/self.sc[:,0,None]
        V=(F[1]*self.J[:,0,1,None]+F[2]*self.J[:,1,1,None])/self.sc[:,1,None]
        G=np.einsum("nhi,nhj->nij",np.stack((U,V),axis=2),np.stack((U,V),axis=2))
        n,m=self.shape
        H=G.reshape(n,m,2,2).mean(axis=1)
        W=np.repeat(np.linalg.inv(np.linalg.cholesky(H)),m,axis=0)
        lam,Q=np.linalg.eigh(W@G@W.swapaxes(1,2))
        val=np.stack((1-lam[:,0],lam[:,1]-1))
        summary={"peak":float(val.max()),"rms":float(np.sqrt(np.mean((lam-1)**2))),
                 "spectrum":[float(lam.min()),float(lam.max())],
                 "comparison_positive":float(np.linalg.eigvalsh(H).min())}
        if not deriv:return val,None,summary
        u,v=U[:,self.axes],V[:,self.axes]
        A=2*u*self.t0;B=u*self.t1+v*self.t0;C=2*v*self.t1
        av=lambda a:np.repeat(a.reshape(n,m,-1).mean(axis=1),m,axis=0)
        Am,Bm,Cm=av(A),av(B),av(C)
        dirs=W.swapaxes(1,2)@Q
        jac=[]
        for j,sg in ((0,-1),(1,1)):
            p=dirs[:,0,j,None];q=dirs[:,1,j,None];L=lam[:,j,None]
            jac.append(sg*(p*p*(A-L*Am)+2*p*q*(B-L*Bm)+q*q*(C-L*Cm)))
        return val,np.stack(jac),summary

    def geo(self,z,cfg,indices=None):
        f=self.state(z)
        if indices is None:
            vals,_=physical.actual_constraints(f,None,cfg["radius"],cfg["centered_diameter"],cfg["focal_ceiling"])
            return vals
        f=f[:,indices]
        C=np.zeros((6,len(indices),3,len(self.axes)))
        for ax,ids in enumerate(self.ids):
            tmp=C[:,:,ax,:]
            tmp[:,:,ids]=self.B_axes[ax][:,indices]
        return physical.actual_constraints(f,C,cfg["radius"],cfg["centered_diameter"],cfg["focal_ceiling"])

    def geosummary(self,z,cfg):
        v=self.geo(z,cfg)
        return {"r_kappa":float(v[:2].max()+cfg["focal_ceiling"]),
                "support_reserve":float(.016-v[2].max()/6),
                "diameter_bound":float(cfg["centered_diameter"]+v[3].max()/3),
                "min_scaled_area":float(.25-v[4].max()/2),"feet":v.shape[1]}


def make_metric(cfg,d,g,directions,world,shift):
    q,J,sc,nm=chart.grid(*g,shift)
    for layer in d["comparison_layers"]:
        q,J=chart.Shear(cfg).apply(q,J,layer)
    return Prepared(q,J,sc,nm,"material",world,directions)


def make_geo(cfg,world,directions,shift):
    n,m=cfg["geometry"]
    knot=np.arccos((1-np.arange(1,8)/8)**.25)
    t=np.unique(np.r_[(np.arange(n)+.31+shift*.23)*PI/(2*n),
                   .001,.004,PI/2-.0002,knot,knot+.00081,knot-.00081,np.arccos([.055,.185,.28])])
    br=world.core.breaks
    u=np.unique(np.mod(np.r_[2*PI*(np.arange(m)+.24*shift)/m,br,br+PI,
        (br[:,None]+np.array([-.013,-.006,-.001,.001,.006,.013])[None,:]).ravel(),
        (br[:,None]+PI+np.array([-.013,-.006,-.001,.001,.006,.013])[None,:]).ravel()],2*PI))
    q=np.column_stack((np.repeat(t,len(u)),np.tile(u,len(t))))
    ref=model.reference(t);sc=np.repeat(np.column_stack((np.hypot(ref[1],ref[7]),ref[0])),len(u),axis=0)
    return Prepared(q,None,sc,(len(t),len(u)),"geometric",world,directions)


def ids_for(v,shape,perchannel):
    rows=[];n,m=shape
    for a in v:
        surf=a.reshape(n,m)
        hottest=np.argpartition(a,-perchannel)[-perchannel:]
        sector=[]
        for grp in np.array_split(np.arange(m),20):
            i,j=np.unravel_index(np.argmax(surf[:,grp]),(n,len(grp)));sector.append(i*m+grp[j])
        rows.append(np.unique(np.r_[hottest,np.arange(n)*m+surf.argmax(axis=1),sector]))
    return rows


def proposal(vals,mat,vg,Jg,radius,trust):
    n=mat.shape[1]
    # All five physical walls are hard: the minimax epigraph is reserved for the two metric sides.
    scale=np.maximum(.025,np.maximum(abs(mat).max(axis=0),abs(Jg).max(axis=0)))
    A=bmat([[csr_matrix(mat/scale),None,csr_matrix(-np.ones((len(vals),1)))],
            [csr_matrix(Jg/scale),None,None],
            [eye(n),-eye(n),None],[-eye(n),-eye(n),None],
            [None,csr_matrix(np.ones((1,n))),None]],format="csr")
    rhs=np.r_[-vals,-vg,np.zeros(2*n),trust]
    cost=np.r_[np.zeros(n),np.full(n,2e-5),1.]
    sol=linprog(cost,A_ub=A,b_ub=rhs,bounds=[(-.15,.15)]*n+[(0,.15)]*n+[(0,None)],method="highs")
    if not sol.success:return None
    return sol.x[:n]/scale


def main(cfg,indir,out):
    fi=next(Path(indir).rglob("installed-nonharmonic-physical-cap.npz"))
    if hashlib.sha256(fi.read_bytes()).hexdigest()!=cfg["source_member_sha"]:raise ValueError("unexpected physical parent")
    d=np.load(fi);world=installed.Installed(chart.PairedWorld(d["base_coefficients"],d["correction"],cfg),
                                          float(d["strength"]),d["width"])
    directions=Directions(cfg);z=np.zeros(len(directions.axes))
    work=make_metric(cfg,d,cfg["working"],directions,world,.32)
    val=make_metric(cfg,d,cfg["validation"],directions,world,.81)
    phys=make_geo(cfg,world,directions,.41)
    before=val.metric(z)[2];g0=phys.geosummary(z,cfg)
    wg=work.metric(z,True)
    probe=np.sin(np.arange(len(z))*.77)/len(z)
    e=1e-6
    fd=(work.metric(e*probe)[0]-work.metric(-e*probe)[0])/(2*e)
    # Discard only exact-orbit eigenvalue coincidences, where a sorted
    # eigenvalue pair has no unique derivative.
    mask=abs(wg[0][0]+wg[0][1])>1e-5
    deriv=float(np.max(abs(fd-wg[1]@probe)[:,mask]))
    if deriv>2e-5:raise ArithmeticError(("metric derivative",deriv))
    history=[];hot=np.empty(0,dtype=int)
    for k in range(cfg["max_steps"]):
        raw,jac,sw=work.metric(z,True)
        independent=val.metric(z)[2];vgeo=phys.geo(z,cfg)
        active=ids_for(raw,work.shape,180)
        values=np.concatenate([v[idx] for v,idx in zip(raw,active)])
        A=np.vstack([j[idx] for j,idx in zip(jac,active)])
        scan=ids_for(vgeo,phys.shape,120)
        hot=np.unique(np.r_[hot,*scan])
        sub,C=phys.geo(z,cfg,hot)
        done=False
        for trust in (1.2,.45,.13,.035):
            dz=proposal(values,A,sub.ravel(),C.reshape(-1,len(z)),cfg["radius"],trust)
            if dz is None:continue
            for i in range(11):
                trial=z+2.**(-i)*dz
                ps=work.metric(trial)[2]
                if ps["peak"]>=sw["peak"]-5e-8:continue
                gs=phys.geo(trial,cfg)
                if gs.max()>2e-6:
                    hot=np.unique(np.r_[hot,gs.argmax(axis=1)]);continue
                cs=val.metric(trial)[2]
                if cs["peak"]>=independent["peak"]-3e-8:continue
                z=trial
                history.append([k,trust,2.**(-i),sw["peak"],ps["peak"],cs["peak"],cs["rms"],float(gs.max())])
                done=True;break
            if done:break
        if not done:break
    after=val.metric(z)[2];g1=phys.geosummary(z,cfg)
    del work,val,phys
    audit=make_metric(cfg,d,cfg["independent"],directions,world,.617)
    independent0=audit.metric(np.zeros_like(z))[2];independent=audit.metric(z)[2]
    del audit
    cc=dict(cfg);cc["geometry"]=[137,319];auditg=make_geo(cc,world,directions,.927)
    gnew=auditg.geosummary(z,cfg)
    report={"physical_steps":len(history),"new_directions":len(z),"registered_validation_before":before,
            "registered_validation_after":after,"independent_before":independent0,"independent_after":independent,
            "geometric_initial":g0,"geometric_final":g1,"geometric_independent":gnew,"derivative_error":deriv,
            "new_coeff_norm":float(np.linalg.norm(z)),"history":history}
    np.savez_compressed(out/"trace-preserved-registered-physical-world.npz",**dict(d),trace_preserving_world=z)
    (out/"actual-registered-physical-history.json").write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps({k:v for k,v in report.items() if k!="history"}))


if __name__=="__main__":
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    main(cfg,sys.argv[2],out)
