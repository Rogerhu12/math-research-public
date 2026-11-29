"""Streamed whole-circle geometry enclosures for the actual R343 long sleeve.

The input is the literal recorded 513-row physical spectrum. Each saved
radial jet is binary data; the intervening position is its exact quintic
Hermite polynomial. This consumer pays its own geometry and does not use a
Cauchy-solution error estimate. A successful certificate is still local
geometry for a sleeve; a complete closed-family reach proof needs its cap.
"""
import argparse
import hashlib
import importlib.util
import json
import math
import os
from pathlib import Path
for key in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):
    os.environ[key]="1"
import numpy as np
from mpmath import iv
ROOT=Path(__file__).resolve().parent
def load(stem):
    sp=importlib.util.spec_from_file_location(stem,ROOT/(stem+".py"))
    m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);return m
F=load("3f95_finite_collar_gram")
I=load("3f95_strong_finite_collar_geometry")
lo,hi=I.lo,I.hi
iv.dps=45
EXPECTED="03d71995f95903cffdb55feb00fc7301555226466895417ad9c3ed788648c6cc"

def rows(path):
    with path.open("rb") as f:
        version=np.lib.format.read_magic(f)
        if version==(1,0):shape,order,dtype=np.lib.format.read_array_header_1_0(f)
        elif version==(2,0):shape,order,dtype=np.lib.format.read_array_header_2_0(f)
        else:raise ValueError("Unsupported recorded array")
        if shape!=(513,3,3073,3) or order or dtype!=np.dtype("<c16"):
            raise ValueError("Different literal physical field")
        size=math.prod(shape[1:])*dtype.itemsize
        for j in range(shape[0]):
            block=f.read(size)
            if len(block)!=size:raise EOFError("Incomplete physical spectrum")
            yield np.frombuffer(block,dtype=dtype).reshape(shape[1:])
        if f.read(1):raise ValueError("Trailing physical coefficients")

def true_frame(path,n):
    a=json.loads(path.read_text())
    if a["schema"]!="R327-anchored-true-position-and-tangent-v1" or a["grid"]!="circle" or a["nodes"]!=n:
        raise ValueError("Wrong full-circle material centers")
    if a["generatorSHA256"]!="a6aade46963001a6a20d5ea11c8e9b8353a9e60f6c96371c7e1d498d1917da57":
        raise ValueError("Unregistered true material frame")
    if a["originalSHA256"]!="25f177678620c57338c52b84568b8ac2f08e8e35d904827b84bec311f52d0cfd":
        raise ValueError("Different original curve")
    if a["cartesianIntegrandSecondDerivativeUpper"]>=66.244:
        raise ValueError("Insufficient global tangent derivative bound")
    z=np.array([r[1:] for r in a["rows"]])
    if z.shape!=(n,3,2,2):raise ValueError("Wrong point frame shape")
    zz=np.zeros(n)
    v=[[(z[:,a,d,0],z[:,a,d,1]) for d in range(2)]+[(zz,zz)] for a in range(3)]
    du=I.iv_pair(iv.pi/n)[1];pm=(lo(-du),hi(du))
    e1=hi(hi(du*du)*hi(4.592)/2)
    e2=hi(hi(du*du)*hi(66.244)/2)
    e3=hi(du*hi(66.244))
    p=[I.add(I.add(v[0][d],I.mult(pm,v[1][d])),(-e1,e1)) for d in range(2)]+[(zz,zz)]
    t=[I.add(I.add(v[1][d],I.mult(pm,v[2][d])),(-e2,e2)) for d in range(2)]+[(zz,zz)]
    t1=[I.add(v[2][d],(-e3,e3)) for d in range(2)]+[(zz,zz)]
    return (p,t,t1),du

def derivative_controls(box,h):
    degree=len(box[0])-1
    return F.div(F.mul(F.pt(degree),F.sub((box[0][1:],box[1][1:]),
                                         (box[0][:-1],box[1][:-1]))),h)

def derivative_samples(values,h):
    c,r=values;degree=c.shape[1]-1
    delta=c[:,1:]-c[:,:-1]
    err=F.bump(r[:,1:]+r[:,:-1]+8*F.EPS*(abs(c[:,1:])+abs(c[:,:-1])))
    f,fr=F.center(F.div(F.pt(degree),h))
    out=delta*f
    radius=F.bump(err*(abs(f)+fr)+abs(delta)*fr+8*F.EPS*abs(delta)*abs(f))
    return out,radius

def angular_global(box,order):
    m=box[0].shape[1]
    mag=np.maximum(abs(box[0]),abs(box[1])).sum(axis=-1).max(axis=0)
    k=np.array([float(j**order) for j in range(m)])
    w=np.full(m,2.);w[0]=w[-1]=1.
    # The exact integer powers may need a single rounding; all positive sums
    # have fewer than 6200 rounded stages, dominated by the displayed factor.
    return hi(np.sum(mag*(w*k)[:,None],axis=0)*(1+3e-12)+1e-280)

def angular_box(samples,box,b,du):
    c,r=samples
    spread=r[b].copy()
    for j in (1,2):
        fac=hi(du**j/math.factorial(j)*(1+3e-12))
        spread=hi(spread+hi((abs(c[b+j])+r[b+j])*fac))
    rem=hi(angular_global(box,b+3)*hi(du**3/6*(1+3e-12)))
    spread=hi(spread+rem[None,:,None])
    left=lo(c[b]-spread).min(axis=0)
    right=hi(c[b]+spread).max(axis=0)
    return [(left[j],right[j]) for j in range(3)]

