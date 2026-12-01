"""Vary the material axes using the residual of a constrained, integrable Cartesian position.

The two spatial tangent rows are gradients of the same global basis. The fit
retains every prescribed low physical Taylor coefficient, with an optional
fixed true endpoint. Spins and positions use the same whole-time objective.
"""
import numpy as np
from scipy.linalg import svd
from r940b_complete_positions_from_the_high_order_rotation_words_of_a_projective_sphere import (
    spatial_basis,temporal_factors,ProjectedWord)
from r940b_high_order_material_rotation_words_for_one_measured_spatial_germ import rotated


def pseudoinverse(A):
    u,s,v=svd(A,full_matrices=False,check_finite=True,lapack_driver='gesdd')
    cutoff=np.finfo(float).eps*max(A.shape)*s[0]
    mask=s>cutoff
    return (v[mask].T/s[mask])@u[:,mask].T,int(np.sum(mask))


def apply(a,c,s,v):
    return c*v+s*np.cross(a[:,None],v)+(1-c)*np.sum(a[:,None]*v,axis=2,keepdims=True)*a[:,None]


class ClosedFit:
    def __init__(self,sources,scale,degree,spatial_modes):
        """Each source is (chart,physical_ordinary_powers,endpoint_six_or_None)."""
        self.sources=sources;self.scale=scale
        self.k=len(sources[0][1])-1;self.degree=degree
        self.phases=2*np.pi*np.arange(2*degree+1)/(2*degree+1)
        self.weights=[];self.bases=[];self.desired=[];self.designs=[]
        p=np.zeros(2*degree);p[::2]=(-1.)**np.arange(1,degree+1)-1
        self.fixed_end=sources[0][2] is not None
        dt=[];factors=[]
        for t in self.phases:
            f,d,g=temporal_factors(t,self.k,degree)
            dt.append(d-g*p if self.fixed_end else d);factors.append((f,g))
        self.time=np.stack(dt)
        self.time_inverse,self.temporal_rank=pseudoinverse(self.time)
        for chart,seq,end in sources:
            if (end is not None)!=self.fixed_end or len(seq)!=self.k+1 or not np.array_equal(seq[0],chart.X):
                raise ValueError('all polar charts must share the chosen endpoint and Taylor conventions')
            w=np.sqrt(chart.weights/(len(sources)*np.sum(chart.weights)))[:,None,None]*chart.L
            bas=spatial_basis(chart)
            psi=chart.P[:,0,spatial_modes]
            if psi.shape!=(len(chart.X),len(spatial_modes)):
                raise ValueError('the axis modes must be common scalar material fields')
            self.bases.append(psi);self.weights.append(w)
            self.designs.append((w@bas[:,1:3]).reshape(-1,bas.shape[2]))
            low=(np.stack([scale**j*v[:,1:3] for j,v in enumerate(seq[1:],1)]) if self.k else
                 np.empty((0,)+chart.X[:,1:3].shape,dtype=chart.X.dtype))
            start=chart.X[:,1:3]
            gap=end[:,1:3]-start if self.fixed_end else 0.
            self.desired.append(np.stack([w@(start+np.einsum('j,jnid->nid',f,low)+g*gap) for f,g in factors]))
        A=np.vstack(self.designs)
        self.space_inverse,self.spatial_rank=pseudoinverse(A)

    def solve(self,words,with_gradient=False):
        if len(words)!=len(self.sources):
            raise ValueError('one true material rotation field is required per chart')
        blocks=[]
        for (chart,_,_),axes,w,base in zip(self.sources,words,self.weights,self.desired,strict=True):
            field=np.stack([rotated(axes,t,chart.X[:,1:3]) for t in self.phases])
            rhs=np.einsum('nij,tnjc->tnic',w,field)-base
            blocks.append(rhs.reshape(len(self.phases),-1,3))
        y=np.concatenate(blocks,axis=1)
        tmp=np.einsum('kt,tnc->knc',self.time_inverse,y,optimize=True)
        co=np.einsum('an,knc->kac',self.space_inverse,tmp,optimize=True)
        residual=[]
        for A,block in zip(self.designs,blocks,strict=True):
            predicted=np.einsum('tk,na,kac->tnc',self.time,A,co,optimize=True)
            residual.append((block-predicted).reshape(len(self.phases),-1,2,3))
        loss=sum(float(np.sum(r*r)) for r in residual)/(2*len(self.phases))
        if not with_gradient:return co,loss
        # Only the rotation field depends on its axes; the fitted coefficient
        # derivative is removed by the residual's two normal equations.
        grad=np.zeros((words[0].shape[1],self.bases[0].shape[1],3));mass=np.zeros_like(grad)
        for (chart,_,_),axes,psi,w,res in zip(self.sources,words,self.bases,self.weights,residual,strict=True):
            for time_index,t in enumerate(self.phases):
                c,s=np.cos(t),np.sin(t)
                dual=w.swapaxes(1,2)@res[time_index]/len(self.phases)
                v=chart.X[:,1:3];suffix=[]
                for a in axes[:,::-1].swapaxes(0,1):
                    suffix.append(v);v=apply(a,c,s,v)
                for j,a in enumerate(axes.swapaxes(0,1)):
                    v=suffix[-1-j]
                    av=np.sum(a[:,None]*v,axis=2,keepdims=True)
                    ar=np.sum(a[:,None]*dual,axis=2,keepdims=True)
                    gu=(s*np.cross(v,dual)+(1-c)*(av*dual+ar*v)).sum(axis=1)
                    gu-=np.sum(a*gu,axis=1,keepdims=True)*a
                    grad[j]+=psi.T@gu
                    dual=apply(a,c,-s,dual)
            # Fixed common material preconditioner, independent of handedness.
            mass+=np.sum(psi*psi*(chart.weights/np.sum(chart.weights))[:,None],axis=0)[None,:,None]/len(words)
        return co,loss,grad,np.maximum(mass,1.e-9)

    def trials(self,words,proposal_scales):
        co,loss,grad,mass=self.solve(words,True)
        direction=-grad/mass
        direction/=max(1.e-14,float(np.linalg.norm(direction)))
        reports=[];best=(loss,words,co,0.)
        for step in proposal_scales:
            updated=[]
            for w,psi in zip(words,self.bases,strict=True):
                delta=np.einsum('nl,jlc->njc',psi,direction)
                delta-=w*np.sum(w*delta,axis=2,keepdims=True)
                a=w+step*delta
                a/=np.sqrt(np.sum(a*a,axis=2,keepdims=True))
                updated.append(a)
            candidate,val=self.solve(updated)
            reports.append(dict(real_step=float(step),position_fit_loss=float(val)))
            if val<best[0]:best=(val,updated,candidate,float(step))
        return best,dict(initial_position_fit_loss=float(loss),gradient_norm=float(np.linalg.norm(grad)),
            temporal_rank=self.temporal_rank,spatial_rank=self.spatial_rank,
            proposed_or_chosen_direction=direction,trials=reports)

    def physical(self,chart,seq,co,end):
        return ProjectedWord(chart,seq,self.scale,co,end)
