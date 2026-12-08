"""One station of the moving torus. Apply the physical period and area return derivative before using metric and contact rows."""
import numpy as np
from scipy.sparse import csr_matrix
from coupled_quotient import raw_basis,gram_jac,cartesian
from covector_rows import hodge_rows,gram_columns
from covector_world import material
from fixed_mark_charts import basis_fields,clock
from return_jets import PeriodAreaReturn,Retract,jet,invariants


class ProjectedStation:
    def __init__(self,parent,t,b,anchor,nt,chart,sh=(75,83)):
        self.parent=parent;self.t=t;self.b=b;self.anchor=anchor;self.nt=nt;self.chart_fn=chart
        self.old=parent.w.old;self.sh=sh;self.mesh=material(sh,0.);self.W=parent.actual(self.mesh)
        self.target,self.harm=invariants(self.W,sh)
        self.op=PeriodAreaReturn(self.W,np.zeros_like(self.W),self.old.form.b,self.old.scale,sh)
        raw=gram_jac(self.W,self.mesh,b)
        self.response=hodge_rows(self.harm,raw);self.P=-self.op.R@self.response
        aff=self.affine(self.W)
        test_response=raw+np.einsum('pabc,ck->pabk',gram_columns(self.W,aff),self.P)
        self.return_defect=float(abs(hodge_rows(self.harm,test_response)).max())
        if self.return_defect>2e-8:raise ArithmeticError(('physical invariant projection',self.return_defect))

    def integrated_metric_columns(self):
        raw=gram_jac(self.W,self.mesh,self.b)
        return raw+np.einsum('pabc,ck->pabk',gram_columns(self.W,self.affine(self.W)),self.P)

    def fields(self,z):return self.parent.actual(z)
    def jets(self,z,third=False):return jet(self.fields(z))
    def chart(self,z):return self.chart_fn(z,self.t)
    def affine(self,W):
        _,U=Retract(W,self.old.form.b,self.old.scale).apply(np.zeros(6),np.eye(6))
        return np.stack(U,2)

    def columns(self,z):
        W,V=cartesian(self,z,self.b)
        return W,V+np.einsum('pjci,ck->pjki',self.affine(W),self.P)

    def actual_direction(self,z,C):
        v=sum(a*C[i] for i,a in clock(self.t,self.nt))[:3]
        W=self.fields(z);V=raw_basis(z,self.b)@v.T
        return W,V+np.einsum('pjci,c->pji',self.affine(W),self.P@v.ravel())

    def returned(self,C,step):
        W,V=self.actual_direction(self.mesh,C)
        cc,r,_=self.op.return_to_target(W+step*V,self.old.form.b,self.old.scale)
        def at(z):
            X,U=self.actual_direction(z,C)
            return Retract(X+step*U,self.old.form.b,self.old.scale).apply(cc)
        return at,float(abs(r).max())

    def ray_rows(self,z,w):
        q,J=self.chart(z);W,V=self.columns(q);e=np.einsum('pij,pj->pi',J,w)
        tangent=W[:,1:3];ray=np.einsum('pa,pai->pi',e,tangent)
        physical=2*np.einsum('pa,pahi,pi->ph',e,V[:,1:3],ray)
        H=W[:,[3,4,4,5]].reshape(-1,2,2,3)
        pos=np.einsum('pa,pabi,pi->pb',e,H,ray);tng=np.einsum('pi,pbi->pb',ray,tangent)
        k=self.b.size;total=self.nt*5*k
        # Every active row has at most the two adjacent sets of time columns.
        values=[];columns=[];row=[]
        for node,a in clock(self.t,self.nt):
            u,du=basis_fields(q,self.b,self.anchor if node in (0,self.nt-1) else None)
            adv=2*(pos[:,:,None]*u[:,None]+tng[:,:,None]*np.einsum('pa,pak->pk',e,du)[:,None]).reshape(len(q),2*k)
            local=a*np.c_[physical,adv]
            values.append(local.ravel());row.append(np.repeat(np.arange(len(q)),5*k))
            columns.append(np.tile(node*5*k+np.arange(5*k),len(q)))
        return csr_matrix((np.concatenate(values),(np.concatenate(row),np.concatenate(columns))),shape=(len(q),total))

    def directional_gram(self,z,C):
        q,J=self.chart(z);W,V=self.actual_direction(q,C);dq=np.zeros_like(q);dJ=np.zeros_like(J)
        for node,a in clock(self.t,self.nt):
            u,du=basis_fields(q,self.b,self.anchor if node in (0,self.nt-1) else None)
            dq+=a*(u@C[node,3:].T)
            dJ+=a*(np.einsum('pbk,ak->pab',du,C[node,3:])@J)
        T=W[:,1:3];H=W[:,[3,4,4,5]].reshape(-1,2,2,3)
        A=J.swapaxes(1,2)@T
        dA=dJ.swapaxes(1,2)@T+J.swapaxes(1,2)@(V[:,1:3]+np.einsum('pabi,pb->pai',H,dq))
        tmp=A@dA.swapaxes(1,2)
        return tmp+tmp.swapaxes(1,2)
