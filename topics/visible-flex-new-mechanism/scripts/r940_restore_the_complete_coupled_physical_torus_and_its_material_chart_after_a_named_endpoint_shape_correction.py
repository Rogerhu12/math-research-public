"""Restore the measured coupled torus, keeping its registered and unregistered evaluations explicit."""
from pathlib import Path
import json
import numpy as np
from canonical_endpoint_adjust import Saved
from canonical_joint_normal import Station,SH,at_coeff,B
from return_jets import Retract
import geometry as E


class CoupledPhysicalWorld:
    def __init__(self,p,which):
        self.p=Path(p);self.model=Saved(self.p);self.cap=self.model.cap
        self.correction=None
        if which=='verified_endpoint_compensation':
            row=json.loads((self.p/'whole-physical-and-registered-metric-after-compact-transverse-endpoint-correction.json').read_text())
            if not row['complete_sampled_pass']:raise ArithmeticError('physical endpoint compensation failed its actual held checks')
            data=np.load(self.p/'actual-two-endpoint-world-correction-on-the-saved-coupled-one-sixteenth.npz')
            self.correction=data['coefficients'];self.width=float(data['width'])
            self.accepted=row
        elif which=='coupled_one_sixteenth':
            self.accepted=self.model.rows[self.model.ind]
        else:raise ValueError('a named physical source is required')
        self.name=which;self.frames={}

    def frame(self,t):
        t=float(t)
        if t not in self.frames:
            c=self.model.step*at_coeff(t,self.model.ts,self.model.coeff)
            if self.correction is not None:
                w=np.maximum(0.,1-(np.array([t,1-t])/self.width)**2)**3
                c+=np.einsum('j,jxyk->xyk',w,self.correction)
            st=Station(self.model.world,t)
            V=E.Basis(st.Z,*SH,2).jets(c)
            repaired,res,_=st.op.return_to_target(st.W+V,B,1.)
            self.frames[t]=(c,repaired,float(np.max(abs(res))))
        return self.frames[t]

    def jets(self,t,z):
        c,repaired,_=self.frame(t)
        raw=self.model.world.jets(t,z)+E.Basis(z,*SH,2).jets(c)
        return Retract(raw,B,1.).apply(repaired)

    def registered(self,t,z):
        q,J=self.model.chart(t,z);W=self.jets(t,q)
        return W[:,0],J.swapaxes(1,2)@W[:,1:3]
