"""Two orthogonal cylindrical crescents with an exactly Euclidean marked polar disk."""
import numpy as np
from bbc97128_weak_cylindrical import Cap
from bbc97128_cap_order_three import Profile,quint,product,reciprocal,split_jet,theta_frame,d3jet

class CrossCap(Cap):
    def __init__(self,cap):
        super().__init__(cap.rho,cap.eta,cap.ramp,cap.c,cap.width,cap.stop)
        # The ideal threshold is sqrt(rho^2-eta^2). Keep the nonsubtractive width formula in evaluation.
        eta=np.sqrt((cap.rho-cap.eta)*(cap.rho+cap.eta));dy=cap.eta**2/(cap.rho+eta)
        self.transverse=Cap(cap.rho,eta,dy/2,cap.c,cap.width,cap.stop)
    def jets(self,t,u,L):
        return super().jets(t,u,L)+self.transverse.jets(t,u+np.pi/2,L)[:,[0,2,1]]
    def polar(self,p,r,u):
        s,c=np.sin(u),np.cos(u);z=r[...,None]*c;y=-r[...,None]*s
        A,_,_,az,kz=self.values(z);B,_,_,ay,ky=self.transverse.values(y)
        X=A+B[[0,2,1]]+np.stack((np.full_like(z,p),y,z));ca,cb=np.cos(ay),np.cos(az)
        N=np.stack((ca*cb,-np.sin(ay)*cb,-ca*np.sin(az)));N/=np.linalg.norm(N,axis=0)
        return X,N,kz+ky
    def second_description(self):
        return dict(eta_exact='sqrt(rho^2-primary_eta^2)',ramp_exact='(rho-eta_exact)/2',eta_binary_evaluation=self.transverse.eta,
                    ramp_binary_evaluation=self.transverse.ramp,curvature=self.transverse.c,
                    support='abs(y)>eta',disk_gram='identity because the two supports have disjoint interiors')

def hoop(cap,u):
    s,c=np.sin(u),np.cos(u);z=cap.rho*c;a=np.clip((abs(z)-cap.eta)/cap.ramp,0,1)
    v,vp,vpp=quint(a);zu=-cap.rho*s*np.sign(z)/cap.ramp;zuu=-abs(z)/cap.ramp
    b=s*s*v;bu=2*s*c*v+s*s*vp*zu;buu=2*(c*c-s*s)*v+4*s*c*vp*zu+s*s*(vpp*zu**2+vp*zuu)
    return b,bu,buu
class CrossProfile(Profile):
    def __init__(self,ref,nu):
        super().__init__(ref,nu);self.second=CrossCap(self.cap).transverse
    def weight(self,t,u):
        d=self.l*(1-t);h=self.h;one=np.ones_like(u);zero=one*0
        if d<=0 or d>=h:return split_jet((1,0,0,0,0,0),one)
        x=d/h;b,bu,buu=np.array(hoop(self.cap,u))+np.array(hoop(self.second,u+np.pi/2))
        B=np.stack((b,zero,bu,zero,zero,buu));D=B+split_jet((x*x,-2*x/h,0,2/h**2,0,0),one)
        q,qp,qpp=quint(x);taper=split_jet((1-q,qp/h,0,-qpp/h**2,0,0),one)
        return split_jet((1,0,0,0,0,0),one)-product(taper,product(B,reciprocal(D)))
    def world_radius(self,R,rs,rss,u,p):
        V=super().world_radius(R,rs,rss,u,p);s,c=np.sin(u),np.cos(u);y=-R*s
        J,D,DD,_,_=self.second.values(y);J,D,DD=[x[[0,2,1]] for x in (J,D,DD)]
        y1=-rs*s;y2=-R*c
        return V+np.stack((J,D*y1,D*y2,DD*y1**2-D*rss*s,DD*y1*y2-D*rs*c,DD*y2**2+D*R*s))
    def local_base(self,t,u,p):
        V,g=super().local_base(t,u,p);d=self.l*(1-t);R0=np.array([self.h+d,-1.,0.,0.,0.,0.])
        delta=product(d3jet(d),self.remainder(t));s,c=np.sin(u),np.cos(u)
        ys=-np.stack((s,s*0,c,s*0,s*0,-s));avg=np.zeros_like(V)
        for node,w in zip(self.nodes,self.weights):
            y=product((R0+(.5+.5*node)*delta)[:,None],ys);S,C=theta_frame(self.second,y);C[0]-=1
            avg+=.5*w*np.stack((product(S,ys),product(C,ys),np.zeros_like(S)),axis=1)
        neg=-self.weight(t,u);neg[0]+=1
        return V+product(delta[:,None,None],product(neg[:,None,:],avg)),g
