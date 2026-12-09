"""The terminal balls protect the ten registered witnesses and the two feet
of the proved terminal chord. The variable common tensor is a spatially
positive partition of symmetric controls in the previous metric frame.
"""
from fractions import Fraction
import json
import numpy as np
from flint import arb,ctx
from true_changed_terminal_and_parallel_motion import qa,ev

def witness_balls(p):
    ctx.prec=180
    a=np.load(p/'five_actual_world_sections_per_segment_with_a_positive_material_dependent_denominator.npz')
    k=np.load(p/'actual_world_endpoint_strains_curvature_pressure_and_the_registered_endpoint_mean.npz')
    v=np.load(p/'true_area_preserving_parallel_torus_schedule_and_one_positive_common_density.npz')
    f=json.loads((p/'globally-bounded-initial-and-terminal-areas-of-the-direct-cartesian-torus.json').read_text())
    g=json.loads((p/'accurate_real_area_and_certified_surviving_focal_and_ball_ratios_on_actual_positive_pairs.json').read_text())
    A0=arb(g['initial_area'][0]).union(arb(g['initial_area'][1]))
    area=arb('14.81202073239').union(arb('14.81256167864'))
    mean=arb('23.23671535277').union(arb('23.25784037636'))
    s=(A0/area).sqrt();d=qa(v['offset'][-1]);w=1/(1-2*d*mean/(s*area)).sqrt()
    fields=[(int(j),c,u,h,n,z) for j,c,u,h,n,z in zip(k['kind'],k['center'],k['axis'],k['width'],k['direction'],v['reference_controls'][-1]) if z!=0]
    labels=f['exact_material_labels']+a['raw_chord_labels'].tolist()
    center=[];rad=[]
    for label in labels:
        Y,N=ev(a['controls'][-1],int(a['denominator']),label,fields)
        P=[(s*y+d*n)*w for y,n in zip(Y,N)]
        q=np.array([float(y.mid()) for y in P])
        # Seven previous moving steps, four new normal steps, and the
        # subsequent terminal parallel, all before any new overall dilation.
        e=sum((y-qa(x))**2 for x,y in zip(q,P))
        # An upper endpoint is used before sqrt at an interval crossing zero.
        r=arb(e.upper()).sqrt()+arb('0.00396875001')+arb('0.0013501')+arb('0.000391')
        R=float(np.nextafter(float(r.upper()),np.inf))
        if not r<qa(R):raise ArithmeticError('upward ball conversion')
        center.append(q);rad.append(R)
    return np.array(center),np.array(rad)

def anchors_clear(c,width,centers,radii):
    z=lambda t:Fraction(float(t))
    return all(sum((z(x)-z(y))**2 for x,y in zip(c,o))>(z(width)+z(r))**2
               for o,r in zip(centers,radii))

class Tensor:
    def __init__(self,q,shape=(9,11)):
        self.shape=shape
        parts=[]
        for i,n in enumerate(shape):
            D=q[:,i,None]-np.arange(n)/n
            b=np.exp((n/2.7)**2*(np.cos(2*np.pi*D)-1));parts.append(b/b.sum(axis=1,keepdims=True))
        self.B=(parts[0][:,:,None]*parts[1][:,None,:]).reshape(len(q),-1)
        self.n=self.B.shape[1]
    def unscaled(self,c):
        x=self.B@c.reshape(self.n,3)
        z=np.empty((len(x),2,2));z[:,0,0]=1+x[:,0];z[:,1,1]=1+x[:,2]
        z[:,0,1]=z[:,1,0]=x[:,1]
        return z
    def point(self,c,h):
        z=self.unscaled(c)
        return np.linalg.inv(np.linalg.cholesky(h*z))
    def area(self,c,Q,A):
        z=self.unscaled(c)
        rho=np.sqrt(np.linalg.det(z))/np.linalg.det(Q)
        norm=A/rho.mean()
        u=np.linalg.inv(z);v=np.stack((u[:,0,0],2*u[:,0,1],u[:,1,1]),axis=-1)
        derivative=-(self.B.T@(rho[:,None]*v)/(2*rho.sum())).ravel()
        return norm,derivative
    def row(self,i,v,lam,norm,dlognorm):
        u=np.array([v[0]**2,2*v[0]*v[1],v[1]**2])
        return -lam*(dlognorm+(self.B[i,:,None]*u).ravel()*norm)
