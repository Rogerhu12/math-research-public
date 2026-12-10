"""Directed certificate for three independent moderately cylindrical disk placements.

The arithmetic grid is 2^-112. Trial real matrices in the Procrustes dual
inequality can use floating point because positive definiteness and every
subsequent bound are independently checked by outward interval arithmetic.
"""
import json,math
import numpy as np
from fractions import Fraction
Q=1<<112
class I:
    __slots__=('l','h')
    def __init__(s,l,h):s.l,s.h=l,h
    def __neg__(s):return I(-s.h,-s.l)
    def __add__(s,v):
        v=R(v);return I(s.l+v.l,s.h+v.h)
    __radd__=__add__
    def __sub__(s,v):return s+(-R(v))
    def __rsub__(s,v):return R(v)+(-s)
    def __mul__(s,v):
        v=R(v);q=[t*r for t in (s.l,s.h) for r in (v.l,v.h)]
        return I(min(q)//Q,-((-max(q))//Q))
    __rmul__=__mul__
    def __truediv__(s,v):
        v=R(v)
        if v.l<=0:raise ArithmeticError('positive divisor')
        return s*I(Q*Q//v.h,-((-Q*Q)//v.l))
    def __rtruediv__(s,v):return R(v)/s
    def sqrt(s):
        assert s.l>=0
        return I(math.isqrt(Q*s.l),math.isqrt(Q*s.h)+1)
    def upperabs(s):return I(0,max(abs(s.h),abs(s.l)))
    def mid(s):return (s.l+s.h)/(2*Q)
def R(v):
    if isinstance(v,I):return v
    a=Fraction(v);top=a.numerator*Q;den=a.denominator
    return I(top//den,-((-top)//den))
def atan_series(n):
    x=R(1)/n;t=x;s=t
    for j in range(1,45):
        t=-t*x*x
        s+=t/(2*j+1)
    r=(t*x*x/91).upperabs().h
    return I(s.l-r,s.h+r)
PI=16*atan_series(5)-4*atan_series(239)
def trig(x,odd):
    t=x if odd else R(1);v=t
    for j in range(1,41):
        k=2*j+odd
        t=-t*x*x/(k*(k-1));v+=t
    k=82+odd;r=(t*x*x/(k*(k-1))).upperabs().h
    return I(v.l-r,v.h+r)
def adj(a):
    return [[a[(j+1)%3][(i+1)%3]*a[(j+2)%3][(i+2)%3]-a[(j+1)%3][(i+2)%3]*a[(j+2)%3][(i+1)%3] for j in range(3)] for i in range(3)]
def dot(a,b):return sum(t*u for t,u in zip(a,b))
def abs2(a):return dot(a,a)
def nuclear_upper(C):
    cm=np.array([[x.mid() for x in row] for row in C])
    eig,v=np.linalg.eigh(cm@cm.T)
    h=(v*np.sqrt(np.maximum(eig,0.)+1e-9))@v.T
    T=[[R(float(h[min(i,j),max(i,j)])) for j in range(3)] for i in range(3)]
    A=adj(T);det=dot(T[0],[A[j][0] for j in range(3)])
    assert min(T[0][0].l,A[2][2].l,det.l)>0
    ct=[[dot(row,other) for other in C] for row in C]
    return (sum(T[i][i] for i in range(3))+sum(ct[i][j]*A[j][i] for i in range(3) for j in range(3))/det)/2
def mark(o,tip):
    A,_,_,_,_,phi,H,dx,tilt,_=o
    c=trig(tilt,0);s=trig(tilt,1)
    b=trig(A,1)/A;d=(1-trig(A,0))/A
    P=[]
    for x,y,z in [(b,R(0),-d),(R(0),R(1),R(0)),(-b,R(0),-d),(R(0),R(-1),R(0))]:
        P.append([dx+c*x+s*z,y,H-s*x+c*z])
    Y=[[p[1],-p[0],p[2]] for p in P[1:]+P[:1]]+[tip]
    P.append(tip);best=0;bestw=0
    for iw in (800,850,900,925,940,950,960,970,980,990):
        W=[R(iw)/4000]*4+[1-R(iw)/1000]
        def ctr(Z):
            mean=[dot(W,col) for col in zip(*Z)]
            return [[a-b for a,b in zip(p,mean)] for p in Z]
        pp,yy=ctr(P),ctr(Y)
        C=[[sum(w*p[i]*y[j] for w,p,y in zip(W,pp,yy)) for j in range(3)] for i in range(3)]
        err=dot(W,[abs2(a)+abs2(b) for a,b in zip(pp,yy)])-2*nuclear_upper(C)
        if err.l>best:best=err.l;bestw=iw
    return I(best,best).sqrt().l,bestw
WORDS=[[1.835653433613479,1.162496106605977,0.39323298740200696,0.569981016907841,0.014511022984981536,5.652662014965033,1.9449722837656735,0.015939540751278403,-0.049585960507392876,1],[1.7667279935255649,1.09759372824803,0.3780926768481731,0.4770974626671523,0.0029796573035418984,4.543078946456467,1.9543157584965227,-0.10208258822560312,-0.04146658636629581,1],[1.7062246105074883,1.0401773675344885,0.3744789080508053,0.49145991157740354,0.017125417616218327,6.210223397348894,1.9676050547510386,0.10843151915818453,-0.09669265173375606,1]]
def run(raw):
    o=[R(x) for x in raw]
    A,rc,b,bl,delta,psi,H,dx,tilt,sign=o
    assert A.l>Q and A.h<2*Q and sign.l==Q
    # Coefficients are bounded from both sides for exact .05/.1 decimal
    # inputs and the stored binary64 representations of 0.05 and 0.10.
    alpha=I(R(Fraction(1,20)).l,R(float(.05)).h)
    eta=I(R(Fraction(1,10)).l,R(float(.10)).h)
    w=rc+b*(1+alpha*PI/2);zr=b*(1+alpha*PI/2)
    lowdepth=bl*(1+eta*PI/2)
    assert (w-lowdepth).l>0
    rhoLo=min((1/A).l,((1+alpha)*b).l,(rc+b).l,((1+eta)*bl-2*delta).l)
    tip=[delta*trig(psi,0),delta*trig(psi,1),-lowdepth]
    L,wt=mark(o,tip)
    cs=trig(tilt,0);st=trig(tilt,1)
    assert cs.l>0
    gap=H-(1-trig(A,0))/A-st.upperabs()/A-zr
    picked=[];best=-100*Q
    for k in range(325,412):
        D=R(k)/100;t=D/10
        if L<=(D/5).h or rhoLo<=t.h or gap.l<=(2*t).h:continue
        for j in range(100,200):
            zc=R(j)/200
            if (zc-zr).l<0 or (w-bl).l<0:continue
            px=cs*dx-st*(H-zc);pz=st*dx+cs*(H-zc)
            if (pz-1/A).l<0:continue
            upperBare=(1+2*px*px+pz*pz).sqrt()
            rhs=1+px*px+(pz-t)*(pz-t)+(1-A*t)*(1-A*t)*px*px
            upperBall=rhs.sqrt()+t
            side=(w*w+zc*zc).sqrt()
            low=bl+((w-bl)*(w-bl)+(zc+eta*bl*PI/2)*(zc+eta*bl*PI/2)).sqrt()+2*delta
            radius=max(x.h for x in (upperBare,upperBall,side,low))
            slack=(D/2).l-radius
            if slack>best:best=slack
            if slack>0:
                picked.append([k,j,slack,upperBare.h,upperBall.h,side.h,low.h]);break
    def fl(x):return x*10**8//Q
    def hi(x):return -((-x*10**8)//Q)
    out=dict(certifiedFiveMarkLower1e8=fl(L),wMilli=wt,verticalSeparationLower1e8=fl(gap.l),
             hardPrincipalRadiusLower1e8=fl(rhoLo),diameterCases=len(picked),bestScanSlack1e8=fl(best))
    if picked:
        item=picked[len(picked)//2]
        out.update(selectedDiameterHundredths=item[0],centerHeightOver200=item[1],
            enclosureSlackLower1e8=fl(item[2]),absoluteEnclosureUpper1e8=[hi(x) for x in item[3:]],
            passingDiameterHundredths=[picked[0][0],picked[-1][0]])
    return out
if __name__=='__main__':
    results=[run(w) for w in WORDS]
    print('CYLINDER_RIGOR '+json.dumps(results),flush=True)
    json.dump(results,open('three_certified_cylindrical_assemblies.json','w'))
