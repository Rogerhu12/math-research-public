"""Choose a single smooth positive heading schedule over the full azimuth, then recover the hard material two-jets."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import minimize
import r938_propagate_three_positive_heading_durations_over_every_registered_spatial_wide_meridian as motion
import r938_choose_the_actual_nonround_cap_height_and_cut_from_bounded_turning_fields_on_an_earlier_wide_shoulder as prior

class Bank:
    def __init__(self,P,Q,u,L,order):
        Z,R,v,k,_=P.read(u);Y,S,w,m,_=Q.read(u)
        self.change=np.stack((S[0]-R[0],Y[0]-Z[0]),axis=-1)
        self.left=np.arctan(v[0]);self.right=np.arctan(w[0])
        self.k0=k[0]/(1+v[0]**2)**1.5;self.k1=m[0]/(1+w[0]**2)**1.5
        self.base=np.arctan2(self.change[:,0],self.change[:,1]);self.angles=np.sin(u)**2
        self.L=L
        x,y=leggauss(order);self.x=(1+x[:,None])/2;self.mass=y/2
        self.smooth=15/14*(self.x-(1-(1-2*self.x)**15)/30)
    def calc(self,p,B,order):
        x=self.x;gap=.006
        heads=[1.545*np.tanh((self.base+a+(b-a)*self.angles)/1.545) for a,b in zip(p[::2],p[1::2])]
        if order<0:heads=heads[::-1]
        project=lambda th:np.column_stack((self.mass@np.sin(th),self.mass@np.cos(th)))
        start=self.left+gap*self.k0*x*(1-x)**3
        last=self.right-gap*self.k1*(1-x)*x**3
        change=self.change-gap*(project(start)+project(last));time=np.full_like(self.base,self.L-2*gap)
        sides=[self.left,*heads,self.right]
        for a,b in zip(sides,sides[1:]):
            d=b-a
            width=np.sqrt(d*d+.0012**2)*15/(14*B)
            change-=width[:,None]*project(a+self.smooth*d)
            time-=width
        V=np.stack([np.column_stack((np.ones_like(a),np.sin(a),np.cos(a))) for a in heads],axis=-1)
        if np.min(abs(np.linalg.det(V)))<1e-10:return np.full((len(time),3),-10.)
        return np.linalg.solve(V,np.column_stack((time,change))[:,:,None])[:,:,0]
    def select(self,k,target,starts):
        bounds=[(-3.,-.22),(-3.,-.22),(-.18,.18),(-.18,.18),(.22,3.),(.22,3.),(-.35,.26)]
        results=[]
        for order in (-1,1):
            for ini in starts:
                def constraint(v):return self.calc(v[:6],k,order).ravel()-v[-1]
                fun=lambda v:-v[-1]+.00012*np.sum(v[:6]**2)
                init=np.r_[ini,min(.05,max(-.34,self.calc(ini,k,order).min()))]
                sol=minimize(fun,init,method='SLSQP',bounds=bounds,constraints=[dict(type='ineq',fun=constraint)],
                             options=dict(maxiter=115,ftol=2e-8))
                coeff=np.r_[sol.x[:6],order]
                margin=float(self.calc(coeff[:6],k,order).min())
                results.append(dict(margin=margin,controls=coeff.tolist(),success=bool(sol.success),nfev=int(sol.nfev)))
            if max(v['margin'] for v in results)>target:break
        return max(results,key=lambda v:v['margin']),results


def material(world,y,u,parent):
    length=world.L
    P,Q=world.P,world.Q
    A,Z=P.material(u);B,W=Q.material(u)
    init=prior.build.marking.controls(A,B,length);zz=prior.build.marking.controls(Z,W,length)
    rows=[];jmin=1e20;inv_error=0.;zprogress=1e20
    for x in y:
        def state(arr):
            return np.stack([fac*(motion.old.G.basis(np.array([x]),5,i)@arr[:,j,:])[0]/length**i
                             for i,j,fac in ((0,0,1),(1,0,1),(0,1,1),(2,0,1),(1,1,1),(0,2,2))])
        angle=state(init);height=state(zz);p=angle[0]
        low=np.zeros_like(u);high=np.full_like(u,length);a=np.full_like(u,length*x)
        for _ in range(18):
            F=world.paired(a,p);diff=F[0,:,2]-height[0]
            if max(abs(diff))<2e-11:break
            low=np.where(diff<0,a,low);high=np.where(diff>=0,a,high)
            v=a-diff/np.maximum(F[1,:,2],1e-10)
            a=np.where((v>=low)&(v<=high),v,(low+high)/2)
        if x==0:a.fill(0.)
        if x==1:a.fill(length)
        F=world.paired(a,p);b=F[:,:,2];inv_error=max(inv_error,float(max(abs(b[0]-height[0]))))
        if min(b[1])<=1e-8:raise ValueError('The physical height ceased to be invertible')
        zprogress=min(zprogress,float(b[1].min()))
        aa=np.empty_like(height);aa[0]=a
        for i in (1,2):aa[i]=(height[i]-b[2]*angle[i])/b[1]
        for i,j,idx in ((1,1,3),(1,2,4),(2,2,5)):
            aa[idx]=(height[idx]-b[2]*angle[idx]-b[3]*aa[i]*aa[j]-b[4]*(aa[i]*angle[j]+aa[j]*angle[i])
                     -b[5]*angle[i]*angle[j])/b[1]
        jmin=min(jmin,float(min(aa[1]*angle[2]-aa[2]*angle[1])))
        rows.append(prior.pull(F,aa,angle))
    return np.stack(rows,axis=1),dict(minimum_material_determinant=jmin,maximum_inverse_height_residual=inv_error,
                  minimum_physical_height_rate=zprogress)
