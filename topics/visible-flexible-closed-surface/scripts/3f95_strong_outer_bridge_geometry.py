"""Directed curvature/support enclosures for the actual raised R327 bridge.

The smooth exponential-and-spline region t >= .095 is independent of the
compact physical collar residual. All numbers determining its immersion
are fixed binary coefficients. No symmetry of the unexpanded collar is used.
"""
import argparse
from fractions import Fraction as Q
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
iv.dps=45
ROOT=Path(__file__).resolve().parent
def module(stem):
    sp=importlib.util.spec_from_file_location(stem,ROOT/(stem+".py"))
    m=importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m
I=module("3f95_strong_finite_collar_geometry")
rp=module("3f95_strong_replay_raised")
lo,hi=I.lo,I.hi
def exact(a):
    z=np.asarray(a,dtype=float)
    return lo(z),hi(z)
def mulval(b,a):return I.mult(b,exact(a))
def horner(poly,x):
    box=(poly[0][-1],poly[1][-1])
    for j in range(len(poly[0])-2,-1,-1):
        box=I.add(I.mult(box,x),(poly[0][j],poly[1][j]))
    return box
def trans(p,origin,scale):
    """Exact ordinary coefficients of p(origin + scale*z)."""
    n=len(p)-1
    return [sum(p[j]*math.comb(j,i)*origin**(j-i)*scale**i for j in range(i,n+1)) for i in range(n+1)]
H=np.array([[1,0,0,-10,15,-6],[0,1,0,-6,8,-3],[0,0,.5,-1.5,1.5,-.5],
            [0,0,0,10,-15,6],[0,0,0,-4,7,-3],[0,0,0,.5,-1,.5]])
H=np.vectorize(Q,otypes=[object])(H)
def bspline_controls(m,span):
    tau=[Q(y) for y in np.linspace(0,1,m+1)]
    knots=[Q(0)]*5+tau+[Q(1)]*5
    T=tau[span];W=tau[span+1]-T
    basis={span+5:[Q(1)]}
    for degree in range(1,6):
        out={}
        for j in range(span+5-degree,span+6):
            p=[Q(0)]*(degree+1)
            for i,left in ((j,True),(j+1,False)):
                if i not in basis:continue
                if left:
                    den=knots[j+degree]-knots[j];v,w=(T-knots[j])/den,W/den
                else:
                    den=knots[j+degree+1]-knots[j+1];v,w=(knots[j+degree+1]-T)/den,-W/den
                for k,h in enumerate(basis[i]):
                    p[k]+=h*v;p[k+1]+=h*w
            out[j]=p
        basis=out
    return {k-3:y for k,y in basis.items() if 0<=k-3<m-1},T,W
def bands(n,k):
    # cos/sin of k_j u at angular midpoints. Every angle is an exact rational
    # multiple of pi. iv bounds supply the middle-table roundoff tolerance.
    phase=np.zeros((2,n,len(k)))
    for i in range(n):
        u=(2*i+1)*iv.pi/(6*n)
        step=iv.cos(3*u),iv.sin(3*u)
        for m in range(81):
            if m%10==0:z=iv.cos(3*m*u),iv.sin(3*m*u)
            for p,elem in enumerate(z):
                q=I.iv_pair(elem)
                if q[1]-q[0]>1e-14:raise ArithmeticError("Trigonometric interval too wide")
                phase[p,i,k==3*m]=(q[0]+q[1])/2
            z=z[0]*step[0]-z[1]*step[1],z[0]*step[1]+z[1]*step[0]
    return phase
