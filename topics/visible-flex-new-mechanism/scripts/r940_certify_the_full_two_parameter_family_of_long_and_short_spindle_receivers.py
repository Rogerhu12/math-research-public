"""Directed all-time normal cones for the rolling exterior of a spindle and an interior separator."""
from functools import lru_cache
import json
import os
from flint import arb,ctx
ctx.prec=144

def q(n,d=1000):return arb(n)/d
def join(a,b):return a.union(b)
def root(x):
    lo=x.lower()
    hi=x.upper()
    return join(lo.sqrt() if lo>0 else arb(0),hi.sqrt() if hi>0 else arb(0))
def unit(x):return x.intersection(arb('0.5 +/- 0.5'))
def pos(x):
    if x<0:return arb(0)
    if x>=0:return x
    return join(arb(0),x.upper())

r=q(202);R1=q(408);R2=q(225);L1=R1+r;L2=R2+r
pay=2*r+q(1,10000)
angular=(pay**2-((L1**2-pay**2)*(L2**2-pay**2)).sqrt())/(L1*L2)
A=q(1120);hard=q(1700);vcut=q(1030);N=2**22

@lru_cache(maxsize=250000)
def height(aa,vv):
    a=q(660)+q(340)*aa/N;v=vcut*vv/N
    sn=v.sin();cs=v.cos();itr=v;coef=arb(1)/2;rem=v;power=sn;a2=a*a;ap=a2
    for k in range(1,19):
        itr=((2*k-1)*itr-power*cs)/(2*k)
        rem-=coef*ap*itr
        coef=coef*(2*k-1)/(2*(k+1));power*=sn**2;ap*=a2
    xmax=(a*sn)**2
    tail=v*coef*xmax**19/(1-xmax)
    return (rem-tail).lower(),rem.upper()

@lru_cache(maxsize=250000)
def source(aa,bb,vl,vh,side):
    a=q(660)+q(340)*join(arb(aa)/N,arb(bb)/N)
    v=vcut*join(arb(vl)/N,arb(vh)/N)
    xx=a*(hard/a).cos();half=a*(hard/a).sin()
    h=pos(root(A*A-half**2)-R2)
    if side==0:
        z=join(height(bb,vl)[0],height(aa,vh)[1])
        nz=unit(a*v.sin());nx=root(1-nz**2)
        b=a*v.cos()+r*nx;Z=z+r*nz
    else:
        fixedz=join(height(bb,N)[0],height(aa,N)[1])
        init=a*vcut.sin();tip=a*vcut.cos()/(1-init**2).sqrt()
        nz=unit(init+(1-init)*join(arb(vl)/N,arb(vh)/N))
        nx=root(1-nz**2)
        b=(tip+r)*nx;Z=fixedz+tip*(nz-init)+r*nz
    return a,xx,h,nx,nz,b,Z

def test(a,b,v,w,j,k,tl,th,side):
    aa,x0,h,H,G,rad,z=source(a,b,v,w,side)
    tau=join(arb(tl)/N,arb(th)/N)
    x0=tau*x0;h=tau*h
    c=-1+2*join(arb(j)/N,arb(k)/N)
    dy2=unit(1-c**2)
    x=rad*c;dx=x-x0
    proj=root(dx**2+z**2)
    gap=pos(proj-h)
    dist=rad**2*dy2+gap**2-L2**2
    if dist>0 or dist<0:return 1,2.
    if proj>0:nu=unit(pos(1-h/proj))
    elif proj<h:nu=arb(0)
    elif h==0:nu=arb(1)
    else:nu=arb('0.5 +/- 0.5')
    dot=(H*rad*dy2+nu*(H*c*dx+G*z))/L2
    if dot>angular:return 2,float(dot.lower())
    return 0,float(dot.lower())

def main():
    side=int(os.environ.get('CAP','0'))
    part=int(os.environ.get('SECTION_ID','0'))
    stack=[([part*N//4,(part+1)*N//4,0,N,0,N,0,N],0)]
    stats=[0,0,0,0];worst=2.
    while stack:
        bounds,depth=stack.pop()
        result,val=test(*bounds,side)
        stats[0]+=1
        if result:
            stats[result]+=1;worst=min(worst,val)
        elif depth>=57 or stats[0]>6000000:
            stats[3]+=1
            if stats[3]<4:print('UNRESOLVED_CONE',bounds,val,flush=True)
            if stats[0]>6000000:break
        else:
            widths=[1.25*(bounds[1]-bounds[0]),1.35*(bounds[3]-bounds[2]),2*(bounds[5]-bounds[4]),1.2*(bounds[7]-bounds[6])]
            i=2*max(range(4),key=widths.__getitem__)
            midpoint=(bounds[i]+bounds[i+1])//2
            if midpoint==bounds[i]:raise ArithmeticError('fixed subdivision exhausted')
            l=bounds[:];h=bounds[:];l[i+1]=midpoint;h[i]=midpoint
            stack.extend([(l,depth+1),(h,depth+1)])
    tip=q(660)*vcut.cos()/(1-(q(660)*vcut.sin())**2).sqrt()
    print('ALL_TRUE_SPINDLE_CONES',json.dumps(dict(side=side,part=part,stats=stats,
       active_cosine_lower=worst,required=float(angular.upper()),tip_lower=float(tip.lower()))),flush=True)
    assert tip>R1 and stats[3]==0 and not stack

if __name__=='__main__':main()
