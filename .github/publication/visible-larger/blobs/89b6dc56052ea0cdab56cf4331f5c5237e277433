"""The R930 physical S section, stopped radial profile and the actual two cap maps."""
from functools import lru_cache
from scipy.interpolate import PchipInterpolator
import numpy as np
from r915_mirror_geometry_and_cap_arch import Integral, step, softclock, turn_angle

B, Z, U, RHO, EASE = .025, 7.6, 6.7, 1.02, 1.e-6
L = U + RHO*np.pi/2 + EASE
RE, EE = 1.25, 1.e-5
TURN = RE*np.pi/2+EE
DR, DP, DB = 1.16*1.70/.999, 1.45, 1.16*.72/.999
START = np.cumsum([0., DR, DP, DP, DR, DB, 3.50, .02])
MAIN_END = START[4]


def pulse(q, main):
    q, main = np.broadcast_arrays(q, main)
    width = np.where(main,.26,.65)
    amp = np.where(main,1.40,.003)
    z = np.clip(np.abs(q)/width,0.,1.)
    return (np.sign(q)*amp*step(z), amp/width*30*z*z*(1-z)**2)


def angular(v):
    v = np.asarray(v)
    seg = np.clip(np.searchsorted(START[1:],v,side='right'),0,6)
    width = START[seg+1]-START[seg]
    x = np.clip((v-START[seg])/width,0.,1.)
    clock = softclock(x)
    clock_v = step(np.minimum(x,1-x)/.001)/(.999*width)
    target = 1.70*np.where(seg==0,clock,1-clock)
    lo = np.zeros_like(v); hi = lo+.30
    for _ in range(43):
        mid=(lo+hi)/2
        keep=mid+pulse(mid,True)[0]<target
        lo=np.where(keep,mid,lo); hi=np.where(keep,hi,mid)
    ramp=(lo+hi)/2
    ramp=np.where(target<=0.,0.,np.where(target>=1.70,.30,ramp))
    mid=.30+.10*np.where(seg==1,step(x),1-step(x))
    small=-.72*np.where(seg==4,clock,1-clock)
    large=(seg<4)
    edge=(seg==0)|(seg==3)
    q=np.where(edge,ramp,np.where(large,mid,np.where(seg<6,small,0.)))
    _, dp=pulse(q,large)
    dq=np.where(edge,np.where(seg==0,1.,-1.)*1.70*clock_v/(1+dp),
        np.where(large,np.where(seg==1,1.,-1.)*.10*30*x*x*(1-x)**2/width,
                 np.where(seg==4,-.72*clock_v,np.where(seg==5,.72*clock_v,0.))))
    dx=np.where(large,1.,np.cos(q))
    ds=np.where(large,1/np.cos(q),1.)
    return q,dq,dx,ds,large


def phase(t):
    return float(step(float(t)/.9))


def rotated(q,p,tau):
    return np.arctan2(np.sign(q)*np.hypot(np.sin(q),np.cos(q)*np.sin(tau*p)),
                      np.cos(q)*np.cos(tau*p))


def angular_marks():
    marks=list(START)
    for i in (0,3,4,5):
        a,b=START[i:i+2]
        marks.extend([a+.001*(b-a),b-.001*(b-a)])
        goal=.26 if i<4 else .65
        left,right=a,b
        for _ in range(47):
            mid=(left+right)/2
            lower=abs(float(angular(np.array([mid]))[0][0]))<goal
            if lower==(i in (0,4)): left=mid
            else: right=mid
        marks.append((left+right)/2)
    return np.unique(marks)


def radial_angle(u):
    return .008*step(u/L)+(1-2*.008/np.pi)*turn_angle(np.asarray(u)-U,RHO,EASE,np.pi/2)


def radial_complement(u):
    u=np.asarray(u)
    remain=np.clip(L-u,0.,RHO*np.pi/2+EASE)
    return .008*step((L-u)/L)+(1-2*.008/np.pi)*turn_angle(remain,RHO,EASE,np.pi/2)


