"""Recover an unrestricted common material from a measured rational rotation.

The pointwise pencil supplies a tangent 1-form. Its scalar integrating factor
and a common global three-component position are solved on the whole sphere.
Finally an unrestricted fixed-rotation linear corrector acts on the Cartesian
position coefficients in a scale gauge. The starting square-root material and
all temporal rotation coefficients remain explicit in every reread.
"""
import argparse
import hashlib
import json
from fractions import Fraction
from pathlib import Path
from time import monotonic_ns

import numpy as np
from scipy.sparse.linalg import LinearOperator,lsmr

from r935_nonaxisymmetric_common_reference_for_the_received_rational_rotation import General,skew
from r935_one_material_for_the_full_rational_rotation_polynomial import at_time,rotation_delta
from r935_the_full_fixed_metric_cayley_equation_on_a_reflected_thick_sphere import (
    Basis,dots,mesh,moments,symmetric_cloud,
)
from r935_continue_the_received_full_cayley_fields_to_larger_fixed_loads import minimax_material,position_hessians
from r935_longdouble_refined_meridian_and_rotation_fields import _fraction,_json_numbers
from r935_matched_quadratic_pole_and_physical_rotation_derivatives import PoleGreenGrid


def magnitude(A):
    return np.sqrt(dots(A,A))


class Source:
    def __init__(self,g,P,prior,d,mer,nsh):
        self.g,self.P,self.prior,self.d,self.mer,self.nsh=g,P,prior,d,mer,nsh
        self.L=prior["degree"]
        self.x=np.asarray(prior["coefficients"],dtype=float)
        small=self.grid(np.array([.41]),np.ones(1),np.array([.19]))
        if [small.shape_basis.keys[i] for i in small.inds]!=list(map(tuple,prior["normal_shape_modes"])):
            raise ValueError("received common shape basis does not match")
        self.c=self.x[small.cs]
        radius=sum(abs(v)*np.sqrt(2*l+1)/(l+1)**2 for v,l in zip(self.c[mer:],small.ell,strict=True))
        self.diam=2.2+2*sum(abs(v)/(i+1)**2 for i,v in enumerate(self.c[:mer]))/np.sqrt(min(P[:2]))+2*radius

    def grid(self,z,w,p):
        return General(self.g,self.P,z,w,p,self.L,self.d,self.mer,self.nsh)

    def fields(self,z,w,p):
        s=self.grid(z,w,p)
        fields=s.fields(self.x)
        return s,fields,s.columns(fields)


def pencil(E,H,U,V,scales,mu,trust):
    blocks=np.concatenate([np.concatenate((-skew(b),skew(a)),axis=-1)/s
                           for a,b,s in zip(U,V,scales,strict=True)],axis=-2)
    G=np.swapaxes(blocks,-1,-2)@blocks
    vals,vec=np.linalg.eigh(G)
    maxev=np.maximum(vals[...,-1],1.e-30)
    ridge=mu*(np.trace(G,axis1=-2,axis2=-1)+1.e-30)
    original=np.concatenate((E,H),axis=-1)
    rhs=(np.swapaxes(vec,-1,-2)@original[...,None])[...,0]
    B=(vec@((rhs*(ridge[...,None]/(np.maximum(vals,0.)+ridge[...,None])))[...,None]))[...,0]
    change=B-original
    # area/Frobenius <= sigma_min. This smooth trust radius enforces
    # injectivity of the provisional pair without selecting discontinuous
    # signs of a nearly repeated smallest singular vector.
    lower=magnitude(np.cross(E,H))/np.sqrt(dots(E,E)+dots(H,H))
    rad=trust*lower
    a=rad/np.sqrt(rad*rad+dots(change,change))
    B=original+a[...,None]*change
    stacked=np.stack(list(U)+list(V),axis=-2)
    plane=np.linalg.svd(stacked,compute_uv=False)
    den=np.maximum(plane[...,0],1.e-30)
    br1,br2=B[...,:3],B[...,3:]
    q=[0,.25,.5,.75,1]
    rec=dict(sixth_over_first=np.quantile(np.sqrt(np.maximum(vals[...,0],0.)/maxev),q).tolist(),
        common_normal_third_over_first=np.quantile(plane[...,-1]/den,q).tolist(),
        trust_multiplier=np.quantile(a,q).tolist(),
        provisional_area_relative=np.quantile(magnitude(np.cross(br1,br2))/magnitude(np.cross(E,H)),q).tolist())
    return br1,br2,rec


