"""Directed Bernstein/Fourier Gram bounds for the actual complete material donor.

Integrate no flow here. The binary physical PVA spectrum and the exact
implicitly normalized material curve define the finite field being checked.
The exact rigid shoulder replacement is treated in its own small difference
coordinates. This program checks every angular cell in each requested span.
"""
import argparse
from fractions import Fraction as Q
import importlib.util
import json
import math
import os
from pathlib import Path
import time

for k in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):os.environ[k]="1"
import numpy as np
from mpmath import iv
ROOT=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("arc_gram_R339",ROOT/"3f95_finite_collar_gram.py")
F=importlib.util.module_from_spec(spec)
spec.loader.exec_module(F)
iv.dps=43
I=iv.mpf


def limit(x):
    return I([max(0.,F.ivbox(x)[0]),min(1.,F.ivbox(x)[1])]) if F.ivbox(x)[0]<1 and F.ivbox(x)[1]>0 else (I(1) if F.ivbox(x)[0]>=1 else I(0))


def monotone(fn,x):
    # The primitive and the smoothstep are increasing on this closed interval.
    lo,hi=F.ivbox(x)
    lo,hi=max(0.,lo),min(1.,hi)
    b0,b1=F.ivbox(fn(I(lo))),F.ivbox(fn(I(hi)))
    return I([b0[0],b1[1]])


def material(N):
    U=iv.pi/3;k=I(".63");u0=I(".89");w=I([".05523651",".05523652"])
    a=(1-k)*U/(U-u0-w/2)
    if F.ivbox(a)[1]>=3.01:raise ArithmeticError("Material amplitude envelope")
    table=np.empty((3,1,3,N,2))
    normal=np.empty((4,1,3,N,2))
    signed=np.empty(N)
    cache={}
    for j in range(N):
        sector=(3*(2*j+1)+N)//(2*N)
        diff=3*(2*j+1)-2*sector*N
        index=abs(diff)
        if index not in cache:
            u=iv.pi*index/(3*N)
            tt=limit((u-u0)/w)
            S=monotone(lambda x:x**5*(126+x*(-420+x*(540+x*(-315+70*x)))),tt)
            if F.ivbox(u-u0)[1]<=0:P=I(0)
            elif F.ivbox(u-u0-w)[0]>=0:P=u-u0-w/2
            else:
                P=w*monotone(lambda x:x**6*(21+x*(-60+x*(I("67.5")+x*(-35+7*x)))),tt)
                if F.ivbox(u-u0-w)[1]>0:
                    # Formula for the constant extension beyond t=1.
                    q0=F.ivbox(P);q1=F.ivbox(u-u0-w/2);P=I([min(q0[0],q1[0]),max(q0[1],q1[1])])
            kap=k+a*S
            prime=630*a*tt**4*(1-tt)**4/w
            cache[index]=(k*u+a*P,kap,prime)
        v,kap,prime=cache[index];sgn=1 if diff>=0 else -1
        theta=2*sector*U+sgn*v
        xx,yy=iv.cos(theta),iv.sin(theta);kp=sgn*prime
        tang=[(-yy,xx,0),(-kap*xx,-kap*yy,0),(-kp*xx+kap**2*yy,-kp*yy-kap**2*xx,0)]
        for b,row in enumerate(tang):
            for d,val in enumerate(row):table[b,0,d,j]=F.ivbox(I(val))
        # On support of the angular gate the original normal angle is k*signed arc.
        b0=2*sector*U+k*(iv.pi*diff/(3*N))
        for d in range(4):
            theta=b0+d*iv.pi/2
            for q,val in enumerate((k**d*iv.cos(theta),k**d*iv.sin(theta),0)):
                normal[d,0,q,j]=F.ivbox(I(val))
        signed[j]=float(diff)*math.pi/(3*N)
    return F.center((table[...,0],table[...,1])),F.center((normal[...,0],normal[...,1])),signed


