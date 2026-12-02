"""Tune each actual outer incident curve and its rigid angular alignment, keeping g0 fixed."""
import argparse
import numpy as np
from two_primary_cuffs import Family
from two_primary_splice import SavedPosition
from two_primary_free_inner import InnerShots

def reverse_jets(j):return [j[0],-j[1],j[2],j[3],-j[4],j[5]]

class OuterSide:
    def __init__(self,f):
        self.f=f
        self.rim=f.rim[::-1]
    def sp(self,s):return self.f.sp(1-s)
    def windows(self,v,theta):return self.f.windows(v,theta)
    def jets(self,s,u,theta,w):return reverse_jets(self.f.jets(1-s,u,theta,w))

class ReversedPosition:
    def __init__(self,old):self.old=old
    def at(self,t,u):return self.old.at(t,u)
    def jets(self,s,p):return reverse_jets(self.old.jets(1-s,p))

class ReturnTest(InnerShots):
    def __init__(self,f,old,N,cut,rate):
        super().__init__(OuterSide(f),ReversedPosition(old),N,cut,rate)
        self.end=7/64
        self.check={int(rate/16):.45,int(self.end*rate):1.}
    def target(self,t):
        u=self.u;h=t*np.pi/3;pack=self.old.at(t,u);w=self.f.windows(u+h,np.pi*t)
        out=[]
        for j,sigma in self.check.items():
            y=j/self.rate
            target=[v+z for v,z in zip(self.f.jets(y,u+h,np.pi*t,w),self.old.jets(y,pack))]
            out.extend([sigma*scale*v for scale,v in zip((1.,.06,.25),target[:3])])
        return np.concatenate(out)
    def response(self,t,params):
        r,obs,turn=self.run(t,params[:,:6])
        target=self.target(t)[None,:,:]
        xr=r.reshape(len(params),-1,3)+target
        rot=np.exp(1j*params[:,6,None])*(xr[...,0]+1j*xr[...,1])
        xr[...,0]=rot.real;xr[...,1]=rot.imag
        return (xr-target).reshape(len(params),-1),turn
    def adjust(self,t,steps):
        p=np.zeros(7)
        for j in range(steps+1):
            eps=2e-7;test=np.vstack((p,p+eps*np.eye(len(p))))
            res,turn=self.response(t,test);r=res[0];cost=np.sqrt(np.mean(r*r))
            print('actual outer return',t,j,'controls',p.tolist(),'merit',cost,
                  'physical waist curvature',turn[0].min()/self.f.rim[0],turn[0].max()/self.f.rim[0],flush=True)
            if j==steps:break
            J=(res[1:]-r[None,:]).T/eps
            d=np.linalg.lstsq(J,-r,rcond=2e-7)[0]
            d*=min(1,.025/max(1e-16,abs(d).max()))
            trial=p[None,:]+np.array([1,.5,.25,.125,.0625,.03125])[:,None]*d
            rr,turn=self.response(t,trial);me=np.sqrt(np.mean(rr*rr,axis=1))
            A=self.f.sp(0);R=self.f.rim[0]
            base=3*abs((3-1/3)*A[0]/R)+12*abs((12-1/12)*A[3]/R)
            L=base+np.sum(np.hypot(trial[:,:6:2],trial[:,1:6:2])*np.array([3,6,9]),axis=1)
            ok=(me<cost*(1-2e-7))&(L<.92)
            if not ok.any():break
            p=trial[np.argmin(np.where(ok,me,np.inf))]
        return p

def main():
    p=argparse.ArgumentParser();p.add_argument('--parent',required=True)
    p.add_argument('--angles',type=int,default=144);p.add_argument('--cut',type=int,default=69)
    p.add_argument('--rate',type=int,default=1024);p.add_argument('--steps',type=int,default=4)
    args=p.parse_args();test=ReturnTest(Family(),SavedPosition(np.load(args.parent)),args.angles,args.cut,args.rate)
    # Endpoint shapes and motions of the existing material-radius proof are held fixed.
    data=[np.zeros(7)]+[test.adjust(t,args.steps) for t in (.25,.5,.75)]+[np.zeros(7)]
    print('true outer native tangent and rigid-angle time nodes',np.asarray(data).tolist(),flush=True)
if __name__=='__main__':main()
