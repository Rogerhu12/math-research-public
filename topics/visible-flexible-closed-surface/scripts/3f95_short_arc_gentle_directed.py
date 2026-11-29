"""Directed full-circle Gram and geometry of a selected slower physical donor.

Use the frozen R353 enclosure primitives, with the rational ramp curvature and
the actual new endpoint supplied by this manifest. A full receipt is obtained
when all native radial intervals are included. A selected interval subset is
labeled with its exact index list. The same gate estimates apply because the
two new positive ramp curvatures are each smaller than the R353 curvature.
"""
import argparse
import importlib.util
import json
import math
import os
from fractions import Fraction as Q
from pathlib import Path
import time

for key in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):os.environ[key]="1"
import numpy as np
from mpmath import iv
ROOT=Path(__file__).resolve().parent


def module(name):
    spec=importlib.util.spec_from_file_location(name,ROOT/(name+".py"))
    obj=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(obj)
    return obj


C=module("3f95_short_arc_continuous")
G=module("3f95_short_arc_geometry")
F,H=C.F,G.G
G.C=C
I=iv.mpf
shifted_bernstein,derivative,convolution=C.shifted_bernstein,C.derivative,C.convolution
mask_metric=C.mask_metric


def local_polys(cmax,left,right):
    c,d,e,k=Q(2,5),Q(9,500),Q(1,10000),Q(63,100)
    f0,p0,c0=1+e*c**4,4*e*c**3,12*e*c**2
    j=(cmax-c0)/d
    polys=([Q(1),0,0,0,e],[f0,p0,c0/2,j/6])
    def zz(p):
        v=[x/k for x in derivative(p)]
        sq=convolution(v,v);four=convolution(sq,sq)
        vals=[-x/8 for x in four]
        for i,x in enumerate(sq):vals[i]-=x/2
        return [Q(0)]+[t/(i+1) for i,t in enumerate(vals)]
    zs=[zz(p) for p in polys]
    zs[1][0]=sum(z*c**i for i,z in enumerate(zs[0]))
    mid=(Q(float(left))+Q(float(right)))/2
    seg=0 if mid<c else 1
    origin=(0,c)[seg]
    f=polys[seg];R=list(f);R[0]-=1;R=[x/k for x in R]
    # At the floating knots including .4/.418 any crossing of the exact
    # decimal branch is <1e-15. Sources agree through order two. On mask
    # boxes, |p/k|<.007, so the discarded square-root terms total <2e-13
    # for speed, and <9e-14 for displacement on [0,.409]. Do not evaluate
    # the circle approximation on the long outer part of the field.
    return (seg,origin,f,R,zs[seg])


def target(cmax,left,right):
    if (left+right)/2<.418:
        _,origin,p,_,_=local_polys(cmax,left,right)
        f=shifted_bernstein(p,left,right,origin,1e-14)
    else:
        s=I(".4");d=I(".018");e=I(".0001");mp=I(cmax.numerator)/I(cmax.denominator)
        f0=1+e*s**4;p0=4*e*s**3;c0=12*e*s*s;j=(mp-c0)/d
        f1=f0+p0*d+c0*d*d/2+j*d**3/6;p1=p0+c0*d+j*d*d/2
        mu=iv.sqrt(mp/f1);y=mu*(I(float(left))-s-d)
        co=(iv.exp(y)+iv.exp(-y))/2;si=(iv.exp(y)-iv.exp(-y))/2
        f0=f1*co+p1*si/mu;p0=f1*mu*si+p1*co
        h=I(float(right))-I(float(left))
        po=[(f0 if i%2==0 else p0)*mu**(i if i%2==0 else i-1)*h**i/math.factorial(i) for i in range(7)]
        # f<1.2, p<.63 and mu<1.21 in this domain, hence |f^(7)|<4.
        rem=F.ivbox(4*h**7/math.factorial(7))[1]+1e-14
        box=[]
        for i in range(7):
            z=sum(po[j]*math.comb(i,j)/math.comb(6,j) for j in range(i+1))
            l,r=F.ivbox(z);box.append((F.lo(l-rem),F.hi(r+rem)))
        q=np.array(box);f=F.center((q[:,0,None,None],q[:,1,None,None]))
    one=(np.ones((1,1,1)),np.zeros((1,1,1)))
    return F.linear((1,one),(-1,F.product(f,f)))


