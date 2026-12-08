"""Release the two jointly shared marked shape coordinates while preserving a common area normalization."""
import numpy as np
from return_jets import Retract,invariants,variation
from coupled_quotient import raw_basis
from fixed_mark_charts import clock


def form(a,b):
    if a<=0:raise ValueError('positive first marked energy required')
    return np.array([[a,b],[b,(1+b*b)/a]])


def raw_metric_change(a,b):
    return np.array([[[1.,0.],[0.,-(1+b*b)/a**2]],[[0.,1.],[1.,2*b/a]]])


def systoles_squared(H):
    m=np.linalg.eigvalsh(H)[0];n=int(np.ceil(np.sqrt(np.diag(H).min()/m)))
    ix=np.arange(-n,n+1);z=np.stack(np.meshgrid(ix,ix,indexing='ij'),-1).reshape(-1,2)
    z=z[(z[:,0]>0)|((z[:,0]==0)&(z[:,1]>0))];v=np.einsum('pi,ij,pj->p',z,H,z)
    return float(v.min()),z[v<=v.min()+2e-11]


class SharedShapeReturn:
    def __init__(self,station,reference=None):
        self.st=station
        self.R=station.op.R
        self.b=station.old.form.b
        self.scale=station.old.scale
        self.sh=station.sh
        self.target=station.target.copy() if reference is None else np.asarray(reference,float).copy()
        self.unreturned_difference=float(abs(station.target-self.target).max())
        self.smallest_initial_response=float(station.op.smin)

    def common_columns(self,z):
        W=self.st.fields(z);A=self.st.affine(W)
        return np.einsum('pjci,cd->pjdi',A,self.R[:,:2])

    def metric_columns(self,z):
        W=self.st.fields(z);T=W[:,1:3];V=self.common_columns(z)[:,1:3]
        dg=np.einsum('pai,pbki->pabk',T,V)
        return dg+dg.swapaxes(1,2)

    def world_ray(self,z,v):
        q,J=self.st.chart(z);W=self.st.fields(q);U=self.common_columns(q)
        e=np.einsum('pij,pj->pi',J,v);ray=np.einsum('pa,pai->pi',e,W[:,1:3])
        return 2*np.einsum('pa,paci,pi->pc',e,U[:,1:3],ray)

    def direction(self,z,C,beta):
        # Raw shape and its two shared columns have the same six affine response jets.
        W=self.st.fields(z)
        raw=sum(w*C[i] for i,w in clock(self.st.t,self.st.nt))[:3]
        a=self.st.P@raw.ravel()+self.R[:,:2]@beta
        V=raw_basis(z,self.st.b)@raw.T+np.einsum('pjci,c->pji',self.st.affine(W),a)
        return W,V

    def correction(self,W,V,beta,h,iterations=4):
        Y=W+h*V
        target=self.target+h*np.r_[beta,0.]
        form(target[0],target[1])
        op=Retract(Y,self.b,self.scale);a=np.zeros(3);smallest=np.inf
        # Fixed iteration count. This defines one continuous map wherever the return matrices remain nonsingular.
        for _ in range(iterations):
            Y,U=op.apply(self.R@a,self.R);v,o=invariants(Y,self.sh);res=v-target
            J=np.column_stack([variation(o,V,self.sh) for V in U])
            smallest=min(smallest,float(np.linalg.svd(J,compute_uv=False)[-1]))
            a-=np.linalg.solve(J,res)
        Y=op.apply(self.R@a);v,_=invariants(Y,self.sh)
        residue=float(abs(v-target).max())
        if residue>2e-9:raise ArithmeticError(('physical common shape difference or fixed-area return residual',residue))
        info=dict(residual=residue,min_jacobian_singular_value=smallest,returned_shape=form(v[0],v[1]).tolist(),log_area=float(v[2]))
        return self.R@a,info

    def returned(self,C,beta,h,iterations=4):
        W,V=self.direction(self.st.mesh,C,beta)
        c,info=self.correction(W,V,beta,h,iterations)
        def at(z):
            X,dX=self.direction(z,C,beta)
            return Retract(X+h*dX,self.b,self.scale).apply(c)
        return at,info
