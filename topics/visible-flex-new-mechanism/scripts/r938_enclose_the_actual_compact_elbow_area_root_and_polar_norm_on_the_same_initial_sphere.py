"""Independent outward diameter of the compact pose, with the actual area root and correlated terminal-cap coordinates."""
import json
import sys
from fractions import Fraction as F
from pathlib import Path

import numpy as np
from flint import arb,ctx
from r938_certify_every_signed_normal_offset_and_the_compact_diameter_of_the_reversed_circular_elbow_sphere import A,box,floats,fi,I,cv,down,up,smooth


def main():
    cfg=json.load(open(sys.argv[1]));out=Path(sys.argv[2]);ctx.prec=120
    E=A('.48129');a=A('1.005');theta=A('2.14');R=A('2.04');edge=A('.0002');L=R*theta/(1-edge)
    ext=A('.3');d=2*(a+1+A('.012')-R*theta.sin()-ext*theta.cos())
    xc=edge/2+(1-edge)*arb.pi()/(2*theta);width=A('.41');first=A('.08');span=A('.89')
    def row(x,lo,hi):
        f,df,_=smooth((x-first)/span);f=1-f;df=-df/span
        y=(x-xc)/width+arb('0.5')
        if y.upper()<=0 or y.lower()>=1:dep=arb(0)
        else:
            y=max(arb(0),y.lower()).union(min(arb(1),y.upper()))
            dep=140*y**3*(1-y)**3/width
        if hi<=F(1,5000) or lo>=1-F(1,5000):
            y=x/edge if hi<=F(1,5000) else (1-x)/edge
            beta=theta*edge*(A('2.5')*y**4-3*y**5+y**6)/(1-edge)
            if lo>=1-F(1,5000):beta=theta-beta
            bp=theta*smooth(y)[0]/(1-edge)
        else:beta=theta*(x-edge/2)/(1-edge);bp=theta/(1-edge)
        return f,df,dep,bp,beta
    def cuts(n):
        return sorted(set([F(i,n) for i in range(n+1)]+[F(2,25),F(97,100),F(1,5000),1-F(1,5000)]))
    def averaged(f):
        count=f.lo.size;eps=np.finfo(float).eps
        return I(down(np.sum(f.lo)*(1-3*count*eps)),up(np.sum(f.hi)*(1+3*count*eps)))
    c=cuts(cfg['area_radial']);nor=cfg['area_angular'];raw=[]
    for lo,hi in zip(c[:-1],c[1:]):
        f,df,dep,bp,_=row(box(lo,hi),lo,hi)
        raw.append([floats(v) for v in (f,df,dep,bp,A(hi-lo))])
    vals=np.array(raw)
    f,df,dep,bp,dx=[I(vals[:,i,0,None],vals[:,i,1,None]) for i in range(5)]
    cos=np.array([floats((arb.pi()*box(F(j,nor),F(j+1,nor))).cos()) for j in range(nor)])
    u=I(cos[:,0],cos[:,1]);Fint=fi(L*(A('.08')+A('.97'))/2)
    def excess(v):
        D=fi(A(v));rr=fi(a)-D*f;hh=fi(L)+fi(E)*dep-rr*bp*u
        corr=averaged(dx*rr*(D*df).sq()/((hh.sq()+(D*df).sq()).root()+hh))/nor
        return 2*fi(a)*fi(E)-(2*Fint+fi(d)+2*fi(E)*averaged(dx*f*dep))*D+2*corr
    tried=[];Dbox=box('.14','.185')
    for low,high in cfg['root_brackets']:
        g0,g1=excess(low),excess(high)
        tried.append([low,high,float(g0.lo),float(g1.hi)])
        if g0.lo>0 and g1.hi<0:Dbox=box(low,high);break
    center=A('2.37308');c=cuts(cfg['diameter_radial']);cx=arb(0);cz=d/2;arm=arb(0)
    def maxsection(ox,oz,rr,beta):
        return max((((ox-center+sg*rr*beta.cos())**2+(oz-sg*rr*beta.sin())**2).sqrt()).upper() for sg in (-1,1))
    arm=maxsection(cx,arb(0).union(cz),a-Dbox,arb(0))
    for lo,hi in zip(c[:-1],c[1:]):
        f,_,dep,_,beta=row(box(lo,hi),lo,hi)
        speed=A(hi-lo)*(L+E*dep);dx=speed*beta.sin();dz=speed*beta.cos()
        arm=max(arm,maxsection(cx+arb(0).union(dx),cz+arb(0).union(dz),a-Dbox*f,beta))
        cx+=dx;cz+=dz
    # At each angle the terminal generator is a straight segment; its squared distance is convex.
    capx=cx+ext*theta.sin();capz=cz+ext*theta.cos()
    straight=max(maxsection(cx,cz,a,theta),maxsection(capx,capz,a,theta))
    e=A('.001');k=arb.pi()/2
    radloss=arb(0);depth=arb(0);early=[]
    for j in range(128):
        x=e*box(F(j,128),F(j+1,128));g=x**2/(2*e)
        rr=e/128*g.sin();zz=e/128*g.cos()
        early.append((radloss+arb(0).union(rr),depth+arb(0).union(zz)))
        radloss+=rr;depth+=zz
    caprad=radloss+(e/2).cos();unit=a/caprad
    def tip(z,rad):
        return maxsection(capx+unit*z*theta.sin(),capz+unit*z*theta.cos(),unit*rad,theta)
    capmax=max(tip(z,caprad-loss) for loss,z in early)
    nc=cfg['cap_radial']
    for j in range(nc):
        q=e/2+(k-e/2)*box(F(j,nc),F(j+1,nc))
        capmax=max(capmax,tip(depth+q.sin()-(e/2).sin(),q.cos()))
    hh=cz+ext*theta.cos()+unit*(depth+1-(e/2).sin())*theta.cos()
    # At expansion E=0, the old certified final pole separation >8.974 is retained.
    result=dict(excess_brackets=tried,radius_drop_interval=str(Dbox),arm_doubled=floats(2*arm)[1],
      terminal_straight_doubled=floats(2*straight)[1],cap_doubled=floats(2*capmax)[1],
      diameter_upper=floats(2*max(arm,straight,capmax))[1],compact_pole_upper=floats(2*hh)[1])
    result['hausdorff_lower']=float(down((floats(A('8.974'))[0]-result['diameter_upper'])/2))
    print('COMPACT_POLAR_DIAMETER',json.dumps(result),flush=True)
    (out/'summary.json').write_text(json.dumps(result,indent=2)+'\n')

if __name__=='__main__':main()
