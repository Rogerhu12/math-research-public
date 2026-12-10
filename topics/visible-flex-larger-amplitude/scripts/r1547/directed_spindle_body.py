"""112-bit outward hard geometry, one independently specified nonumbilic spindle.
No fitted field is an input. Support widths include the upper inward tangent balls.
"""
import json,math
from fractions import Fraction as Fr
import numpy as np
from directed_cylindrical_hard_geometry import I,R,Q,PI,trig,nuclear_upper,abs2,dot
# Independent physical placement from the completed joint budget.
RAW=[0.84,0.4178943293233041,0.46654675858358885,2.25,0.005641713809299188,0.7633844628698925,4.112016593091782]
DELTA=0.037206188721582295;PSI=0.72;WEIGHTS=[0.8185585007260967,0.95]
def f(x,y=1):return R(Fr(x,y))
def box(a,b):return I(a.l,b.h)
def sq(a):
    q=a*a
    return I(0,q.h) if a.l<=0<=a.h else q
def absbound(a):
    return I(0,max(-a.l,a.h))
def atan(z):
    x=z/(1+(1+sq(z)).sqrt());term=x;s=x
    for k in range(1,39):
        term=-term*sq(x);s+=term/(2*k+1)
    rem=absbound(term*sq(x)/79);return 2*I(s.l-rem.h,s.h+rem.h)
def height_table():
    # T(y)=integral_y^(7/25) sqrt((1-b²t²)/(1-t²))dt. Integrand cells enclose complete segments.
    b=f(15,16);T={280:f(0)}
    def length(i):
        y=box(f(i,1000),f(i+1,1000))
        return ((1-b*b*sq(y))/(1-sq(y))).sqrt()/1000
    for i in range(280,802):T[i+1]=T[i]-length(i)
    for i in range(279,-355,-1):T[i]=T[i+1]+length(i)
    return T

