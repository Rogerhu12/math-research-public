#!/usr/bin/env python3
"""A certified global material diffeomorphism of a fixed physical bridge, in both coordinates."""
from fractions import Fraction as Q
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicSpline
from scipy.linalg import solve
from scipy.optimize import linprog

HERE=Path(__file__).resolve().parent
DEFINITION="inverse-two-coordinate-material-diffeomorphism-v1"


class Basis:
    def __init__(self,t,u,n,m,L,radial):
        self.t,self.u,self.L=t,u,L
        self.R=radial(t,n,0);self.Rt=radial(t,n,1)
        k=3*np.arange(m+1);self.k=k
        raw=np.cos(u[:,None]*k);sin=np.sin(u[:,None]*k)
        self.cos=raw/np.maximum(k,1);self.cos_u=-sin*(k>0)
        self.sin=sin[:,1:]/k[1:];self.sin_u=raw[:,1:]
        self.na=(n-1)*(m+1);self.nb=(n-1)*m
        self.n,self.m=n,m
        self._rows=None

    def split(self,c):
        return c[:self.na].reshape(self.n-1,self.m+1),c[self.na:].reshape(self.n-1,self.m)

    def values(self,c):
        a,b=self.split(c)
        return (self.L*(self.R@a@self.cos.T),self.Rt@a@self.cos.T,
                self.L*(self.R@a@self.cos_u.T),self.R@b@self.sin.T,
                self.Rt@b@self.sin.T/self.L,self.R@b@self.sin_u.T)

    def rows(self):
        if self._rows is None:
            def tensor(r,f):
                v=np.einsum("ir,jm->ijrm",r,f)
                return v.reshape(len(self.t)*len(self.u),-1)
            self._rows=(self.L*tensor(self.R,self.cos),tensor(self.Rt,self.cos),
                        self.L*tensor(self.R,self.cos_u),tensor(self.Rt,self.sin)/self.L,
                        tensor(self.R,self.sin_u))
        return self._rows


def rational_jacobian(lattice,c):
    # In (t,w) on the lifted strip, bound the infinity operator norm of
    # D(Phi-id). The derivative of the clamped quintic uses the four-degree
    # B-spline subpartition and its actual positive knot differences.
    a,b=lattice.split(c);n,m=lattice.n,lattice.m
    knots=[Q(0)]*5+list(map(Q,np.linspace(0,1,n+1)))+[Q(1)]*5
    def bounds(block,ks):
        scalar=[[Q(float(x))/max(k,1) for x,k in zip(row,ks)] for row in block]
        zero=[Q(0)]*len(ks)
        full=[zero]*3+scalar+[zero]*3
        t=max(5*sum(abs(v-w) for v,w in zip(full[i+1],full[i]))/(knots[i+6]-knots[i+1])
              for i in range(len(full)-1))
        u=max(sum(k*abs(v) for k,v in zip(ks,row)) for row in full)
        return t,u
    at,aw=bounds(a,list(range(0,3*m+1,3)))
    bt,bw=bounds(b,list(range(3,3*m+1,3)))
    exact=max(at+aw,bt+bw)
    return float(np.nextafter(float(exact),np.inf))


