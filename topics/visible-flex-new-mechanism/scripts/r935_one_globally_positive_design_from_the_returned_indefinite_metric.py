"""Fit one globally positive new inverse metric to the returned common connection.

The unknowns are symmetric Cartesian matrices at the controls of a tensor
Bernstein polynomial on [-1,1]^3. Their Loewner bounds imply spherical bounds
on every tangent plane. An independent directed polynomial comparison certifies
the actual finite harmonic coefficients used by the existing Levi-Civita reader.
"""
import argparse
from fractions import Fraction
import hashlib
import json
from math import comb
from pathlib import Path
from time import perf_counter_ns
import traceback

import numpy as np
from flint import arb, ctx
from numpy.polynomial.legendre import leggauss

import r935_global_rational_Gauss_chart_and_full_time_Codazzi_operator as chart
from r935_positive_common_metric_recovery_by_one_global_elliptic_operator import Galerkin, AMB
from r935_the_full_fixed_metric_cayley_equation_on_a_reflected_thick_sphere import radial
from r935_true_levi_civita_curvature_on_each_recovered_inverse_metric import result as curvature
from r935_longdouble_refined_meridian_and_rotation_fields import _json_numbers


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def features(z,phi,J):
    prof=radial(z,J)
    cols=[]
    for m in range(J+1):
        modes=[np.ones_like(phi)] if m==0 else [np.sqrt(2)*np.cos(m*phi),np.sqrt(2)*np.sin(m*phi)]
        for phase in modes:
            cols.append(prof[m][0][:,None,:]*phase[None,:,None])
    return np.concatenate(cols,axis=-1).reshape(len(z)*len(phi),-1)


def coordinates(d,reference_degree):
    J=3*d
    q=max(J,reference_degree)+2
    z,zw=leggauss(q)
    phi=2*np.pi*np.arange(2*q+1)/(2*q+1)
    Y=features(z,phi,J)
    old=features(z,phi,reference_degree)
    r=np.sqrt(1-z*z)[:,None]
    n=np.stack(np.broadcast_arrays(r*np.cos(phi),r*np.sin(phi),z[:,None]),axis=-1).reshape(-1,3)
    t=(1+n)/2
    one=[np.stack([comb(d,i)*v**i*(1-v)**(d-i) for i in range(d+1)],axis=1) for v in t.T]
    W=np.einsum("na,nb,nc->nabc",*one,optimize=True).reshape(len(t),-1)
    w=np.repeat(zw/(2*len(phi)),len(phi))
    transfer=(Y*w[:,None]).T@W
    if np.max(abs(Y@transfer-W))>1e-12:
        raise ArithmeticError("quadrature does not reproduce the tensor polynomial on its governing sphere")
    return transfer,W,old


def decode(c):
    return np.einsum("...i,ijk->...jk",c,AMB,optimize=True)


def encode(C):
    return np.einsum("...jk,ijk->...i",C,AMB,optimize=True)


def projection(c):
    C=np.eye(3)+decode(c)
    val,O=np.linalg.eigh(C)
    new=(O*np.clip(val,.512,1.988)[...,None,:])@np.swapaxes(O,-1,-2)
    return encode((new+np.swapaxes(new,-1,-2))/2-np.eye(3))


