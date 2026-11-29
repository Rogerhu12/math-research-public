"""Directed whole-annulus marked meridian obstruction for the literal strong position and frozen g."""
import argparse
from fractions import Fraction as Q
import hashlib
import importlib.util
import inspect
import json
import math
import os
from pathlib import Path

for key in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):
    os.environ[key]="1"

import numpy as np
from mpmath import iv

ROOT=Path(__file__).resolve().parent
iv.dps=45
N=181


def module(name,sha=None):
    path=ROOT/(name+".py")
    if sha is not None and hashlib.sha256(path.read_bytes()).hexdigest()!=sha:
        raise ValueError(("Different interval source",name))
    spec=importlib.util.spec_from_file_location(name,path)
    m=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


outer=module("3f95_strong_outer_bridge_geometry","16d34c7c22aea7dc1e3eb908f216e0073f61d6a35a1ce3242587ab58d2d0c7c7")
inlet=module("3f95_strong_inlet_bridge_geometry","98eec5d5e066ec5351f5bf6d43b2c151ae39564ee69c4cd0b7eb0b384237271e")
energy=module("3f95_strong_99958_boundary_energies","4d72b51104b7759e32a910baf8aa697a31bbded7d2eae93f4bebed1f071abd1c")
I=outer.I


def qbox(x):
    return (I.lo(float(x)),I.hi(float(x)))


def pos_average(a):
    if len(a[0])!=N or np.any(a[0]<-1e-200):
        raise ArithmeticError("Positive 181-term average expected")
    # Pairwise or linear IEEE summation of 181 nonnegative numbers and division by 181.
    return (max(0.,float(I.lo(a[0].sum()/N*(1-1e-12)))),
            float(I.hi(a[1].sum()/N*(1+1e-12)+1e-290)))


def angles_and_inlet(field,table):
    if (table["schema"]!="R327-anchored-true-position-and-tangent-v1" or table["grid"]!="half" or
        table["nodes"]!=N or table["generatorSHA256"]!=hashlib.sha256((ROOT/"3f95_r327_position_enclosure.cjs").read_bytes()).hexdigest() or
        table["originalSHA256"]!="25f177678620c57338c52b84568b8ac2f08e8e35d904827b84bec311f52d0cfd" or
        [row[0] for row in table["rows"]]!=list(range(N))):
        raise ValueError("Require the original directed 181-angle R327 position table")
    gamma=np.asarray([row[1] for row in table["rows"]])
    desc,dc=field.ends.incoming_modes(80)
    incoming_sha=hashlib.sha256(np.ascontiguousarray(dc).view(np.uint8)).hexdigest()
    if incoming_sha!="d8930728430b9e3bef602662c28fb5cec1fef3e61edae5fccffde1f453971e19":
        raise ValueError("Different binary incoming lift")
    A=outer.angular(desc,N)[0,0]
    trig=inlet.tables(I,N,3072)
    S=field.ends.core.spectrum[-1]
    if S.shape!=(3,3073,3):
        raise ValueError("Abridged physical collar spectrum")
    cos=(I.lo(trig[0][:,1]-2e-14),I.hi(trig[0][:,1]+2e-14))
    sin=(I.lo(trig[1][:,1]-2e-14),I.hi(trig[1][:,1]+2e-14))
    result=[]
    for d in range(3):
        coef=S[d].view(float).reshape(*S[d].shape,2)
        vec=I.boxes(I.pt(coef),3072,trig,0.,0)
        if d==0:
            vec[0]=I.add(vec[0],(gamma[:,0,0],gamma[:,0,1]))
            vec[1]=I.add(vec[1],(gamma[:,1,0],gamma[:,1,1]))
            vec[2]=I.add(vec[2],I.add(I.pt(.35),I.pt(.16)))
        if d==1:
            vec[2]=I.add(vec[2],I.pt(1.))
        cart=[I.add(I.mult(cos,vec[0]),I.mult(sin,vec[1])),
              I.sub(I.mult(cos,vec[1]),I.mult(sin,vec[0])),vec[2]]
        low=at_angles(I.pt(dc[d]),A)
        result.append([I.sub(a,b) for a,b in zip(cart,low)])
    return result,A,np.array(desc)[:,1]//3


def at_angles(box,angular):
    # The table's trig centers are certified to 1e-14. For <=241 modes the
    # error of a radix-2 round-to-nearest dot is below 241u/(1-241u).
    l,h=box
    mid=(l+h)/2
    mag=np.maximum(abs(l),abs(h))
    width=(h-l)/2+4e-15*(mag+1e-290)
    spare=float(I.hi((width.sum()+3e-12*(1+mag.sum()))*(1+2e-12)))
    return [(I.lo(angular[:,j,:]@mid-spare),I.hi(angular[:,j,:]@mid+spare)) for j in range(3)]


