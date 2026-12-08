"""Exact saved s=.70 joint quartic world and the registered tensors, with the old normal serving as an independent physical basis."""
import numpy as np
from covector_world import World,array,product
from covector_rows import frame
from fixed_mark_charts import increment,clock
from return_jets import Retract,PeriodAreaReturn,jet
from harmonic_world import grid

class ReturnedWorld:
    def __init__(self,old,t,b,ac,layers,C,step=.70):
        self.old=old;self.t=t;self.b=b;self.ac=ac;self.layers=layers;self.C=C;self.step=step
        self.h=sum(v*C[j,2] for j,v in clock(t,len(C)))
        sh=(59,69);z=grid(*sh,.25).reshape(-1,2);W,V=self.old_displacement(z,self.h)
        self.op=PeriodAreaReturn(W,V,old.form.b,old.scale,sh)
        self.coeff,self.res,_=self.op.return_to_target(W+step*self.op.V,old.form.b,old.scale)
    def old_displacement(self,z,h):
        W=self.old.jets(z);a=self.b.jets(z);f={i:x@h[:,None] for i,x in a.items()}
        return array(W),array(product(frame(W)[2],f))
    def fields(self,z):
        Y,V=self.old_displacement(z,self.h);_,extra=Retract(Y,self.old.form.b,self.old.scale).apply(np.zeros(6),self.op.cdir[:,None])
        return Retract(Y+self.step*(V+extra[0]),self.old.form.b,self.old.scale).apply(self.coeff)
    def jets(self,z,third=False):return jet(self.fields(z))
    def chart(self,z):
        J=np.tile(np.eye(2),(len(z),1,1))
        for s,c in self.layers:z,J=increment(z,J,self.t,c,self.b,self.ac,float(s))
        return increment(z,J,self.t,self.C[:,:2],self.b,self.ac,self.step)
    def dg(self,z,T=None):
        if T is None:T=self.fields(z)[:,1:3]
        W=self.old.jets(z);N=frame(W)[2];d=np.stack([N[1,0],N[0,1]],axis=1);F=self.b.jets(z)
        P=F[0,0];D=np.stack([F[1,0],F[0,1]],axis=1)
        TN=np.einsum('pai,pi->pa',T,N[0,0]);Td=T@d.swapaxes(-1,-2)
        a=Td[:,:,:,None]*P[:,None,None,:]+TN[:,:,None,None]*D[:,None,:,:]
        return a+a.swapaxes(1,2)
