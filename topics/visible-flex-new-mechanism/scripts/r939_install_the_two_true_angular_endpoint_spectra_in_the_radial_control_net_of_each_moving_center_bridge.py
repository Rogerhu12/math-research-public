"""Install dense measured position, slope and acceleration spectra on six full radial endpoint controls of a horizontal center bridge."""
import numpy as np
from scipy.interpolate import BSpline
import r939_invert_a_center_bridge_and_evaluate_its_outer_parallel_as_one_physical_height_and_bearing_surface as outer
P=outer.p
class Basis(P.Basis):
    def __init__(self,lo,hi,n,left,right,angles=512,modes=96):
        super().__init__(lo,hi,10,n)
        self.t=np.r_[[0.]*6,[.012,.042,.095,.165,.26,.38,.5,.62,.74,.835,.905,.958,.988],[1.]*6]
        self.nr=len(self.t)-6;self.rad=BSpline(self.t,np.eye(self.nr),5)
        self.greville=np.array([self.t[i+1:i+6].mean() for i in range(self.nr)]);self.zg=lo+self.span*self.greville
        self.D1=np.diff(np.eye(self.nr),axis=0)*5/((self.t[6:-1]-self.t[1:-6])*self.span)[:,None]
        self.D2=4*np.diff(self.D1,axis=0)/((self.t[6:-2]-self.t[2:-6])*self.span)[:,None]
        self.idx=np.r_[np.arange(3),np.arange(self.nr-3,self.nr)];self.free=np.arange(3,self.nr-3)
        u=2*np.pi*np.arange(angles)/angles
        self.freq=2*np.arange(modes//2+1);self.coeff=np.zeros((self.nr,len(self.freq)))
        src=np.vstack([d.section(np.full_like(u,z),u)[:3] for z,d in ((lo,left),(hi,right))])
        hat=np.fft.rfft(src,axis=1).real[:,self.freq]/angles;hat[:,1:]*=2
        B=np.stack([self.rad(x,j)/self.span**j for x in (0.,1.) for j in range(3)])[:,self.idx]
        self.coeff[self.idx]=np.linalg.solve(B,hat)
        self.error=np.max(abs(hat@np.cos(self.freq[:,None]*u)-src),axis=1)
    def fixed(self,z,u):
        x=(z-self.z0)/self.span;phi=u[:,None]*self.freq
        a=np.cos(phi);d=-np.sin(phi)*self.freq;b=a*(1-self.freq**2)
        R=[(self.rad(x,j)/self.span**j)@self.coeff for j in range(3)]
        s=lambda Q,V:np.einsum('ij,ij->i',Q,V)
        return np.stack((s(R[0],a),s(R[1],a),s(R[2],a),s(R[0],d),s(R[1],d),s(R[0],b)))
    def evaluate(self,C,z,u):
        return super().evaluate(C,z,u)+self.fixed(z,u)
    def actual_controls(self,C,z,u):return self.evaluate(C,z,u)
    def old(self,C,z,u):return super().evaluate(C,z,u)