class Target:
    def __init__(self,proj,stage):
        self.proj,self.stage=proj,stage
        # The cubic table proposes only. Every finally reported small-grid
        # value below calls the actual saved fixed-target source at all sites.
        ports=stage.ports;self.caches=[]
        family=getattr(ports,"family",None)
        objects=[ports,getattr(ports,"raw",None),family,getattr(family,"goal",None)]
        seen=set()
        for obj in objects:
            if obj is None:continue
            for key in ("_full_lift","left_fields","tables","native_tables","_full_left"):
                cache=getattr(obj,key,None)
                if isinstance(cache,dict) and id(cache) not in seen:
                    seen.add(id(cache));self.caches.append(cache)
        self.L=proj.D[3]
        # Preserve the original frozen source and its sample-grid identity.
        anchor=proj.design.target_frozen(ports,proj.D,stage.common.t,*stage.frozen)
        if not np.array_equal(anchor,stage.fixed[1]):
            raise ValueError("Actual canonical fixed target does not match the continuing stage")
        t=np.unique(np.r_[np.linspace(0,1,1025),stage.train.t,stage.common.t,
             np.linspace(0,.0001/self.L,25),1-np.linspace(0,.0001/self.L,25)])
        # Regular, observational and clamped-Hermite grids can name the
        # same physical node with last-bit differences. A cubic interpolant
        # must not infer an unbounded derivative from a near-zero interval.
        # This affects only the proposal table, never a true metric query.
        t=t[np.r_[True,np.diff(t)>2e-12]]
        t[0],t[-1]=0.,1.
        if np.min(np.diff(t))<1e-12:
            raise ArithmeticError("Insufficient separation of proposal knots")
        sample=self.actual(t)
        self.spline=CubicSpline(t,sample)

    def actual(self,t):
        t=np.asarray(t)
        if t.min()<-1e-14 or t.max()>1+1e-14:
            raise ArithmeticError(("A material point left the joining strip",float(t.min()),float(t.max())))
        unique,ids=np.unique(np.clip(t,0,1),return_inverse=True)
        out=[]
        for start in range(0,len(unique),48):
            old=[set(d) for d in self.caches]
            value=self.proj.design.target_frozen(self.stage.ports,self.proj.D,unique[start:start+48],*self.stage.frozen)
            out.append(value)
            for d,keys in zip(self.caches,old):
                for key in tuple(d):
                    if key not in keys:del d[key]
        return np.concatenate(out)[ids].reshape(*t.shape,2)


def selected(model,g,t_count,u_count,peaks):
    nr,nu=model.shape
    ir=np.unique(np.r_[np.round(np.linspace(0,nr-1,min(t_count,nr))).astype(int),
                        np.unravel_index(np.argmax(peaks),peaks.shape)[0],
                        [np.argmin(abs(model.t-z)) for z in (.09,.115,.14,.16,.184,.21)]])
    iu=np.unique(np.r_[np.round(np.linspace(0,nu-1,min(u_count,nu))).astype(int),
                        np.unravel_index(np.argmax(peaks),peaks.shape)[1]])
    return ir,iu


def state(table,c,target,actual=False):
    l,V,U,oldg=table
    A,As,Aw,B,Bs,Bw=l.values(c)
    sx=1+As;pu=1+Bw
    det=sx*pu-Aw*Bs
    if det.min()<=0:raise ArithmeticError("Material chart reversed orientation")
    at=l.t[:,None]+A/l.L
    g=target.actual(at) if actual else target.spline(at)
    if g.min()<=0:raise ArithmeticError("Nonpositive radial metric")
    newV=(pu[...,None]*V-Bs[...,None]*U)/det[...,None]
    newU=(sx[...,None]*U-Aw[...,None]*V)/det[...,None]
    dot=lambda x,y:np.einsum("...i,...i->...",x,y)
    E,F,G=dot(V,V),dot(V,U),dot(U,U)
    e,w=g[...,0],g[...,1];ee,gg=oldg[:,0,None],oldg[:,1,None]
    ra=dot(newV,newV)/e-1;rb=dot(newV,newU)/np.sqrt(e*w);rd=dot(newU,newU)/w-1
    peak=abs(ra+rd)/2+np.hypot((ra-rd)/2,rb)
    # Residual in the forward material chart is used only to propose a step.
    r=[(E-e*sx*sx-w*Bs*Bs)/ee,(F-e*sx*Aw-w*Bs*pu)/np.sqrt(ee*gg),
       (G-e*Aw*Aw-w*pu*pu)/gg]
    return dict(peak=float(peak.max()),pointwise=peak,at=at,g=g,forward=(sx,Aw,Bs,pu),
                residual=r,mindet=float(det.min()))


