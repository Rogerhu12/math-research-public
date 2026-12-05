"""Directed continuous 1-ppm spectral Gram certificate for the R1346 435b middle shoulder."""
import argparse,hashlib,importlib,json,math
from pathlib import Path
from fractions import Fraction as Q
from math import comb
from types import SimpleNamespace
import numpy as np
from c9e73f4a_native_cartesian import restored
from c9e73f4a_core_metric_bound import add,mul,poly,spline_piece
from c9e73f4a_mobile_embedding import Spline
rc=importlib.import_module('199e704e_normal_curvature_retune')
gram=importlib.import_module('199e704e_normal_cauchy_gram')
vector=importlib.import_module('199e704e_normal_vector')
def restrict(P,a,b):
    def split(P,t):
        left=[P[0]];right=[P[-1]]
        while len(P)>1:
            P=(1-t)*P[:-1]+t*P[1:];left.append(P[0]);right.append(P[-1])
        return np.stack(left),np.stack(right[::-1])
    if a:_,P=split(P,a)
    if b<1:P,_=split(P,(b-a)/(1-a))
    return P
def elevate(P,n):
    m=len(P)-1
    return np.stack([sum(P[j]*float(Q(comb(m,j)*comb(n-m,i-j),comb(n,i))) for j in range(max(0,i-n+m),min(i,m)+1)) for i in range(n+1)])
def bcoef(f,n):
    return np.array([float(sum(f[j]*Q(comb(i,j),comb(n,j)) for j in range(min(len(f),i+1)))) for i in range(n+1)])
def prod(P,W):
    a=len(P)-1;b=len(W)-1
    vals=[]
    for i in range(a+b+1):
        s=0
        for j in range(max(0,i-b),min(i,a)+1):
            s=s+np.sum(P[j]*W[i-j],axis=-1)*float(Q(comb(a,j)*comb(b,i-j),comb(a+b,i)))
        vals.append(s)
    return np.stack(vals)
def controls(a,b,h):
    P,V,S=a;U,W,Z=b
    p=np.stack((P,P+h*V/5,P+2*h*V/5+h*h*S/20,U-2*h*W/5+h*h*Z/20,U-h*W/5,U))
    d=np.stack((V,V+h*S/4,5*(U-P)/h-2*(V+W)+h*(Z-S)/4,W-h*Z/4,W))
    return p,d

