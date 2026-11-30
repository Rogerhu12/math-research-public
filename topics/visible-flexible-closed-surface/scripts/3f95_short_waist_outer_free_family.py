"""All-phase normal tube, true fixed grip and true macroscopic held motion of the single outer waist seed."""
from fractions import Fraction as Q
from pathlib import Path
import argparse, importlib.util, json
import numpy as np

def mod(n):
    spec=importlib.util.spec_from_file_location(n,Path(__file__).with_name(n+'.py'))
    o=importlib.util.module_from_spec(spec);spec.loader.exec_module(o);return o
F=mod('3f95_short_waist_outer_field_bounds');D=mod('3f95_strong_thick_double_enneper')
I,rat=D.I,D.rat
def box(l,h):return I(rat(l).l,rat(h).h)
def rows(z):return I(np.array([v.l for v in z])[:,None],np.array([v.h for v in z])[:,None])
def powi(x,n):
    y=I(1)
    for _ in range(n):y=y*x
    return y
def dot(a,b):return sum(x*y for x,y in zip(a,b,strict=True))
def norm2(x):return sum(a.square() for a in x)
def cross(a,b):return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]
def bezier(a,x):
    q=list(map(rat,a))
    while len(q)>1:q=[(1-x)*t+x*v for t,v in zip(q,q[1:])]
    return q[0]
w=Q(3,25);a=Q(3,4);c=Q(5,4);R=Q(28,25);p=R**4;d=Q(9,200);fz=1-d+2*d*d/7
eps=Q(1,400);tube=Q(37,100);axis=Q(69,80);ceiling=Q(100,37)
def physical(v,P,Ba,outer=True,early=False):
    side=1 if outer else -1;b=box(F.lo,F.hi) if outer else rat(Q(1,5))
    sw=(2-v.square()).sqrt();y=side*v*sw;yv=2*side*(1-v.square())/sw
    yvv=side*(-4*v/sw+2*v*(1-v.square())/powi(sw,3))
    r=(rat(R) if outer else 1)+rat(a)*y+b*powi(y,6);ry=rat(a)+6*b*powi(y,5)
    rv=ry*yv;rvv=ry*yvv+30*b*powi(y,4)*yv.square()
    if early:
        x=v/rat(d);qa=1-x+rat(Q(2,7))*x.square();qb=5-6*x+2*x.square();qc=20-30*x+12*x.square()
        ff=rat(d*d)*powi(x,5)*qa;fp=rat(d)*powi(x,4)*qb;fpp=powi(x,3)*qc
        be=v*qa/qb;al=qa*qc/qb.square()
    else:
        ff=v.square()-rat(d)*v+rat(2*d*d/7);fp=2*v-rat(d);fpp=I(2);be=ff/fp;al=2*ff/fp.square()
    z=rat(c)*(rat(fz)-ff);zv=-rat(c)*fp;zvv=-rat(c)*fpp
    if not outer:return (r,rv,rvv,z,zv,zvv,*([I(0)]*6))
    # Use the exact equation for P_v and the derivatives without division by r_v.
    pv=8*(rv*al-rvv*be)*Ba/r
    B=-rat(c*p)*ff*Ba;Bv=-rat(c*p)*fp*P;Bvv=-rat(c*p)*(fpp*P+fp*pv)
    C=rat(p/3)*(r*P+8*rv*be*Ba);Cv=rat(3*p)*rv*P;Cvv=rat(3*p)*(rvv*P+rv*pv)
    return r,rv,rvv,z,zv,zvv,B,Bv,Bvv,C,Cv,Cvv

def flat(v):
    width=Q(1,10);x=v;r=rat(Q(51,50))+rat(width)*v;val=p*R/3;D1=3*p;D2=Q(96,5)*p/R
    ctr=[Q(0)]*3+[val-2*width*D1/5+width**2*D2/20,val-width*D1/5,val]
    cb=[5*(y-z) for z,y in zip(ctr,ctr[1:])];cc=[4*(y-z) for z,y in zip(cb,cb[1:])]
    return r,rat(width),I(0),rat(c*fz),I(0),I(0),I(0),I(0),I(0),bezier(ctr,x),bezier(cb,x),bezier(cc,x)
