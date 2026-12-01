"""Price the fixed R433 complement with streamed constraints in a physical Riesz subspace."""
from pathlib import Path
import importlib.util
import sys
import numpy as np
from scipy.linalg import qr
from scipy.optimize import linprog

sp=importlib.util.spec_from_file_location("price",Path(__file__).with_name("3f95_short_waist_fixed_annulus_exchange.py"))
P=importlib.util.module_from_spec(sp);sp.loader.exec_module(P)

def search(grids,c,trust,iterations,cap,count,compact=0):
    cost=P.Cost(grids[0]);old=np.array([g.calc(c,True)[:2] for g in grids])
    columns=[];rng=np.random.default_rng(731)
    compact=compact or 72
    for grid in grids:
        r,h=P.gram_rows(grid,c,c,count)
        k,b=grid.curvature_contacts(c,c,cap-.045)
        for J,rank in ((r,h),(k,-b)):
            if not len(J):continue
            J=cost.dual(J)
            u=J/np.maximum(np.linalg.norm(J,axis=1,keepdims=True),1e-15)
            columns.extend((u[np.argsort(rank)[-4:]].T,u.T@rng.normal(size=(len(u),max(1,compact//(2*len(grids)))))))
    Y,_=qr(np.column_stack(columns),mode="economic")
    wall=np.column_stack((Y,np.zeros(len(Y))))
    width=Y.shape[1]
    A=[wall,-wall];rhs=[np.full(2*len(Y),trust)]
    best=None;trial=c
    for iteration in range(iterations):
        for grid in grids:
            J,h=P.gram_rows(grid,c,trial,count)
            A.append(np.column_stack((cost.dual(J)@Y,-np.ones(len(J)))));rhs.append(-h)
            J,b=grid.curvature_contacts(c,trial,cap-.035)
            if len(J):
                violation=J@(trial-c).ravel()-b
                choice=np.argsort(violation)[-min(150,len(J)):]
                mat=cost.dual(J[choice])@Y
                A.append(np.column_stack((mat,np.zeros(len(mat)))));rhs.append(b[choice]+.0345)
        rows=np.vstack(A);bounds=np.concatenate(rhs)
        fit=linprog(np.r_[np.zeros(width),1.],A_ub=rows,b_ub=bounds,
                    bounds=[(None,None)]*width+[(0,None)],method="highs",options={"time_limit":30.,"threads":1})
        if not fit.success:
            print("restricted LP",fit.message,flush=True);break
        move=cost.primal(Y@fit.x[:-1]);trial=c+move
        for weight in (1.,.8,.6,.45,.3,.2,.125,.0625,.03125,.015625):
            field=c+weight*move
            observed=np.array([g.calc(field,True)[:2] for g in grids])
            if np.all(observed[:,0]<old[:,0]) and np.all(observed[:,1]<cap):
                score=observed[:,0].max()
                if best is None or score<best[0]:best=(score,weight,field,observed)
        print("streamed exchange",iteration+1,rows.shape,fit.fun,best and (best[0],best[1]),flush=True)
    return best

if __name__=="__main__":
    P.subproblem=search
    P.main()

