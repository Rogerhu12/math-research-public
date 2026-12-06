"""Canonical material-coordinate two-jet of the complete smooth annulus and both rim Cauchy frames."""
import json
import sys
import time
from pathlib import Path
import numpy as np
import r940_close_every_central_longitude_of_the_shortened_oblique_disk_pair_by_a_smooth_nonconvex_fixed_length_return_and_test_the_full_two_sided_tube as parent

E=parent.E;P=parent.P;CUT=parent.CUT;END=parent.END;L=parent.L
H,R,PA,BA,EDGE=10.2,1.024,.42,.35,.009
LC=CUT+END
LH=2*LC+L
PERIOD=LH+2*H
M=np.array([-1.,1.,1.])
def smooth(v):return v**3*(10+v*(-15+6*v))
def rim_width(l):
    l=np.remainder(l,PERIOD)
    z=np.minimum(l,LH-l)/.9
    t=np.clip(z,0,1);sig=np.where(l<LH/2,1.,-1.)
    w=.46+.54*smooth(t)
    wp=np.where((z>0)&(z<1),.54/.9*30*t*t*(1-t)**2*sig,0)
    wpp=np.where((z>0)&(z<1),.54/.9**2*60*t*(1-t)*(1-2*t),0)
    return w,wp,wpp

def clocks(t):
    def prim(x):return x**4*(2.5-3*x+x*x)
    lo=np.minimum(t/EDGE,1.);hi=np.minimum((1-t)/EDGE,1.)
    f=np.where(t<EDGE,EDGE*prim(lo),np.where(t<1-EDGE,t-EDGE/2,1-EDGE-EDGE*prim(hi)))/(1-EDGE)
    df=np.where(t<EDGE,smooth(lo),np.where(t<1-EDGE,1.,smooth(hi)))/(1-EDGE)
    return f,df

class Turn:
    def __init__(self,a,b):
        self.a=a;self.delta=b-a;self.length=R*abs(self.delta)/(1-EDGE)
    def eval(self,s):
        s=np.atleast_1d(s);t=np.clip(s/self.length,0.,1.);x=np.zeros((len(s),2))
        for l,h in ((0.,EDGE),(EDGE,1-EDGE),(1-EDGE,1.)):
            v=np.maximum(0,np.minimum(h,t)-l)
            u=l+v[:,None]*(1+parent.GL)/2
            ang=self.a+self.delta*clocks(u)[0]
            x+=np.column_stack((np.cos(ang)@parent.GW,np.sin(ang)@parent.GW))*(v*self.length/2)[:,None]
        p,dp=clocks(t);ang=self.a+self.delta*p;curv=self.delta*dp/self.length
        return x,np.column_stack((np.cos(ang),np.sin(ang))),curv

class Body:
    def __init__(self,lam):
        self.lam=lam;self.h=lam*P;self.c=np.sqrt(1-self.h**2)
        a,z,*_=parent.native.planar_generator(np.array([CUT,-END]),E,.99,lam)
        self.plane=self.c*a[0]+self.h*z[0]+L/2
        initial=np.array([self.plane-self.c*a[1]-self.h*z[1],-self.h*a[1]+self.c*z[1]])
        phi=2*np.arcsin(self.h);ratio=phi/(2*np.arcsin(P))
        psi=PA*ratio;beta=BA*ratio
        ts=[Turn(phi,psi),Turn(psi,np.pi+beta),Turn(np.pi+beta,np.pi)]
        ds=[t.eval(t.length)[0][0] for t in ts]
        spare=H-sum(t.length for t in ts)
        A=(spare*np.cos(beta)-initial[0]-sum(q[0] for q in ds))/(np.cos(psi)+np.cos(beta))
        ss=[A,spare-A];assert min(ss)>0
        self.end_r=[];self.records=[];s0=0.;x=initial
        for j,t in enumerate(ts):
            self.records.append((s0,x.copy(),t,None));s0+=t.length;self.end_r.append(s0);x=x+ds[j]
            if j<2:
                T=np.array([np.cos(t.a+t.delta),np.sin(t.a+t.delta)])
                self.records.append((s0,x.copy(),None,T));s0+=ss[j];self.end_r.append(s0);x=x+ss[j]*T
        if abs(x[0])>2e-11 or abs(s0-H)>3e-12:raise ArithmeticError((x,s0))
    def hard(self,l,y):
        k=l-LC;rev=k>L;z=np.where(rev,L-k,k)
        by,f,q=parent.new_transverse(y,self.lam);dq=.036*np.maximum(abs(y)-.5,0)**2
        ql=q/self.lam;dy=np.sqrt(1-ql*ql)
        x=CUT+np.minimum(z,0)-P*f
        a,v,ad,vd,add,vdd=parent.native.planar_generator(x,E,.99,self.lam)
        zero=np.zeros_like(a)
        V=np.column_stack((ad,zero,vd));U=np.column_stack((add,zero,vdd))
        B=np.column_stack((zero,dy,ql));BB=np.column_stack((zero,-ql*dq/(self.lam*dy),dq/self.lam))
        xx=-P*q;dd=-P*dq;sgn=np.where(rev,-1.,1.)
        pos=np.column_stack((a,by,v+f/self.lam))+np.maximum(z,0)[:,None]*np.array([self.c,0,self.h])
        W=np.stack((pos,sgn[:,None]*V,B+xx[:,None]*V,U,(sgn*xx)[:,None]*U,
                    BB+(xx*xx)[:,None]*U+dd[:,None]*V))
        # All returned Cartesian vectors use the orthonormal marked oblique body frame.
        rot=np.array([[self.c,0,-self.h],[0,1,0],[self.h,0,self.c]])
        W=W@rot;W[0,:,0]-=self.plane;W[:,rev,:]*=M
        return W
    def eval(self,l,y):
        l,y=np.broadcast_arrays(np.asarray(l,float),np.asarray(y,float));l=np.remainder(l.ravel(),PERIOD);y=y.ravel()
        W=np.zeros((6,len(l),3));hard=l<=LH
        if np.any(hard):W[:,hard,:]=self.hard(l[hard],y[hard])
        ii=np.flatnonzero(~hard);q=l[ii]-LH;rev=q>H;q=np.where(rev,2*H-q,q)
        part=np.minimum(np.searchsorted(self.end_r,q),len(self.records)-1)
        for j,(start,origin,t,V) in enumerate(self.records):
            ix=np.flatnonzero(part==j)
            if len(ix)==0:continue
            D=q[ix]-start
            if t is not None:
                x,T,k=t.eval(D)
            else:
                T=np.broadcast_to(V,(len(ix),2));k=np.zeros(len(ix));x=D[:,None]*T
            ind=ii[ix];x=x+origin;n=np.column_stack((-T[:,1],T[:,0]))
            W[0,ind,:]=np.column_stack((x[:,0],y[ind],x[:,1]))
            W[1,ind,:]=np.column_stack((T[:,0],0*k,T[:,1]));W[2,ind,1]=1.
            W[3,ind,:]=np.column_stack((k*n[:,0],0*k,k*n[:,1]))
        if np.any(rev):
            jj=ii[rev];W[:,jj,:]*=M;W[1,jj,:]*=-1;W[4,jj,:]*=-1
        return W

