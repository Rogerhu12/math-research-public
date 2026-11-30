"""Exact-form physical meridian/angle second jets at the closed equators and flat seams."""
import numpy as np

def replace(g):
    m=g.S.m;u=g.u;co=np.cos(3*u)[None,:];si=np.sin(3*u)[None,:]
    er=np.stack([np.cos(u),np.sin(u),0*u],axis=1);et=np.stack([-np.sin(u),np.cos(u),0*u],axis=1);ez=np.array([0.,0.,1.])
    acc=[];mixed=[];ang=[]
    for j,t in g.block:
        r,z,a,B,C,rt,zt,at,Bt,Ct=m.base(j,t);n=len(r)
        if j in (0,5):
            v=t if j==5 else 1-t
            # The parent selects one true outer shooting solution, whose on-sheet values P and weighted Pbar are finite at v=0.
            width=m.width;c=1.25
            y=v*np.sqrt(2-v*v);d0=np.sqrt(2-v*v);yv=2*(1-v*v)/d0
            yvv=-4*v/d0+2*v*(1-v*v)/d0**3;b=m.bs[0];ry=.75+6*b*y**5
            rv=ry*yv;rtt=ry*yvv+30*b*y**4*yv*yv
            x=v/width;early=v<=width
            fp=np.where(early,width*x**4*(5-6*x+2*x*x),2*v-width)
            fpp=np.where(early,x**3*(20-30*x+12*x*x),2.)
            ff=np.where(early,width**2*x**5*(1-x+2*x*x/7),v*v-width*v+2*width**2/7)
            qa=1-x+2*x*x/7;qb=5-6*x+2*x*x
            be=np.where(early,v*qa/qb,ff/np.where(early,1.,fp))
            al=np.where(early,qa*(20-30*x+12*x*x)/qb**2,2*ff/np.where(early,1.,fp)**2)
            pp,pb=m.sol.sol(v);pv=8*(rv*al-rtt*be)*pb/r
            Btt=-c*m.pout*(fpp*pp+fp*pv);Ctt=3*m.pout*(rtt*pp+rv*pv);ztt=-c*fpp
            if j==5:Ctt=-Ctt;ztt=-ztt
        else:
            rtt=0*r;Btt=0*r;ztt=0*r
            Ctt=np.where(r>=m.ri,m.sheet(r,2)*m.flat**2,0.)
            if j==4:Ctt=-Ctt
        def xyz(a,b,c):return (a[...,None]*er+b[...,None]*et+c[...,None]*ez).reshape(-1,3)
        ep=m.eps
        acc.append(xyz(rtt[:,None]-3*ep*Btt[:,None]*co,ep*Btt[:,None]*si,ztt[:,None]+ep*Ctt[:,None]*co))
        mixed.append(xyz(8*ep*Bt[:,None]*si,rt[:,None]+0*co,-3*ep*Ct[:,None]*si))
        ang.append(xyz(24*ep*B[:,None]*co-r[:,None],8*ep*B[:,None]*si,-9*ep*C[:,None]*co))
    g.init[3:]=[np.concatenate(v) for v in (acc,mixed,ang)]
    return g