def mat(table,st,target):
    l,V,U,g0=table
    A,As,Aw,Bs,Bw=l.rows()
    sx,au,bs,pu=map(np.ravel,st["forward"])
    e,g=st["g"].reshape(-1,2).T
    de,dg=(target.spline(st["at"],1)/l.L).reshape(-1,2).T
    old=np.broadcast_to(g0[:,None,:],st["g"].shape).reshape(-1,2)
    def row(a,as_,aw,bs_,bw,divide):
        return np.column_stack((a[:,None]*A+as_[:,None]*As+aw[:,None]*Aw,
                                 bs_[:,None]*Bs+bw[:,None]*Bw))/divide[:,None]
    zero=np.zeros_like(sx)
    return (row(de*sx*sx+dg*bs*bs,2*e*sx,zero,2*g*bs,zero,old[:,0]),
            row(de*sx*au+dg*bs*pu,e*au,e*sx,g*pu,g*bs,np.sqrt(old[:,0]*old[:,1])),
            row(de*au*au+dg*pu*pu,zero,2*e*au,zero,2*g*pu,old[:,1]))


def proposals(small,states,target,span):
    total=None;rhs=None;cuts=[];values=[]
    nv=span
    for tab,st in zip(small,states):
        M=mat(tab,st,target)
        r=[x.ravel() for x in st["residual"]]
        w=1+12*(st["pointwise"].ravel()/max(st["peak"],1e-15))**4
        for j in range(3):
            m=M[j]*(w*(2**.5 if j==1 else 1.))[:,None]
            y=r[j]*w*(2**.5 if j==1 else 1.)
            H=m.T@m/len(y);d=m.T@y/len(y)
            total=H if total is None else total+H
            rhs=d if rhs is None else rhs+d
        n=len(r[0]);q=min(n,54)
        for a in np.arange(12)*np.pi/12:
            co,si=np.cos(a),np.sin(a)
            val=co*co*r[0]+2*co*si*r[1]+si*si*r[2]
            for sign in (-1.,1.):
                ind=np.argpartition(sign*val,n-q)[-q:]
                J=(co*co*M[0][ind]+2*co*si*M[1][ind]+si*si*M[2][ind])
                cuts.append(-sign*J/max(st["peak"],1e-15))
                values.append(-sign*val[ind]/max(st["peak"],1e-15))
    total.flat[::len(total)+1]+=max(1.,np.max(total.diagonal()))*1e-8
    yield solve(total,rhs,assume_a="pos")
    A=np.concatenate(cuts);b=np.concatenate(values)
    AA=np.column_stack((A,-np.ones(len(A))))
    for size in (.0015,.0005):
        lp=linprog(np.r_[np.zeros(nv),1.],A_ub=AA,b_ub=b,
                   bounds=[(-size,size)]*nv+[(0.,1.05)],method="highs")
        if lp.success:yield lp.x[:-1]


def fixed_material_sites(model,pointwise):
    """Keep a fixed list of original material nodes for all subsequent charts."""
    count=min(36,pointwise.size)
    hot=np.argpartition(pointwise.ravel(),pointwise.size-count)[-count:]
    ti=np.unique([np.argmin(abs(model.t-z)) for z in
                  (0.,.04,.085,.115,.145,.18,.24,.34,.48,.65,.82,1.)])
    ui=np.unique(np.rint(np.linspace(0,len(model.u)-1,9)).astype(int))
    extra=(ti[:,None]*len(model.u)+ui[None,:]).ravel()
    ids=np.unique(np.r_[hot,extra])
    return np.unravel_index(ids,pointwise.shape)


