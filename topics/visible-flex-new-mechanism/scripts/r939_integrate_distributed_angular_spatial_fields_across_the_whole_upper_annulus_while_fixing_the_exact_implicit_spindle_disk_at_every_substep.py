"""Implicit-midpoint ambient maps fix the true cap itself and can move free points at the same height and radius."""
import numpy as np
from scipy.special import ellipeinc
import r939_transport_the_whole_polar_spindle_by_unconditionally_invertible_transverse_shears_which_translate_the_true_upper_cap_rigidly as old
import r939_change_actual_horizontal_section_widths_and_vertical_material_heights_by_globally_invertible_conditional_dilations_and_two_fixed_plane_flows as generic
import r939_move_material_points_inside_the_polar_shell_by_a_spatial_displacement_that_vanishes_exactly_on_the_complete_spindle_cap as barrier


class Flow(generic.Displacement):
    def __init__(self,theta,tilt,cap,op):
        self.r=old.Shear(theta,cap,dict(op,lower=.095));self.cap=cap;self.op=op
        self.r.low=op['lower']
        if op['top']-self.r.low<.15:raise ValueError('The upper and lower field supports overlap incorrectly')
        self.r.high=op['top'];self.n=self.r.n
        self.e=np.r_[np.cos(tilt)*self.r.e[:2],np.sin(tilt)]
        self.size=self.r.size-1
        self.steps=int(op['midpoint_steps'])
    def cut(self,X,order):
        f=np.ones(len(X));g=np.zeros((len(X),3));H=np.zeros((len(X),3,3))
        ids=np.flatnonzero(np.linalg.norm(X-self.cap['pole'],axis=1)<self.cap['S']*self.cap['cut']+self.op['external_width'])
        if len(ids):
            f[ids],g[ids],H[ids]=barrier.gate(X[ids],self.cap,self.op['delta'],self.op['external_width'],self.op['soft_radius'])
        return f,g,H
    def linear(self,X,order):
        v=[p[:,:-1] for p in self.r.table(X,order)];f,d,h=self.cut(X,order);ez=np.array([0.,0.,1.])
        g=v[1][:,:,None]*ez+v[2][:,:,None]*self.n
        H=None
        if order==2:
            orig=(v[3][:,:,None,None]*np.outer(ez,ez)+v[4][:,:,None,None]*(np.outer(ez,self.n)+np.outer(self.n,ez))
                  +v[5][:,:,None,None]*np.outer(self.n,self.n))
            H=f[:,None,None,None]*orig+v[0][:,:,None,None]*h[:,None,:,:]+g[:,:,:,None]*d[:,None,None,:]+d[:,None,:,None]*g[:,:,None,:]
        return f[:,None]*v[0],f[:,None,None]*g+v[0][:,:,None]*d[:,None,:],H

    def scalar(self,X,c,order):
        v=[p[:,:-1]@c for p in self.r.table(X,order)];f,d,h=self.cut(X,order);val=v[0]
        z=np.array([0.,0.,1.]);g=v[1][:,None]*z+v[2][:,None]*self.n
        H=None
        if order==2:
            orig=(v[3][:,None,None]*np.outer(z,z)+v[4][:,None,None]*(np.outer(z,self.n)+np.outer(self.n,z))+v[5][:,None,None]*np.outer(self.n,self.n))
            H=f[:,None,None]*orig+val[:,None,None]*h+g[:,:,None]*d[:,None,:]+d[:,:,None]*g[:,None,:]
        return f*val,f[:,None]*g+val[:,None]*d,H

    def bound(self,c):
        L=self.r.high-self.r.low;k=self.r.rad.t;deg=self.r.rad.k;nc=len(k)-deg-1
        C=np.zeros((nc,2*self.r.modes+1));C[3:-3]=c.reshape(self.r.nrad,-1)
        amp=float(np.max(abs(C).sum(axis=1)))
        derivative=np.diff(C,axis=0)*deg/(L*(k[deg+1:nc+deg]-k[1:nc]))[:,None]
        zg=float(np.max(abs(derivative).sum(axis=1)))
        angular=(self.r.freq*np.r_[0,np.repeat(np.arange(1,self.r.modes+1),2)])
        sg=float(np.max(abs(C*angular).sum(axis=1)))
        h=.944
        gate_bound=(1+h/np.sqrt(1-h*h))/self.op['delta']+3.75/self.op['external_width']
        # Exact ideal axes obey e.n=0; retain their computed dot product as well.
        return amp,gate_bound*amp*np.linalg.norm(self.e)+abs(self.e[2])*zg+abs(self.e@self.n)*sg

    def finite(self,X,c):
        active=(X[:,2]>self.r.low)&(X[:,2]<self.r.high)
        if not np.all(active):
            p=np.zeros(len(X));grad=np.zeros_like(X);H=np.zeros((len(X),3,3))
            if np.any(active):p[active],grad[active],H[active]=self.finite(X[active],c)
            return p,grad,H
        if not np.any(c):return np.zeros(len(X)),np.zeros_like(X),np.zeros((len(X),3,3))
        amp,B=self.bound(c);dt=1/self.steps
        if .5*dt*B>=self.op['midpoint_margin']:raise ValueError('Global midpoint monotonicity is not certified by the chosen coefficient bound')
        # All substeps translate in the same direction: propagate one scalar ambient jet.
        p=np.zeros(len(X));grad=np.zeros_like(X);H=np.zeros((len(X),3,3));I=np.eye(3)
        for _ in range(self.steps):
            A=X+p[:,None]*self.e
            u,g,_=self.scalar(A,c,1);v=dt*u;lo=np.full(len(v),-dt*amp-1e-15);hi=-lo
            for j in range(12):
                Q=A+.5*v[:,None]*self.e;f,g,_=self.scalar(Q,c,1);gap=v-dt*f
                if abs(gap).max()<2e-13:break
                lo=np.where(gap<0,v,lo);hi=np.where(gap>0,v,hi)
                nv=v-gap/(1-.5*dt*(g@self.e))
                v=np.where((nv>=lo)&(nv<=hi),nv,.5*(lo+hi))
            Q=A+.5*v[:,None]*self.e;fv,g,h=self.scalar(Q,c,2)
            if np.max(abs(v-dt*fv))>9e-13:raise ArithmeticError('Unresolved implicit midpoint root')
            den=1-.5*dt*(g@self.e)
            gp=dt*g/den[:,None];M=I+.5*self.e[None,:,None]*gp[:,None,:]
            Hp=dt*(M.transpose(0,2,1)@h@M)/den[:,None,None]
            J=I+self.e[None,:,None]*grad[:,None,:];factor=1+gp@self.e
            H=J.transpose(0,2,1)@Hp@J+factor[:,None,None]*H
            grad=np.einsum('nd,ndk->nk',gp,J)+grad;p+=v
        return p,grad,H
