"""One directed DFT per native radial span, shared by its Gram and shape certificates."""
from pathlib import Path
import importlib.util
import json
import math

import numpy as np
from mpmath import iv

ROOT=Path(__file__).resolve().parent


def module(stem):
    f=ROOT/(stem+".py")
    sp=importlib.util.spec_from_file_location(stem,f);m=importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


P=module("3f95_strong_r346_fields")
B=module("3f95_strong_r346_bridge_certificate")
F=module("3f95_finite_collar_gram")
G=module("3f95_long_negative_geometry")
I=G.I
iv.dps=45
TANGENT_GENERATOR="866e16a61f2f5cc34585accf1037f9e8deed7413935bba9010eeb2987caa03df"


def coast_target(left,right):
    x0=iv.mpf(P.JOIN);f0=1+10*x0**4;p0=40*x0**3
    mu2=120*x0*x0/f0;mu=iv.sqrt(mu2)
    def jets(v):
        z=iv.exp(mu*v);ch=(z+1/z)/2;sh=(z-1/z)/2
        return f0*ch+p0*sh/mu,mu*f0*sh+p0*ch
    a,b=iv.mpf(float(left)),iv.mpf(float(right))
    h=b-a
    f,p=jets(a)
    terms=[h**j*mu2**(j//2)*(p if j%2 else f)/math.factorial(j) for j in range(7)]
    # All derivatives are positive over this coast. Lagrange's seventh-order
    # remainder of f is bounded at the right end, uniformly over the span.
    radius=float(I.hi(float((h**7*mu2**3*jets(b)[1]/math.factorial(7)).b)))
    pad=iv.mpf([-radius,radius])
    coeff=[]
    for i in range(7):
        q=sum(terms[j]*math.comb(i,j)/math.comb(6,j) for j in range(i+1))+pad
        coeff.append(F.ivbox(q))
    c=np.asarray(coeff)
    z=F.center((c[:,0,None,None],c[:,1,None,None]))
    one=(np.ones((1,1,1)),np.zeros((1,1,1)))
    return F.linear((1,one),(-1,F.product(z,z)))


def gram(C,h,D,frame,data,delta,target):
    ab,bb=F.full_angular_bounds(C,h)
    rem=F.remainders(ab,bb,data)
    screen=np.zeros(3)
    for j in range(0,D[0].shape[-1],1024):
        ix=slice(j,j+1024)
        A=F.radial_derivative(tuple(z[:3,...,ix] for z in D),h)
        V=tuple(z[1:4,...,ix] for z in D)
        TT=tuple(z[...,ix] for z in frame)
        allj=[F.metric_jet(A,V,TT,b) for b in range(3)]
        allj[0][2]=F.linear((1,allj[0][2]),(1,target))
        for d in range(3):
            u=[]
            for b in range(3):
                c,r=allj[b][d]
                u.append(I.hi(np.max(abs(c)+r,axis=(0,1))))
            whole=I.hi((u[0]+delta*u[1]+delta**2*u[2]/2+delta**3*rem[d]/6)*(1+1e-12))
            screen[d]=max(screen[d],float(whole.max()))
    return float(I.hi(max(screen[0]+screen[1],screen[1]+screen[2])))


def geometry(C,h,D,base,du,offset,left,right):
    current=C;samples=D;jets={}
    for a in range(3):
        for b in range(3-a):
            jets[a,b]=G.angular_box(samples,current,b,du)
        if a<2:
            current=G.derivative_controls(current,h)
            samples=G.derivative_samples(samples,h)
    for b in range(3):
        jets[0,b]=[I.add(z,w) for z,w in zip(jets[0,b],base[b])]
    zz=I.add(I.add((I.lo(.35),I.hi(.35)),I.pt(offset)),(left,right))
    jets[0,0][2]=I.add(jets[0,0][2],zz)
    jets[1,0][2]=I.add(jets[1,0][2],I.pt(1.))
    X,V,U,A,M,Q=[jets[key] for key in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]
    N=I.cross(U,V);area=I.iroot(I.normsq(N))
    if area[0].min()<=0:raise ArithmeticError("Need finer sleeve area enclosure")
    W=I.div(I.dot([X[0],X[1],B.scalar_axis(X[2])],N),area)
    rho=I.iroot(I.add(I.square(X[0]),I.square(X[1])))
    norm=I.iroot(I.normsq(X))
    mix=I.iroot(I.add(I.square(I.add(rho,I.pt(I.hi(2.197)))),I.square(I.add(X[2],I.pt(I.hi(.233))))))
    E,c,g=I.normsq(V),I.dot(V,U),I.normsq(U)
    good=(W[0]>.113)&(norm[1]<1.879)&(mix[1]<3.759)&(X[2][0]>.348)
    wall=I.mult(I.pt(8.84),area)
    for sign in (-1.,1.):
        a,b,d=[I.add(I.mult(v,wall),I.mult(I.pt(sign),I.dot(N,w))) for v,w in zip((E,c,g),(A,M,Q))]
        good&=(a[0]>0)&(d[0]>0)&(I.sub(I.mult(a,d),I.square(b))[0]>0)
    return dict(unresolved=int((~good).sum()),minW=float(W[0].min()),maxNorm=float(norm[1].max()),
                maxMixed=float(mix[1].max()),minHeight=float(X[2][0].min()),minArea=float(area[0].min()))


def prove(folder,tangent,position):
    data=json.loads(tangent.read_text());nodes=data["nodes"]
    if nodes!=16384 or data["sourceSHA256"]!="25f177678620c57338c52b84568b8ac2f08e8e35d904827b84bec311f52d0cfd":
        raise ValueError("Different true R327 material source or grid")
    if P.digest(tangent)!="eca688666732dddea662923e9d079ad81ba6462422130619ddf01804a1e103c8":
        # The installed Node may produce different, still conservative rows.
        # Verify the generating proof source, since its own interval operations
        # provide the numeric bounds; report the genuinely new table identity.
        if P.digest(ROOT/"3f95_r327_tangent_enclosure.cjs") != TANGENT_GENERATOR:
            raise ValueError("Different interval tangent proof source")
    if any(not math.isfinite(data[k]) or data[k]<0 for k in ("globalAbsCurvatureFirst","globalAbsCurvatureSecond")):
        raise ValueError("Invalid curvature derivative table")
    TT=F.material(data,nodes)
    base,du=G.true_frame(position,nodes)
    # The first R343 helper used 4.591 in the horizontal position Taylor
    # remainder. The public R327 bound is 4.591883. Add the full difference
    # even on helper revisions already employing 4.592.
    extra=I.hi(I.hi(I.hi(du*du)*I.hi(.001000001))/2)
    for c in (0,1):
        base[0][c]=I.add(base[0][c],(-extra,extra))
    dft=F.DirectedDFT(nodes)
    sums=[]
    for piece,offset in (("quartic",0.),("coast",P.JOIN)):
        file=folder/(piece+".npy")
        C=np.load(file,mmap_mode="r",allow_pickle=False)
        mesh=np.load(folder/(piece+"-mesh.npy"),allow_pickle=False)
        if len(mesh)!=len(C) or mesh[0]!=0 or np.any(np.diff(mesh)<=0):
            raise ValueError("Bad real native radial mesh")
        if piece=="quartic":
            if mesh[-1]!=P.JOIN or np.any(C[0]):raise ValueError("Real collar misses central C2 inlet")
            joint=C[-1].copy()
        elif not np.array_equal(C[0],joint) or mesh[-1]!=P.COAST:
            raise ValueError("Real collar pieces have different PVA")
        if C.shape[1]!=3 or C.shape[3]!=3 or C.dtype!=np.dtype("<c16"):
            raise ValueError("Unexpected real Fourier field")
        phase=dft.phase(C.shape[2],1,nodes)
        rows=[]
        for i,(a,b) in enumerate(zip(mesh[:-1],mesh[1:])):
            ctrl,h=F.controls(C[i],C[i+1],a,b)
            samples=F.physical_spectra(ctrl,dft,phase)
            target=F.target_residual(a,b) if piece=="quartic" else coast_target(a,b)
            r=geometry(ctrl,h,samples,base,du,offset,a,b)
            r["relativeGram"]=gram(ctrl,h,samples,TT,data,du,target)
            r["index"]=i;rows.append(r)
            if (i+1)%32==0:
                print(json.dumps({"stage":piece,"completed":i+1,"total":len(mesh)-1,
                                  "relative":max(a["relativeGram"] for a in rows),
                                  "unresolved":sum(a["unresolved"] for a in rows)}),flush=True)
        result=dict(piece=piece,spans=len(rows),angles=nodes,wholeCircle=True,
                    fieldSHA=P.digest(file),meshSHA=P.digest(folder/(piece+"-mesh.npy")),
                    centerFrameSHA=P.digest(position),tangentSHA=P.digest(tangent),consumerSHA=P.digest(__file__),
                    geometryHelperSHA=P.digest(ROOT/"3f95_long_negative_geometry.py"),
                    gramHelperSHA=P.digest(ROOT/"3f95_finite_collar_gram.py"),positionXYExtra=float(extra),
                    minW=min(r["minW"] for r in rows),maxNorm=max(r["maxNorm"] for r in rows),
                    maxMixed=max(r["maxMixed"] for r in rows),minHeight=min(r["minHeight"] for r in rows),
                    relativeGram=max(r["relativeGram"] for r in rows),
                    unresolved=sum(r["unresolved"] for r in rows),cells=len(rows)*nodes)
        out=folder/(piece+"-directed.json")
        out.write_text(json.dumps({**result,"rows":rows},indent=2)+"\n")
        print(json.dumps({"observer":"sleeve-Gram-and-geometry","receiptSHA":P.digest(out),**result}),flush=True)
        sums.append(result)
    return sums
