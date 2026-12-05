"""Select a common-axis cylinder using both hard-rim normal-ball orders, actual separation and finite phase costs."""
import numpy as np
from scipy.optimize import minimize
from scipy.spatial.distance import cdist
from scipy.spatial.transform import Rotation
import r938_insert_a_true_constant_speed_nonround_cylinder_between_two_registered_polar_rims_and_compute_its_separation_cost as core


class Search:
    def __init__(self,c,A,B,hard,poly,r,n=40):
        self.c,self.A,self.B,self.hard,self.poly,self.r=c,A,B,hard,poly,r
        self.ua=2*np.pi*np.arange(n)/n;self.n=n
        self.g,self.gp,_=core.section(self.ua+c.phase,c.e,1.)
        self.d=abs(np.angle(np.exp(1j*(self.ua[:,None]-self.ua))))
        self.jd=np.arange(n);self.phases=np.asarray([[(j+i)%n for i in self.jd] for j in self.jd])
        self.upright=np.stack((self.g.real,self.g.imag,np.zeros(n)),axis=1)
        self.out=np.stack((self.gp.imag,-self.gp.real,np.zeros(n)),axis=1)

    def parameters(self,x):
        center=self.c.center+x[:3]
        R=Rotation.from_rotvec(np.r_[x[3:5],0.]).as_matrix()@self.c.R
        return center,R,x[5],x[6]

    def read(self,x):
        c,R,P,b=self.parameters(x);n=self.n
        axis=R[:,2];sec=c+P*self.upright@R.T
        dz=b/2*axis
        low=sec-dz;high=sec+dz
        d0=cdist(self.A,low);d1=cdist(high,self.B);mid=np.hypot(self.d*P,b)
        v=(d0[:,:,None]+mid[None]).min(axis=1)
        pair=(v[:,:,None]+d1[None]).min(axis=1)
        phase=float(min(pair[self.jd[None,:],self.phases].max(axis=1).min(),
                        pair[self.jd[None,:],(-self.phases)%n].max(axis=1).min()))
        col=np.minimum(d0.min(axis=0),2*self.r);row=np.minimum(d1.min(axis=1),2*self.r)
        # Saturated BLW is only a ranking surrogate; rigorous upper routes reject long chords separately.
        U=float((2*self.r*np.arcsin(col[:,None]/(2*self.r))+mid+2*self.r*np.arcsin(row[None,:]/(2*self.r))).min())
        h,nm=self.hard
        y=(h-c)@R;nu=nm@R
        phi=P*self.upright[:,:2];out=self.out[:,:2]
        cover=[]
        for sign in (-1,1):
            outd=cdist(y[:,:2],phi+sign*self.r*out)
            d=np.hypot(outd,np.maximum(abs(y[:,2])-b/2,0.)[:,None]);cover.append(float(d.min()-self.r))
            p=y+sign*self.r*nu
            din=cdist(p[:,:2],phi)
            d=np.hypot(din,np.maximum(abs(p[:,2])-b/2,0.)[:,None]);cover.append(float(d.min()-self.r))
        gx=min(float(np.min((self.B-c)@axis))-b/2,-b/2-float(np.max((self.A-c)@axis)))
        qi=self.poly.q[::17];slack=self.poly.u[::17]-self.poly.b[::17]-(qi@c)
        ff=(qi@R)[:,:2];lat=np.sqrt(np.sum(ff*ff,axis=1))
        mx=float(max(abs(self.g)))
        slab=float(np.min(slack-P*mx*lat-b/2*abs(qi@axis)))
        return dict(registered_lower_proposal=phase,short_surrogate=U,ordered_margin=cover,height_clearance=gx,
                    diameter_slack=slab,axis=axis.tolist())

    def cost(self,x):
        v=self.read(x)
        miss=v['registered_lower_proposal']-v['short_surrogate']
        ball=min(v['ordered_margin']);s=v['diameter_slack'];z=v['height_clearance']
        return (max(0,miss+.028)+.12*miss+3*max(0,.025-ball)+4*max(0,.04-z)
                +4*max(0,.012-s)+.055*np.sum(x[:5]**2)+.14*(x[5]-self.c.P)**2
                +.16*(x[6]-(self.c.s1-self.c.s0)*self.c.v)**2)

    def run(self,start,budget):
        lim=[(-.27,.27),(-.27,.27),(-.24,.24),(-.46,.46),(-.46,.46),(.67,1.02),(.13,.40)]
        sol=minimize(self.cost,start,method='Powell',bounds=lim,options={'maxfev':budget,'xtol':.001,'ftol':1e-4})
        x=sol.x;center,R,P,b=self.parameters(x);c=self.c
        M,Q=core.rational_rotation(R)
        v=b/(c.s1-c.s0)
        return core.Cylinder(np.rint(center*2**28)/2**28,M,Q,c.e,float(P),c.phase,c.s0,c.s1,float(v)),dict(
            changes=x.tolist(),calls=sol.nfev,merit=float(sol.fun),proposal=self.read(x))