def fit(sys,T,W,Yold,cold,steps):
    # The affine term r0 already contains the physical response of G=I.
    ray=np.linalg.lstsq(W,Yold@cold.reshape(-1,6),rcond=1e-10)[0]
    zero=np.zeros_like(ray)
    forward=lambda c:sys.matvec((T@c).ravel())+sys.r0
    energy=lambda r:.5*float(r@r)
    candidates=[zero,projection(ray)]
    scores=[energy(forward(c)) for c in candidates]
    idx=int(np.argmin(scores))
    x=candidates[idx].copy();best=x.copy();value=scores[idx]
    y=x.copy();L=1.;momentum=1.;history=[];previous=value
    for k in range(steps):
        r=forward(y);v=energy(r)
        grad=T.T@sys.reverse(r).reshape(-1,6)
        for _ in range(70):
            point=projection(y-grad/L)
            e=energy(forward(point))
            dv=point-y
            major=v+np.sum(grad*dv)+.5*L*np.sum(dv*dv)
            if e<=major+1e-13*(1+abs(v)):break
            L*=2
        else:raise ArithmeticError("projected-gradient majorant did not close")
        if e<value:
            best=point.copy();value=e
        if k==0 or k%10==9 or k+1==steps:
            history.append(dict(step=k+1,objective=e,best=value,L=L))
        next_m=(1+np.sqrt(1+4*momentum*momentum))/2
        if e<=previous:
            y=point+((momentum-1)/next_m)*(point-x)
        else:
            y=point.copy();next_m=1.
        x=point;previous=e;momentum=next_m;L=max(L*.90,1e-12)
    rb=forward(best)
    gb=T.T@sys.reverse(rb).reshape(-1,6)
    return best,dict(start_objectives=scores,start_selected=idx,history=history,
                     last_step_projected_gradient=float(L*np.linalg.norm(best-projection(best-gb/L))))


# Polynomials in x,y,z with outward Arb coefficients. On S^2 substitute
# z^2=1-x^2-y^2 before bounding the coefficient l1 norm, so the harmonic
# quadrature is a convenience and never has to be trusted for positivity.
def ball(x):
    a,b=Fraction(x).as_integer_ratio()
    return arb(a)/b


def plus(a,b):
    p=dict(a)
    for k,v in b.items():p[k]=p.get(k,arb(0))+v
    return p


def scale(p,a):
    return {k:v*a for k,v in p.items()}


def mul(a,b):
    p={}
    for (i,j,k),u in a.items():
        for (l,m,n),v in b.items():
            key=(i+l,j+m,k+n)
            p[key]=p.get(key,arb(0))+u*v
    return p


def mon(a,b,c):
    return {(a,b,c):arb(1)}


def harmonic_polys(J):
    one=mon(0,0,0);x=mon(1,0,0);y=mon(0,1,0);z=mon(0,0,1)
    re,im=one,{};diag=arb(1);rows=[]
    for m in range(J+1):
        if m:
            re,im=plus(mul(re,x),scale(mul(im,y),-1)),plus(mul(re,y),mul(im,x))
            diag*=-(arb(2*m+1)/(2*m)).sqrt()
        v=[scale(one,diag)]
        if m<J:v.append(scale(mul(z,v[0]),arb(2*m+3).sqrt()))
        for l in range(m+2,J+1):
            den=l*l-m*m
            a=(arb(4*l*l-1)/den).sqrt()
            b=(arb((l-1)**2-m*m)/(4*(l-1)**2-1)).sqrt()
            v.append(scale(plus(mul(z,v[-1]),scale(v[-2],-b)),a))
        for phase in ([re] if m==0 else [scale(re,arb(2).sqrt()),scale(im,arb(2).sqrt())]):
            rows.extend(mul(phase,q) for q in v)
    return rows


def bernstein_polys(d):
    def line(axis,i):
        q={}
        for a in range(i+1):
            for b in range(d-i+1):
                key=[0,0,0];key[axis]=a+b;key=tuple(key)
                v=Fraction(comb(d,i)*comb(i,a)*comb(d-i,b)*(-1)**b,2**d)
                q[key]=q.get(key,arb(0))+ball(v)
        return q
    return [mul(mul(line(0,i),line(1,j)),line(2,k))
            for i in range(d+1) for j in range(d+1) for k in range(d+1)]


def normal_form_bound(p):
    p=dict(p)
    for k in range(max(e[2] for e in p),1,-1):
        for i,j,k0 in [key for key in p if key[2]==k]:
            v=p.pop((i,j,k0))
            for key,sgn in [((i,j,k-2),1),((i+2,j,k-2),-1),((i,j+2,k-2),-1)]:
                p[key]=p.get(key,arb(0))+sgn*v
    return sum((v.abs_upper() for v in p.values()),arb(0))


