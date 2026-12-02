"""Read and improve the true quaternion-normalized common-material curl.

The physical body curl has denominator S=D^2+|N|^2. All time polynomial
coefficients still refer to one reference. The read includes exact axis
values and time intervals, including the fixed normals at the equatorial
x-axis. A signed Bernstein condition on these two axes preserves the
component of the quaternion through t=0 there.
"""
import argparse
import hashlib
import json
from fractions import Fraction as Q
from math import comb,factorial
from pathlib import Path
from time import monotonic_ns

import numpy as np

import r935_the_isolated_13_26_39_52_fourth_order_cap_transfer as dy
from r935_nonaxisymmetric_common_reference_for_the_received_rational_rotation import General,positions
from r935_drive_the_full_polynomial_by_registered_material_motion_and_tangent_balls import Endpoint,drive
from r935_one_material_for_the_full_rational_rotation_polynomial import at_time
from r935_the_full_fixed_metric_cayley_equation_on_a_reflected_thick_sphere import dots,mesh
from r935_longdouble_refined_meridian_and_rotation_fields import _fraction,_json_numbers
from r935_matched_quadratic_pole_and_physical_rotation_derivatives import PoleGreenGrid


def dfact(n):
    v=1
    while n>0:
        v*=n
        n-=2
    return v


def trans(n,a,b):
    # Power coefficients on [0,1] to Bernstein coefficients on [a,b].
    return [[sum(Q(comb(i,h)*comb(j,h),comb(n,h))*a**(j-h)*(b-a)**h
                 for h in range(min(i,j)+1)) for j in range(n+1)] for i in range(n+1)]