class FullShape:
    def __init__(self,src,z,wt,p,J,opt):
        self.src,self.z,self.wt,self.p,self.J=src,z,wt,p,J
        self.grid,self.f,(self.U,self.V)=src.fields(z,wt,p)
        self.X,self.E,self.H=self.grid.geometry(src.c)
        self.B=Basis(z,p,J,"polar")
        self.active=np.array([l>0 and (m+(k<2))%2==0 for k,l,m in self.B.keys])
        self.lap=self.B.degrees*(self.B.degrees+1)
        self.inv=np.divide(1.,self.lap,out=np.zeros_like(self.lap,dtype=float),where=self.active)
        self.W=wt[:,None,None]/len(p)
        self.sqrtW=np.sqrt(self.W)
        self.refarea=magnitude(np.cross(self.E,self.H))
        self.weight=self.sqrtW/self.refarea[:,:,None]
        self.energy=float(np.sum(self.W[:,:,0]*(dots(self.E,self.E)+dots(self.H,self.H))))
        self.pin=self.B.adjoint(None,self.W*self.E,self.W*self.H)/self.energy
        self.pin[~self.active]=0.
        self.scales=[max(1.e-14,float(np.sqrt(np.sum(self.W[:,:,0]*(dots(a,a)+dots(b,b)))))) for a,b in zip(self.U,self.V,strict=True)]
        self.mu=float(opt.get("kernel_ridge",.008))
        self.trust=float(opt.get("kernel_trust",.9))

    def hodge(self,A,C):
        coef=self.inv*self.B.adjoint(None,self.W*A,self.W*C)
        _,t,p=self.B.apply(coef)
        return coef,A-t,C-p

    def integral_shape(self,opt):
        A,C,read=pencil(self.E,self.H,self.U,self.V,self.scales,self.mu,self.trust)
        scalar=Basis(self.z,self.p,int(opt.get("factor_degree",10)),"polar")
        inds=[i for i,(k,l,m) in enumerate(scalar.keys) if k==0 and l>0 and m%2==0]
        raw0,r0,s0=self.hodge(A-self.E,C-self.H)
        remainder=lambda a,b:np.r_[(a*self.sqrtW).ravel(),(b*self.sqrtW).ravel()]
        base=remainder(r0,s0)
        cols=[]
        shapes=[]
        for i in inds:
            e=np.zeros(scalar.size)
            e[i]=1.
            phi=scalar.apply(e)[0][:,:,0,None]
            cc,ra,rb=self.hodge(phi*A,phi*C)
            cols.append(remainder(ra,rb))
            shapes.append(cc)
        M=np.column_stack(cols)
        d=np.array([1+scalar.keys[i][1] for i in inds])
        smooth=float(opt.get("factor_ridge",.0005))
        augmented=np.vstack((M,np.diag(smooth*d)))
        coeff=np.linalg.lstsq(augmented,np.r_[-base,np.zeros(len(inds))],rcond=2.e-12)[0]
        # Real normalized spherical harmonics have sup <= sqrt(2l+1).
        # A sufficient pole-inclusive whole-sphere scale bound ensures the
        # searched factor has a single positive orientation everywhere.
        gap=float(np.sum(np.sqrt(2*d-1)*abs(coeff)))
        min_factor=float(opt.get("minimum_global_factor",.15))
        shrink=min(1.,(1-min_factor)/max(gap,1.e-30))
        coeff*=shrink
        rhs=raw0+coeff@np.array(shapes)
        # For X_new=gamma*X_anchor+B*c, constrain <dX_new,dX_anchor>
        # to the exact same discrete energy as the anchor. A single global
        # positive rescaling preserves every normalized geometric threshold.
        scaler=1/(1+self.pin@rhs)
        if scaler<=0:
            raise ArithmeticError("the integrated common reference reverses the scale gauge")
        return rhs*scaler,dict(pencil=read,coexact_and_unresolved_before=float(np.linalg.norm(base)),
            coexact_and_unresolved_after=float(np.linalg.norm(base+M@coeff)),
            factor_singular_values=np.linalg.svd(M,compute_uv=False).tolist(),factor_coefficients=coeff.tolist(),
            factor_modes=[scalar.keys[i] for i in inds],factor_global_lower=1-gap*shrink,
            scale_gauge_multiplier=scaler,provisional_kernel_ridge=self.mu,provisional_trust=self.trust)

    def natural(self,cc):
        return 1-float(self.pin@cc)

    def correct(self,cc,opt):
        act=self.active
        l=self.B.degrees[act]
        pre=1/(l+1.)
        ridge=float(opt.get("cartesian_ridge",.006))
        reg=ridge*(1+l)**float(opt.get("ridge_exponent",.5))
        def columns(dE,dH):
            return np.stack([(np.cross(a,dH)-np.cross(b,dE))*self.weight
                             for a,b in zip(self.U,self.V,strict=True)])
        base=columns(self.E,self.H)
        shp=base.shape
        def lift(v):
            c=np.zeros(self.B.size)
            c[act]=pre*np.asarray(v).ravel()
            return c
        def mv(v):
            c=lift(v)
            _,a,b=self.B.apply(c)
            gamma=-self.pin@c
            return np.r_[columns(a+gamma*self.E,b+gamma*self.H).ravel(),reg*np.asarray(v).ravel()]
        def mt(y):
            y=np.asarray(y).ravel()
            yy=y[:base.size].reshape(shp)*self.weight
            e=sum(np.cross(v,s) for v,s in zip(self.V,yy,strict=True))
            h=sum(np.cross(s,u) for u,s in zip(self.U,yy,strict=True))
            hodge=self.B.adjoint(None,e,h)-self.pin*np.sum(e*self.E+h*self.H)
            return pre*hodge[act]+reg*y[base.size:]
        A=LinearOperator((base.size+len(l),len(l)),matvec=mv,rmatvec=mt,dtype=float)
        u=np.sin(np.arange(len(l))*.7)
        y=np.cos(np.arange(A.shape[0])*.43)
        a,b=float(mv(u)@y),float(u@mt(y))
        defect=abs(a-b)/max(1.,abs(a),abs(b))
        if defect>3.e-9:
            raise ArithmeticError("unrestricted material operator and adjoint disagree")
        v0=cc[act]/pre
        ls=lsmr(A,np.r_[-base.ravel(),reg*v0],x0=v0,atol=3.e-11,btol=3.e-11,conlim=1.e12,
                maxiter=int(opt.get("cartesian_iterations",150)))
        return lift(ls[0]),dict(adjoint_relative=defect,linear=[int(ls[1]),int(ls[2]),float(ls[3]),float(ls[4]),float(ls[6])],
            unrestricted_cartesian_unknowns=len(l),ridge=ridge)