def fixed_material_probe(proj,stage,field,x,c,spans,modes,target,sites):
    """Invert the true chart and independently re-evaluate the physical field."""
    model=stage.common
    it,iu=sites
    T,W=model.t[it],model.u[iu]
    L=proj.D[3];operator=proj.design.base.radial
    def pairs(t,w):
        basis=Basis(t,w,spans,modes,L,operator)
        aa,bb=basis.split(c)
        def paired(r,c,f):return np.einsum("ij,ij->i",r@c,f)
        return (paired(basis.R,aa,basis.cos),paired(basis.Rt,aa,basis.cos),
                L*paired(basis.R,aa,basis.cos_u),paired(basis.R,bb,basis.sin),
                paired(basis.Rt,bb,basis.sin)/L,paired(basis.R,bb,basis.sin_u))
    t,w=T.copy(),W.copy()
    for _ in range(240):
        a,_,_,b,_,_=pairs(t,w)
        next_t=np.clip(T-a,0.,1.);next_w=np.clip(W-b,0.,np.pi/3)
        delta=max(np.max(abs(next_t-t)),np.max(abs(next_w-w)))
        t,w=next_t,next_w
        if delta<1e-14:break
    a,As,Aw,b,Bs,Bw=pairs(t,w)
    error=float(max(np.max(abs(t+a-T)),np.max(abs(w+b-W))))
    k=rational_jacobian(Basis(T,W,spans,modes,L,operator),c)
    if error/max(1-k,1e-16)>4e-12:raise ArithmeticError(("Material inverse precision",error,k))
    V0,U0=field[1][it,iu],field[2][it,iu]
    if np.any(c):
        vv=[];uu=[]
        for start in range(0,len(t),6):
            tx=t[start:start+6];wx=w[start:start+6];z=np.arange(len(tx))
            keys=[set(cache) for cache in target.caches]
            phys=proj.design.Field(stage.ports,proj.D,tx,wx,*stage.space)
            V,U=[v.reshape(len(tx),len(wx),3)[z,z] for v in phys.jets(x,((1,0),(0,1)))]
            vv.append(V);uu.append(U)
            for cache,prior in zip(target.caches,keys):
                for key in tuple(cache):
                    if key not in prior:del cache[key]
        V,U=np.concatenate(vv),np.concatenate(uu)
    else:V,U=V0,U0
    sx,pu=1+As,1+Bw
    det=sx*pu-Aw*Bs
    vn=(pu[:,None]*V-Bs[:,None]*U)/det[:,None]
    un=(sx[:,None]*U-Aw[:,None]*V)/det[:,None]
    g=stage.fixed[1][it];e,gg=g.T
    def peak(v,u):
        dot=lambda p,q:np.einsum("ij,ij->i",p,q)
        a=dot(v,v)/e-1;b=dot(v,u)/np.sqrt(e*gg);d=dot(u,u)/gg-1
        p=abs(a+d)/2+np.hypot((a-d)/2,b);j=np.argmax(p)
        return dict(value=float(p[j]),t=float(T[j]),u=float(W[j]))
    return dict(count=len(t),material_nodes_sha=proj.design.arrsha(np.column_stack((T,W))),
                same_material_original=peak(V0,U0),same_material_current=peak(vn,un),
                inverse_residual=error,posterior_coordinate_error=error/(1-k))