def inspect(phys,ori,th,point):
    cn,sn,c1,s1=th;ep=rat(eps)
    r,rv,rvv,z,zv,zvv,B,Bv,Bvv,C,Cv,Cvv=phys
    P=(r-3*ep*B*cn,ep*B*sn,z+ep*C*cn)
    V=(rv-3*ep*Bv*cn,ep*Bv*sn,zv+ep*Cv*cn);U=(8*ep*B*sn,r,-3*ep*C*sn)
    A=(rvv-3*ep*Bvv*cn,ep*Bvv*sn,zvv+ep*Cvv*cn)
    M=(8*ep*Bv*sn,rv,-3*ep*Cv*sn);L=(24*ep*B*cn-r,8*ep*B*sn,-9*ep*C*cn)
    n=cross(U,V);nn=norm2(n).sqrt();n=[ori*x/nn for x in n]
    E=norm2(V);F=dot(V,U);G=norm2(U);ks=dot(A,n);km=dot(M,n);ku=dot(L,n);K=rat(ceiling)
    sylv=[]
    for sig in (-1,1):
        aa=K*E+sig*ks;bb=K*F+sig*km;dd=K*G+sig*ku
        sylv+=[aa.l,(aa*dd-bb.square()).l]
    rho=norm2(P[:2]).sqrt();support=dot(P,n)-rat(axis)*dot(P[:2],n[:2])/rho
    ang=P[0]*n[1]-P[1]*n[0]
    off=rat(axis)*ang.square()/powi(rho-rat(tube),3)
    # The target point is on the opposite outer equator. In the local moving frame its target coordinates are p(cos u,-sin u,0).
    negp=(r+3*ep*B*cn,-ep*B*sn,z-ep*C*cn)
    dist=norm2((point*c1-negp[0],-point*s1-negp[1],negp[2]))
    norm=norm2(P)
    gramE=(ep**2 if False else ep.square())*(9*Bv.square()+Cv.square()+Bv.square())/2+rv.square()+zv.square()
    gramG=r.square()+ep.square()*(64*B.square()+9*C.square())/2
    # The first-order cross term vanishes exactly by the shooting ODE.
    e=ep.square()*(8*Bv.square()+Cv.square())*(cn.square()-rat(Q(1,2)))/gramE
    g=ep.square()*(64*B.square()+9*C.square())*(sn.square()-rat(Q(1,2)))/gramG
    f=ep.square()*(-24*Bv*B-3*Cv*C)*cn*sn/(gramE*gramG).sqrt()
    # Always valid even if e-g contains 0.
    lam=((e+g).square().sqrt()+((e-g).square()+4*f.square()).sqrt())/2
    return min(float(np.min(p)) for p in sylv),float(np.min(support.l)),float(np.max(off.h)),float(np.max(norm.h)),float(np.min(dist.l)),float(np.max(lam.h)),float(np.min(rho.l))
def prove(rad,ang):
    root=F.Bound();pv,av=root.enclose(Q(1),Q(1))
    waist_r=rat(R+a)+box(F.lo,F.hi)
    point=waist_r+rat(3*eps*c*p*fz)*box(*av)
    theta=[D.trig_table(ang,k,cs) for k,cs in [(3,True),(3,False),(1,True),(1,False)]]
    agg=[np.inf,np.inf,0.,0.,np.inf,0.,np.inf];failed=[];cells=0
    for typ in ('outer','inner','flat'):
        edges=sorted({Q(i,rad) for i in range(rad+1)}|{Q(0),d,Q(1,10),Q(1,4),Q(1,2),Q(3,4),Q(1)})
        groups=[(l,h) for l,h in zip(edges,edges[1:])]
        for i in range(0,len(groups),24):
            batch=groups[i:i+24];below=[p for p in batch if p[1]<=d];above=[p for p in batch if p[0]>=d]
            for sub,early in [(below,True),(above,False)]:
                if not sub:continue
                v=rows([box(l,h) for l,h in sub])
                if typ=='flat':
                    j=flat(v);sgn=1
                else:
                    if typ=='outer':
                        pa=[root.enclose(l,h) for l,h in sub];P,A=[rows([box(*z) for z in col]) for col in zip(*pa)]
                    else:P=A=I(0)
                    j=physical(v,P,A,typ=='outer',early);sgn=-1 if typ=='outer' else 1
                if typ=='flat':sgn=-1 # r increases outward while upper material orientation points inward.
                # Reflecting across z=0 preserves all scalar bounds including distance from the equatorial witness.
                got=inspect(j,sgn,theta,point);cells+=len(sub)*ang
                for k in range(7):
                    agg[k]=(min if k in (0,1,4,6) else max)(agg[k],got[k])
                if not (got[0]>0 and got[1]>float(tube)+1e-12 and got[2]<2 and got[3]<3.7**2/4-1e-12 and got[4]>.185**2+1e-12 and got[6]>.37+1e-12):
                    failed.append((typ,float(sub[0][0]),float(sub[-1][1]),got))
    out=dict(root=root.diagnostic,radial=rad,angular_full_half=ang,upper_cells=cells,unresolved_batches=len(failed),worst=agg,failed=failed[:8],point=[float(point.l),float(point.h)])
    print(json.dumps(out),flush=True)
    if failed:raise SystemExit(1)
if __name__=='__main__':
    opt=argparse.ArgumentParser();opt.add_argument('--radial',type=int,default=1024);opt.add_argument('--angle',type=int,default=256);o=opt.parse_args()
    prove(o.radial,o.angle)