def factor_curl(src,scales,mu,trust,h):
    # The round orthonormal polar coframe is (dtheta,sin(theta)dphi),
    # so dB(e_theta,e_phi)=partial_theta B_phi+cot(theta) B_phi
    # -csc(theta) partial_phi B_theta. These entirely independent probes
    # measure both scalar integrating-factor equations away from the poles.
    th=np.linspace(.15,1.49,9)
    ph=2*np.pi*(np.arange(19)+.17)/19
    cache={}
    def pair(i,j):
        if (i,j) not in cache:
            z=np.cos(th+i*h)
            g,fields,(U,V)=src.fields(z,np.ones(len(z)),ph+j*h)
            _,E,H=g.geometry(src.c)
            cache[i,j]=pencil(E,H,U,V,scales,mu,trust)[:2]
        return cache[i,j]
    def derivative(field,i,j):
        t=th+i*h
        return ((field(i+1,j)[1]-field(i-1,j)[1])/(2*h)
                +np.cos(t)[:,None,None]/np.sin(t)[:,None,None]*field(i,j)[1]
                -(field(i,j+1)[0]-field(i,j-1)[0])/(2*h*np.sin(t)[:,None,None]))
    alphas={}
    normal=[]
    def alpha(i,j):
        if (i,j) not in alphas:
            a,b=pair(i,j)
            C=derivative(pair,i,j)
            AA=np.stack((b,-a),axis=-1)
            AT=np.swapaxes(AA,-1,-2)
            ab=np.linalg.solve(AT@AA,(-AT@C[...,None]))[...,0]
            n=np.cross(a,b)
            if i==j==0:
                normal.extend((abs(dots(n,C))/magnitude(n)).ravel())
            alphas[i,j]=(ab[...,0,None],ab[...,1,None])
        return alphas[i,j]
    ca=derivative(alpha,0,0)[...,0]
    return dict(step=h,theta_range=[float(th[0]),float(th[-1])],probe_count=len(th)*len(ph),
                normal_curl_max=float(np.max(normal)),normal_curl_rms=float(np.linalg.norm(normal)/np.sqrt(len(normal))),
                integrating_one_form_curl_max=float(np.max(abs(ca))),integrating_one_form_curl_rms=float(np.sqrt(np.mean(ca**2))))


