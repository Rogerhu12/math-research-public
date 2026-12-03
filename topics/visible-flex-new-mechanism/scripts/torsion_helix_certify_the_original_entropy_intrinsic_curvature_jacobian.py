"""Certify dK wedge d|grad K|^2 at true points of the original entropy skin.

The all-site entropy, dyadic saved centers and squared radii are fixed.
Only previously proposed physical disk anchors are used as initial guesses.
An all-site four-variable Krawczyk inclusion certifies a true level point.
Third and fourth derivatives are exact Gibbs-cumulant identities, enclosed
with Arb. No finite difference, truncated Gibbs sum or old full mesh solve.
"""
import argparse
from fractions import Fraction
from hashlib import sha256
from itertools import combinations, combinations_with_replacement
import json
import math
from pathlib import Path
import time
import traceback

import mpmath as mp
import numpy as np
from flint import arb, ctx
import torsion_helix_resume_true_exterior_projection_full_site as recovery


def ident(path):
    raw=Path(path).read_bytes()
    return dict(name=Path(path).name,bytes=len(raw),sha256=sha256(raw).hexdigest())


def aq(q):
    q=Fraction(q)
    return arb(q.numerator)/q.denominator


def mq(q):
    q=Fraction(q)
    return mp.mpf(q.numerator)/q.denominator


def exact_float(x):
    return Fraction.from_float(float(x))


def dot(a,b):
    return sum(x*y for x,y in zip(a,b,strict=True))


def matvec(A,x):
    return [dot(row,x) for row in A]


def inverse3(M):
    a,b,c=M[0];d,e,f=M[1];g,h,i=M[2]
    co=[[e*i-f*h,c*h-b*i,b*f-c*e],
        [f*g-d*i,a*i-c*g,c*d-a*f],
        [d*h-e*g,b*g-a*h,a*e-b*d]]
    det=a*co[0][0]+b*co[1][0]+c*co[2][0]
    if not det>0:
        raise ArithmeticError("Positive all-site dual Hessian determinant unresolved")
    return [[v/det for v in row] for row in co]


def enclosed(x):
    if not x.is_finite():
        return dict(finite=False,lower=None,upper=None)
    def one(v,sg):
        m,r,e=v.mid_rad_10exp(42)
        return dict(numerator=str(int(m)+sg*int(r)),power_of_ten=int(e))
    value=float(x.mid())
    return dict(finite=True,lower=one(x.lower(),-1),upper=one(x.upper(),1),
                midpoint=value if math.isfinite(value) else None)


