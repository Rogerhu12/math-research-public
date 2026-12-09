"""Choose the complete radial profile by its true flex mode, then develop every mode."""
import argparse
import json
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from numpy.polynomial import Polynomial
from r940_develop_the_actual_complete_superhemispherical_isometric_disks_outward_to_a_free_reflection_waist import Development,disk

class Profile:
    def __init__(self,a,R,V,Y,Z):
        self.a=a;self.R=R;self.V=V
        self.B=2*a*(1-a*a)/R
        self.ang0=-np.arcsin((1-3*a*a)/(1-a*a))
        self.curv0=self.B**2*R/((1-a*a)**4*np.cos(self.ang0))
        self.A0=-8*a**3/(3*self.B)
        self.U0=-2*a/np.sqrt(1-2*a*a)
        self.disktop=-2/(3*self.B)*((1-2*a*a)**1.5-1)
        x=Polynomial([0,1/V]);w=1-x
        self.poly=self.ang0*w**4+4*(self.ang0+V*self.curv0/4)*x*w**3+6*Y*x*x*w*w+4*Z*x**3*w
        self.dp=self.poly.deriv()
    def integrate(self):
        def fun(t,u):
            f,h,A,U=u;ang=self.poly(t)
            c=np.cos(ang);s=np.sin(ang)
            return [-s,c,c*U,3*self.dp(t)*A/(f*c*c)]
        self.sol=solve_ivp(fun,(0,self.V),[self.R,0.,self.A0,self.U0],method='DOP853',rtol=2e-11,atol=2e-12,dense_output=True)
        return self.sol.y[3,-1]
    def report(self):
        v=np.linspace(0,self.V,1025);f,h,A,U=self.sol.sol(v)
        ang=self.poly(v)
        rr=np.linspace(0,self.a,513)
        X,D,G,N,II=disk(np.column_stack([rr,0*rr]),0.,self.B)
        zoff=-X[-1,2]+h[-1]
        dia=2*max(np.max(np.hypot(X[:,0],X[:,2]+zoff)),np.max(np.hypot(f,h[-1]-h)))
        curv=max(np.max(np.abs(self.dp(v))),np.max(np.cos(ang)/f),self.curv0)
        support0=np.min(np.sum((X+np.array([0,0,zoff]))*N,axis=1))
        support1=np.min(f*np.cos(ang)-(h[-1]-h)*np.sin(ang))
        return dict(a=self.a,V=self.V,B=self.B,A_end=float(A[-1]),U_end=float(U[-1]),D0=dia,
               curvature=curv,scaled_focal=dia*curv/10,inner_support=min(support0,support1)-dia/10,
               waist_radius=f[-1],lower_donor_height=zoff,minimum_profile_radius=f.min(),max_angle=max(abs(ang)))

class Focused(Development):
    def __init__(self,profile,N,steps):
        a=profile.a;Q=4*np.pi*a*a/(1-a*a)
        super().__init__(dict(period=2*np.pi*profile.R,mass=Q),N,steps,profile.V)
        self.profile=profile
    def metric(self,v,c):
        p=self.profile
        f=p.sol.sol(v)[0];ang=p.poly(v)
        return (f/p.R)*np.ones(self.N),-np.sin(ang)/p.R*np.ones(self.N),(p.dp(v)*np.cos(ang)/f)*np.ones(self.N)

def main():
    ap=argparse.ArgumentParser();ap.add_argument('cfg');ap.add_argument('out',type=Path);args=ap.parse_args()
    cfg=json.loads(Path(args.cfg).read_text());args.out.mkdir(exist_ok=True)
    res={'models':[],'rims':[]};R=cfg['R']
    def save(): (args.out/'summary.json').write_text(json.dumps(res,indent=2))
    for im,(a,V,Y,lower,upper) in enumerate(cfg['models']):
        def rho(z):
            p=Profile(a,R,V,Y,z)
            return p.integrate()
        fl,fu=rho(lower),rho(upper)
        if fl*fu>=0:
            res['models'].append(dict(i=im,a=a,same_sign=[fl,fu]));save();continue
        z=brentq(rho,lower,upper,xtol=2e-13)
        p=Profile(a,R,V,Y,z);p.integrate();rep=p.report()
        rep.update(i=im,Y=Y,Z=z,bracket_values=[fl,fu])
        res['models'].append(rep);print('FULL_FOCUSED_MODEL',json.dumps(rep),flush=True);save()
        for N,st in cfg['checks']:
            iv=Focused(p,N,st)
            for j,t in enumerate(cfg['phases']):
                try:
                    diag,states=iv.run(t,[],True)
                    rr,th=np.meshgrid(np.linspace(0,a,75),np.arange(160)*2*np.pi/160,indexing='ij')
                    xx=np.stack([rr*np.cos(th),rr*np.sin(th)],axis=-1)
                    X,D,G,NN,ii=disk(xx,t,p.B)
                    ds=np.max(np.abs(np.linalg.eigvalsh(ii/((2/p.B)**2*(1-rr*rr)**2)[...,None,None])))
                    record=dict(i=im,N=N,steps=st,t=t,actual_donor_curvature=ds,
                          real_focal_diagnostic=rep['D0']*max(ds,diag['maximum_principal_curvature'])/10,**diag)
                    if N==cfg['checks'][-1][0]:
                        np.savez_compressed(args.out/f'focused-{im}-{j}.npz',field=states,Y=Y,Z=z,a=a,R=R,V=V,t=t)
                except (ArithmeticError,ValueError) as e:
                    record=dict(i=im,N=N,steps=st,t=t,failed=str(e))
                res['rims'].append(record);save();print('NONLINEAR_FOCUSED_RIM',json.dumps(record),flush=True)
if __name__=='__main__':main()