class Reading:
    def __init__(self,src,J,opt):
        self.src,self.J,self.opt=src,J,opt
        n=max(J,src.L)+int(opt.get("position_extra",10))
        z,w,p=mesh(int(1.6*n)+7,4*n+14,.179)
        self.low,self.f,(self.U,self.V)=src.fields(z,w,p)
        self.geo=self.low.geometry(src.c)
        self.P=Basis(z,p,J,"polar")
        self.bp=Basis(z,p,n,"polar")
        lp=self.bp.degrees*(self.bp.degrees+1)
        self.inv=np.divide(1.,lp,out=np.zeros(len(lp)),where=lp>0)
        self.W=w[:,None,None]/len(p)
        zz,ww,pp=mesh(len(z)+7,len(p)+11,.371)
        self.hh,self.fh,(self.Uh,self.Vh)=src.fields(zz,ww,pp)
        self.geoh=self.hh.geometry(src.c,True)
        self.h=Basis(zz,pp,J,"polar")
        self.bh=Basis(zz,pp,n,"polar")
        self.vw=ww[:,None]/len(pp)
        self.ix=np.unique(np.linspace(0,len(zz)-1,min(19,len(zz)),dtype=int))
        self.ip=np.unique(np.linspace(0,len(pp)-1,min(41,len(pp)),dtype=int))

    def geometry(self,c,gamma):
        lo=[gamma*q+r for q,r in zip(self.geo,self.P.apply(c),strict=True)]
        hh=[gamma*q+r for q,r in zip(self.geoh,(*self.h.apply(c),*position_hessians(self.h,c)),strict=True)]
        return lo,hh

    def ratio(self,c,gamma,full):
        (_,E,H),high=self.geometry(c,gamma)
        X,T,V,tt,mp,aa=high
        area=magnitude(np.cross(T,V))
        origarea=magnitude(np.cross(self.geoh[1],self.geoh[2]))
        if np.min(area)<1.e-13:
            raise ArithmeticError("unrestricted material has a sampled immersion singularity")
        norm=np.stack([magnitude(np.cross(a,V)-np.cross(b,T))/area
                         for a,b in zip(self.Uh,self.Vh,strict=True)])
        dims=np.array([sum(abs(c[i])*np.sqrt(2*l+1) for i,(kk,l,m) in enumerate(self.h.keys) if kk==k)
                       for k in range(3)])
        diam=float(abs(gamma)*self.src.diam+2*np.linalg.norm(dims))
        rec=dict(holdout_coefficient_max=np.max(norm,axis=(1,2)).tolist(),
                 holdout_coefficient_rms=np.sqrt(np.sum(norm**2*self.vw[None],axis=(1,2))).tolist(),
                 minimum_area_relative_to_received=float(np.min(area/origarea)),scale_gauge=float(gamma),
                 diameter_upper_from_coefficients=diam)
        if not full:
            return rec
        base=symmetric_cloud(X[self.ix[:,None],self.ip])
        def sampled_actual(t):
            N,D=at_time(self.f,t)
            coef=self.inv*self.bp.adjoint(None,self.W*rotation_delta(N,D,E),self.W*rotation_delta(N,D,H))
            a,b,e=self.bh.apply(coef)
            F,A,B=X+a,T+b,V+e
            dtt,dmp,daa=position_hessians(self.bh,coef)
            nor=np.cross(A,B)
            area2=magnitude(nor)
            nor/=area2[:,:,None]
            ee,ff,gg=dots(A,A),dots(A,B),dots(B,B)
            l,mu,n=dots(nor,tt+dtt),dots(nor,mp+dmp),dots(nor,aa+daa)
            det=area2*area2
            tr=(gg*l-2*ff*mu+ee*n)/det
            K=(l*n-mu**2)/det
            km=(abs(tr)+np.sqrt(np.maximum(0.,tr**2-4*K)))/2
            Eref,Gref=dots(T,T),dots(V,V)
            gram=[(ee-Eref)/Eref,(ff-dots(T,V))/np.sqrt(Eref*Gref),(gg-Gref)/Gref]
            cloud=symmetric_cloud(F[self.ix[:,None],self.ip])
            normals=symmetric_cloud(nor[self.ix[:,None],self.ip])
            bound=minimax_material(base,cloud,30)
            bound.pop("lower_over_D_upper_2p2",None)
            bound["lower_over_current_diameter_upper"]=bound["lower"]/diam
            ball=float("inf")
            for pt,no in zip(cloud,normals,strict=True):
                ds=cloud-pt
                a=dots(ds,ds)
                h=2*abs(ds@no)
                keep=(a>1.e-16)&(h>1.e-16)
                if np.any(keep):
                    ball=min(ball,float(np.min(a[keep]/h[keep])))
            return dict(time=t,gram_component_max=[float(np.max(abs(a))) for a in gram],
                sample_curvature_radius=float(1/np.max(km)),sample_pair_radius=ball,
                sample_min_area=float(np.min(area2)),registered_material=bound,
                moment=moments(F,A,B,self.vw))
        rec["times"]=[sampled_actual(float(t)) for t in self.opt.get("time_samples",[0.,.5,1.])]
        return rec