def certified_angles(N,k):
    if N<1024 or N&(N-1):raise ValueError('dyadic grid')
    unit=2**88;quarter=N//4;cs={0:(unit,unit,0,0),quarter:(0,0,unit,unit)}
    gap=quarter
    while gap>1:
        for i in range(0,quarter,gap):
            a=cs[i];b=cs[i+gap];xl,xh,yl,yh=[a[j]+b[j] for j in range(4)]
            den0=math.isqrt(xl*xl+yl*yl);den1=1+math.isqrt(xh*xh+yh*yh)
            cs[i+gap//2]=(unit*xl//den1,-(-unit*xh//den0),unit*yl//den1,-(-unit*yh//den0))
        gap//=2
    c0=[];s0=[]
    for i in range(quarter+1):
        l,h,lo,hi=cs[i]
        if max(h-l,hi-lo)*10**17>unit:raise ArithmeticError('angular root enclosure width')
        c0.append((l+h)/(2*unit));s0.append((lo+hi)/(2*unit))
    a=np.asarray(c0[:-1]);b=np.asarray(s0[:-1]);c=np.r_[a,-b,-a,b];s=np.r_[b,a,-b,-a]
    ix=k[:,None]*np.arange(N)%N
    return c[ix],s[ix]
def strict_angle(X,table):
    # X is a real/imaginary pair of exact Fraction coefficient arrays.
    t=np.asarray(X,dtype=float);t[:,1:-1]*=2
    if t.ndim!=4 or t.shape[-1]!=2 or t.shape[1]>129:raise ArithmeticError('Fourier shape')
    if np.sum(np.abs(t),axis=(1,3)).max()>=31.:raise ArithmeticError('coefficient norm')
    co,si=table;P=np.matmul(t[...,0].swapaxes(1,2),co)-np.matmul(t[...,1].swapaxes(1,2),si)
    out=P.swapaxes(1,2)
    if np.abs(out).max()>3.999:raise ArithmeticError('pointwise derivative budget')
    return out
def test_psd(E,F,G,limit):
    if not all(np.isfinite(v).all() for v in (E,F,G)):raise ArithmeticError('nonfinite bound')
    delta=2.e-9
    off=np.nextafter(np.abs(F)+delta,np.inf);off2=np.nextafter(off*off,np.inf)
    lo=float(np.nextafter(float(limit),-np.inf))
    for sign in (1.,-1.):
        d=np.nextafter(np.nextafter(lo-sign*E,-np.inf)-delta,-np.inf)
        e=np.nextafter(np.nextafter(lo-sign*G,-np.inf)-delta,-np.inf)
        if np.any(d<=0) or np.any(e<=0) or np.any(np.nextafter(d*e,-np.inf)<=off2):return False
    return True

def solve(a):
    need=((a.world,'435b9cb5ab9b246be28459689fb70dca0bac6995bab3d29c387f5c0a7cceba03'),(a.metric,'806062c05054b26a5e8a9776a671ba8a6bbf031e22f48398291f79b513548376'))
    if any(hashlib.sha256(f.read_bytes()).hexdigest()!=s for f,s in need):raise ValueError('wrong world or radial design')
    if rc.KEY!='2559619f7fdd2bd189bdcbf9636d456e5dbb6360cb9a22f4dd96a31b15c37b9d':raise ValueError('R1339 parent')
    if not (a.angular>=2048 and 0<=a.first<a.end):raise ValueError('range')
    inp=Path('continuation-inputs');_,ch,c=restored(SimpleNamespace(**{key:inp/name for key,name in vector.FILES.items()}));ed,profile=gram.profile(ch,c)
    dm=np.load(a.metric);new=Spline(list(map(Q,dm['knots'])),np.array([Q(float(t)) for t in dm['c']],dtype=object))
    ed=sorted(set(ed+rc.EDGES+list(map(Q,dm['knots']))))
    data=np.load(a.world);v=list(map(Q,data['knots']));H=data['jet_coefficients']
    if H.shape!=(713,3,129,3) or str(data['target'])!='61eac05bf02afe9bf64999cec839fff548cf632ce9ee84c29c2f928cf94d6511' or not np.isfinite(H).all() or v!=sorted(set(v)):raise ValueError('physical representation')
    k=np.arange(H.shape[2]);amp=1/math.cos(2*max(k)*math.pi/a.angular);table=certified_angles(a.angular,k);limit=Q(1,10**6)*(1-20*Q(2*int(max(k)),a.angular)**2);success=True;fromfra=np.vectorize(lambda t:Q(float(t)),otypes=[object])
    worst=(0,None);nbox=0
    for i in range(a.first,min(len(v)-1,a.end)):
        l,r=v[i:i+2];hh=H[i:i+2];Hq=fromfra(np.stack((hh.real,hh.imag),axis=-1));P,V=controls(*Hq,r-l);U=P[...,::-1].copy();U[...,0]*=-1;U=U*k[None,:,None,None]
        cuts=[l,*[t for t in ed if l<t<r],r]
        for x,y in zip(cuts[:-1],cuts[1:]):
            subV=strict_angle(restrict(V,(x-l)/(r-l),(y-l)/(r-l)),table);subU=strict_angle(restrict(U,(x-l)/(r-l),(y-l)/(r-l)),table)
            A,R=profile(x,y);R=add(R,rc.correction(x,y))
            if x>=Q(dm['knots'][3]) and y<=Q(dm['knots'][-4]):R=add(R,spline_piece(new,x,y))
            amin=np.nextafter(min(bcoef(A,len(A)-1)),-np.inf);rmin=np.nextafter(min(bcoef(R,len(R)-1)),-np.inf);n=max(10,2*(len(A)-1),2*(len(R)-1));
            if min(amin,rmin)<.5 or n>16 or np.max(abs(bcoef(mul(A,A),n)))>32 or np.max(abs(bcoef(mul(R,R),n)))>32:raise ArithmeticError('radial arithmetic budget')
            E=(elevate(prod(subV,subV),n)-bcoef(mul(A,A),n)[:,None])/amin**2
            F=elevate(prod(subV,subU),n)/(amin*rmin)
            G=(elevate(prod(subU,subU),n)-bcoef(mul(R,R),n)[:,None])/rmin**2
            success=success and test_psd(E,F,G,limit);peak=amp*np.max(abs((E+G)/2)+np.hypot((E-G)/2,F));nbox+=1
            if peak>worst[0]:worst=peak,(i,float(x),float(y))
        if i%70==0:print(json.dumps(dict(done=i,envelope=worst,certified=success)),flush=True)
    if not nbox:raise ValueError('empty span')
    print(json.dumps(dict(status='directed_psd',envelope_diagnostic=worst,boxes=nbox,verified_whole_chunk=success,first=a.first,end=min(a.end,len(v)-1))),flush=True)
    if not success:raise ArithmeticError('positive-semidefinite comparison has not certified this chunk')
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('world',type=Path);p.add_argument('metric',type=Path);p.add_argument('--first',type=int,default=0);p.add_argument('--end',type=int,default=10**8);p.add_argument('--angular',type=int,default=8192);solve(p.parse_args())