def axes_polynomials(g,x):
    dy.S=1<<1200
    I=dy.I
    zero=I.rational(0)
    unit=I.rational(1)
    result={}
    for name,z,ph in (("north",1,0),("south",-1,0),("plus_x",0,0),("plus_y",0,1),
                      ("minus_x",0,2),("minus_y",0,3)):
        co=[[unit]+[zero]*g.d]+[[zero]*(g.d+1) for _ in range(3)]
        cache={}
        def Y(l,m,sine):
            key=l,m,sine
            if key in cache:
                return cache[key]
            ang=([0,1,0,-1] if sine else [1,0,-1,0])[(m*ph)%4]
            if ang==0 or (z and m) or (not z and (l+m)%2):
                return zero
            leg=(Q(z**l) if z else Q((-1)**((l+m)//2)*dfact(l+m-1),dfact(l-m)))
            norm=I.rational(Q((1+(m>0))*(2*l+1)*factorial(l-m),factorial(l+m))).sqrt()
            cache[key]=norm*I.rational(ang*leg)
            return cache[key]
        for j,(a,b,v,h) in enumerate(g.rows,start=1):
            for c,i in zip(x[a],np.flatnonzero(v),strict=True):
                k,l,m=g.ax.keys[i]
                if c:
                    co[k+1][j]+=I.rational(Q(float(c)))*Y(l,m,k in (0,2))
            for c,i in zip(x[b],np.flatnonzero(h),strict=True):
                _,l,m=g.polar.keys[i]
                if c:
                    co[0][j]+=I.rational(Q(float(c)))*Y(l,m,False)
        result[name]=co
    return result


def exact_axes(g,x,cells=16):
    result={}
    for name,co in axes_polynomials(g,x).items():
        I=dy.I
        def at(c,t):
            v=I.rational(0)
            for a in c[::-1]:
                v=v*I.rational(t)+a
            return v
        zeroN=all(a.lo==a.hi==0 for c in co[1:] for a in c)
        minlow=None
        zeros=[]
        uncertain=[]
        def visit(a,b,depth):
            nonlocal minlow
            mat=trans(g.d,a,b)
            components=[]
            for c in co:
                coeff=[sum((I.rational(u)*v for u,v in zip(row,c,strict=True)),I.rational(0)) for row in mat]
                components.append(I(min(k.lo for k in coeff),max(k.hi for k in coeff)))
            lower=sum(v.square().lo for v in components)
            if zeroN and at(co[0],a).lo*at(co[0],b).lo<0 and (
                (at(co[0],a).lo>0 and at(co[0],b).hi<0) or (at(co[0],b).lo>0 and at(co[0],a).hi<0)):
                lo,hi=a,b
                left=at(co[0],a).lo>0
                for _ in range(55):
                    mid=(lo+hi)/2
                    f=at(co[0],mid)
                    if f.lo<=0<=f.hi:
                        break
                    if (f.lo>0)==left:
                        lo=mid
                    else:
                        hi=mid
                zeros.append([str(lo),str(hi)])
            elif lower<=0 and depth<7:
                m=(a+b)/2
                visit(a,m,depth+1)
                visit(m,b,depth+1)
                return
            elif lower<=0:
                uncertain.append([str(a),str(b)])
            minlow=lower if minlow is None else min(minlow,lower)
        for i in range(cells):
            visit(Q(i,cells),Q(i+1,cells),0)
        c=np.asarray([[float(Q(v.lo+v.hi,2*dy.S)) for v in row] for row in co])
        ss=sum(np.convolve(r,r) for r in c)
        roots=np.polynomial.polynomial.polyroots(np.arange(1,len(ss))*ss[1:])
        ts=[0.,1.]+[float(r.real) for r in roots if abs(r.imag)<1.e-8 and 0<r.real<1]
        tmin=min(ts,key=lambda t:sum(np.polynomial.polynomial.polyval(t,k)**2 for k in c))
        result[name]=dict(component_power_midpoints=c.tolist(),identically_zero_vector_part=zeroN,
            certified_common_zero_intervals=zeros,unresolved_zero_intervals=uncertain,
            certified_S_lower_dyadic_numerator=str(minlow),certified_S_lower_dyadic_bits=1200,
            certified_S_lower_at_this_axis=(max(0.,float(np.nextafter(float(Q(minlow,dy.S)),-np.inf))) if minlow else 0.),
            minimum_stationary_time=tmin,stationary_S_float=sum(np.polynomial.polynomial.polyval(tmin,k)**2 for k in c))
    return result


def representative_scan(g,x,count,cells):
    K,(f,E,H,U,V)=g.residual(x)
    area=np.sqrt(dots(np.cross(E,H),np.cross(E,H)))
    d=g.d
    q=[np.zeros_like(E)]+[r[0] for r in f]
    b=[np.ones_like(E[:,:,0])]+[r[3] for r in f]
    S=np.array([sum(b[i]*b[k-i]+dots(q[i],q[k-i]) for i in range(max(0,k-d),min(d,k)+1)) for k in range(2*d+1)])
    times=np.linspace(0.,1.,count)
    rows=[]
    for t in times:
        n,den=at_time(f,t)
        sq=den**2+dots(n,n)
        c=sum(t**k*a for k,a in enumerate(K,start=1))
        curl=2*np.sqrt(dots(c,c))/(area*np.maximum(sq,1.e-300))
        at=np.unravel_index(np.argmax(curl),curl.shape)
        smallest=np.unravel_index(np.argmin(sq),sq.shape)
        rows.append(dict(t=t,minimum_S=float(sq[smallest]),where_minimum=[float(g.z[smallest[0]]),float(g.p[smallest[1]])],
            maximum_body_curl=float(curl[at]),where_maximum=[float(g.z[at[0]]),float(g.p[at[1]])],
            S_at_maximum=float(sq[at]),raw_numerator_over_area_at_peak=float(np.sqrt(dots(c,c))[at]/area[at])))
    lower=float("inf")
    upper=0.
    numerator=np.concatenate((np.zeros_like(K[:1]),K),axis=0)
    for j in range(cells):
        M=np.asarray(trans(2*d,Q(j,cells),Q(j+1,cells)),dtype=float)
        vals=np.tensordot(M,S,axes=1)
        low=np.min(vals,axis=0)
        lower=min(lower,float(np.min(low)))
        if np.min(low)<=0:
            upper=None
        elif upper is not None:
            coeff=np.tensordot(M,numerator,axes=1)
            upper=max(upper,float(np.max(2*np.max(np.sqrt(dots(coeff,coeff)),axis=0)/(area*low))))
    return dict(spatial_nodes=[len(g.z),len(g.p)],floating_time_Bernstein_cells=cells,
                on_material_net_whole_time_S_lower=lower,on_material_net_whole_time_curl_upper=upper,
                worst_sampled_curl=max(rows,key=lambda v:v["maximum_body_curl"]),
                least_sampled_S=min(rows,key=lambda v:v["minimum_S"]),times=rows)


class Normalized:
    def __init__(self,g,opt):
        self.g=g
        self.weight=1.
        self.n=int(opt.get("physical_time_nodes",11))
        if self.n<2*g.d+1:
            raise ValueError("at least 2d+1 distinct time readings required")
        self.t=(1-np.cos(np.linspace(0.,np.pi,self.n)))/2
        tw=np.diff(np.r_[self.t[0],(self.t[:-1]+self.t[1:])/2,self.t[-1]])
        self.weights=np.sqrt(tw[:,None,None]*g.wt[None,:,None]/len(g.p))
        self.floor=float(opt.get("min_S",.09))
        self.bar=float(opt.get("denominator_weight",.12))
        self.raw=float(opt.get("coefficient_weight",.025))
        self.signed=float(opt.get("axis_weight",.2))
        self.axisfloor=float(opt.get("min_signed_axis_D",.20))
        # Here N vanishes identically by both material reflection symmetries.
        # These rows depend only on the spatial scalar D coefficients, and
        # every Bernstein row bounds a full time interval at that fixed point.
        ax=General(g.base,g.P,np.array([0.]),np.ones(1),np.array([0.,np.pi]),
                   g.L,g.d,g.mer,g.shape_basis.L)
        cols=np.zeros((2,g.d,g.size))
        for j,(a,b,v,h) in enumerate(g.rows):
            for i in range(2):
                select=np.zeros((1,2,3))
                select[0,i,0]=1.
                cols[i,j,b]=ax.polar.adjoint(select,None,None)[h]
        ncell=int(opt.get("axis_time_cells",6))
        self.axis=np.vstack([np.asarray(trans(g.d,Q(k,ncell),Q(k+1,ncell)),dtype=float)[:,1:]@cols[i]
                             for i in range(2) for k in range(ncell)])
        self.axisw=self.signed/np.sqrt(len(self.axis))
        if len(self.axis)>len(g.z)*len(g.p):
            raise ValueError("too many fixed-axis time rows to pack on this spatial grid")

    def __getattr__(self,k):
        return getattr(self.g,k)

    def repair_signed_axes(self,x):
        rows=self.axis
        U,s,V=np.linalg.svd(rows,full_matrices=False)
        keep=s>1.e-12*s[0]
        A=U[:,keep]*s[keep]
        change=np.zeros(sum(keep))
        start=1+rows@x
        # Dykstra projections in the at-most 2d-dimensional row space.
        # They compute the least Euclidean coefficient change satisfying
        # all signed Bernstein inequalities. The verified output margin is
        # checked on the actual coefficients before this design is accepted.
        corr=np.zeros((len(rows),len(change)))
        scale=np.sum(A*A,axis=1)
        for k in range(1600):
            old=change.copy()
            for j,row in enumerate(A):
                trial=change+corr[j]
                gap=self.axisfloor-start[j]-row@trial
                new=trial+(max(0.,gap)/scale[j])*row if scale[j]>1.e-24 else trial
                corr[j]=trial-new
                change=new
            if np.max(abs(change-old))<1.e-13 and np.min(start+A@change)>=self.axisfloor-1.e-10:
                break
        y=x+V[keep].T@change
        actual=1+rows@y
        if np.min(actual)<self.axisfloor-1.e-8:
            raise ArithmeticError("signed-axis repair did not secure its full-time polynomial margin")
        return y,dict(minimum_Bernstein_before=float(np.min(start)),minimum_Bernstein_after=float(np.min(actual)),
                      coefficient_change_l2=float(np.linalg.norm(y-x)),row_space_rank=int(sum(keep)),updates=k+1)

    def residual(self,x):
        K,st=self.g.residual(x)
        f,E,H=st[:3]
        normal=np.cross(E,H)
        area=np.sqrt(dots(normal,normal))
        if np.min(area)<1.e-14:
            raise ArithmeticError("current material becomes singular on the physical quadrature")
        normal/=area[:,:,None]
        M=np.array([at_time(f,t)[0] for t in self.t])
        D=np.array([at_time(f,t)[1] for t in self.t])
        S=D**2+dots(M,M)
        if np.min(S)<1.e-24:
            raise ArithmeticError("sampled rational quaternion too close to its exact zero for normalized work")
        P=self.t[:,None]**np.arange(1,len(K)+1)
        Ht=np.tensordot(P,K,axes=1)
        c=2*self.weights/(area[None]*S)
        r=c[:,:,:,None]*Ht
        log=np.log(S/self.floor)
        gap=self.bar*self.weights*np.minimum(log,0.)
        sgaps=1+self.axis@x-self.axisfloor
        inc=np.zeros_like(r)
        inc[:,:,:,0]=gap
        inc[0,:,:,1].flat[:len(sgaps)]=self.axisw*np.minimum(sgaps,0.)
        rows=np.concatenate((r,inc,self.raw*K*self.g.weight),axis=0)
        return rows,(*st,M,D,S,c,r,log<0,sgaps<0,P,normal,area)

    def jac(self,st,dx):
        f,E,H,U,V,M,D,S,c,r,active,sga,P,n,area=st
        v=self.g.fields(dx)
        de,dh=self.g.tangential_increment(dx[self.g.cs])
        du,dv=self.g.columns(f,v)
        dK=np.array([np.cross(a,H)-np.cross(b,E)+np.cross(i,dh)-np.cross(j,de)
                      for a,b,i,j in zip(du,dv,U,V,strict=True)])
        dN=np.tensordot(P[:,:self.g.d],np.array([a[0] for a in v]),axes=1)
        dD=np.tensordot(P[:,:self.g.d],np.array([a[3] for a in v]),axes=1)
        dlog=2*(dots(M,dN)+D*dD)/S
        da=dots(n,np.cross(de,H)+np.cross(E,dh))/area
        phys=c[:,:,:,None]*np.tensordot(P,dK,axes=1)-r*(dlog+da[None])[:,:,:,None]
        gaps=np.zeros_like(phys)
        gaps[:,:,:,0]=self.bar*self.weights*dlog*active
        gaps[0,:,:,1].flat[:len(sga)]=self.axisw*sga*(self.axis@dx)
        return np.concatenate((phys,gaps,self.raw*dK*self.g.weight),axis=0)

    def adj(self,st,Y):
        f,E,H,U,V,M,D,S,c,r,active,sga,P,n,area=st
        phys=Y[:self.n]
        gaps=Y[self.n:2*self.n]
        y=np.tensordot(P.T,phys*c[:,:,:,None],axes=1)+self.raw*Y[2*self.n:]*self.g.weight
        ret=self.g.adj(st[:5],y)
        pairing=dots(phys,r)
        q=2*(-pairing+self.bar*self.weights*active*gaps[:,:,:,0])/S
        for j,(a,b,v,h) in enumerate(self.g.rows):
            t=P[:,j,None,None]
            ret[a]+=self.g.ax.adjoint(np.sum((q*t)[:,:,:,None]*M,axis=0),None,None)[v]
            d=np.zeros_like(E)
            d[:,:,0]=np.sum(q*t*D,axis=0)
            ret[b]+=self.g.polar.adjoint(d,None,None)[h]
        fac=-np.sum(pairing,axis=0)/area
        ye=fac[:,:,None]*np.cross(H,n)
        yh=fac[:,:,None]*np.cross(n,E)
        ret[self.g.cs]+=np.asarray([np.sum(ye*de+yh*dh) for de,dh in zip(self.g.dE,self.g.dH,strict=True)])
        ret+=self.axis.T@(self.axisw*sga*gaps[0,:,:,1].ravel()[:len(sga)])
        return ret


def main(old,cfg,previous,out):
    start=monotonic_ns()
    excluded=0
    o=dict(cfg["search"].get("normalized_quaternion",{}))
    group=int(previous["group"])
    mid=lambda seq:sum(map(Q,seq))/2
    metric=dict(a=str(old["profile_a"]),bd=[str(mid(v)) for v in old["static_proof"]["rectangle"]],
        sigma=str(old["sigma"]),q_squared=str(mid(old["mixed_roots"][group]["q_squared"])),
        canonical_seed_ratio=str(mid(old["mixed_roots"][group]["mixed_ratio"])))
    if previous["metric_before"]!=metric:
        raise ValueError("received macro state belongs to a different initial physical material")
    d=previous["time_degree"]
    pr=max((v for v in previous["levels"] if "coefficients" in v),key=lambda x:x["degree"])
    mer=len(pr["meridian_shape"])
    ns=max(v[1] for v in pr["normal_shape_modes"])
    S=_fraction(metric["sigma"])
    q=np.sqrt(_fraction(metric["q_squared"]))
    P=np.asarray([float(S+q),float(S-q),1.])
    report=dict(identity=cfg["identity"],static=cfg["static"],source_identity=previous["identity"],
                group=group,metric_before=metric,time_degree=d,source_degree=pr["degree"],levels=[])
    def emit(label,record):
        nonlocal excluded
        t=monotonic_ns()
        print("R935_NORMALIZED_QUATERNION",label,json.dumps(_json_numbers(record),separators=(",",":"),allow_nan=False),flush=True)
        excluded+=monotonic_ns()-t
    def save():
        nonlocal excluded
        t=monotonic_ns()
        report["exclusive_science_ns"]=t-start-excluded
        out.mkdir(parents=True,exist_ok=True)
        raw=(json.dumps(_json_numbers(report),separators=(",",":"),allow_nan=False)+"\n").encode()
        (out/"summary.tmp").write_bytes(raw)
        (out/"summary.tmp").replace(out/"summary.json")
        excluded+=monotonic_ns()-t
        return raw
    try:
        base=PoleGreenGrid(old,cfg,128,7)
        oldg=General(base,P,np.array([.36]),np.ones(1),np.array([.17]),pr["degree"],d,mer,ns)
        if [oldg.shape_basis.keys[i] for i in oldg.inds]!=list(map(tuple,pr["normal_shape_modes"])):
            raise ValueError("physical common shape basis does not match")
        original=np.asarray(pr["coefficients"],dtype=float)
        oldkeys=oldg.pad(original)
        read_deg=pr["degree"]
        z,w,p=mesh(int(o.get("read_latitudes",1.6*read_deg+9)),int(o.get("read_angles",4*read_deg+19)),.417)
        read=General(base,P,z,w,p,read_deg,d,mer,ns)
        report["received_exact_axes"]=exact_axes(oldg,original)
        report["received_physical_reread"]=representative_scan(read,original,int(o.get("read_times",81)),int(o.get("time_cells",32)))
        axsumm=lambda ax:{k:{l:v[l] for l in ("certified_common_zero_intervals","certified_S_lower_at_this_axis",
                    "minimum_stationary_time","stationary_S_float")} for k,v in ax.items()}
        compact=lambda r:{k:v for k,v in r.items() if k!="times"}
        emit("received",dict(axes=axsumm(report["received_exact_axes"]),physical=compact(report["received_physical_reread"])))
        save()
        if not o.get("read_only",False):
            frozen=None
            targets=list(map(float,o.get("ratios",[.12,.20,.30])))
            for i,L in enumerate(o.get("degrees",[read_deg,read_deg+6])):
                zz,v,pp=mesh(int(1.5*L)+5,4*L+10,.037)
                g=General(base,P,zz,v,pp,L,d,mer,ns)
                xx=np.array([oldkeys.get(k,0.) for k in g.pad(np.zeros(g.size))])
                if frozen is not None:
                    xx[g.cs]=frozen
                a=Normalized(g,o)
                endpoint=Endpoint(g,o)
                hh,ww,pph=mesh(len(zz)+7,len(pp)+13,.319)
                hold=General(base,P,hh,ww,pph,L,d,mer,ns)
                row=dict(degree=L,design=i<int(o.get("design_levels",1)),drives=[])
                report["levels"].append(row)
                xx,row["signed_axis_initial_projection"]=a.repair_signed_axes(xx)
                raw,state=a.residual(xx)
                direction=np.sin(.331*np.arange(a.size)+.79)/(1+a.degrees)
                direction/=np.linalg.norm(direction)
                analytic=a.jac(state,direction)[:a.n]
                checks=[]
                for step in (2.e-5,2.e-6,2.e-7):
                    difference=(a.residual(xx+step*direction)[0][:a.n]-a.residual(xx-step*direction)[0][:a.n])/(2*step)
                    checks.append([step,float(np.linalg.norm(difference-analytic)/max(np.linalg.norm(analytic),1.e-15))])
                row["physical_curl_directional_check"]=checks
                if min(q[1] for q in checks)>5.e-4:
                    raise ArithmeticError("finite differences do not reproduce the true normalized curl derivative")
                for target in targets if i==0 else [targets[-1]]:
                    xx,history=drive(a,endpoint,xx,target,o,row["design"])
                    true=representative_scan(hold,xx,int(o.get("read_times",81)),int(o.get("time_cells",32)))
                    ax=exact_axes(g,xx)
                    physical=positions(base,P,L,d,mer,xx,ns,o)
                    row["drives"].append(dict(target=target,history=history,holdout_coefficients=hold.scores(xx),
                         physical=true,axes=ax,positions=physical))
                    row.update(coefficients=xx.tolist(),meridian_shape=xx[g.cs][:mer].tolist(),
                        nonaxisymmetric_shape=xx[g.cs][mer:].tolist(),normal_shape_modes=[g.shape_basis.keys[k] for k in g.inds])
                    emit("drive",dict(target=target,degree=L,axes=axsumm(ax),physical=compact(true),
                                     final_time=physical["readings"][-1],last=history[-1]))
                    save()
                if i+1>=int(o.get("design_levels",1)) and frozen is None:
                    frozen=xx[g.cs].copy()
                oldkeys=g.pad(xx)
        report["status"]="actual quaternion read on axes and material net with its true curl denominator"
    except (ArithmeticError,ValueError,RuntimeError,StopIteration,np.linalg.LinAlgError) as e:
        report.update(status="normalized quaternion reading incomplete",error=repr(e))
        emit("failure",dict(error=repr(e),complete=[len(v["drives"]) for v in report["levels"]]))
    raw=save()
    emit("receipt",dict(exclusive_science_ns=report["exclusive_science_ns"],summary_bytes=len(raw),
                        summary_sha256=hashlib.sha256(raw).hexdigest()))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    for k in ("static","config","previous","out"):
        p.add_argument("--"+k,type=Path,required=True)
    v=p.parse_args()
    main(*(json.loads(getattr(v,k).read_text()) for k in ("static","config","previous")),v.out)