def metric_span(cmax,left,right,D,A,bx,h,T,ga,gb,normal,signed,delta,i):
    B=(D[0][1:5],D[1][1:5])
    derivative_data=dict(fullSectorCurvature=[.63,3.65],globalAbsCurvatureFirst=135.,
                         globalAbsCurvatureSecond=40000.)
    J=[F.metric_jet(A,B,T,b) for b in range(3)]
    J[0][2]=F.linear((1,J[0][2]),(1,target(cmax,left,right)))
    rem=F.remainders(ga,gb,derivative_data)
    bound=[]
    for r in range(3):
        v=[]
        for b in range(3):
            center,rad=J[b][r]
            v.append(F.hi(np.max(abs(center)+rad,axis=(0,1))))
        e=F.hi((v[0]+delta*v[1]+delta*delta/2*v[2]+delta**3/6*rem[r])*(1+1e-12))
        bound.append(float(e.max()))
    base=float(F.hi(max(bound[0]+bound[1],bound[2]+bound[1])))
    mask,dev=mask_metric(D,A,ga,gb,normal,signed,delta,left,right)
    rec=dict(span=i,s=[float(left),float(right)],base=base,mask=mask,raw_EFG=bound,
             window_displacement_and_derivatives=dev,relative=max(base,mask))
    return rec


