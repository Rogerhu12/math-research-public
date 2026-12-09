"""A closed physical torus with explicit forward world splines and positive-time interpolation of the saved physical coefficients."""
from pathlib import Path
import numpy as np
import geometry as E
from normal_density import transform
from return_jets import Retract
from canonical_joint_normal import at_coeff,B
from harmonic_world import pull
from simultaneous_material import chart as registered_shear


def compose(W,J):
    """Return the physical six-jet of W evaluated at the two-component jet J, in raw coordinates."""
    T=J[:,1:3]@W[:,1:3]
    L=J[:,[3,4,4,5]].reshape(-1,2,2,2)
    H=W[:,[3,4,4,5]].reshape(-1,2,2,3)
    C=np.einsum('pia,pabk,pjb->pijk',J[:,1:3],H,J[:,1:3],optimize=True)+np.einsum('pija,pak->pijk',L,W[:,1:3])
    return np.stack([W[:,0],T[:,0],T[:,1],C[:,0,0],C[:,0,1],C[:,1,1]],axis=1)


class ForwardTorus:
    def __init__(self,path,step_index):
        p=Path(path)
        self.data=dict(np.load(p/'complete-physical-forward-parameter-frames-at-all-newly-validated-torus-times.npz'))
        members=('new-common-density-and-returned-physical-torus-direction.npz',
                 'common-period-and-area-released-time-local-shape-direction.npz',
                 'actual-local-cartesian-shape-direction-and-entire-spatial-comparison-target.npz')
        member=next(n for n in members if (p/n).exists())
        self.direction=dict(np.load(p/member))
        self.physical_direction_member=member
        self.t=self.data['times'];self.j=int(step_index);self.h=float(self.data['steps'][self.j])
        self.selected=self.data['physical_returns'][self.j]
        self.cap=float(self.direction['cap']*(1+self.h*self.direction['relative_cap']))
        self.cached={}

    def coefficients(self,t):
        if t not in self.cached:
            j=int(np.clip(np.searchsorted(self.t,t,side='right')-1,0,len(self.t)-2))
            x=(t-self.t[j])/(self.t[j+1]-self.t[j]);a=x*x*(3-2*x)
            def blend(arr):return (1-a)*arr[j]+a*arr[j+1]
            keys=('core','chart','shift','first_mobius','normal_field','right_matrix','outer','parent_return','material_shear')
            z={k:blend(self.data[k]) for k in keys}
            z['return']=blend(self.selected)
            z['direction']=self.h*at_coeff(t,self.direction['times'],self.direction['xyz'])
            self.cached[t]=z
        return self.cached[t]

    def forward(self,t,x):
        c=self.coefficients(t)
        def field(z,P):return E.Basis(z,*P.shape[:2],2).jets(P)
        Q=field(x,c['chart']);Q[:,0]+=x+c['shift'];Q[:,1:3]+=np.eye(2)
        W=(transform(field(x,c['core']),c['first_mobius'])+field(x,c['normal_field']))@c['right_matrix']
        W+=compose(field(Q[:,0],c['outer']),Q)
        W=Retract(W,B,1.).apply(c['parent_return'])
        if self.h:
            W+=compose(field(Q[:,0],c['direction']),Q)
            W=Retract(W,B,1.).apply(c['return'])
        return W,Q

    def registered(self,t,z):
        c=self.coefficients(t);eye=np.broadcast_to(np.eye(2),(len(z),2,2))
        goal,J=registered_shear(z,eye,c['material_shear'])
        x,U=pull(c['chart'],goal-c['shift'])
        W,Q=self.forward(t,x)
        if np.max(abs(U-Q[:,1:3].swapaxes(1,2)))>2e-10:raise ArithmeticError('forward material jet differs from inverse chart')
        raw=np.linalg.solve(U,J)
        return W[:,0],raw.swapaxes(1,2)@W[:,1:3]

    def check_forward(self,t,x):
        W,_=self.forward(t,x);out=[]
        for h in (2e-5,4e-6):
            err=0.
            for k in range(2):
                v=h*np.eye(2)[k];a,_=self.forward(t,x+v);b,_=self.forward(t,x-v)
                observed=(a[:,:3]-b[:,:3])/(2*h)
                expected=W[:,[1+k,3+k,4+k]]
                err=max(err,float(np.max(abs(observed-expected))/(1+np.max(abs(expected)))))
            out.append(err)
        return min(out)
