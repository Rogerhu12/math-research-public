"""112-bit outward hard geometry, one independently specified nonumbilic spindle.
No fitted field is an input. Support widths include the upper inward tangent balls.
"""
import json,math
from fractions import Fraction as Fr
import numpy as np
from directed_cylindrical_hard_geometry import I,R,Q,PI,trig,nuclear_upper,abs2,dot
# Independent physical placement from the completed joint budget.
WORDS=[(1.00,3.78),(1.20,3.89),(1.35,4.02),(1.48,4.14)]
BS=7/16; BL=7/16; HH=2.16; DX=0.; ANG=0.
DELTA=1/64;PSI=.625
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
def height_table(b,z0,lo,hi):
    # The integral is anchored at the exact represented angle, not at a
    # decimal height station. Only complete scalar cells are accumulated.
    m=z0.l*1000//Q
    def fn(y):
        return ((1-b*b*sq(y))/(1-sq(y))).sqrt()
    def length(i):
        return fn(box(f(i,1000),f(i+1,1000)))/1000
    ref=f(m,1000)
    T={m:(z0-ref)*fn(box(ref,z0))}
    for i in range(m,hi+4):T[i+1]=T[i]-length(i)
    for i in range(m-1,lo-5,-1):T[i]=T[i+1]+length(i)
    return T

def run(word,grid=14,ny=4,np_=112):
    Rc,bs,bl,H,dx,theta,D=map(R,[word[0],BS,BL,HH,DX,ANG,word[1]]);tau=D/10
    ce=f(4,5);se=f(3,5);d=1/se;b=f(5,16)
    c0=f(1);z0=f(0);v0=f(1)
    yl=ce*z0-se*c0;yh=ce*z0+se*c0
    ilo=yl.l*1000//Q;ihi=-((-yh.h*1000)//Q)
    assert ilo>-1000 and ihi<1000 and (ce*c0-se*absbound(z0)).l>0
    cs=trig(theta,0);sn=trig(theta,1);T=height_table(b,z0,ilo,ihi);Bdir=grid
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
    # At sc=pi/2 the two axes are exact and the four rim labels interchange
    # material axes under the compensated quarter turn. The bottom label is
    # the axis point on the actual translated flat receiver disk.
    x0=geo(-se,f(0),TT(-se))[0]
    e=2*atan(se/(1+ce))
    y0=geo(f(0),e,TT(f(0)))[0]
    assert e.h<(PI*b).l
    X=x0[0];Y=y0[1];dh=x0[2]-y0[2]
    w=Rc+bs*(1+f(1,20)*PI/2);zr=w-Rc
    bottom=-bl*(1+PI/20)
    psi=R(PSI);delta=R(DELTA)
    assert (w+bottom-delta).l>0
    Z=(x0[2]+y0[2])/2-bottom
    weight=1-sq(dh)/(4*sq(Z))
    assert 0<weight.l<=weight.h<Q
    mark=(weight*(sq(X-Y)+sq(dh))).sqrt()
    # X>0 on the cap; all longitude magnitudes are strictly below pi/2.
    cells=[];minZ=10*Q;curRadius=10*Q;skip=0
    angles=[box(PI*j/(2*np_),PI*(j+1)/(2*np_)) for j in range(np_)]
    M=10**6
    lo=lambda x:x.l*M//Q
    hi=lambda x:-((-x.h*M)//Q)
    for i in range(ilo,ihi,ny):
        j=min(ihi,i+ny);y=box(f(i,1000),f(j,1000));sc=(1-sq(y)).sqrt()
        curRadius=min(curRadius,(d*b*sc/(1-sq(b*y)).sqrt()).l)
        for ph in angles:
            if (c0*sc*trig(ph,0)+z0*y).h<ce.l:skip+=1;continue
            pos,N=geo(y,ph,box(T[j],T[i]));minZ=min(minZ,pos[2].l)
            cen=[a-tau*n for a,n in zip(pos,N)]
            cells.append(([lo(x) for x in cen],[hi(x) for x in cen]))
            mir=[cen[0],-cen[1],cen[2]];cells.append(([lo(x) for x in mir],[hi(x) for x in mir]))
    assert len(cells)>0
    pts=np.array(cells,dtype=np.int64);ci,ca=pts[:,0,:],pts[:,1,:]
    B=Bdir;directions=set()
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
    return dict(axisBounds1e8=[lower(X.l),lower(Y.l),lower(dh.l),lower(weight.l)],Rc=word[0],D=word[1],B=B,ny=ny,nphi=np_,ilo=ilo,ihi=ihi,retained=len(cells)//2,skip=skip,dir=len(vals),Q=str(Q),
             conservativeFloor1e8=[lower(s) for s in test],rawIntegers=list(map(str,test)),passAll=min(test)>0,
             markFloor=lower(mark.l),widthCeil=-((-widths.h*10**8)//Q),gapFloor=lower(gap.l))
if __name__=='__main__':
    rows=[]
    for w in WORDS:
        z=run(w);rows.append(z);print('DIRECTED_COAXIAL_AXIS '+json.dumps(z),flush=True)
    from pathlib import Path
    Path('full_directed_coaxial_axis.json').write_text(json.dumps(rows))