def run(B=18,ny=4,np_=144):
    Rc,bs,bl,H,dx,theta,D=map(R,RAW);tau=D/10
    b=f(15,16);d=f(5,3);c0=f(24,25);z0=f(7,25);v0=(1-sq(b*z0)).sqrt()
    cs=trig(theta,0);sn=trig(theta,1);T=height_table()
    def TT(y):
        i=y.l*1000//Q;j=-((-y.h*1000)//Q)
        return box(T[j],T[i])
    def geo(y,ph,h):
        sc=(1-sq(y)).sqrt();v=(1-sq(b*y)).sqrt()
        c=trig(ph/b,0);s=trig(ph/b,1)
        # chart and orientation are the explicit R1512 spindle in a new mounting.
        x=d*b*(sc*c-c0);fy=d*b*sc*s;z=d*h
        ax=b*z0*x+v0*z;az=v0*x-b*z0*z
        nx=v*c;ny=v*s;nz=-b*y;u=b*z0*nx+v0*nz;w=v0*nx-b*z0*nz
        return [dx+cs*ax-sn*az,fy,H+sn*ax+cs*az],[cs*u-sn*w,ny,sn*u+cs*w]
    marks=[];rt=f(1,2).sqrt()
    csq=[f(1),rt,f(0),-rt,f(-1),-rt,f(0),rt]
    snq=[f(0),rt,f(1),rt,f(0),-rt,f(-1),-rt]
    for c,s in zip(csq,snq):
        X=f(4,5)*c0+f(3,5)*c*z0;Y=f(3,5)*s;y=f(4,5)*z0-f(3,5)*c*c0
        marks.append(geo(y,atan(Y/X),TT(y))[0])
    phi=R(PSI);delta=R(DELTA)
    w=Rc+bs*(1+f(1,20)*PI/2);zr=w-Rc
    tip=[delta*trig(phi,0),delta*trig(phi,1),-bl*(1+f(1,10)*PI/2)]
    ring=[[w*c,w*s,f(0)] for c,s in zip(csq,snq)]
    mark0=marks+ring+[tip];mark1=[[-p[0],-p[1],p[2]] for p in marks[4:]+marks[:4]]+ring+[tip]
    a,bt=map(R,WEIGHTS);W=[a/8]*8+[(1-a)*(1-bt)/8]*8+[(1-a)*bt]
    def center(A):
        mean=[dot(W,v) for v in zip(*A)]
        return [[a-b for a,b in zip(p,mean)] for p in A]
    p,q=center(mark0),center(mark1)
    C=[[sum(t*a[i]*b[j] for t,a,b in zip(W,p,q)) for j in range(3)] for i in range(3)]
    mark=(dot(W,[abs2(x)+abs2(y) for x,y in zip(p,q)])-2*nuclear_upper(C)).sqrt()
    # Material cos(ell)>=4/5, y=cos(s) in [-.352,.8], X_sphere>=.6,
    # abs(Y_sphere)<=.6 implies |phi|<=pi/4<.8. The endpoints are exact.
    cells=[];minZ=10*Q;curRadius=10*Q;skip=0
    angles=[box(f(4*j,5*np_),f(4*(j+1),5*np_)) for j in range(np_)]
    M=10**6
    lo=lambda x:x.l*M//Q
    hi=lambda x:-((-x.h*M)//Q)
    for i in range(-352,800,ny):
        j=min(800,i+ny);y=box(f(i,1000),f(j,1000));sc=(1-sq(y)).sqrt()
        curRadius=min(curRadius,(d*b*sc/(1-sq(b*y)).sqrt()).l)
        for ph in angles:
            if (c0*sc*trig(ph,0)+z0*y).h<f(4,5).l:skip+=1;continue
            pos,N=geo(y,ph,box(T[j],T[i]));minZ=min(minZ,pos[2].l)
            cen=[a-tau*n for a,n in zip(pos,N)]
            cells.append(([lo(x) for x in cen],[hi(x) for x in cen]))
            mir=[cen[0],-cen[1],cen[2]];cells.append(([lo(x) for x in mir],[hi(x) for x in mir]))
    assert len(cells)>0
    pts=np.array(cells,dtype=np.int64);ci,ca=pts[:,0,:],pts[:,1,:]
    directions=set()
    for axis in range(3):
        for a in range(-B,B+1):
            for c in range(-B,B+1):
                for sign in (-1,1):
                    v=[a,c];v.insert(axis,B*sign);directions.add(tuple(v))
    Dirs=np.array(sorted(directions),dtype=np.int64)
    assert int(np.abs(pts).max())*3*B<2**60
    vals={}
    for vs in np.array_split(Dirs,(len(Dirs)+95)//96):
        projected=(ca@np.maximum(vs.T,0)+ci@np.minimum(vs.T,0)).max(axis=0)
        for v,pc in zip(vs,projected):
            xy=f(int(v[0])**2+int(v[1])**2).sqrt()
            mag=f(sum(int(s)**2 for s in v)).sqrt();t=int(v[2])
            if t>=0:
                fixed=Rc*xy+bs*mag+bs*PI/40*(xy+t)
            else:
                fixed=(w-bl)*xy+bl*mag+bl*PI/20*(-t)+delta*xy
            upper=f(int(pc),M)+tau*mag
            vals[tuple(v)]=max(upper.h,fixed.h)
    worst=f(0)
    for v,n in vals.items():
        width=I(0,n+vals[tuple(-i for i in v)])/f(sum(int(s)**2 for s in v)).sqrt()
        if width.h>worst.h:worst=width
    widths=worst/(1-f(1,B*B))
    rho=min(curRadius,(bs*(1+f(1,20))).l,(bl*(1+f(1,10))-2*delta).l)
    gap=I(minZ,minZ)-zr
    # n on the rim has magnitude at least the smaller principal curvature; k1k2=1/d².
    kmin=I(curRadius,curRadius)/(d*d)
    test=[(mark-D/5).l,((I(rho,rho))-tau).l,(gap-2*tau).l,(D-widths).l,(w-bl*(1+PI/20)).l,kmin.l]
    lower=lambda x:x*10**8//Q
    return dict(B=B,ny=ny,nphi=np_,retained=len(cells)//2,skip=skip,dir=len(vals),Q=str(Q),
             conservativeFloor1e8=[lower(s) for s in test],rawIntegers=list(map(str,test)),passAll=min(test)>0,
             markFloor=lower(mark.l),widthCeil=-((-widths.h*10**8)//Q),gapFloor=lower(gap.l))
if __name__=='__main__':
    print('DIRECTED_SPINDLE '+json.dumps(run()),flush=True)
