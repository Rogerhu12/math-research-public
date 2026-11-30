"""First positive turn in the protected material-cone angle, then a compact negative turn."""
import math
import numpy as np
from turn_profile import NODES, WEIGHTS

K=.55
class ProtectedTurns:
    def __init__(self,peak,cut,caps):
        budget,down=map(float,caps)
        if min(budget,down)<=0 or budget>3 or down>2.65:
            raise ValueError("Invalid protected turn controls")
        self.cut=float(cut["radius"])
        last=-math.atan2(1.,float(cut["backgroundSlope"]))
        if not (.10<peak<math.asin(K)-1e-5) or cut["backgroundSecond"]!=0:
            raise FloatingPointError("Positive meridian peak left the regular protected-angle chart")
        tau=math.asin(math.sin(peak)/K)
        self.end_tau=tau
        self.protect_duration=tau/(.9*budget)
        self.protect_loss_floor=tau/math.sqrt(K*budget*(1+K*self.protect_duration))
        pieces=[];length,r=0.,1.
        for first,(lo,hi,cap) in enumerate(((0.,tau,budget),(peak,last,down))):
            sg=1 if hi>lo else -1
            duration=abs(hi-lo)/(.9*cap);angle=lo
            for width,rate,acc in ((.1*duration,0.,sg*cap/(.1*duration)),(.8*duration,sg*cap,0.),(.1*duration,sg*cap,-sg*cap/(.1*duration))):
                pieces.append((length,r,angle,rate,acc))
                u=width*NODES
                v=np.sin(angle+u*(rate+.5*acc*u))
                if first==0:v*=K
                r+=width*float(v@WEIGHTS)
                angle+=width*(rate+.5*acc*width)
                length+=width
            if abs(angle-hi)>1e-13:raise ArithmeticError("Incorrect protected meridian end angle")
        self.pieces=np.asarray([*pieces,(length,r,last,0.,0.)])
        self.last_angle=last
        self.end=length+(self.cut-r)/math.sin(last)
        self.join=self.end-.05
        if self.join<=length:raise FloatingPointError("Protected turn lost its genuine end cone")
        self.breaks=np.r_[self.pieces[:,0],self.join,self.end]

    def profile(self,s):
        s=np.atleast_1d(np.asarray(s,float))
        i=np.clip(np.searchsorted(self.pieces[:,0],s,side="right")-1,0,len(self.pieces)-1)
        s0,r,a,v,ac=self.pieces[i].T
        u=s-s0;d=u[:,None]*NODES
        angle=a+u*(v+.5*ac*u)
        angles=a[:,None]+d*(v[:,None]+.5*ac[:,None]*d)
        weight=np.where(i<3,K,1.)
        return r+u*weight*(np.sin(angles)@WEIGHTS),weight*np.sin(angle),weight*np.cos(angle)*(v+ac*u)