def refine(proj,stage,x,steps,work,spans=12,modes=10):
    if stage.frozen is None or min(steps,spans,modes)<1:raise ValueError("Need a true frozen source")
    work=Path(work);work.mkdir(parents=True,exist_ok=False)
    design=proj.design
    target=Target(proj,stage)
    small=[];large=[];old_full=[]
    for j,(model,g) in enumerate(zip((stage.train,stage.common),stage.fixed)):
        V,U=[v.reshape(*model.shape,3) for v in model.jets(x,((1,0),(0,1)))]
        lattice=Basis(model.t,model.u,spans,modes,proj.D[3],design.base.radial)
        c=np.zeros(lattice.na+lattice.nb)
        big=(lattice,V,U,g);large.append(big)
        p=state(big,c,target)
        ir,iu=selected(model,g,25+8*j,37+12*j,p["pointwise"])
        sub=Basis(model.t[ir],model.u[iu],spans,modes,proj.D[3],design.base.radial)
        small.append((sub,V[np.ix_(ir,iu)],U[np.ix_(ir,iu)],g[ir]))
        old_full.append(p["peak"])
    tid=proj.metric_id(stage.ports,*stage.frozen,"frozen")
    common=design.arrsha(stage.fixed[1])
    obs=[state(t,c,target,actual=True) for t in small]
    large_obs=[state(t,c,target) for t in large]
    canonical_sites=fixed_material_sites(stage.common,large_obs[1]["pointwise"])
    def save(i,method,cap):
        cert=rational_jacobian(small[0][0],c)
        if cert>=1:raise ArithmeticError("The global material map's bi-Lipschitz proof failed")
        a,b=small[0][0].split(c)
        frame=design.save_field(work,"actual-chart-%03d"%i,x=x,radial_coefficients=a,angular_coefficients=b,
            radial_breaks=np.linspace(0,1,spans+1),angular_modes=3*np.arange(modes+1),
            source_space=stage.space,physical=proj.D,source_coefficients=design.arrsha(x),
            donor=stage.ports.payload_sha,native_base=hasattr(stage.ports,"sigma"),
            incoming=float(getattr(stage.ports,"incoming_cut",stage.ports.analytic["s"][-1])),
            rotation=float(getattr(stage.ports.raw,"delta",0.)),target_sha=tid,common_target_sha=common,
            representation=DEFINITION,source_sha=proj.arc.hashfile(Path(__file__)),map_derivative_upper=cert)
        row=dict(step=i,method=method,field_sha=frame["sha"],target_sha=tid,common_target_sha=common,
                 true_peaks=[o["peak"] for o in obs],true_shapes=[list(t[1].shape[:2]) for t in small],
                 full_grid_interpolated=[o["peak"] for o in large_obs],map_derivative_upper=cert,
                 extra_exact_sites=cap,
                 native_grid_convention="X and Y compared at corresponding physical sites",
                 fixed_material=fixed_material_probe(proj,stage,large[1],x,c,spans,modes,target,canonical_sites))
        with (work/"steps.jsonl").open("ab") as fd:fd.write(proj.canonical(row)+b"\n")
        proj.emit("physical_two_coordinate_field",**row)
        return row
    row=save(0,"original_physical_map",[])
    for i in range(1,steps+1):
        accepted=False
        for d in proposals(small,obs,target,len(c)):
            for alpha in (1.,.5,.25,.125,.0625,.03125):
                y=c+alpha*d
                try:approx=[state(t,y,target) for t in small]
                except ArithmeticError:continue
                if any(v["peak"]>=q["peak"]*(1-1e-5) for v,q in zip(approx,obs)):continue
                try:broad=[state(t,y,target) for t in large]
                except ArithmeticError:continue
                if any(v["peak"]>=q["peak"]*(1-1e-5) for v,q in zip(broad,large_obs)):continue
                if rational_jacobian(small[0][0],y)>=.85:continue
                actual=[state(t,y,target,actual=True) for t in small]
                if any(v["peak"]>=q["peak"] for v,q in zip(actual,obs)):continue
                # Recompute the actual radial target at all predicted broad-grid
                # peak sites, with the stored native first derivatives there.
                sites=[];failed=False
                for st,tab,prior in zip(broad,large,large_obs):
                    ids=np.argpartition(st["pointwise"].ravel(),st["pointwise"].size-32)[-32:]
                    ij=np.unravel_index(ids,st["pointwise"].shape)
                    exact=target.actual(st["at"][ij]);relative=np.max(abs(st["g"][ij]/exact-1))
                    bound=float((1+st["peak"])*(1+relative)-1)+3e-15
                    sites.append(dict(sites=len(ids),target_relative=float(relative),exact_site_upper=bound))
                    if bound>=prior["peak"]:failed=True
                if failed:continue
                c,obs,large_obs=y,actual,broad
                row=save(i,"strict_true_metric_on_two_grids",sites);accepted=True;break
            if accepted:break
        if not accepted:break
    proj.emit("physical_two_coordinate_selected",selected=row,original_full_interpolated=old_full)
    return c,row
