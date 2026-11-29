"""Wide R854 controls with one polar half-turn and the genuine .47 translated chord."""
import numpy as np
import density_lip_controls as previous

L=.82
H=.47
YMAX=previous.YMAX
size=previous.size
lift=previous.lift
radial=previous.radial
quadrature=previous.quadrature
base_angles=previous.base_angles


class Angles(previous.Angles):
    def __init__(self,s,theta,word,derivative):
        phi,phis,eta,etas=base_angles(s,theta)
        u,v,q=np.moveaxis(word,-1,0)
        us,vs,_=np.moveaxis(derivative,-1,0)
        a=np.tanh(u);ap=1-a*a
        b=np.tanh(np.arctanh(eta/YMAX)+v);bp=1-b*b
        self.log_base=2.4*np.tanh(q)
        self.log_der=2.4*(1-np.tanh(q)**2)
        self.phi=phi+.5*np.sin(2*phi)*a
        self.eta=YMAX*b
        self.phis=phis*(1+np.cos(2*phi)*a)+.5*np.sin(2*phi)*ap*us
        speed=etas/(YMAX*(1-(eta/YMAX)**2))+vs
        self.etas=YMAX*bp*speed
        self.pu=.5*np.sin(2*phi)*ap
        self.psu=phis*np.cos(2*phi)*ap-np.sin(2*phi)*a*ap*us
        self.ev=YMAX*bp
        self.esv=-2*YMAX*b*bp*speed
        P=self.phi;E=self.eta
        self.T=np.stack((np.cos(P),np.sin(P)*np.cos(E),np.sin(P)*np.sin(E)),axis=-1)
        self.tp=np.stack((-np.sin(P),np.cos(P)*np.cos(E),np.cos(P)*np.sin(E)),axis=-1)
        self.te=np.stack((0*P,-np.sin(P)*np.sin(E),np.sin(P)*np.cos(E)),axis=-1)
        self.ts=self.tp*self.phis[...,None]+self.te*self.etas[...,None]
        self.speed=np.sqrt(self.phis**2+(np.sin(P)*self.etas)**2+1e-10)
        self.kp=np.sin(P)*np.cos(P)*self.etas**2/self.speed
        self.kps=self.phis/self.speed
        self.kes=np.sin(P)**2*self.etas/self.speed


def clock(t):
    v,vp,vpp=previous.clock(t)
    factor=(L-1)/(previous.L-1)
    return t+factor*(v-t),1+factor*(vp-1),factor*vpp