class Entropy:
    def __init__(self,c,q,tau):
        self.c=[[exact_float(v) for v in row] for row in c]
        self.q=[exact_float(v) for v in q]
        self.d=[dot(row,row)/2-v for row,v in zip(self.c,self.q,strict=True)]
        self.tau=Fraction(tau)
        self.cm=[[mq(v) for v in row] for row in self.c]
        self.dm=[mq(v) for v in self.d]
        self.tm=mq(self.tau)

    def mpfield(self,y,point,k):
        a=list(y[:3]);x=[mq(v) for v in point];x[k]=y[3]
        score=[(dot(c,a)-d)/self.tm for c,d in zip(self.cm,self.dm,strict=True)]
        shift=max(score)
        ee=[mp.exp(z-shift) for z in score];mass=sum(ee);p=[z/mass for z in ee]
        mu=[sum(w*c[j] for w,c in zip(p,self.cm,strict=True)) for j in range(3)]
        cv=[[c[j]-mu[j] for j in range(3)] for c in self.cm]
        C=[[sum(w*v[i]*v[j] for w,v in zip(p,cv,strict=True)) for j in range(3)] for i in range(3)]
        f=[a[j]+mu[j]-2*x[j] for j in range(3)]
        value=-dot(a,a)/2+2*dot(x,a)-dot(x,x)-self.tm*(shift+mp.log(mass))
        J=[[mp.mpf(i==j)+C[i][j]/self.tm for j in range(3)]+[mp.mpf(-2 if i==k else 0)] for i in range(3)]
        J.append([-v for v in f]+[2*(a[k]-x[k])])
        return mp.matrix([*f,value]),mp.matrix(J)

    def refine(self,seed,point,k):
        y=mp.matrix([mq(exact_float(v)) for v in seed])
        count=0
        for count in range(25):
            f,J=self.mpfield(y,point,k)
            if max(abs(v) for v in f)<mp.mpf("1e-90"):break
            step=mp.lu_solve(J,f)
            y-=step
        else:
            raise ArithmeticError("High precision four-variable level refinement did not converge")
        f,J=self.mpfield(y,point,k)
        center=[Fraction(mp.nstr(v,115)) for v in y]
        C=J**-1
        precondition=[[Fraction(mp.nstr(C[i,j],115)) for j in range(4)] for i in range(4)]
        return center,precondition,dict(iterations=count,residual=str(max(abs(v) for v in f)))

    def field(self,y,point,k):
        a=y[:3];x=[aq(v) for v in point];x[k]=y[3]
        c=[[aq(v) for v in row] for row in self.c]
        d=[aq(v) for v in self.d];tau=aq(self.tau)
        scores=[dot(row,a)-di for row,di in zip(c,d,strict=True)]
        # The fixed index is only an algebraic scaling. All sites remain.
        ix=max(range(len(scores)),key=lambda j:float(scores[j].mid()))
        shift=scores[ix]
        ee=[((z-shift)/tau).exp() for z in scores]
        mass=sum(ee)
        if not mass>0:raise ArithmeticError("The positive Gibbs partition could not be enclosed")
        weight=[w/mass for w in ee]
        mu=[sum(w*row[j] for w,row in zip(weight,c,strict=True)) for j in range(3)]
        cv=[[row[j]-mu[j] for j in range(3)] for row in c]
        cov=[[sum(w*row[i]*row[j] for w,row in zip(weight,cv,strict=True)) for j in range(3)] for i in range(3)]
        f=[a[j]+mu[j]-2*x[j] for j in range(3)]
        value=-dot(a,a)/2+2*dot(x,a)-dot(x,x)-shift-tau*mass.log()
        J3=[[arb(i==j)+cov[i][j]/tau for j in range(3)] for i in range(3)]
        J=[row+[arb(-2 if i==k else 0)] for i,row in enumerate(J3)]
        J.append([-v for v in f]+[2*(a[k]-x[k])])
        return dict(f=[*f,value],J=J,J3=J3,weight=weight,centered=cv,
                    gradient=[2*(a[j]-x[j]) for j in range(3)],point=x,tau=tau)

    def certify(self,center,Cq,point,k,bits,exponent):
        ctx.prec=bits
        radius=aq(Fraction(1,2**exponent))
        c=[aq(v) for v in center]
        box=[(v-radius).union(v+radius) for v in c]
        fixed=self.field(c,point,k);full=self.field(box,point,k)
        C=[[aq(v) for v in row] for row in Cq]
        E=[[arb(i==j)-sum(C[i][a]*full["J"][a][j] for a in range(4)) for j in range(4)] for i in range(4)]
        correction=matvec(C,fixed["f"])
        error=(arb(0)-radius).union(radius)
        displacement=[-correction[i]+sum(E[i][j]*error for j in range(4)) for i in range(4)]
        contraction=max([sum(abs(v) for v in row).upper() for row in E])
        inclusion=all(abs(v)<radius for v in displacement)
        if not (inclusion and contraction<1):
            return dict(bits=bits,root_radius_exponent=exponent,root_certified=False,
                        contraction=enclosed(contraction),displacement=[enclosed(v) for v in displacement])
        jet=intrinsic(full,k)
        return dict(bits=bits,root_radius_exponent=exponent,root_certified=True,
                    contraction=enclosed(contraction),root=[enclosed(v) for v in box],
                    level=enclosed(full["f"][3]),dual_equations=[enclosed(v) for v in full["f"][:3]],
                    **jet)


