"""Interpolate the complete c9cfd21 material chart as a donor on native (t,u)."""
import numpy as np
from scipy.interpolate import RectBivariateSpline,CubicSpline
from bbc97128_polar_conformal import Polar
from c9e73f4a_conformal_exchange import transfer
from c9e73f4a_constructive_mixed_cone import ray,basis,rails,lift


class NativeDonor:
    def __init__(self,source,shape,field,state,nt=159,nq=129,levels=401):
        _,g=transfer(source,shape);p=Polar(g,32,4);p.coeff=np.load(field,allow_pickle=False)
        z=np.load(state,allow_pickle=False)
        c=ray.RayChart(g,p,nt,nq,3,11);c.radial_fraction=np.linspace(0,1,levels)
        guide=dict(xi=z['guide_xi'],s=z['guide_s'],L=z['guide_L']);leaf=z['leaf'];L=float(guide['L'])
        if len(leaf)!=22:raise ValueError('expected the original c9cfd21 material chart')
        lf=lift(z['lambda_cosine'],c.q);F=rails(c,z['z'],lf,p,leaf,guide)
        # Reconstruct the very same native latitude expression before its inverse level interpolation.
        amp,dt,*_=c.amplitudes(z['z'],lf);X,T,*_=c.X
        v=np.linalg.norm((1+amp[...,None])*T+dt[...,None]*X,axis=-1);A=ray.integrate(v,c.t);A=A[-1:]-A
        t=c.t[:,None];q=c.q;s0=A-(1-10*t**3+15*t**4-6*t**5)*(A[0]-L)
        H=CubicSpline(guide['xi'],guide['s'],bc_type=((2,0.),'natural'))
        def cut(a):
            a=np.clip(a,0,1);return a**3*(10-15*a+6*a*a)
        blend=cut(t/.022)*cut((.99-t)/.05)*(np.cos(t*np.arange(4)*np.pi)@leaf[:4,None])
        s=s0+blend*(H(c.xi)-s0)
        wave=np.cos(2*np.arange(1,7)[:,None]*q)
        rr=np.arange((len(leaf)-4)//6);s+=(4*t*(1-t))**3*((2*t-1)**rr)@(leaf[4:].reshape(-1,6)@wave)
        x=c.radial_fraction;nr=int(z['nr']);nm=int(z['nm']);ph=z['phase'];B=basis(x,nr)[0];n=B.shape[1]
        k=2*np.arange(1,nm+1);dc=np.cos(np.pi*x[:,None]*np.arange(4))@ph[-4:]
        theta=(1-dc[:,None])*F[6]+dc[:,None]*q+(B@ph[:n*nm].reshape(n,nm))@np.sin(k[:,None]*q)
        self.U=RectBivariateSpline(c.t,q,c.u);self.v=RectBivariateSpline(c.t,q,s/L)
        self.theta=RectBivariateSpline(x,q,theta);self.nr=nr;self.hg=ph[n*nm:n*(nm+1)]
        self.E=CubicSpline(z['x'],np.log(z['E']),bc_type=((1,0.),(1,0.)))
        self.G=CubicSpline(z['x'],np.log(z['G']),bc_type=((1,2*L/g.rho),(1,0.)))

    def at(self,t,u):
        """Broadcast paired native station arrays on one whole closed quadrant."""
        t,u=np.broadcast_arrays(np.asarray(t,float),np.asarray(u,float));shape=t.shape;t=t.ravel();u=u.ravel()
        if np.any((t<0)|(t>1)|(u<0)|(u>np.pi/2)):raise ValueError('native quadrant range')
        q=u.copy()
        for _ in range(14):
            err=self.U.ev(t,q)-u;du=self.U.ev(t,q,dy=1)
            if np.min(du)<=0:raise ValueError('interpolated ray inverse folded')
            if np.max(abs(err),initial=0)<2.e-13:break
            q=np.clip(q-err/du,0,np.pi/2)
        if np.max(abs(self.U.ev(t,q)-u),initial=0)>2.e-11:raise ArithmeticError('native inverse did not settle')
        qu=1/self.U.ev(t,q,dy=1);qt=-self.U.ev(t,q,dx=1)*qu
        v=np.clip(self.v.ev(t,q),0,1);vq=self.v.ev(t,q,dy=1)
        vt=self.v.ev(t,q,dx=1)+vq*qt;vu=vq*qu;th=self.theta.ev(v,q)
        thv=self.theta.ev(v,q,dx=1);thq=self.theta.ev(v,q,dy=1)
        ht=thv*vt+thq*qt;hu=thv*vu+thq*qu
        h=1+basis(v,self.nr)[0]@self.hg
        result=dict(v=v,theta=th,v_t=vt,v_u=vu,theta_t=ht,theta_u=hu,
                    A=np.exp(self.E(v)),R=np.exp(self.G(v)/2)/h,det=vt*hu-vu*ht)
        return {k:value.reshape(shape) for k,value in result.items()}