def angular(desc,n):
    comp,k=np.array(desc).T;phase=bands(n,k)
    def scalar(p):
        q=(p-(comp==1).astype(int))%4
        return ((q==0)*phase[0]-(q==1)*phase[1]-(q==2)*phase[0]+(q==3)*phase[1])*k**p
    result={}
    for b in range(3):
        for d in range(2):
            basis=np.zeros((n,3,len(k)))
            for p in range(b+1):
                for i in (0,1):
                    a=(i+b-p)%4
                    basis[:,a%2,comp==i]+=((-1.)**(a//2)*math.comb(b,p)*scalar(p+d))[:,comp==i]
            basis[:,2,comp==2]=scalar(b+d)[:,comp==2]
            result[b,d]=basis
    return result
def build(ends,state,local):
    L,n,m,C=state
    desc,dc=ends.incoming_modes(80)
    k=np.array(desc)[:,1].copy();nm=len(k)
    dmap={d:i for i,d in enumerate(desc)}
    P=np.full((6,nm),Q(0),dtype=object);R=P.copy()
    rates=np.array([Q(.68)*Q(L)*int(j) for j in k],dtype=object)
    weights=np.array([[Q(y) for y in row] for row in dc])
    scale=Q(L)
    for j,lam in enumerate(rates):
        c0,c1,c2=weights[:,j]
        initials=(c0,scale*c1+lam*c0,scale**2*c2+2*lam*scale*c1+lam**2*c0)
        P[:,j]=sum((H[i]*v for i,v in enumerate(initials)),start=np.zeros(6,dtype=object))
    for j,key in enumerate(ends.rm):
        R[:,dmap[key]]=sum((H[3+i]*Q(val)*(-scale)**i for i,val in enumerate(ends.rc[:,j])),start=np.zeros(6,dtype=object))
    def spline(n,m,controls):
        keys=[(i,3*j) for j in range(m+1) for i in range(3) if i!=1 or j]
        ids=[dmap[d] for d in keys]
        slots=[]
        for span in range(n):
            B,T,W=bspline_controls(n,span)
            cf=np.full((6,nm),Q(0),dtype=object)
            for c,pos in enumerate(ids):
                cf[:,pos]=[sum(B[j][p]*Q(controls[j,c]) for j in B) for p in range(6)]
            slots.append((T,W,cf))
        return slots
    raw=spline(n,m,C)
    groups=[(Q(0),Q(1),raw)]
    if local is not None:
        c,a,b,mm=local;groups.append((Q(a),Q(b)-Q(a),spline(len(c)+1,mm,c)))
    knots={Q(0),Q(1),Q(.095)}
    for shift,width,spans in groups:
        knots.update(shift+width*v[0] for v in spans);knots.add(shift+width)
    knots=sorted(knots)
    # On each intrinsic span the total is Q(v)+P(v) exp(-lambda*t).
    # Form every local polynomial and all derivatives using exact rationals.
    def derivative(M,W):
        out=np.full(M.shape,Q(0),dtype=object);out[:-1]=M[1:]*np.arange(1,6,dtype=object)[:,None]/W
        return out
    def shift_poly(M,T,W):
        return np.array(trans(list(M),T,W),dtype=object)
    def interval_coeff(M):
        f=np.array(M,dtype=float)
        return lo(f),hi(f)
    for T,Rt in zip(knots,knots[1:]):
        W=Rt-T
        q=shift_poly(R,T,W);p=shift_poly(P,T,W)
        mid=(T+Rt)/2
        for shift,width,spans in groups:
            if not shift<mid<shift+width:continue
            ss=(mid-shift)/width
            j=next(j for j,(v,h,_) in enumerate(spans) if v<=ss<=v+h)
            origin,unit,co=spans[j]
            q=q+shift_poly(co,((T-shift)/width-origin)/unit,W/(width*unit))
        jets=[]
        for r in range(4):
            jets.append((interval_coeff(q/scale**r),interval_coeff(p/scale**r)))
            q=derivative(q,W);p=derivative(p,W)-p*rates
        yield T,W,jets
def term(radial,b,A,k,du):
    left,right=radial
    center=(left+right)/2
    mag=np.maximum(abs(left),abs(right))
    widths=(right-left)/2+3e-15*(mag+1e-300)
    out=[]
    for i in range(3):
        vb=A[b,0][:,i,:];db=A[b,1][:,i,:]
        v=vb@center;d=db@center
        growth=(k+1.)**b
        # b-th Cartesian derivative is being represented in moving frame.
        # Two further moving-frame scalar derivatives cost exactly k^2.
        norm=float(growth@mag)
        spread=float(growth@widths)+du*(abs(d)+du/2*(growth*k*k@mag))
        spread+=3e-12*(1+norm+du*(growth*k@mag))
        out.append((lo(v-spread),hi(v+spread)))
    return out
def verify(o):
    br,mat,ends=rp.physical_ports(o.collar,o.port,o.height)
    tag=hashlib.sha256(f"{rp.digest(o.port)}/{o.height.hex()}/{rp.digest(ROOT/'3f95_strong_raised_bridge.py')}".encode()).hexdigest()
    if (rp.digest(o.collar)!="acd211cb7d54fd40a1237e1271481f502db052852b727b30f79ac382c28052fd" or
        rp.digest(o.port)!="648b98fba148a52242d23a42d2fd5179c25f5287e8e35c45e3f282e130bfea65" or
        rp.digest(o.seed)!="34ed75bd1bc650377de8a2d646637a17e6217adc627c74fd03cf5ae4b8cfc859"):
        raise ValueError("The registered R336 source fields differ")
    if o.inlet_only and not o.frenet:raise ValueError("The true inlet requires the R327 material interval rows")
    state=rp.read_state(o.seed,rp.digest(o.collar),tag)
    local=None
    if o.local:
        with np.load(o.local) as z:
            if str(z["seedSHA"])!=rp.digest(o.seed):raise ValueError("Different physical base")
            local=(z["C"].copy(),*z["region"].copy(),int(z["modes"]))
    desc,dc=ends.incoming_modes(80);k=np.asarray(desc)[:,1].copy()
    lam=[Q(.68)*Q(state[0])*int(j) for j in k]
    rates=exact(np.array(lam,dtype=float));N=o.angles
    A=angular(desc,N)
    du=I.iv_pair(iv.pi/(6*N))[1]
    inlet=None;leakage={}
    if o.frenet:
        inm=module("3f95_strong_inlet_bridge_geometry")
        mat=json.loads(o.frenet.read_text())
        if mat["R327SourceSHA"]!="25f177678620c57338c52b84568b8ac2f08e8e35d904827b84bec311f52d0cfd":raise ValueError("Wrong R327 source")
        with np.load(o.collar) as z:correction=z["deltaSpectrum"][-1].copy()
        inlet,leakage=inm.residual(I,mat,correction,desc,dc,A,N,du,o.collar_modes)
    worst=dict(support=math.inf,norm=0.,mixed=0.,height=math.inf,area=math.inf,d1=math.inf,d2=math.inf,det=math.inf)
    missing=0;cells=0;first=1.;last=0.;badloc=[]
    for T,W,coef in build(ends,state,local):
        if T<Q(.095) and inlet is None:continue
        if T>=Q(.095) and o.inlet_only:continue
        sub=max(1,math.ceil(float(W)*o.radial))
        for ii in range(sub):
            z0=Q(ii,sub);z1=Q(ii+1,sub);zm=(z0+z1)/2
            t0=T+W*z0;t1=T+W*z1;tm=(t0+t1)/2
            # The exponential table uses directed interval arithmetic with an
            # independently evaluated exact midpoint, then monotonicity and the
            # mean-value bound on e^{-lambda*t} for the full radial box.
            # t midpoint converted from exact rational; pad by two ulps before exponentiation.
            one=I.iv_pair(iv.exp(-iv.mpf([lo(float(tm)),hi(float(tm))])*iv.mpf(float(.68))*iv.mpf(float(state[0]))*3))
            et=[I.pt(1.)]
            for h in range(80):et.append(I.mult(et[-1],one))
            ids=k//3
            exp_center=np.array([v[0] for v in et])[ids],np.array([v[1] for v in et])[ids]
            rad=hi(float((t1-t0)/2))
            edge=I.iv_pair(iv.exp(iv.mpf(hi(rad))*iv.mpf(float(.68))*iv.mpf(float(state[0]))*240))[1]
            exp_range=(np.maximum(0.,lo(exp_center[0]*(1-rad*rates[1]*edge))),hi(exp_center[1]*(1+rad*rates[1]*edge)))
            z=lo(float(z0)),hi(float(z1));mid=exact(float(zm))
            def val(r,v,ex):
                a,b=coef[r];return I.add(horner(a,v),I.mult(horner(b,v),ex))
            jets={}
            for r in range(3):
                core=val(r,mid,exp_center)
                der=val(r+1,z,exp_range)
                # der is the physical-s derivative; radial cell is in normalized t.
                er=hi(np.maximum(abs(der[0]),abs(der[1]))*rad*hi(state[0]))
                ran=lo(core[0]-er),hi(core[1]+er)
                for b in range(3-r):
                    jets[r,b]=term(ran,b,A,k,du)
                    # R330 exact right endpoint repair, incl raised mean-height rounding.
                    jets[r,b]=[(lo(x-2e-12),hi(y+2e-12)) for x,y in jets[r,b]]
            if T<Q(.095):inm.add_inlet(I,jets,inlet,H,state[0],t0,t1)
            P,V,U,A2,B,D=[jets[q] for q in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]
            norm=I.cross(U,V);area=I.iroot(I.normsq(norm))
            support=I.div(I.dot(P,norm),area);pn=I.iroot(I.normsq(P));rho=I.iroot(I.add(I.square(P[0]),I.square(P[1])))
            mix=I.iroot(I.add(I.square(I.add(rho,I.pt(hi(2.197)))),I.square(I.add(P[2],I.pt(hi(.233))))))
            E,F,G=I.normsq(V),I.dot(U,V),I.normsq(U);IK=I.mult(I.pt(float(o.kappa)),area)
            aa,bb,cc=[I.dot(norm,y) for y in (A2,B,D)]
            diag1=[];diag2=[];det=[]
            for sg in (-1.,1.):
                h,j,h2=[I.add(I.mult(w,IK),I.mult(I.pt(sg),q)) for w,q in zip((E,F,G),(aa,bb,cc))]
                diag1.append(h[0]);diag2.append(h2[0]);det.append(I.sub(I.mult(h,h2),I.square(j))[0])
            d1,d2,dd=[np.minimum(*x) for x in (diag1,diag2,det)]
            ok=(d1>0)&(d2>0)&(dd>0)&(support[0]>.115)&(pn[1]<1.915)&(mix[1]<3.830)&(P[2][0]>.348)
            if np.any(~ok) and len(badloc)<8:badloc.append([float(tm),np.flatnonzero(~ok)[::max(1,int((~ok).sum())//5)].tolist()])
            missing+=int((~ok).sum());cells+=N
            first=min(first,float(t0));last=max(last,float(t1))
            for key,q in (("support",support[0]),("height",P[2][0]),("area",area[0]),("d1",d1),("d2",d2),("det",dd)):
                worst[key]=min(worst[key],float(np.min(q)))
            worst["norm"]=max(worst["norm"],float(np.max(pn[1])));worst["mixed"]=max(worst["mixed"],float(np.max(mix[1])))
    incoming_hash=hashlib.sha256(np.ascontiguousarray(dc).view(np.uint8)).hexdigest()
    if incoming_hash!="d8930728430b9e3bef602662c28fb5cec1fef3e61edae5fccffde1f453971e19":
        raise ValueError("Different binary coefficients in the exponential incoming lift")
    return dict(scope="full physical bridge" if inlet is not None and not o.inlet_only else ("actual physical inlet" if o.inlet_only else "smooth t>=.095 full physical bridge region"),symmetryLeakage={str(k):v for k,v in leakage.items()},cells=cells,unresolved=missing,
                badloc=badloc,first=first,last=last,kappa=o.kappa,anglesPerHalfSector=N,radialDensity=o.radial,
                bounds=worst,seedSHA=rp.digest(o.seed),localSHA=rp.digest(o.local) if o.local else None,portSHA=rp.digest(o.port),
                collarSHA=rp.digest(o.collar),incomingBinarySHA=incoming_hash)
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for key in ("collar","port","seed","out"):p.add_argument(key,type=Path)
    p.add_argument("--frenet",type=Path);p.add_argument("--inlet-only",action="store_true");p.add_argument("--collar-modes",type=int,default=340)
    p.add_argument("--local",type=Path);p.add_argument("--height",type=float,default=1.55)
    p.add_argument("--radial",type=int,default=600);p.add_argument("--angles",type=int,default=216);p.add_argument("--kappa",type=float,default=8.68)
    o=p.parse_args();r=verify(o)
    with o.out.open("x") as f:json.dump(r,f,indent=2);f.write("\n")
    print(json.dumps(r),flush=True)