def ccontrols(left,right,lo,hi):
    h=F.sub(F.pt(hi),F.pt(lo));h2=F.mul(h,h)
    A,B=F.pt(left[0]),F.pt(right[0])
    V,W=[F.div(F.mul(h,F.pt(z)),F.pt(5)) for z in (left[1],right[1])]
    G,H=[F.div(F.mul(h2,F.pt(z)),F.pt(20)) for z in (left[2],right[2])]
    q=F.stk([A,F.add(A,V),F.add(F.add(A,F.mul(F.pt(2),V)),G),
             F.add(F.sub(B,F.mul(F.pt(2),W)),H),F.sub(B,W),B])
    # Exact cos/sin/cos cylindrical to positive Cartesian Fourier conversion.
    # The final allocated real Fourier mode is zero so R339's endpoint weight
    # convention can be used with exactly the same physical field.
    M=left.shape[-1]-1
    L=np.zeros((6,3*M+3,3,2));R=L.copy()
    def t(axis,idx):return q[0][:,axis,idx],q[1][:,axis,idx]
    def put(m,ax,ri,v):L[:,m,ax,ri]=v[0];R[:,m,ax,ri]=v[1]
    k=np.arange(1,M+1)
    pl=F.mul(F.pt(.25),F.add(t(0,k),t(1,k)))
    mi=F.mul(F.pt(.25),F.sub(t(0,k),t(1,k)))
    put(3*k+1,0,0,pl);put(3*k+1,1,1,F.neg(pl))
    put(3*k-1,0,0,mi);put(3*k-1,1,1,mi)
    p0=F.mul(F.pt(.5),t(0,0))
    put(1,0,0,p0);put(1,1,1,F.neg(p0));put(0,2,0,t(2,0))
    put(3*k,2,0,F.mul(F.pt(.5),t(2,k)))
    return (L,R),h


def convolution(a,b):
    out=[Q(0)]*(len(a)+len(b)-1)
    for i,v in enumerate(a):
        for j,w in enumerate(b):out[i+j]+=v*w
    return out


def derivative(p):
    return [v*i for i,v in enumerate(p)][1:] or [Q(0)]


def shifted_bernstein(poly,x0,x1,origin,err=0.):
    deg=len(poly)-1
    z=Q(float(x0))-origin
    dx=Q(float(x1))-Q(float(x0))
    power=[sum(poly[j]*math.comb(j,i)*z**(j-i) for j in range(i,deg+1))*dx**i for i in range(deg+1)]
    data=[]
    for i in range(deg+1):
        val=sum(power[j]*Q(math.comb(i,j),math.comb(deg,j)) for j in range(i+1))
        v=float(val)
        data.append((F.lo(F.lo(v)-err),F.hi(F.hi(v)+err)))
    z=np.array(data)
    return F.center((z[:,0,None,None],z[:,1,None,None]))


def local_polys(left,right):
    c,d,e,k=Q(2,5),Q(9,500),Q(1,10000),Q(63,100)
    f0,p0,c0=1+e*c**4,4*e*c**3,12*e*c**2
    j=(Q(36,25)-c0)/d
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


def target(left,right):
    if (left+right)/2<.418:
        _,origin,p,_,_=local_polys(left,right)
        f=shifted_bernstein(p,left,right,origin,1e-14)
    else:
        s=I(".4");d=I(".018");e=I(".0001");mp=I("1.44")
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
def scalar_vector(poly,vec):
    a,ar=poly;b,br=vec
    c=a*b
    er=abs(a)*br+abs(b)*ar+ar*br+20*F.EPS*abs(c)
    return c,F.bump(er)


def vertical(poly,n):
    c,r=poly
    z=np.zeros((len(c),3,n));e=z.copy()
    z[:,2]=c[:,0,:];e[:,2]=r[:,0,:]
    return z,e


def max_vector(field):
    c,r=field
    # An l1 norm bounds each Euclidean vector, with a directed last step.
    return float(F.hi(np.sum(F.hi(np.max(abs(c)+r,axis=0)),axis=0).max()*(1+2e-14)))


def mask_metric(D,A,globalA,globalB,normal,signed,delta,left,right):
    if left>=.40600000000001:return 0.,[0.,0.,0.]
    if right>.409:raise ValueError("Refine the radial row adjacent to the gate")
    active=abs(signed)<.883+delta+1e-12
    if right<=.39999999999999:
        active&=(abs(signed)>.877-delta-1e-12)
    if not np.any(active):return 0.,[0.,0.,0.]
    _,origin,p,R,Z=local_polys(left,right)
    count=int(active.sum())
    nr=(normal[0][...,active],normal[1][...,active])
    levels={}
    for a,row in ((0,D),(1,A)):
        Rp=derivative(R) if a else R
        Zp=derivative(Z) if a else Z
        r=shifted_bernstein(Rp,left,right,origin,2e-14)
        z=shifted_bernstein(Zp,left,right,origin,2e-13)
        for b in range(4-a):
            uv=(row[0][b][...,active],row[1][b][...,active])
            pieces=[(1,uv),(-1,scalar_vector(r,F.component(nr,b)))]
            if not b:pieces.append((-1,vertical(z,count)))
            levels[a,b]=max_vector(F.linear(*pieces))
    def bound(a,b):
        if a:
            rem=globalA[b+3]+.02
        else:
            rem=globalB[b+2]+.002
        return F.hi((levels[a,b]+delta*levels[a,b+1]+delta**2*levels[a,b+2]/2+delta**3*rem/6)*(1+1e-12))
    pos=bound(0,0);du=bound(0,1);ds=bound(1,0)
    # f>=1. On the rigid portion where both cutoffs are exactly one the
    # original circle is used. Otherwise a derivative of either scalar
    # quintic cutoff is at most 1.875/.006=312.5.
    dc=ds+(312.50000000001 if right>.39999999999999 else 0)*pos
    ec=du+312.50000000001*pos
    inc=F.hi(np.hypot(dc,ec)*(1+2e-14))
    return float(F.hi((2*inc+inc*inc)*(1+2e-14))),[float(pos),float(ds),float(du)]


