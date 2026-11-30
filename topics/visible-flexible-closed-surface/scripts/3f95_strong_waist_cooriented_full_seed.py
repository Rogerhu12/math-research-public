"""Full six material jets of a cooriented nonaxisymmetric R395 candidate.

The old Outer.target remains the fixed R395 metric, including the original
static marker metrics. All position methods below use the new shoulder.
"""
from pathlib import Path
import importlib.util
import numpy as np

def load(name):
    s=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m

O=load('3f95_short_waist_single_outer')
H=O.H
def product(a,b):
    return np.stack((a[0]*b[0],a[1]*b[0]+a[0]*b[1],
                     a[2]*b[0]+2*a[1]*b[1]+a[0]*b[2]))
def taper(v):
    x=np.clip(v/.21,0.,1.);w=1.-x
    return np.stack((x**3*(10-15*x+6*x*x),30*x*x*w*w/.21,
                     60*x*w*(1-2*x)/.21**2))
def cap(v):
    x=(v-.806)/.1;q=np.maximum(0,1-x*x);k=.0005
    return k*np.stack((q**3,-6*x*q*q/.1,
                       np.where(q>0,(-6+36*x*x-30*x**4)/.1**2,0.)))
def coefs(parent,j,t):
    t=np.atleast_1d(np.asarray(t,float))
    if j not in range(6) or np.any((t<0)|(t>1)):raise ValueError('R395 chart domain')
    Z=np.zeros_like(t);one=np.stack((Z+1,Z,Z))
    if j in (1,4):
        sgn=-1 if j==1 else 1
        r=parent.rf-parent.flat*t if j==1 else 1+parent.flat*t
        rr=np.stack((r,Z+sgn*parent.flat,Z));zz=one*parent.h
        cc=np.stack([np.where(r>=parent.ri,parent.sheet(r,i)*(sgn*parent.flat)**i,0.)
                     for i in range(3)])
        bb=np.zeros_like(cc);w=np.zeros_like(cc)
    else:
        outer=j in (0,5);sgn=1 if j in (2,5) else -1
        v=t if sgn==1 else 1-t
        r,rv,rvv,f,fp,fpp=H.terms(v,parent.bs[int(not outer)],
                                   1 if outer else -1,parent.rf if outer else 1,parent.width)
        rr=np.stack((r,rv,rvv));zz=np.stack((parent.h-H.C*f,-H.C*fp,-H.C*fpp))
        w=taper(v) if outer else np.zeros_like(rr)
        if outer:
            P,Ba=parent.sol.sol(v)
            early=v<parent.width;x=v/parent.width
            q=1-x+2*x*x/7;q1=5-6*x+2*x*x;q2=20-30*x+12*x*x
            be=np.where(early,v*q/q1,np.divide(f,fp,out=Z.copy(),where=fp!=0))
            al=np.where(early,q*q2/q1**2,np.divide(f*fpp,fp**2,out=Z.copy(),where=fp!=0))
            pv=8*(rv*al-rvv*be)*Ba/r
            bb=-H.C*parent.pout*np.stack((f*Ba,fp*P,fpp*P+fp*pv))
            cc=parent.pout*np.stack(((r*P+8*rv*be*Ba)/3,3*rv*P,3*(rvv*P+rv*pv)))
            rr=rr+cap(v)
        else:
            bb=np.zeros_like(rr);cc=np.zeros_like(rr)
        for v in (rr,zz,bb,cc,w):v[1]*=sgn
    osc=.025*one+.975*w
    mean=-.707*(one-w)
    zz=zz+parent.eps*product(cc,mean)
    A=-3*parent.eps*product(bb,osc);B=parent.eps*product(bb,osc);C=parent.eps*product(cc,osc)
    if j>=3:zz=-zz;C=-C
    return rr,zz,A,B,C

def mark_jets(j,u,out):
    for chart,angle,index in ((1,0,1),(1,2*np.pi/3,2),(1,4*np.pi/3,3),(4,0,4)):
        if j!=chart:continue
        r=.003;G=1+index/12
        qx=out[0][...,0]-1.01*np.cos(angle);qy=out[0][...,1]-1.01*np.sin(angle)
        q=(qx*qx+qy*qy)/r**2;active=(q>0)&(q<1)
        h=np.where(active,q,1.);w=1-h
        f=1e-7*h**G*w**6
        d=1e-7*h**(G-1)*w**5*(G*w-6*h)
        dd=1e-7*h**(G-2)*w**4*(G*(G-1)*w*w-12*G*h*w+30*h*h)
        def first(k):return 2*(qx*out[k][...,0]+qy*out[k][...,1])/r**2
        v=first(1);b=first(2)
        out[0][...,2]+=f;out[1][...,2]+=d*v;out[2][...,2]+=d*b
        for i,k,l,p,q1 in ((3,1,1,v,v),(4,1,2,v,b),(5,2,2,b,b)):
            cross=np.sum(out[k][...,:2]*out[l][...,:2],axis=-1)
            out[i][...,2]+=dd*p*q1+d*(first(i)+2*cross/r**2)
    return out

class Outer(O.Outer):
    def six(self,j,t,u,theta=0.,mark=True):
        u=np.atleast_1d(np.asarray(u,float));cu=np.cos(u)[None,:];su=np.sin(u)[None,:]
        c=np.cos(3*(u-theta))[None,:];s=np.sin(3*(u-theta))[None,:]
        r,z,a,b,k=[v[:,:,None] for v in coefs(self,j,t)]
        def xyz(R,T,Z):
            return np.stack((R*cu-T*su,R*su+T*cu,np.broadcast_to(Z,np.broadcast_shapes(R.shape,cu.shape))),axis=-1)
        def rad(i):return xyz(r[i]+a[i]*c,b[i]*s,z[i]+k[i]*c)
        def ur(i):return xyz((-3*a[i]-b[i])*s,r[i]+(a[i]+3*b[i])*c,-3*k[i]*s)
        out=[rad(0),rad(1),ur(0),rad(2),ur(1),xyz(-r[0]-(10*a[0]+6*b[0])*c,-(10*b[0]+6*a[0])*s,-9*k[0]*c)]
        return mark_jets(j,u,out) if mark and j in (1,4) else out
    def chart(self,j,t,u,theta=0.,mark=True):
        return self.six(j,t,u,theta,mark)[0]

if __name__=='__main__':
    p=Outer();mx=0.
    for j in range(6):
        a=p.six(j,[1.],[0.,.4,2.]);b=p.six((j+1)%6,[0.],[0.,.4,2.])
        mx=max(mx,float(np.max(abs(a[0]-b[0]))))
    u=np.array([.13,.84,2.2]);t=np.array([.18,.51,.83]);h=2e-6
    fd=0.
    for j in range(6):
        q=p.six(j,t,u,.32);a=p.six(j,t+h,u,.32);b=p.six(j,t-h,u,.32)
        l=p.six(j,t,u+h,.32);r=p.six(j,t,u-h,.32)
        for a1,b1,v in ((a[0],b[0],q[1]),(l[0],r[0],q[2]),(a[1],b[1],q[3]),
                         (a[2],b[2],q[4]),(l[2],r[2],q[5])):
            fd=max(fd,float(np.max(abs((a1-b1)/(2*h)-v))))
    print(dict(six_cuff_position_gap=mx,six_full_jet_fd=fd),flush=True)
    if mx>5e-8 or fd>5e-6:raise ArithmeticError('fitted coefficient or chart derivative')