def geometry_span(i,mesh,D,A,bx,h,dft,phase,ga,gb,normals,signed,du,ref,K):
    l,r=mesh[i:i+2]
    I=G.I
    hi,lo=F.hi,F.lo
    # Differentiate coefficient boxes first for the second spatial s jet;
    # this avoids cancellation loss from subtracting rounded DFT outputs
    # twice across the narrow .018/128 radial cells.
    b1=H.derivative_controls(bx,h);b2=H.derivative_controls(b1,h)
    sec=F.physical_spectra(b2,dft,phase)
    dx={}
    for a,sam,poly in ((0,D,bx),(1,A,b1),(2,sec,b2)):
        for b in range(3-a):dx[a,b]=H.angular_box(sam,poly,b,du)
    jets={key:list(vector) for key,vector in dx.items()}
    for b in range(3):
        jets[0,b]=[I.add(x,y) for x,y in zip(dx[0,b],ref[b])]
    jets[0,0][2]=I.add(jets[0,0][2],(lo(l),hi(r)))
    jets[1,0][2]=I.add(jets[1,0][2],I.pt(1.))
    raw=G.raw_measure(jets,K)
    row=G.mask_geometry(i,mesh,dx,raw,D,A,ga,gb,normals,signed,du,ref)
    # Every radial cell meeting an actual low arm ball is either wholly
    # close to the planar inlet or has z>.348 throughout. This OR gate
    # avoids losing coverage to a mesh row that straddles s=.35.
    row["arm_rejection"]=bool(row["z"]>.348 or (
        row["horizontal_from_gamma"]<.001 and row["vertical_from_s"]<.0005))
    row["ok"]=bool(row["raw_K_Sylvester_min"]>0 and row["K_image_mask"]<K and
         row["W"]>.115 and row["norm"]<1.8795 and row["mixed"]<3.759 and row["arm_rejection"])
    return row


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("manifest",type=Path)
    p.add_argument("out",type=Path)
    p.add_argument("--what",choices=("metric","geometry"),required=True)
    p.add_argument("--angles",type=int)
    p.add_argument("--spans",help="Comma-separated indices and/or half-open start:stop ranges")
    p.add_argument("--curvature-wall",type=float,default=8.64)
    o=p.parse_args()
    t0=time.monotonic()
    rec=json.loads(o.manifest.read_text())
    path=o.manifest.parent/rec["payload_file"]
    expected={"gentle08":(Q(16,25),.968),"gentle07":(Q(49,100),1.046)}
    cmax,end=expected[rec["case"]]
    if rec["exact_ramp_fpp"]!=str(cmax) or rec["physical_end"]!=end or rec["input_blob"]!="1a25d129fd7ae6acbcb629d00f1ffb06c1ac5991":
        raise ValueError("Different meridian or material generator")
    worker=ROOT/"3f95_short_arc_gentle_donor.cjs"
    if rec["version"]!="arc-material-R351-gentle-finite-donor-v1" or rec["producer_sha"]!=F.sha(worker) or rec["observer_sha"]!=F.sha(ROOT/"3f95_short_arc_field.cjs"):
        raise ValueError("Different full-domain physical field generation")
    pins={name:F.sha(ROOT/name) for name in ("3f95_short_arc_continuous.py","3f95_short_arc_geometry.py",
            "3f95_finite_collar_gram.py","3f95_long_negative_geometry.py","3f95_strong_finite_collar_geometry.py")}
    if (pins["3f95_short_arc_continuous.py"],pins["3f95_short_arc_geometry.py"],pins["3f95_finite_collar_gram.py"])!=(
       "462a74701df353a71f39455b9a0692e2ed27abb6c8adbc2ab6a9966eb05c80cb","eacef4d16872d9a93d2a9d17a8e99fc36f7d76f14ad7a3ee54a041ced0b49b0a",
       "10c63669488de85efe940b47468bc045ff9018a3e577c2a910db536d10d031c2"):
        raise ValueError("Directed R353 dependencies changed")
    n,a,b,m=rec["shape"];mesh=np.asarray(rec["s"])
    if (a,b)!=(3,3) or not 1<m<=2049 or len(mesh)!=n or mesh[0]!=0 or mesh[-1]!=end or not np.all(np.diff(mesh)>0):
        raise ValueError("Incompatible physical mesh")
    if not np.any(mesh==.4) or not np.any(mesh==.4+.018):
        raise ValueError("Both physical ramp interfaces must occur in the native mesh")
    if F.sha(path)!=rec["payload_sha256"] or path.stat().st_size!=n*9*m*8:
        raise ValueError("Different actual physical coefficients")
    dat=np.memmap(path,mode="r",dtype="<f8",shape=(n,3,3,m))
    if np.any(dat[0]) or rec["physical_start"]!=.89:raise ValueError("Wrong lower material or curve")
    N=o.angles or (32768 if o.what=="metric" else 8192)
    if N<8192 or N&(N-1) or 3*m>=N//2:raise ValueError("Full-circle DFT resolution")
    ids=set()
    if o.spans is None:ids.update(range(n-1))
    else:
        for token in o.spans.split(","):
            if ":" in token:
                i,j=map(int,token.split(":"))
                ids.update(range(i,j))
            else:ids.add(int(token))
    if not ids or min(ids)<0 or max(ids)>=n-1:raise ValueError("Invalid radial subset")
    if o.out.exists():raise FileExistsError(o.out)
    # mask_metric is an audited original function whose chosen local primitive
    # must correspond to the selected physical profile in THIS module instance.
    C.local_polys=lambda l,r:local_polys(cmax,l,r)
    T,normals,signed=C.material(N)
    delta=F.ivbox(iv.pi/N)[1]
    ref=G.curve(T,delta) if o.what=="geometry" else None
    dft=F.DirectedDFT(N);phase=dft.phase(3*(m-1)+3,1,N)
    rows=[]
    for i in sorted(ids):
        l,r=mesh[i:i+2]
        bx,h=C.ccontrols(dat[i],dat[i+1],l,r)
        D=F.physical_spectra(bx,dft,phase)
        A=F.radial_derivative((D[0][:4],D[1][:4]),h) if o.what=="metric" else H.derivative_samples((D[0][:4],D[1][:4]),h)
        ga,gb=F.full_angular_bounds(bx,h)
        if o.what=="metric":
            v=metric_span(cmax,l,r,D,A,bx,h,T,ga,gb,normals,signed,delta,i)
        else:
            v=geometry_span(i,mesh,D,A,bx,h,dft,phase,ga,gb,normals,signed,delta,ref,o.curvature_wall)
        rows.append(dict(v,span=i))
        if len(rows)%32==0:print(json.dumps(dict(done=len(rows),native_spans=n-1)),flush=True)
    if o.what=="metric":
        summary=dict(relative=max(q["relative"] for q in rows))
    else:
        summary=dict(K_outer_wall=o.curvature_wall,gate_K=max(q["K_image_mask"] for q in rows),
            raw_min_Sylvester=min(q["raw_K_Sylvester_min"] for q in rows),W=min(q["W"] for q in rows),
            norm=max(q["norm"] for q in rows),mixed=max(q["mixed"] for q in rows),
            unresolved=sum(not q["ok"] for q in rows))
    report=dict(schema="whole-gentle-material-directed-v1",computed=o.what,case=rec["case"],
        source=F.sha(Path(__file__)),producer=rec["producer_sha"],field_sha=rec["payload_sha256"],
        manifest_sha=F.sha(o.manifest),dependencies=pins,N=N,checked=len(rows),spans=n-1,
        whole=len(rows)==n-1,seconds=time.monotonic()-t0,**summary)
    with o.out.open("x") as f:json.dump(dict(report,rows=rows),f);f.write("\n")
    print(json.dumps(report),flush=True)
    if summary.get("unresolved",0):raise ArithmeticError("Some tested geometry cells remain unresolved")


if __name__=="__main__":
    main()