def exact_spd(C):
    return (C[0][0]>0 and C[0][0]*C[1][1]>C[0][1]**2 and
        C[0][0]*(C[1][1]*C[2][2]-C[1][2]**2)-C[0][1]*(C[0][1]*C[2][2]-C[1][2]*C[0][2])
              +C[0][2]*(C[0][1]*C[1][2]-C[1][1]*C[0][2])>0)


def certify(d,C,coeff):
    ctx.prec=148
    if not np.array_equal(C,np.swapaxes(C,-1,-2)):raise ValueError("asymmetric actual control")
    for A in C:
        low=[[Fraction(float(A[i,j]))-int(i==j)*Fraction(51,100) for j in range(3)] for i in range(3)]
        high=[[int(i==j)*Fraction(199,100)-Fraction(float(A[i,j])) for j in range(3)] for i in range(3)]
        if not exact_spd(low) or not exact_spd(high):raise ArithmeticError("a stored control fails exact Sylvester bounds")
    H=harmonic_polys(3*d);B=bernstein_polys(d)
    bounds=[]
    for j,(a,b) in enumerate([(0,0),(1,1),(2,2),(0,1),(1,2),(2,0)]):
        p=scale(mon(0,0,0),int(a==b))
        fac=arb(1) if a==b else 1/arb(2).sqrt()
        for w,V in zip(coeff.reshape(-1,6)[:,j],H,strict=True):
            p=plus(p,scale(V,ball(float(w))*fac))
        for w,V in zip(C[:,a,b],B,strict=True):
            p=plus(p,scale(V,-ball(float(w))))
        bounds.append(normal_form_bound(p))
    # A symmetric 3x3 entrywise perturbation of 1/1000 costs at most 3/1000
    # in operator norm, versus .01 guaranteed by the strict control bounds.
    if not all(b<arb(1)/1000 for b in bounds):
        raise ArithmeticError("whole-sphere polynomial comparison exceeds the permitted difference: "+str(bounds))
    return dict(ambient_and_tangent_min_lower_exact="1/2",ambient_and_tangent_max_upper_exact="2",
                actual_control_bounds=["51/100","199/100"],symmetric_entry_difference_upper_arb=[str(v) for v in bounds],
                spatial_variable="the original round material unit vector at every point of S2",
                no_global_curvature_or_solder_claim=True)