def main(old,cfg,previous,out):
    now=monotonic_ns()
    excluded=0
    opt=dict(cfg["search"].get("kernel_material",{}))
    group=int(previous["group"])
    mid=lambda v:sum(map(Fraction,v))/2
    metric=dict(a=str(old["profile_a"]),bd=[str(mid(v)) for v in old["static_proof"]["rectangle"]],
        sigma=str(old["sigma"]),q_squared=str(mid(old["mixed_roots"][group]["q_squared"])),
        canonical_seed_ratio=str(mid(old["mixed_roots"][group]["mixed_ratio"])))
    if previous["metric_before"]!=metric:
        raise ValueError("physical octic data do not match the received reference")
    sigma=_fraction(metric["sigma"])
    q=np.sqrt(_fraction(metric["q_squared"]))
    P=np.array([float(sigma+q),float(sigma-q),1.])
    prior=max((v for v in previous["levels"] if "coefficients" in v and "normal_shape_modes" in v),
               key=lambda v:v["degree"])
    report=dict(identity=cfg["identity"],static=cfg["static"],group=group,metric_before=metric,
                source_identity=previous["identity"],rotation_degree=prior["degree"],
                time_degree=previous["time_degree"],levels=[])
    def emit(label,v):
        nonlocal excluded
        t=monotonic_ns()
        print("R935_KERNEL_MATERIAL",label,json.dumps(_json_numbers(v),separators=(",",":"),allow_nan=False),flush=True)
        excluded+=monotonic_ns()-t
    def save():
        nonlocal excluded
        t=monotonic_ns()
        report["exclusive_science_ns"]=t-now-excluded
        out.mkdir(parents=True,exist_ok=True)
        raw=(json.dumps(_json_numbers(report),separators=(",",":"),allow_nan=False)+"\n").encode()
        (out/"summary.tmp").write_bytes(raw)
        (out/"summary.tmp").replace(out/"summary.json")
        excluded+=monotonic_ns()-t
        return raw
    try:
        g=PoleGreenGrid(old,cfg,128,7)
        src=Source(g,P,prior,previous["time_degree"],len(prior["meridian_shape"]),
                   max(v[1] for v in prior["normal_shape_modes"]))
        last=None
        for J in list(map(int,opt.get("position_degrees",[20,32]))):
            n=max(src.L,J)+4
            z,wt,p=mesh(int(1.5*n)+6,4*n+12,.061)
            system=FullShape(src,z,wt,p,J,opt)
            reading=Reading(src,J,opt)
            v=np.zeros(system.B.size)
            row=dict(position_degree=J,received_material=reading.ratio(v,1.,last is None))
            report["levels"].append(row)
            if last is not None:
                c0=np.array([last[0].get(k,0.) for k in system.B.keys])
                row["previous_material_frozen"]=reading.ratio(c0,last[1],False)
            if last is None:
                row["provisional_integrability"]=[factor_curl(src,system.scales,system.mu,system.trust,h)
                     for h in opt.get("factor_probe_steps",[.00012,.00006])]
            c,fit=system.integral_shape(opt)
            row["factor"]=fit
            row["integrated_material"]=reading.ratio(c,system.natural(c),bool(opt.get("read_factor_positions",True)))
            c,linear=system.correct(c,opt)
            gamma=system.natural(c)
            row["unrestricted_solver"]=linear
            row["final_material"]=reading.ratio(c,gamma,True)
            row["scale_on_entire_received_reference"]=gamma
            row["cartesian_coefficients"]=c.tolist()
            last=dict(zip(system.B.keys,c,strict=True)),gamma
            emit("common_shape",dict(J=J,initial=row["received_material"]["holdout_coefficient_max"],
                    integrated=row["integrated_material"]["holdout_coefficient_max"],final=row["final_material"]["holdout_coefficient_max"],
                    factor_before=fit["coexact_and_unresolved_before"],factor_after=fit["coexact_and_unresolved_after"],
                    final_time=row["final_material"]["times"][-1],kernel=fit["pencil"]))
            save()
        report["status"]="integrating factor and unrestricted common positions measured at exactly the received rotations"
    except (ArithmeticError,ValueError,RuntimeError,StopIteration,np.linalg.LinAlgError) as e:
        report.update(status="kernel material reading incomplete",error=repr(e))
        emit("failure",dict(error=repr(e),complete=sum("final_material" in r for r in report["levels"])))
    raw=save()
    emit("receipt",dict(exclusive_science_ns=report["exclusive_science_ns"],summary_bytes=len(raw),
                        summary_sha256=hashlib.sha256(raw).hexdigest()))


if __name__=="__main__":
    a=argparse.ArgumentParser()
    for k in ("static","config","previous","out"):
        a.add_argument("--"+k,type=Path,required=True)
    v=a.parse_args()
    main(*(json.loads(getattr(v,k).read_text()) for k in ("static","config","previous")),v.out)
