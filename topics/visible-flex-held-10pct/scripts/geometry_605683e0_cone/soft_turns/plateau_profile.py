"""A material shoulder whose steep final cone lasts 0.065, ending at the chosen regular disk."""
import math

import numpy as np
from protected_profile import K, ProtectedTurns
from turn_profile import NODES,WEIGHTS


class PlateauTurns(ProtectedTurns):
    family="R138-protected-negative-plateau-v1"
    intermediate_angle=-1.
    final_duration=.065

    def __init__(self,peak,cut,caps):
        up,down=map(float,caps);self.cut=float(cut["radius"])
        last=-math.atan2(1.,float(cut["backgroundSlope"]))
        mid=self.intermediate_angle
        if not (.10<peak<math.asin(K)-1e-5 and last<mid<0. and 0<up<=3. and 0<down<=2.65):
            raise FloatingPointError("Invalid protected meridian parameters")
        if cut["backgroundSecond"]!=0:raise ValueError("The terminal disk is not conical to second order")
        tau=math.asin(math.sin(peak)/K);self.end_tau=tau
        self.protect_duration=tau/(.9*up)
        self.protect_loss_floor=tau/math.sqrt(K*up*(1+K*self.protect_duration))
        pieces=[];length=0.;radius=1.

        def turn(lo,hi,bound,weight):
            nonlocal length,radius
            dur=abs(hi-lo)/(.9*bound);rate=math.copysign(bound,hi-lo);ang=lo
            for width,speed,acc in ((.1*dur,0.,rate/(.1*dur)),(.8*dur,rate,0.),(.1*dur,rate,-rate/(.1*dur))):
                pieces.append((length,radius,ang,speed,acc))
                u=width*NODES
                radius+=width*weight*float(np.sin(ang+u*(speed+.5*acc*u))@WEIGHTS)
                ang+=width*(speed+.5*acc*width);length+=width
            if abs(ang-hi)>2e-14:raise ArithmeticError("Different terminal angle")
        turn(0.,tau,up,K)
        turn(peak,mid,down,1.)
        pos=len(pieces);start=length;r0=radius
        turn(mid,last,down,1.)
        vm=math.sin(mid);ve=math.sin(last)
        wait=(self.cut-ve*self.final_duration-radius)/vm
        if wait<=0:raise FloatingPointError("The regular disk leaves no physical intermediate cone")
        self.intermediate_duration=wait
        pieces[pos:]=[(s+wait,r+wait*vm,ang,v,ac) for s,r,ang,v,ac in pieces[pos:]]
        pieces.insert(pos,(start,r0,mid,0.,0.))
        radius+=wait*vm;length+=wait
        pieces.append((length,radius,last,0.,0.))
        self.last_angle=last;self.end=length+self.final_duration;self.join=self.end-.05
        if abs(radius+ve*self.final_duration-self.cut)>4e-15 or self.join<=length:
            raise ArithmeticError("The true terminal cone misses its intended metric or native bridge")
        self.pieces=np.array(pieces)
        self.breaks=np.r_[self.pieces[:,0],self.join,self.end]