def restore(summary,reference,conn,metric,snapshot):
    doc=json.loads(summary.read_bytes())
    row=next(r for r in doc["degrees"] if r["time_degree"]==3)
    leaf=next(r for r in row["elliptic_levels"] if r["degree"]==8)
    for path,meta in ((reference,doc["reference"]),(conn,row["connection"]),
                      (metric,leaf["checkpoint"]),(snapshot,row["global_chart_snapshot"])):
        if digest(path)!=meta["sha256"] or path.stat().st_size!=meta["bytes"]:
            raise ValueError("received scientific state differs: "+str(path))
    if (doc["affine_field_sha256"]!="5579a531e05e4949f7216bd0d2249b800e783e79f1fbdbe60201e433310936ae"
        or leaf["same_G_connections"]["archived_min_G_eigenvalue"]>=0):
        raise ValueError("wrong nonpositive antecedent or affine material")
    load=lambda path:{k:v for k,v in np.load(path,allow_pickle=False).items()}
    archived=load(reference);state=load(conn);old=load(metric)
    with np.load(snapshot,allow_pickle=False) as snap:
        if (str(snap["reference_sha256"])!=doc["reference"]["sha256"] or
            not np.array_equal(snap["target_x"],archived["x"]) or not np.array_equal(snap["target_phi"],archived["phi"])):
            raise ValueError("global material provider belongs to another reference")
    ref=chart.Reference.__new__(chart.Reference)
    ref.x,ref.Q,ref.n,ref.frames,ref.B,ref.dB=(archived[k] for k in ("x","Q","normal","frames","B","dB"))
    ref.A=archived["A"];ref.X=(archived["Xs"],archived["Xphi"])
    return ref,archived["phi"],state,old["coefficients"],row,leaf


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ("config","summary","reference","connection","metric","snapshot","output"):
        parser.add_argument("--"+key,required=True,type=Path)
    a=parser.parse_args()
    cfg=json.loads(a.config.read_bytes());opt=cfg["positive_design"]
    if digest(a.summary)!=cfg["artifacts"]["prior"]["summary_sha256"]:
        raise ValueError("incorrect parent summary")
    a.output.mkdir(parents=True,exist_ok=True);start=perf_counter_ns()
    record=dict(status="entered",source_sha256=digest(Path(__file__)),levels=[],parent_summary_sha256=digest(a.summary),
                distinct_designs=True,positive_new_metric_xyz_reconstructed=False,global_Gram_certified=False)
    def save():
        record["elapsed_ns"]=perf_counter_ns()-start
        tmp=a.output/"summary.tmp";tmp.write_text(json.dumps(_json_numbers(record),allow_nan=False)+"\n")
        tmp.replace(a.output/"summary.json")
    def checkpoint(name,**arrays):
        path=a.output/(name+".npz");tmp=path.with_suffix(".tmp")
        with tmp.open("wb") as f:np.savez_compressed(f,**arrays)
        tmp.replace(path);return dict(name=path.name,sha256=digest(path),bytes=path.stat().st_size)
    save()
    try:
        ref,p,shared,old,parent,leaf=restore(a.summary,a.reference,a.connection,a.metric,a.snapshot)
        record.update(restored_unconstrained=leaf["all_archived_material_nodes"],
                      old_chart=parent["chart"]["nodal_continuous_time_round_Codazzi"],
                      fixed_time_chart_sha256=digest(a.snapshot))
        for d,steps in opt["designs"]:
            d=int(d);J=3*d;entry=dict(d=d,harmonic_degree=J,status="started");record["levels"].append(entry)
            idx=np.unique(np.r_[np.arange(0,len(ref.x),int(opt["latitude_stride"])),0,len(ref.x)//2,len(ref.x)-1])
            sys=Galerkin(ref,shared["Gamma"],shared["P"],idx,J)
            T,W,Y=coordinates(d,8)
            c,diagnostics=fit(sys,T,W,Y,old,int(steps))
            coeff=(T@c).ravel();C=np.eye(3)+decode(c)
            entry["fit"]=diagnostics
            entry["native_controls_and_harmonics"]=checkpoint("positive-frozen-"+str(d),
                    controls=C,coefficients=coeff,J=J,tensor_degree=d,
                    material_snapshot_sha256=np.array(digest(a.snapshot)),connection_sha256=np.array(digest(a.connection)))
            entry["whole_material_positivity"]=certify(d,C,coeff);save()
            allrows=Galerkin(ref,shared["Gamma"],shared["P"],np.arange(len(ref.x)),J)
            fixed={};entry["all_archived_nodes"]=allrows.read(coeff,fixed)
            report,fields=curvature(ref,p,J,coeff,shared,fixed,int(opt["time_subdivisions"]),int(opt["latitude_tile"]))
            entry["Levi_Civita"]=report
            if not fields:raise ArithmeticError("a certified positive metric did not reach physical curvature")
            entry["frozen_curvature_fields"]=checkpoint("positive-curvature-"+str(d),**fields)
            entry["status"]="held fixed for the all-time nodal comparison";save()
        record["status"]="completed";save()
    except Exception as exc:
        record.update(status="partial",error=repr(exc),traceback=traceback.format_exc());save();raise


if __name__=="__main__":main()
