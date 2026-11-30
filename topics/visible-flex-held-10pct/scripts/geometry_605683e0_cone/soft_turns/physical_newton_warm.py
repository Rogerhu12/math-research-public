"""Fresh sparse Newton steps for the initial guess, with the original disk, chart and five-site domain."""
import json

import numpy as np
from scipy.integrate._bvp import prepare_sys
from scipy.sparse.linalg import splu

from broad_transport import merit
from solve import write


def install(a):
    import solve
    previous=solve.warm
    def corrected(cls,port,obj,seed):
        x,y,p=previous(cls,port,obj,seed)
        col,jac=prepare_sys(obj.n,len(x),obj.M,obj.fun,obj.bc,obj.fun_jac,obj.bc_jac,x,np.diff(x))
        score,_=merit(obj,x,y,p);record=[]
        for iteration in range(16):
            cr,ym,nodes,mids=col(y,p);bc=obj.bc(y[:,0],y[:,-1],p)
            F=np.r_[cr.ravel(order="F"),bc]
            if score<min(5e-9,.002*a.tol):break
            J=jac(y,p,ym,nodes,mids,bc)
            try:lu=splu(J);du=lu.solve(-F)
            except RuntimeError:break
            dy=du[:y.size].reshape(y.shape,order="F");dp=du[y.size:]
            found=None;tried=[]
            for k in range(18):
                alpha=2.**(-k);yy=y+alpha*dy;pp=p+alpha*dp
                try:
                    value,diag=merit(obj,x,yy,pp)
                except (FloatingPointError,ValueError,np.linalg.LinAlgError) as err:
                    tried.append(dict(alpha=alpha,domain=str(err)[:180]));continue
                tried.append(dict(alpha=alpha,**diag))
                if np.isfinite(value) and value<(1.-.015*alpha)*score:
                    found=(yy,pp,value,alpha);break
            record.append(dict(iteration=iteration,before=score,equations=J.shape[0],
                               fresh_linear_relative=float(abs(J@du+F).max()/max(1.,float(abs(F).max()))),trials=tried))
            if found is None:break
            y,p,score,alpha=found
            np.savez_compressed(a.out/"last-physical-polish.npz",x=x,y=y,p=p,pscale=obj.pscale,
                                source=seed.name,lambda_core=a.lam)
            print(json.dumps(dict(fresh_physical_warm=iteration,merit=score,alpha=alpha)),flush=True)
        write(a.out/"physical-polish.json",dict(final_merit=score,iterations=record))
        obj.initial(p)
        return x,y,p
    solve.warm=corrected