def edges(field):
    cut={Q(0),Q(1),Q(.095),Q(.0002),Q(1)-Q(.0002)}
    for state in (field.seed,field.frozen):
        cut.update(Q(x) for x in np.linspace(0,1,state[1]+1))
    for rg,_,C in (field.core,(field.meta["window"],field.M,field.W)):
        a,b=map(Q,rg)
        cut.update(a+(b-a)*Q(x) for x in np.linspace(0,1,len(C)+2))
    return cut


def algebra(field,cut,actual):
    src=inspect.getsource(outer.build)
    marker="    knots={Q(0),Q(1),Q(.095)}"
    if src.count(marker)!=1:
        raise ArithmeticError("Unexpected piecewise source")
    src=src.replace(marker,'''    if extra is not None:
        rg,mm,coeff=extra
        a,b=map(Q,rg)
        groups.append((a,b-a,spline(len(coeff)+1,mm,coeff)))
    knots=set(common_cut)''')
    extra=(field.meta["window"],field.M,field.W) if actual else None
    env=dict(outer.__dict__,common_cut=cut,extra=extra)
    exec(compile(src,str(Path(__file__)),"exec"),env)
    reg,m,C=field.core
    local=(C,*reg,m) if actual else None
    return env["build"](field.ends,field.seed if actual else field.frozen,local)


def exponent_table(t,L,ids):
    e=I.iv_pair(iv.exp(-iv.mpf(.68)*iv.mpf(L)*iv.mpf(3)*iv.mpf(list(qbox(t)))))
    powers=[I.pt(1.)]
    for _ in range(80):
        powers.append(I.mult(powers[-1],e))
    return np.array([item[0] for item in powers])[ids],np.array([item[1] for item in powers])[ids]


def inlet_factors(t0,t1,L,r):
    middle=(t0+t1)/2/Q(.095)
    rad=(t1-t0)/2/Q(.095)
    terms=[]
    for d in range(3):
        poly=list(outer.H[d])
        for _ in range(r):
            poly=[i*poly[i] for i in range(1,len(poly))]
        tr=outer.trans(poly,middle,Q(1))
        multi=(Q(L)*Q(.095))**(d-r)
        tol=sum(abs(z)*rad**j for j,z in enumerate(tr) if j)*multi
        center=tr[0]*multi
        terms.append((I.lo(float(center-tol)),I.hi(float(center+tol))))
    return terms


def evaluate(coef,r,z,ex,angular,incoming,factors):
    p,q=coef[r]
    radial=I.add(outer.horner(p,z),I.mult(outer.horner(q,z),ex))
    vec=at_angles(radial,angular)
    if factors is not None:
        for d in range(3):
            for j in range(3):
                vec[j]=I.add(vec[j],I.mult(factors[d],incoming[d][j]))
    return vec


def speeds(coef,midbox,rangebox,em,er,angular,incoming,fc,fr,target):
    def sq(r,center):
        j=evaluate(coef,r,midbox if center else rangebox,em if center else er,
                   angular,incoming,fc if center else fr[r])
        n=I.normsq(j)
        if target:
            n=pos_average(n)
            if r==1:
                n=I.add(n,I.pt(2.**-60))
        return n
    middle=I.iroot(sq(1,True))
    whole=I.iroot(sq(1,False))
    acc=sq(2,False)
    jerk=I.iroot(sq(3,False))
    if np.any(whole[0]<=0):
        return middle,whole,None
    # Norm second derivative of a vector-valued curve is bounded by ||C||+||A||^2/||V||.
    # For the target use its concatenated 181 velocity vectors divided by sqrt(181)
    # and the additional constant radial coordinate 2^-30.
    second=I.add(jerk,I.div(acc,whole))
    return middle,whole,second[1]


