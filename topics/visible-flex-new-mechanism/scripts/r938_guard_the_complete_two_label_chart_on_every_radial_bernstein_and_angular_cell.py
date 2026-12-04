"""A local-in-cells, whole-annulus certificate for both actual forward labels.
The previous norm<.9 sufficient condition is retained only as a diagnostic.
Strict radial derivative and positive determinant imply the global inverse by
first solving q(x,u) at fixed u, then its strictly increasing angular circle map.
"""
import numpy as np
from scipy.interpolate import BSpline
from r938_use_two_forward_material_labels_and_their_exact_inverse_two_jets_on_a_complete_world import Labels

class CellLabels(Labels):
    def __init__(self,q,u,c):
        super().__init__(q,u,c);self.c=c
        total=len(self.knots)-6;B=BSpline(self.knots,np.eye(total)[:,3:-3],5,extrapolate=False)
        original=np.unique(self.knots);subdiv=c['radial_guard_subdivisions']
        knots=np.unique(np.concatenate([np.linspace(a,b,subdiv+1) for a,b in zip(original[:-1],original[1:])]))
        for z in knots[1:-1]:
            amount=5-int(np.sum(B.t==z))
            if amount>0:B=B.insert_knot(z,amount)
        self.control=np.array([B.c[5*i:5*i+6] for i in range(len(knots)-1)])
        self.derivative=5*np.diff(self.control,axis=1)/np.diff(knots)[:,None,None]
        count=c['angular_guard_cells'];self.centres=2*np.pi*(np.arange(count)+.5)/count;self.radius=np.pi/count
        out=[];out1=[]
        out.append(np.ones(count));out1.append(np.zeros(count))
        for k in range(1,c['label_angular_modes']+1):
            out.extend((np.cos(k*self.centres),np.sin(k*self.centres)))
            out1.extend((-k*np.sin(k*self.centres),k*np.cos(k*self.centres)))
        self.A=np.stack(out,axis=1);self.A1=np.stack(out1,axis=1)
    def interval(self,D,radial,angular):
        base=self.derivative if radial else self.control
        C=np.einsum('sbr,rac->sbac',base,D)
        V=np.einsum('sbac,ta->sbtc',C,self.A1 if angular else self.A)
        frequency=self.freq**(angular+1)
        err=np.sum(abs(C)*frequency[None,None,:,None],axis=2)*self.radius
        err+=2e-11*(1+np.sum(abs(C),axis=2))
        lo=np.min(V-err[:,:,None,:],axis=1);hi=np.max(V+err[:,:,None,:],axis=1)
        return lo,hi
    def guard(self,D):
        out=super().guard(D)
        Lx,Hx=self.interval(D,1,0);Lu,Hu=self.interval(D,0,1)
        qx=(1+Lx[:,:,0],1+Hx[:,:,0]);au=(1+Lu[:,:,1],1+Hu[:,:,1])
        qu=(Lu[:,:,0],Hu[:,:,0]);ax=(Lx[:,:,1],Hx[:,:,1])
        diagonal=np.minimum.reduce([a*b for a in qx for b in au])
        cross=np.maximum.reduce([a*b for a in qu for b in ax])
        det=diagonal-cross
        qlo=float(qx[0].min());alo=float(au[0].min());dlo=float(det.min())
        out.update(guard_kind='whole_radial_Bernstein_and_angular_cells',
            radial_derivative_lower=qlo,angular_derivative_lower=alo,determinant_lower=dlo,
            radial_spans=len(self.control),angular_cells=len(self.centres),
            admissible=bool(qlo>self.c['minimum_label_radial_derivative'] and alo>self.c['minimum_label_angular_derivative']
                and dlo>self.c['minimum_label_determinant']))
        return out
