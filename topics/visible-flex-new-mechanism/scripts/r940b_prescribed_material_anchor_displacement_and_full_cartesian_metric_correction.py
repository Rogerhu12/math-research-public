"""Exact material anchor interpolation and polar tangent correction in a global C2 spatial basis."""
import numpy as np
from scipy.linalg import qr,cho_factor,cho_solve
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import registration
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def optimal_anchor(x,y,w,gain):
    w=w/np.sum(w);x0=w@x;y0=w@y;xx=x-x0;yy=y-y0
    C=(w[:,None]*yy).T@xx;U,_,Vt=np.linalg.svd(C);Q=U@Vt
    G=(w[:,None]*xx).T@xx;H=Q.T@C
    H0=(1-gain)*G+gain*(H+H.T)/2
    goal=y0+xx@Q.T+gain*(yy-xx@Q.T)
    # Direct minimization on the new targets remains valid when the old polar frame changes.
    cy=goal-w@goal;V,_,W=np.linalg.svd((w[:,None]*cy).T@xx)
    diff=cy-xx@(V@W).T
    cert=np.sqrt(w@np.sum(diff**2,axis=1))
    return goal,dict(min_pencil_eigenvalue=float(np.linalg.eigvalsh(H0)[0]),parity=float(np.linalg.det(Q)),
                     direct_full_orthogonal_weighted_rms=float(cert),unscaled_residual=float(np.sqrt(w@np.sum((yy-xx@Q.T)**2,axis=1))))


class Pinned:
    @measured('B11_select_true_anchor_weights_and_resolve_the_actual_spatial_collocation_rank')
    def __init__(self,model,qend):
        a=model.a;self.a=a;self.p=model
        xyz=a.Y[:,0];end=xyz+a.B[0]@qend
        reg=registration(xyz,end,32);part=reg['components'][reg['lower_component']]
        top=np.argsort(-part['weights'])[:12];ix=np.asarray(part['indices'])[top];w=np.asarray(part['weights'])[top]
        b=a.B[0]@model.M;v=b[ix]
        _,R,perm=qr(v.T,pivoting=True,mode='economic');d=abs(np.diag(R))
        keep=perm[:min(8,np.count_nonzero(d>max(d[0]*.0001,1e-10)))]
        ids=list(map(int,ix[keep]));weights=list(map(float,w[keep]))
        if len(ids)<2:
            if not ids:
                ids=[int(np.argmax(np.linalg.norm(b,axis=1)))];weights=[1.]
            j=ids[0];base=b[j];perp=b-np.outer(b@base,base)/(base@base)
            distinct=np.linalg.norm(perp,axis=1)>max(1.e-9,np.linalg.norm(base)*.0001)
            dx=np.linalg.norm(xyz-xyz[j],axis=1);dy=np.linalg.norm(end-end[j],axis=1)
            distinct&=dx>1.e-6*a.D
            if not np.any(distinct):raise ValueError('the entire spatial basis has no second independent physical site')
            k=int(np.argmax(np.where(distinct,abs(dx-dy),-np.inf)));ids.append(k);weights=[.5,.5]
        self.ids=np.array(ids,dtype=int);self.weights=np.array(weights)/sum(weights);self.values=b[self.ids]
        self.anchor_selection=dict(weighted_registration_sites=len(top),independent_witness_sites=len(keep),
            used_two_point_distance_recovery=len(keep)<2,active_physical_sites=len(ids))
        U,d,Vt=np.linalg.svd(self.values,full_matrices=True);n=len(d)
        self.pinv=(Vt[:n].T/d)@U.T;self.null=Vt[n:].T
        self.bt=model.BT@self.null;self.bh=model.second@self.null
        self.penalty=self.bh.T@self.bh/len(a.Y)
    def fit_node(self,q,gain,width,iters):
        p=self.p;a=self.a;ids=self.ids;w=self.weights;source=a.Y[ids,0];old=source+a.B[0][ids]@q
        goal,detail=optimal_anchor(source,old,w,gain)
        q=q+p.M@(self.pinv@(goal-old))
        for _ in range(iters):
            T=a.L@(a.Y+a.delta(q))[:,1:3];u,s,v=np.linalg.svd(T,full_matrices=False)
            if s.min()<1e-5:raise ArithmeticError('proposed anchor field has a singular physical frame')
            e=np.max(abs(s*s-1),axis=1);weight=.045+(e/max(e.max(),1e-10))**2
            # Preserve the actual spatial Hessian on each small step while correcting the
            # error in both material tangent vectors. Every delta lies in the anchor nullspace.
            W=weight[:,None,None];B=(self.bt*W).reshape(-1,self.bt.shape[-1])
            J=self.bt.reshape(-1,self.bt.shape[-1]);res=(u@v-T).reshape(-1,3)
            H=B.T@J/len(T)+(width*p.a.D)**2*self.penalty+1e-7*np.eye(J.shape[1])
            step=cho_solve(cho_factor(H),B.T@res/len(T))
            q=q+p.M@(self.null@step)
        miss=np.sqrt(w@np.sum((source+a.B[0][ids]@q-goal)**2,axis=1))
        if not np.isfinite(miss) or miss>2e-8:raise ArithmeticError('actual material anchors were not realised')
        detail['weighted_anchor_error']=miss;detail['length_lower_after_anchor_errors']=max(0.,detail['direct_full_orthogonal_weighted_rms']-miss)
        return q,detail
    @measured('B11_full_cartesian_retraction_to_the_frozen_metric_at_all_prescribed_material_keyframes')
    def path(self,curves,gain,width,iters):
        result=[np.zeros_like(curves[0])];obs=[]
        for co in curves[1:]:
            q,s=self.fit_node(co,gain,width,iters);result.append(q);obs.append(s)
        return np.stack(result),obs