def intrinsic(data,k):
    g=data["gradient"];tau=data["tau"];A=inverse3(data["J3"])
    if not abs(g[k])>arb(1)/10:
        raise ArithmeticError("True graph transversality was not certified")
    H=[[4*A[i][j]-2*arb(i==j) for j in range(3)] for i in range(3)]
    axes=[j for j in range(3) if j!=k]
    unit=[[arb(i==j) for i in range(3)] for j in range(3)]
    slope=[-g[j]/g[k] for j in axes]
    T=[[unit[j][a]+s*unit[k][a] for a in range(3)] for j,s in zip(axes,slope,strict=True)]
    basis=[*T,unit[k]]
    transformed=[matvec(A,v) for v in basis]
    p=data["weight"];v=data["centered"]
    projections=[[dot(row,b) for b in transformed] for row in v]
    def expect_product(indices):
        result=arb(0)
        for w,pr in zip(p,projections,strict=True):
            z=w
            for j in indices:z*=pr[j]
            result+=z
        return result
    def Hform(i,j):
        return dot(basis[i],matvec(H,basis[j]))
    third={}
    for ids in combinations_with_replacement(range(3),3):
        third[ids]=-8*expect_product(ids)/tau**2
    def d3(ids):return third[tuple(sorted(ids))]
    cov={}
    vectors={}
    for i,j in combinations_with_replacement(range(2),2):
        cov[i,j]=expect_product((i,j))
        vectors[i,j]=[sum(w*row[a]*pr[i]*pr[j] for w,row,pr in zip(p,v,projections,strict=True)) for a in range(3)]
    def get(bank,i,j):return bank[tuple(sorted((i,j)))]
    def d4(ids):
        i,j,k0,l=ids
        splits=((i,j,k0,l),(i,k0,j,l),(i,l,j,k0))
        cumulant=expect_product(ids)-sum(get(cov,a,b)*get(cov,c,d) for a,b,c,d in splits)
        product=sum(dot(get(vectors,a,b),matvec(A,get(vectors,c,d))) for a,b,c,d in splits)
        return 16*product/tau**4-16*cumulant/tau**3
    q={(i,):slope[i] for i in range(2)}
    def qv(ids):return q[tuple(sorted(ids))]
    for i,j in combinations_with_replacement(range(2),2):
        q[i,j]=-Hform(i,j)/g[k]
    for ids in combinations_with_replacement(range(2),3):
        term=d3(ids)
        for at in range(3):
            term+=Hform(2,ids[at])*qv(ids[:at]+ids[at+1:])
        q[ids]=-term/g[k]
    for ids in combinations_with_replacement(range(2),4):
        term=d4(ids)
        for pair in combinations(range(4),2):
            other=[r for r in range(4) if r not in pair]
            term+=qv(tuple(ids[r] for r in pair))*d3((2,ids[other[0]],ids[other[1]]))
        for at in range(4):
            term+=Hform(2,ids[at])*qv(ids[:at]+ids[at+1:])
        i,j,l,m=ids
        term+=Hform(2,2)*(qv((i,j))*qv((l,m))+qv((i,l))*qv((j,m))+qv((i,m))*qv((j,l)))
        q[ids]=-term/g[k]
    W=1+sum(v*v for v in slope)
    Wa=[2*sum(qv((r,))*qv((r,a)) for r in range(2)) for a in range(2)]
    Wab=[[2*sum(qv((r,a))*qv((r,b))+qv((r,))*qv((r,a,b)) for r in range(2)) for b in range(2)] for a in range(2)]
    B=qv((0,0))*qv((1,1))-qv((0,1))**2
    Ba=[qv((0,0,a))*qv((1,1))+qv((0,0))*qv((1,1,a))-2*qv((0,1))*qv((0,1,a)) for a in range(2)]
    Bab=[[qv((0,0,a,b))*qv((1,1))+qv((0,0,a))*qv((1,1,b))+qv((0,0,b))*qv((1,1,a))+qv((0,0))*qv((1,1,a,b))-2*(qv((0,1,a))*qv((0,1,b))+qv((0,1))*qv((0,1,a,b))) for b in range(2)] for a in range(2)]
    K=B/W**2
    Ka=[Ba[a]/W**2-2*B*Wa[a]/W**3 for a in range(2)]
    Kab=[[Bab[a][b]/W**2-2*(Ba[a]*Wa[b]+Ba[b]*Wa[a]+B*Wab[a][b])/W**3+6*B*Wa[a]*Wa[b]/W**4 for b in range(2)] for a in range(2)]
    invg=[[arb(i==j)-slope[i]*slope[j]/W for j in range(2)] for i in range(2)]
    gradnorm=dot(Ka,matvec(invg,Ka))
    derivative=[]
    for a in range(2):
        di=[[-(qv((i,a))*slope[j]+slope[i]*qv((j,a)))/W+slope[i]*slope[j]*Wa[a]/W**2 for j in range(2)] for i in range(2)]
        derivative.append(2*dot([Kab[i][a] for i in range(2)],matvec(invg,Ka))+dot(Ka,matvec(di,Ka)))
    omega=Ka[0]*derivative[1]-Ka[1]*derivative[0]
    return dict(chart_axes=axes,graph_coordinate=k,gradient=[enclosed(v) for v in g],
                graph_derivatives={"".join(map(str,ids)):enclosed(value) for ids,value in q.items()},
                Gaussian_curvature=enclosed(K),K_first=[enclosed(v) for v in Ka],
                K_second=[[enclosed(v) for v in row] for row in Kab],
                squared_intrinsic_K_gradient=enclosed(gradnorm),
                gradient_norm_first=[enclosed(v) for v in derivative],
                omega=enclosed(omega),omega_strict_nonzero=bool(omega>0 or omega<0))


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for name in ("config","received","out"):ap.add_argument("--"+name,type=Path,required=True)
    a=ap.parse_args();cfg=json.loads(a.config.read_bytes());a.out.mkdir(parents=True,exist_ok=True)
    start=time.perf_counter_ns()
    report=dict(status="entered",source=ident(__file__),config=ident(a.config),points=[],
                old_full_mesh_projections_repeated=0,old_harmonic_solves=0,
                scientific_scope="All-site root and analytic four-jets at new true graph points; no truncation or finite difference.")
    def save():
        report["science_ns"]=time.perf_counter_ns()-start
        tmp=a.out/"summary.tmp";tmp.write_text(json.dumps(report,allow_nan=False,indent=2)+"\n");tmp.replace(a.out/"summary.json")
    save()
    try:
        paths={}
        for key,spec in cfg["inputs"].items():
            path=a.received/spec["folder"]/spec["name"]
            if ident(path)!=dict(name=spec["name"],bytes=spec["bytes"],sha256=spec["sha256"]):
                raise ValueError("Physical input identity differs: "+key)
            paths[key]=path
        gr=json.loads(paths["graft_summary"].read_bytes())
        with np.load(paths["finite"],allow_pickle=False) as z:c=z["centers"].copy()
        with np.load(paths["regular"],allow_pickle=False) as z:
            q=z["squared_radii"].copy()
            if str(z["finite_parent_sha256"])!=cfg["inputs"]["finite"]["sha256"]:
                raise ValueError("Original squared radii have a different finite parent")
        if gr["new_weight_regular_geometry"]["state_sha256"]!=cfg["inputs"]["regular"]["sha256"]:
            raise ValueError("The original entropy geometry differs")
        tau=Fraction(gr["whole_entropic_analytic_skin"]["tau"])
        mp.mp.dps=120
        exact=Entropy(c,q,tau)
        recovery.REPORT.clear()
        recovery.REPORT.update(rejected_fast_batches=0,full_site_rescued_queries=0,
             nested_scalar_profile_calls=0,max_rescued_dual_residual=0.)
        soft=recovery.FullSiteSoft(c,q,float(tau))
        report.update(all_site_count=len(c),tau_exact=str(tau),input_identities=cfg["inputs"]);save()
        for label in cfg["candidates"]:
            row=dict(candidate=label,status="entered",enclosures=[]);report["points"].append(row);save()
            try:
                with np.load(paths[label],allow_pickle=False) as z:
                    x=z["physical_center"].copy();normal=z["chart_frame"][:,2].copy();node=int(z["center_node"])
                k=int(np.argmax(abs(normal)));fixed=[exact_float(v) for v in x]
                original=x.copy();dual=x+.24*normal
                for step in range(12):
                    val,g,H,aa=soft(x[None,:],dual[None,:]);dual=aa[0]
                    if abs(val[0])<2e-12:break
                    if abs(g[0,k])<.1:raise ArithmeticError("Proposed Cartesian graph lost transversality")
                    x[k]-=val[0]/g[0,k]
                center,C,diag=exact.refine([*dual,x[k]],fixed,k)
                row.update(center_node=node,fixed_coordinates=[str(v) for v in fixed],
                           approximate_anchor=original.tolist(),root_center=[str(v) for v in center],
                           exact_preconditioner=[[str(v) for v in r] for r in C],
                           high_precision_refinement=diag)
                save()
                for bits,exponent in cfg["certificates"]:
                    result=exact.certify(center,C,fixed,k,bits,exponent)
                    row["enclosures"].append(result);save()
                    print("TRUE_ENTROPY_INTRINSIC_POINT",label,bits,json.dumps({key:result.get(key) for key in
                        ("root_certified","contraction","Gaussian_curvature","K_first","omega","omega_strict_nonzero")},allow_nan=False),flush=True)
                row["status"]="completed actual all-site point enclosures";save()
            except Exception as exc:
                row.update(status="unresolved true point",error=repr(exc),traceback=traceback.format_exc());save()
                print("TRUE_POINT_UNRESOLVED",label,row["error"],flush=True)
        report["strict_points"]=[r["candidate"] for r in report["points"] if any(x.get("omega_strict_nonzero") for x in r["enclosures"])]
        report["status"]="completed the requested true-point certificates";save()
    except Exception as exc:
        report.update(status="partial",error=repr(exc),traceback=traceback.format_exc());save();raise


if __name__=="__main__":
    main()