def prove(manifest,out,N,chosen=None):
    started=time.monotonic()
    obj=json.loads(manifest.read_text())
    payload=manifest.parent/obj["payload_file"]
    digest=F.sha(payload)
    if digest!=obj["payload_sha256"] or obj["version"]!="arc-material-R317-finite-donor-v1":
        raise ValueError("Physical source identity differs")
    n,a,c,m=obj["shape"]
    if (a,c)!=(3,3) or m>1025 or n!=len(obj["s"]) or obj["physical_start"]!=.89:
        raise ValueError("Incompatible actual finite field or gamma")
    if F.sha(ROOT/"3f95_finite_collar_gram.py")!="10c63669488de85efe940b47468bc045ff9018a3e577c2a910db536d10d031c2":
        raise ValueError("Expected the reviewed R339 directed operations")
    if N<8192 or N&(N-1) or 3*m>=N//2:raise ValueError("Need full-circle power-of-two oversampling")
    if out.exists():raise FileExistsError(out)
    mesh=np.asarray(obj["s"])
    dat=np.memmap(payload,mode="r",dtype="<f8",shape=(n,3,3,m))
    if not np.any(mesh==.4) or not np.any(mesh==.4+.018):
        raise ValueError("Finite radial knots must include both physical transition interfaces")
    if np.any(dat[0]) or mesh[0]!=0 or mesh[-1]!=.781 or np.any(np.diff(mesh)<=0):
        raise ValueError("Wrong initial material or radial knot ordering")
    ids=list(range(n-1)) if chosen is None else sorted(set(chosen))
    if ids and (ids[0]<0 or ids[-1]>=n-1):raise ValueError("Requested outside physical mesh")
    T,normal,signed=material(N)
    dft=F.DirectedDFT(N)
    phase=dft.phase(3*(m-1)+3,1,N)
    delta=F.ivbox(iv.pi/N)[1]
    # S9'=630 t^4(1-t)^4 and S9''=2520 t^3(1-t)^3(1-2t).
    # 3.01*630/(256*.0552)<135, 3.01*2520/(64*.0552^2)<40000.
    derivative_data=dict(fullSectorCurvature=[.63,3.65],globalAbsCurvatureFirst=135.,
                         globalAbsCurvatureSecond=40000.)
    rows=[]
    for i in ids:
        left,right=mesh[i:i+2]
        bx,h=ccontrols(dat[i],dat[i+1],left,right)
        D=F.physical_spectra(bx,dft,phase)
        A=F.radial_derivative((D[0][:4],D[1][:4]),h)
        B=(D[0][1:5],D[1][1:5])
        J=[F.metric_jet(A,B,T,b) for b in range(3)]
        J[0][2]=F.linear((1,J[0][2]),(1,target(left,right)))
        ga,gb=F.full_angular_bounds(bx,h)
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
        rows.append(rec)
        if len(rows)%32==0:print(json.dumps(dict(done=len(rows),worst=max(r["relative"] for r in rows))),flush=True)
    report=dict(schema="material-arc-directed-five-jet-Bernstein-v1",source_sha=F.sha(Path(__file__)),
        manifest_sha=F.sha(manifest),payload_sha=digest,tangent_width=[".05523651",".05523652"],
        sample_grid=N,wholeDomain=len(ids)==n-1,radialSpans=n-1,checked=len(rows),
        maximum=max((r["relative"] for r in rows),default=0),rows=rows,seconds=time.monotonic()-started)
    out.write_text(json.dumps(report)+"\n")
    print(json.dumps({k:v for k,v in report.items() if k!="rows"}),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("manifest",type=Path)
    p.add_argument("out",type=Path)
    p.add_argument("--angles",type=int,default=32768)
    p.add_argument("--spans",help="Comma-separated honest pilot subset")
    o=p.parse_args()
    prove(o.manifest,o.out,o.angles,None if not o.spans else [int(i) for i in o.spans.split(",")])