def measure(jets,K):
    P,V,U,A,B,D=[jets[p] for p in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]
    N=I.cross(U,V);area=I.iroot(I.normsq(N))
    if np.min(area[0])<=0:raise ArithmeticError("Need finer area enclosures")
    support=I.div(I.dot(P,N),area)
    rho=I.iroot(I.add(I.square(P[0]),I.square(P[1])))
    pn=I.iroot(I.normsq(P))
    zabs=(np.minimum(abs(P[2][0]),abs(P[2][1])),np.maximum(abs(P[2][0]),abs(P[2][1])))
    mixed=I.iroot(I.add(I.square(I.add(rho,I.pt(hi(2.197)))),
                       I.square(I.add(zabs,I.pt(hi(.233))))))
    E,Fg,G=I.normsq(V),I.dot(V,U),I.normsq(U)
    ka=I.mult(I.pt(K),area)
    na,nb,nd=I.dot(N,A),I.dot(N,B),I.dot(N,D)
    ok=np.ones(len(P[0][0]),dtype=bool)
    minimum=np.full(3,np.inf)
    for sign in (-1.,1.):
        a=I.add(I.mult(ka,E),I.mult(I.pt(sign),na))
        b=I.add(I.mult(ka,Fg),I.mult(I.pt(sign),nb))
        d=I.add(I.mult(ka,G),I.mult(I.pt(sign),nd))
        det=I.sub(I.mult(a,d),I.square(b))
        minimum=np.minimum(minimum,[a[0].min(),d[0].min(),det[0].min()])
        ok&=(a[0]>0)&(d[0]>0)&(det[0]>0)
    ok&=(support[0]>.113)&(pn[1]<1.879)&(mixed[1]<3.759)&(P[2][0]>.348)
    rim=I.sub(I.mult(I.dot(D,V),G),I.mult(I.dot(D,U),Fg))
    return dict(unresolved=int((~ok).sum()),support=float(support[0].min()),
        norm=float(pn[1].max()),mixed=float(mixed[1].max()),z=float(P[2][0].min()),
        area=float(area[0].min()),radialHeight=float(V[2][0].min()),
        azimuth=float(I.sub(I.mult(P[0],U[1]),I.mult(P[1],U[0]))[0].min()),
        minimumDiagonalsAndDeterminant=minimum.tolist(),rimNumeratorUpper=float(rim[1].max()))

def run(o):
    field=F.sha(o.spectrum)
    if field!=EXPECTED:raise ValueError("Different actual 512-span field")
    if o.angles<8192 or o.angles&(o.angles-1):raise ValueError("Use a power-of-two full circle at least 8192")
    source=F.sha(Path(__file__))
    pins=dict(fieldSHA=field,frameSHA=F.sha(o.positions),sourceSHA=source,
              angularCells=o.angles,curvatureWall=o.curvature)
    receipt=o.out.with_suffix(".progress.json")
    done=[]
    if o.resume and receipt.exists():
        old=json.loads(receipt.read_text())
        if any(old.get(k)!=v for k,v in pins.items()):raise ValueError("Different prior certificate")
        done=old["rows"]
        if [r["span"] for r in done]!=list(range(len(done))):raise ValueError("Incomplete prior radial coverage")
    base,du=true_frame(o.positions,o.angles)
    dft=F.DirectedDFT(o.angles);phase=dft.phase(3073,1,o.angles)
    mesh=np.linspace(0.,1.23*.32,513)
    reader=rows(o.spectrum);left=next(reader)
    for j,right in enumerate(reader):
        if j<len(done):left=right;continue
        controls,h=F.controls(left,right,mesh[j],mesh[j+1]);left=right
        values=F.physical_spectra(controls,dft,phase)
        current=controls;sample=values;jets={}
        for a in range(3):
            for b in range(3-a):jets[a,b]=angular_box(sample,current,b,du)
            if a<2:
                current=derivative_controls(current,h)
                sample=derivative_samples(sample,h)
        for b in range(3):jets[0,b]=[I.add(x,y) for x,y in zip(jets[0,b],base[b])]
        jets[0,0][2]=I.add(jets[0,0][2],(lo(.35+.16+mesh[j]),hi(.35+.16+mesh[j+1])))
        jets[1,0][2]=I.add(jets[1,0][2],I.pt(1.))
        result=measure(jets,o.curvature);result["span"]=j;done.append(result)
        payload={**pins,"rows":done}
        receipt.write_text(json.dumps(payload))
        print(j,result["unresolved"],result["support"],result["norm"],flush=True)
    if len(done)!=512:raise ValueError("Incomplete actual sleeve")
    result={**pins,"checkedCells":512*o.angles,"unresolved":sum(r["unresolved"] for r in done),
        "minimumSupport":min(r["support"] for r in done),
        "maximumNorm":max(r["norm"] for r in done),"maximumMixed":max(r["mixed"] for r in done),
        "minimumHeight":min(r["z"] for r in done),"minimumArea":min(r["area"] for r in done),
        "lastSpanRimNumeratorUpper":done[-1]["rimNumeratorUpper"],
        "wholeCircle":True,"infiniteCauchySolutionClaim":False,
        "completeClosedReachClaim":False,"rows":done}
    with o.out.open("x") as f:json.dump(result,f,indent=2);f.write("\n")
    return result

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for name in ("spectrum","positions","out"):p.add_argument(name,type=Path)
    p.add_argument("--angles",type=int,default=8192)
    p.add_argument("--curvature",type=float,default=8.84)
    p.add_argument("--resume",action="store_true")
    o=p.parse_args();r=run(o)
    print(json.dumps({k:v for k,v in r.items() if k!="rows"}),flush=True)