def frames(W,wp,wpp):
    X,S,U,A,B,C=W
    V=S+wp[:,None]*U
    a=A+2*wp[:,None]*B+wp[:,None]**2*C+wpp[:,None]*U
    area=np.cross(S,U);area/=np.linalg.norm(area,axis=1)[:,None]
    speed=np.linalg.norm(V,axis=1);T=V/speed[:,None];E=np.cross(area,T)
    kg=np.sum(E*a,axis=1)/speed**2;kn=np.sum(area*a,axis=1)/speed**2
    G=np.einsum('ina,jna->nij',W[1:3],W[1:3])
    ij=np.stack((np.sum(E*S,axis=1),np.sum(E*U,axis=1)),axis=-1)
    v=np.linalg.solve(G,ij[...,None])[...,0]
    mix=(A+wp[:,None]*B)*v[:,0,None]+(B+wp[:,None]*C)*v[:,1,None]
    tg=np.sum(area*mix,axis=1)/speed
    return np.stack((T,E,area)),np.stack((speed,kg,kn,tg))

def main(out):
    start=time.perf_counter();out.mkdir(exist_ok=True)
    l=np.unique(np.r_[np.linspace(0,PERIOD,385,endpoint=False),0,LC,LC+L,LH,LH+H,.9,LH-.9]);w,wp,wpp=rim_width(l)
    levels=np.linspace(-1,1,13);ll=np.repeat(l,len(levels));yy=(w[:,None]*levels).ravel()
    phase=np.unique(np.r_[np.linspace(.02,1,17),.1,.75])[::-1];g0=None;rk0=None
    gerr=0.;kgerr=0.;mirror=0.;FD=0.;seam=[]
    for i,lam in enumerate(phase):
        b=Body(lam);W=b.eval(ll,yy);G=np.einsum('ina,jna->nij',W[1:3],W[1:3])
        up=b.eval(l,w);lo=b.eval(l,-w);fu,ku=frames(up,wp,wpp);fl,kl=frames(lo,-wp,-wpp)
        reflect=up*np.array([1,-1,1])
        reflect[[2,4]]*=-1
        mirror=max(mirror,float(np.max(abs(lo-reflect))))
        if g0 is None:g0=G.copy();rk0=ku[:2].copy()
        gerr=max(gerr,float(np.max(abs(G-g0))));kgerr=max(kgerr,float(np.max(abs(ku[:2]-rk0))))
        # A fresh common material probe, including both complete transition collars.
        for ds,du in ((1.,0.),(0.,1.)):
            sl=slice(19,None,17);x=ll[sl]+.000181;u=yy[sl]-.000223;hh=1.7e-6
            fd=(b.eval(x+ds*hh,u+du*hh)[:3]-b.eval(x-ds*hh,u-du*hh)[:3])/(2*hh)
            exact=b.eval(x,u)[[1,3,4] if ds else [2,4,5]]
            FD=max(FD,float(np.max(abs(fd-exact))))
        seam.append([float(ku[2].min()),float(ku[2].max()),float(ku[3].min()),float(ku[3].max())])
        np.savez_compressed(out/f'actual-complete-shortened-annulus-and-two-rims-{i}.npz',
            material_l=ll,material_y=yy,W=W,G=G,rim_l=l,width=w,width_prime=wp,width_second=wpp,
            upper_W=up,lower_W=lo,upper_frame=fu,lower_frame=fl,upper_invariants=ku,lower_invariants=kl,lam=lam,period=PERIOD)
    rec=dict(phases=phase.tolist(),material_points=len(ll),per_rim=len(l),period=PERIOD,full_width=.92,
             all_gram=gerr,arclength_and_intrinsic_geodesic_curvature=kgerr,mirror=mirror,all_jet_fd=FD,
             signed_boundary_normal_curvature_and_geodesic_torsion_ranges=seam,seconds=time.perf_counter()-start)
    (out/'summary.json').write_text(json.dumps(rec,indent=2)+'\n')
    print('CLOSED_ANNULUS_JETS',json.dumps(rec),flush=True)
    assert gerr<3e-13 and kgerr<3e-11 and mirror<3e-13 and FD<5e-5
if __name__=='__main__':main(Path(sys.argv[3]))