class Geometry:
    def __init__(self,level):
        self.level=int(level)
        self.h=(.075,.043,.022,.012)[self.level]
        self.marks=angular_marks()
        def radial_vel(u):
            a=radial_angle(u); b=radial_complement(u)
            return np.stack((np.where(a<.8,np.sin(a),np.cos(b)),
                             np.where(a<.8,np.cos(a),np.sin(b))),axis=-1)
        self.rad=Integral([0.,U,U+EASE,L-EASE,L],radial_vel,[0.,L],self.h/2)
        self.de,self.pe=self.rad.total
        def end_vel(v):
            a=turn_angle(v,RE,EE,np.pi/2)
            return np.stack((np.where(v==TURN,0.,np.cos(a)),-np.sin(a)),axis=-1)
        self.end=Integral([0.,EE,TURN-EE,TURN],end_vel,[0.,TURN],self.h/2)
        self.orig=self.half(0.)
        self.xe,self.sh=self.orig.total[:2]
        self.side=2*TURN+2*(Z+self.end.total[1])
        self.period=4*self.sh+2*self.side
        self.arcmarks=self.orig.get(self.marks)[:,1]
        axis=np.unique(np.r_[self.marks,np.linspace(0.,START[-1],1601)])
        self.invs=PchipInterpolator(self.orig.get(axis)[:,1],axis)
        self.inve=PchipInterpolator(self.cap_prefix(axis,0.)[:,0],axis)

    @lru_cache(maxsize=16)
    def half(self,t):
        tau=phase(t)
        def vel(v):
            q,dq,dx,ds,large=angular(v); p,_=pulse(q,large)
            qt=rotated(q,p,tau); ex=dx+self.de*np.cos(q)*dq
            return np.stack((dx,ds,np.cos(qt)*ds,np.sin(qt)*ds,
                             np.cos(tau*p)*ex,np.sin(tau*p)*ex),axis=-1)
        return Integral(self.marks,vel,START,self.h)

    def cap_prefix(self,v,t,order=0):
        v=np.asarray(v); h=self.half(float(t)); x=np.clip(v/MAIN_END,0.,1.)
        if order==0: weight=step(x)
        elif order==1: weight=30*x**2*(1-x)**2/MAIN_END
        elif order==2: weight=60*x*(1-x)*(1-2*x)/MAIN_END**2
        else: raise ValueError('unsupported cap jet')
        # Exact lobe caps and middle have a common end shortening.
        out=h.get(v,order)[...,4:6].copy()
        out[...,0]+=(h.total[2]-h.total[4])*weight
        return out

    def native(self,goal,cap=False,strict=False):
        goal=np.maximum(0.,np.asarray(goal)); bound=self.xe if cap else self.sh
        aim=np.minimum(bound,goal)
        if strict and np.max(goal)>bound+1.e-7:raise ValueError('material label outside long graph')
        v=(self.inve if cap else self.invs)(aim)
        for _ in range(3):
            if cap:
                val=self.cap_prefix(v,0.)[...,0]; slope=self.cap_prefix(v,0.,1)[...,0]
            else:
                val=self.orig.get(v)[...,1];slope=self.orig.get(v,1)[...,1]
            v=np.clip(v-(val-aim)/slope,0.,START[-1])
        return v

    def positive_arm(self,s,t):
        s=np.asarray(s); v=self.native(abs(s)); sign=np.sign(s)
        q,dq,dx,ds,large=angular(v); p,_=pulse(q,large)
        h=self.half(float(t)); x=h.get(v); shift=self.xe-h.total[2]
        pos=np.stack((shift+sign*x[...,2],Z-h.total[3]+x[...,3]),axis=-1)
        return pos,sign*q,dq/ds,sign*p,large

    def cap(self,x,z,sg,t):
        x,z=np.broadcast_arrays(x,z)
        v=self.native(abs(x),True); h=self.half(float(t))
        row=self.cap_prefix(v,t); extra=np.maximum(0.,abs(x)-self.xe)
        return np.stack((self.xe-h.total[2]+np.sign(x)*(row[...,0]+extra),
                         sg*(B+self.pe-h.total[5]+row[...,1]),z),axis=-1)

    def section(self,s,t):
        v=np.asarray(s)%self.period
        upper=v<=2*self.sh
        bottom=(v>=2*self.sh+self.side)&(v<=4*self.sh+self.side)
        arm=np.where(upper,1.,-1.)
        sh=np.where(upper,v-self.sh,3*self.sh+self.side-v)
        sh=np.clip(sh,-self.sh,self.sh)
        pos,q,k,p,large=self.positive_arm(sh,t)
        qt=rotated(q,p,phase(t))
        x=pos[...,0];z=arm*pos[...,1]
        tx=arm*np.cos(qt);tz=np.sin(qt)
        right=v<2*self.sh+self.side
        w=np.clip(np.where(right,v-2*self.sh,v-4*self.sh-self.side),0.,self.side)
        first=w<=TURN; last=w>=self.side-TURN
        vv=np.where(first,w,np.where(last,self.side-w,TURN))
        e=self.end.get(vv); vel=self.end.get(vv,1)
        xe=self.xe+e[...,0]; ze=np.where(first,Z+e[...,1],np.where(last,-Z-e[...,1],
                      Z+self.end.total[1]-(w-TURN)))
        shift=2*(self.xe-self.half(float(t)).total[2])
        chamber=~(upper|bottom)
        x=np.where(chamber,np.where(right,xe,shift-xe),x)
        z=np.where(chamber,np.where(right,ze,-ze),z)
        tx=np.where(chamber,np.where(right,1.,-1.)*np.where(first,vel[...,0],
                                                np.where(last,-vel[...,0],0.)),tx)
        tz=np.where(chamber,np.where(right,1.,-1.)*np.where(first|last,vel[...,1],-1.),tz)
        h=np.hypot(tx,tz)
        return np.stack((x,z),axis=-1),np.stack((tz/h,-tx/h),axis=-1),sh,arm,chamber

    def center(self,s,y,t):
        xy=self.section(s,t)[0]
        return np.stack(np.broadcast_arrays(xy[...,0],y,xy[...,1]),axis=-1)

    def reference(self,s,u,sg,t=0.):
        # These material positions are also used to fill the two disk meshes
        # and to give the training rim coordinates. Use the same finite unit
        # inward direction as the Cartesian six-jet field.
        xy,_,_,j,_,_=self.sectionjets(s,t); r=self.rad.get(u)
        pos=xy+r[...,0,None]*j
        return np.stack(np.broadcast_arrays(pos[...,0],sg*(B+r[...,1]),pos[...,1]),axis=-1)

    def baseline(self,s,u,sg,t):
        return self.baseline_jets(s,u,sg,t)[...,0,:]

    def capjets(self,x,z,sg,t):
        x,z=np.broadcast_arrays(x,z); v=self.native(abs(x),True);sign=np.sign(x)
        e1=self.cap_prefix(v,0.,1)[...,0]; e2=self.cap_prefix(v,0.,2)[...,0]
        d=self.cap_prefix(v,t,1);dd=self.cap_prefix(v,t,2)
        one=d/e1[...,None];two=dd/e1[...,None]**2-d*(e2/e1**3)[...,None]
        far=abs(x)>=self.xe
        ax=np.where(far,1.,one[...,0]); ay=np.where(far,0.,sg*sign*one[...,1])
        axx=np.where(far,0.,sign*two[...,0]); ayy=np.where(far,0.,sg*two[...,1])
        zero=np.zeros_like(x)
        fx=np.stack((ax,ay,zero),axis=-1);fxx=np.stack((axx,ayy,zero),axis=-1)
        ez=np.stack((zero,zero,zero+1.),axis=-1)
        return np.stack((self.cap(x,z,sg,t),fx,ez,fxx,0*fx,0*fx),axis=-2)

    def sectionjets(self,s,t):
        s=np.asarray(s);shape=s.shape; axis,ix=np.unique(s.ravel(),return_inverse=True)
        cp,_,sh,arm,ch=self.section(axis,t)
        v=self.native(abs(sh)); sg=np.where(sh<0,-1.,1.)
        a=self.orig.get(v,1)[:,1];b=self.orig.get(v,2)[:,1];c=self.orig.get(v,3)[:,1]
        v1=sg*arm/a;v2=-b/a**3;v3=sg*arm*(3*b*b/a**5-c/a**4)
        h=self.half(float(t)); orient=np.stack((sg,arm),axis=-1)
        p1=h.get(v,1)[:,2:4]*orient;p2=h.get(v,2)[:,2:4]*orient;p3=h.get(v,3)[:,2:4]*orient
        d=p1*v1[:,None];dd=p2*v1[:,None]**2+p1*v2[:,None]
        ddd=p3*v1[:,None]**3+3*p2*(v1*v2)[:,None]+p1*v3[:,None]
        cyc=axis%self.period;rt=cyc<2*self.sh+self.side
        w=np.clip(np.where(rt,cyc-2*self.sh,cyc-4*self.sh-self.side),0.,self.side)
        first=w<=TURN; last=w>=self.side-TURN
        vv=np.where(first,w,np.where(last,self.side-w,TURN))
        for j,val in enumerate((d,dd,ddd),1):
            row=self.end.get(vv,j)
            xx=np.where(first,row[:,0],np.where(last,(-1)**j*row[:,0],0.))
            zz=np.where(first,row[:,1],np.where(last,(-1)**(j+1)*row[:,1],-float(j==1)))
            chamber=np.where(rt,1.,-1.)[:,None]*np.stack((xx,zz),axis=-1)
            val[ch]=chamber[ch]
        speed=np.linalg.norm(d,axis=-1); tang=d/speed[:,None]
        sp=(tang*dd).sum(-1);tan1=(dd-sp[:,None]*tang)/speed[:,None]
        spp=(tan1*dd+tang*ddd).sum(-1)
        tan2=(ddd-2*sp[:,None]*tan1-spp[:,None]*tang)/speed[:,None]
        def rot(a): return a[:,[1,0]]*np.array([1.,-1.])
        return tuple(a[ix].reshape(shape+(2,)) for a in (cp,d,dd,rot(tang),rot(tan1),rot(tan2)))

    def reference_jets(self,s,u,sg,t=0.):
        s,u=np.broadcast_arrays(s,u)
        P,D,DD,J,J1,J2=self.sectionjets(s,t)
        r=self.rad.get(u);dr=self.rad.get(u,1);ddr=self.rad.get(u,2)
        def vec(a,y):
            x,y,z=np.broadcast_arrays(a[...,0],y,a[...,1]);return np.stack((x,y,z),axis=-1)
        def scale(v,a):return v[...,None]*a
        return np.stack((vec(P+scale(r[...,0],J),sg*(B+r[...,1])),
                         vec(D+scale(r[...,0],J1),0.),vec(scale(dr[...,0],J),sg*dr[...,1]),
                         vec(DD+scale(r[...,0],J2),0.),vec(scale(dr[...,0],J1),0.),
                         vec(scale(ddr[...,0],J),sg*ddr[...,1])),axis=-2)

    def baseline_jets(self,s,u,sg,t):
        s,u=np.broadcast_arrays(s,u); m=self.reference_jets(s,u,sg,t)
        o=self.reference_jets(s,u,sg,0.); px=o[...,0,0]; pz=o[...,0,2]
        cap=self.capjets(px,pz,sg,t); c=np.zeros_like(m)
        c[...,0,:]=cap[...,0,:]
        c[...,0,1]+=o[...,0,1]-sg*(B+self.pe)
        for j in range(1,6):
            c[...,j,:]=cap[...,1,:]*o[...,j,0,None]+cap[...,2,:]*o[...,j,2,None]
            c[...,j,1]+=o[...,j,1]
        for j,i,k in ((3,1,1),(4,1,2),(5,2,2)):
            c[...,j,:]+=cap[...,3,:]*(o[...,i,0]*o[...,k,0])[...,None]
        x=np.clip(u/L,0.,1.); w=step(x);du=30*x*x*(1-x)**2/L;ddu=60*x*(1-x)*(1-2*x)/L**2
        delta=c-m;out=m+w[...,None,None]*delta
        out[...,2,:]+=du[...,None]*delta[...,0,:]
        out[...,4,:]+=du[...,None]*delta[...,1,:]
        out[...,5,:]+=2*du[...,None]*delta[...,2,:]+ddu[...,None]*delta[...,0,:]
        return out
