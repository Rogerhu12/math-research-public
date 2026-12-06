"""Recover a retained surface two-jet across a genuine spatial Cartesian block."""
import ast
import inspect
import textwrap
import numpy as np
import r940_invert_the_actual_three_generations_of_compact_spindle_graphs_on_registered_cartesian_two_jets_and_recover_their_upstream_surface as recovered


class AmbientBlock:
    def __init__(self,node,time,core):
        self.node=node;self.time=float(time);self.core=core
        self.method=node.eval
        tree=ast.parse(textwrap.dedent(inspect.getsource(self.method)))
        calls=[a for a in ast.walk(tree) if isinstance(a,ast.Call) and isinstance(a.func,ast.Attribute)
               and a.func.attr=='eval' and isinstance(a.func.value,ast.Attribute) and a.func.value.attr=='parent']
        if len(calls)!=1:raise ValueError('This stage has no single direct material-preserving parent evaluation')
        call=calls[0]
        if len(call.args)<3 or not all(isinstance(q,ast.Name) and q.id==v for q,v in zip(call.args[:3],('t','x','u'))):
            raise ValueError('A material input changed inside the candidate spatial block')
        allowed={id(q) for q in call.args[1:3]}
        extra=[a for a in ast.walk(tree) if isinstance(a,ast.Name) and a.id in ('x','u') and id(a) not in allowed]
        if extra:raise ValueError('The candidate uses material parameters outside its parent')
        # The allowed classes are additionally audited for their geometric control law.
        # Material-dependent staged maps do not become physical just by passing the caller variables unchanged.
        self.name=type(node).__module__

    def apply(self,W):
        n=W.shape[1];x=np.full(n,.431543);u=np.full(n,1.024497)
        hint=np.cross(W[1],W[2]);norm=np.linalg.norm(hint,axis=1)
        if np.any(norm<=1e-19):raise ArithmeticError('The supplied affine test plane is singular')
        hint/=norm[:,None]
        def supplied(t,q,a,second=True):
            if t!=self.time or not np.array_equal(q,x) or not np.array_equal(a,u):
                raise ArithmeticError('The spatial block requested an unregistered material evaluation')
            f,_,_=self.core.area.forms(W,hint);f.update(frame=f['T'],I=f['G'])
            return f
        parent=self.node.parent
        old=parent.__dict__.get('eval');parent.eval=supplied
        try:output=self.method(self.time,x,u,True)
        finally:
            if old is None:del parent.eval
            else:parent.eval=old
        return self.core.pack(output)

    def jet(self,X):
        return recovered.cartesian_derivatives(self.apply,X)

    def inverse(self,W,start=None,lower_lipschitz=None):
        if lower_lipschitz is not None and not lower_lipschitz>0:raise ValueError('A positive independently proved bound is required')
        out=W.copy();target=W[0];x=target.copy() if start is None else np.asarray(start).copy()
        worst_det=np.inf;iterations=0
        for it in range(22):
            y,J,H=self.jet(x)
            residual=y-target;error=np.linalg.norm(residual,axis=1)
            worst_det=min(worst_det,float(np.linalg.det(J).min()))
            if error.max()<2.e-13:break
            if np.linalg.det(J).min()<=0:raise ArithmeticError('Orientation failed on a trial inverse point')
            delta=np.linalg.solve(J,residual[:,:,None])[:,:,0];active=error>1e-13
            accepted=~active
            for factor in (1.,.5,.25,.125,.0625,.03125):
                ids=np.flatnonzero(~accepted)
                if not len(ids):break
                proposal=x[ids]-factor*delta[ids]
                plane=np.zeros((6,len(ids),3));plane[0]=proposal;plane[1,:,0]=1.;plane[2,:,1]=1.
                val=self.apply(plane)[0]
                good=np.linalg.norm(val-target[ids],axis=1)<error[ids]
                x[ids[good]]=proposal[good];accepted[ids[good]]=True
            if not accepted.all():raise ArithmeticError('A physical inverse did not reduce the saved position residual')
            iterations=it+1
        y,J,H=self.jet(x);res=float(np.linalg.norm(y-target,axis=1).max())
        if res>5e-12 or np.linalg.det(J).min()<=0:raise ArithmeticError('The inverse has not reached its physical branch')
        def solve(q):return np.linalg.solve(J,q[:,:,None])[:,:,0]
        out[0]=x
        for i in (1,2):out[i]=solve(W[i])
        for i,j,k in ((1,1,3),(1,2,4),(2,2,5)):
            out[k]=solve(W[k]-np.einsum('nabc,nb,nc->na',H,out[i],out[j]))
        forward=self.apply(out)
        check=np.max(abs(forward-W)/(1+abs(W)),axis=(1,2))
        if np.max(check)>2e-8:raise ArithmeticError(('Physical block did not reproduce all six derivatives',check))
        audit=dict(module=self.name,points=len(x),newton_iterations=iterations,smallest_numerical_determinant=worst_det,
                   position_residual=res,maximum_relative_forward_error_per_jet=check.tolist())
        if lower_lipschitz is not None:
            audit['conditional_position_error_from_evaluated_residual']=res/lower_lipschitz
        return out,audit