def run(o):
    F,ids=energy.input_field(o)
    known=["acd211cb7d54fd40a1237e1271481f502db052852b727b30f79ac382c28052fd",
           "648b98fba148a52242d23a42d2fd5179c25f5287e8e35c45e3f282e130bfea65",
           "fda33efc09ee618d99e9f6aecde3289344d720e0d015d1bb0288bbd50f9b7bb7",
           "34ed75bd1bc650377de8a2d646637a17e6217adc627c74fd03cf5ae4b8cfc859"]
    if ids[:4]!=known or F.L!=1.23 or len(F.W)+1 not in (48,96,192):
        raise ValueError("Different physical or metric family")
    if o.density<20 or o.density>100000:
        raise ValueError("Unsupported radial subdivision count")
    document=json.loads(o.reference_table.read_text())
    incoming,angular,mode_ids=angles_and_inlet(F,document)
    cut=edges(F)
    actual=algebra(F,cut,True)
    target=algebra(F,cut,False)
    L=F.L
    total_actual=np.zeros(N)
    total_target=0.
    midpoint_actual=np.zeros(N)
    midpoint_target=0.
    count=0
    touched=Q(0)
    native_margin=1.
    for (T,W,coef),(T2,W2,ref) in zip(actual,target,strict=True):
        if T!=touched or T!=T2 or W!=W2 or W<=0:
            raise ArithmeticError("A whole radial source interval is missing")
        touched=T+W
        n=max(1,math.ceil(W*o.density))
        for j in range(n):
            z0,z1=Q(j,n),Q(j+1,n)
            zm=(z0+z1)/2
            left,right=T+W*z0,T+W*z1
            mid=(left+right)/2
            h=Q(L)*(right-left)
            hbox=qbox(h)
            em=exponent_table(mid,L,mode_ids)
            lower=exponent_table(right,L,mode_ids)[0]
            upper=exponent_table(left,L,mode_ids)[1]
            exrange=(lower,upper)
            if T < Q(.095):
                if right>Q(.095):
                    raise ArithmeticError("Physical ingress cutoff straddled")
                middle=inlet_factors(mid,mid,L,1)
                full={r:inlet_factors(left,right,L,r) for r in (1,2,3)}
            else:
                middle=None
                full={1:None,2:None,3:None}
            args=(qbox(zm),(qbox(z0)[0],qbox(z1)[1]),em,exrange,angular,incoming,middle,full)
            xm,xb,xsecond=speeds(coef,*args,False)
            gm,gb,gsecond=speeds(ref,*args,True)
            method=I.div(I.square(hbox),I.pt(24.))[1]
            xu=xb[1] if xsecond is None else np.minimum(xb[1],I.hi(xm[1]+I.hi(method*xsecond)))
            transition=left<Q(.0002) or right>1-Q(.0002)
            if transition:
                # E* is a convex combination of raw and one (left), or 1+w^2 (right).
                # Its exact positive speed is at least min(raw speed,1).
                gl=min(gb[0],1.)
            else:
                gl=gb[0] if gsecond is None else max(gb[0],I.lo(gm[0]-I.hi(method*gsecond)))
            if gl<=0 or not np.isfinite(xu).all():
                raise ArithmeticError("Missing a radial-speed lower or upper bound")
            native_margin=min(native_margin,gl)
            total_actual=I.hi(total_actual+I.hi(hbox[1]*xu))
            total_target=float(I.lo(total_target+I.lo(hbox[0]*gl)))
            # The two center accumulations are printed only as diagnostics.
            midpoint_actual+=float(h)*(xm[0]+xm[1])/2
            midpoint_target+=float(h)*(gm[0]+gm[1])/2
            count+=1
    if touched!=Q(1):
        raise ArithmeticError("Incomplete radial coverage")
    # R330 and R336 bound the physical effective right endpoint Hermite correction in
    # each Cartesian first-derivative component by 2e-12. Integrate its Euclidean
    # norm over 1.23, with slack on both curves; no third derivative of that repair is needed.
    upper=I.hi(total_actual+1e-11)
    lower=float(I.lo(total_target-1e-11))
    guaranteed=I.lo(1-I.square(I.div(I.pt(upper),I.pt(lower)))[1])
    ranking=np.argsort(-guaranteed)
    witnesses=[dict(index=int(j),angle_in_units_pi_over_three=[2*int(j)+1,2*N],
                    physical_upper=float(upper[j]),relative_gram_necessary_lower=float(guaranteed[j]))
               for j in ranking[:5]]
    return dict(schema="R362-directed-whole-fixed-rim-meridian-v1",identities=ids,
                source=energy.canon.digest(Path(__file__)),table=energy.canon.digest(o.reference_table),
                domain=[0,1],radial_intervals=count,target_angular_nodes=N,physical_angles=N,
                target_distance_lower=lower,minimum_target_speed_lower=native_margin,witnesses=witnesses,
                midpoint_diagnostic_only=[float(np.min(midpoint_actual)),float(midpoint_target)],
                condition="same physical position and arbitrary boundary-point-fixing reparametrization of this whole annulus")


if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    for name in ("collar","port","frozen","seed","core","physical","reference_table","out"):
        ap.add_argument(name,type=Path)
    ap.add_argument("--density",type=int,default=2200)
    ap.add_argument("--require",type=float,default=0.)
    o=ap.parse_args()
    result=run(o)
    with o.out.open("x") as f:
        json.dump(result,f,indent=2,allow_nan=False)
        f.write("\n")
    print(json.dumps(result,allow_nan=False),flush=True)
    if result["witnesses"][0]["relative_gram_necessary_lower"]<=o.require:
        raise SystemExit("The requested strict obstruction was not established")
