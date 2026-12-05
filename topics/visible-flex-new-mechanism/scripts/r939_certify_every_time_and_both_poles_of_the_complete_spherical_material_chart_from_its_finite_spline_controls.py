"""Certify the actual determinant over the complete time interval and unbounded two-pole chart."""
from fractions import Fraction as F
from math import comb
import numpy as np
from flint import arb,ctx

S=2**32


def rational(x):
    n,d=float(x).as_integer_ratio()
    return F(n,d)


def interval(a):
    left=int(float(a.lower())*S)-3;right=int(float(a.upper())*S)+3
    while not a>=arb(left)/S:left-=2
    while not a<=arb(right)/S:right+=2
    return left,right


def times(n):
    """Exact cubic Bernstein transforms of a uniform not-a-knot time spline, in knot units."""
    eye=np.asarray([[F(int(i==j)) for j in range(n)] for i in range(n)],dtype=object)
    A=eye*0;rhs=eye*0
    A[0,:3]=[1,-2,1];A[-1,-3:]=[1,-2,1]
    for j in range(1,n-1):
        A[j,j-1:j+2]=[1,4,1]
        rhs[j]=6*(eye[j-1]-2*eye[j]+eye[j+1])
    # Gaussian elimination uses rational pivots and a simultaneous right-hand side.
    for j in range(n):
        pivot=next(i for i in range(j,n) if A[i,j])
        if pivot!=j:
            A[[j,pivot]]=A[[pivot,j]];rhs[[j,pivot]]=rhs[[pivot,j]]
        val=F(A[j,j]);A[j]=A[j]/val;rhs[j]=rhs[j]/val
        for i in range(n):
            if i!=j:
                v=A[i,j];A[i]-=v*A[j];rhs[i]-=v*rhs[j]
    M=rhs;out=[]
    for j in range(n-1):
        d=eye[j+1]-eye[j]
        out.append(np.stack([eye[j],eye[j]+d/3-(2*M[j]+M[j+1])/18,
                    eye[j+1]-d/3-(M[j]+2*M[j+1])/18,eye[j+1]]))
    return np.stack(out)


def enc(a):
    vals=a.ravel()
    return int(min(vals)*S//1),-int((-max(vals))*S//1)


def mul(i,j):
    v=[i[0]*j[0],i[1]*j[0],i[0]*j[1],i[1]*j[1]]
    return min(v),max(v)


def certify(charts,basis,angle_boxes=40):
    values=np.stack([ch.coeff for ch in charts]);nt,lenbasis,_=values.shape
    exact=np.array([rational(v) for v in values.ravel()],dtype=object).reshape(nt,-1)
    simple=(times(nt).reshape(-1,nt)@exact).reshape(nt-1,4,lenbasis,2)
    count=len(basis.edges)+2;n=count-3;step=2*rational(basis.cut)/n
    knot=[0]*4+list(range(1,n))+[n]*4
    ctx.prec=100
    trig={}
    for j in range(angle_boxes):
        for k in range(basis.degree+1):
            x=arb.pi()*(2*j+1)*k/angle_boxes;d=arb.pi()*k/angle_boxes
            for kind,val in [(0,x.cos()),(1,x.sin())]:
                v=interval(val);w=interval(d)[1]
                trig[j,k,kind]=(max(-S,v[0]-w),min(S,v[1]+w))
    det_min=None;argmin=None;boxes=0;ofs=0;waves=[]
    for k in range(basis.degree+1):
        kstep=k*step;end=[F(1),1+kstep/3,1+kstep+kstep*kstep/3]
        left=1 if k else 0
        nf=count-5+left
        for kind in range(1 if not k else 2):
            data=simple[:,:,ofs:ofs+nf];ofs+=nf
            raw=np.zeros((nt-1,4,count,2),dtype=object)
            if k:raw[:,:,:3]=data[:,:,0,None,:]*np.array(end,dtype=object)[None,None,:,None]
            raw[:,:,3:-3]=data[:,:,left:-1]
            raw[:,:,-3:]=data[:,:,-1,None,:]*np.array(end[::-1],dtype=object)[None,None,:,None]
            dr=np.stack([3*(raw[:,:,j+1]-raw[:,:,j])/(step*(knot[j+4]-knot[j+1])) for j in range(count-1)],axis=2)
            waves.append((k,kind,raw,dr))
    if ofs!=lenbasis:raise ValueError(('coefficient ordering',ofs,lenbasis))
    # interval matrices hold derivatives with coordinates (x,u), targets (U,a).
    for it in range(nt-1):
        for jr in range(n+2):
            pieces=[]
            for k,kind,raw,dr in waves:
                if jr<n:
                    bb=[enc(raw[it,:,jr:jr+4,a]) for a in range(2)]
                    dd=[enc(dr[it,:,jr:jr+3,a]) for a in range(2)]
                else:
                    sign=-1 if jr==n else 1
                    end=0 if sign<0 else -1
                    value=raw[it,:,end]
                    fac=(-sign*k)
                    bb=[enc(value[:,a]) for a in range(2)]
                    dd=[enc(fac*value[:,a]) for a in range(2)]
                    if k:
                        bb=[(min(0,l),max(0,u)) for l,u in bb]
                        dd=[(min(0,l),max(0,u)) for l,u in dd]
                pieces.append((k,kind,bb,dd))
            for ja in range(angle_boxes):
                low=[[0,0],[0,0]];high=[[0,0],[0,0]]
                for k,kind,bb,dd in pieces:
                    c=trig[ja,k,kind];d=trig[ja,k,1-kind]
                    for a in range(2):
                        l,u=mul(c,dd[a]);low[a][0]+=l;high[a][0]+=u
                        l,u=mul(d,bb[a]);factor=k if kind else -k
                        x,y=sorted((factor*l,factor*u));low[a][1]+=x;high[a][1]+=y
                Z=S*S
                ac=(Z+low[0][0],Z+high[0][0]);bd=(Z+low[1][1],Z+high[1][1])
                det=mul(ac,bd)[0]-mul((low[0][1],high[0][1]),(low[1][0],high[1][0]))[1]
                if det_min is None or det<det_min:det_min=det;argmin=[it,jr,ja]
                boxes+=1
    return dict(determinant_lower_numerator=str(det_min),denominator=str(S**4),minimum_lower=float(F(det_min,S**4)),
                all_boxes=boxes,argmin=argmin,regular_everywhere=bool(det_min>0),time_pieces=nt-1,
                compact_radial_pieces=n,exact_harmonic_ends=2,angular_sectors=angle_boxes)
