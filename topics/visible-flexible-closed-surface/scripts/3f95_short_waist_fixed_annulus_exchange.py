"""Exchange signed metric and curvature rows for the remaining three charts of R433."""
import argparse
import importlib.util
from pathlib import Path
import numpy as np
from scipy.linalg import cholesky, solve_triangular
from scipy.optimize import linprog

spec=importlib.util.spec_from_file_location("fixed",Path(__file__).with_name("3f95_short_waist_fixed_annulus_complement.py"))
F=importlib.util.module_from_spec(spec);spec.loader.exec_module(F)

def active_sites(values,count):
    rr,aa=values.shape
    peak=values.max()
    ids=set(np.argpartition(values.ravel(),-min(count,values.size))[-count:])
    for r in range(0,rr,5):
        for u in range(0,aa,7):
            block=values[r:r+5,u:u+7]
            i,j=np.unravel_index(np.argmax(block),block.shape)
            if block[i,j]>.35*peak:ids.add((r+i)*aa+u+j)
    return np.unravel_index(sorted(ids),values.shape)

def gram_rows(grid,c,trial,count):
    G,V,U,_=grid.calc(trial)
    f=G[:,:,1]/np.sqrt(2)
    base,v,u,_=grid.calc(c)
    rows=[];offset=[]
    for sign in (1,-1):
        theta=.5*np.arctan2(2*sign*f,sign*(G[:,:,0]-G[:,:,2]))
        p,q=np.cos(theta),np.sin(theta)
        values=sign*(p*p*G[:,:,0]+2*p*q*f+q*q*G[:,:,2])
        i,j=active_sites(values,count)
        p,q=p[i,j],q[i,j]
        tangent=p[:,None]*v[i,j]+q[:,None]*u[i,j]
        left=2*sign*p[:,None]*tangent;right=2*sign*q[:,None]*tangent/grid.f[i,None]
        J=grid.rad[1][i]*np.einsum("si,sic->sc",left,grid.ang[0][j])[:,None,:]
        J+=grid.rad[0][i]*np.einsum("si,sic->sc",right,grid.ang[1][j])[:,None,:]
        R=base[i,j]
        h=sign*(p*p*R[:,0]+np.sqrt(2)*p*q*R[:,1]+q*q*R[:,2])
        rows.append(J.reshape(len(p),-1));offset.append(h)
    return np.vstack(rows),np.concatenate(offset)

class Cost:
    def __init__(self,grid):
        self.S=grid.shape;self.fac=[]
        for j,(k,_) in enumerate(self.S.columns):
            R=[grid.rad[d][...,j] for d in (0,1,2)]
            H=R[1].T@R[1]+(1+k*k)*(R[0]/grid.f[:,None]).T@(R[0]/grid.f[:,None])
            H+=.001*(R[2].T@R[2]+2*k*k*(R[1]/grid.f[:,None]).T@(R[1]/grid.f[:,None])+k**4*(R[0]/grid.f[:,None]**2).T@(R[0]/grid.f[:,None]**2))
            self.fac.append(cholesky(H+1e-7*np.eye(len(H)),lower=True))
    def dual(self,rows):
        rows=rows.reshape(-1,*self.S.shape)
        out=np.empty_like(rows)
        for j,L in enumerate(self.fac):
            out[:,:,j]=solve_triangular(L,rows[:,:,j].T,lower=True,check_finite=False).T
        return out.reshape(len(rows),-1)
    def primal(self,z):
        z=z.reshape(self.S.shape)
        return np.column_stack([solve_triangular(L.T,z[:,j],lower=False,check_finite=False) for j,L in enumerate(self.fac)])

def subproblem(grids,c,trust,iterations,cap,count,compact=0):
    cost=Cost(grids[0]);Grows=[];Gbase=[];Krows=[];Kmax=[];best=None
    old=np.array([g.calc(c,True)[:2] for g in grids])
    trial=c
    for inner in range(iterations):
        for grid in grids:
            rows,vals=gram_rows(grid,c,trial,count)
            Grows.append(cost.dual(rows));Gbase.append(vals)
            # The current nonlinear trial chooses both the site and its physical Rayleigh direction.
            rows,b=grid.curvature_contacts(c,trial,cap-.035)
            if len(rows):
                least=min(140,len(rows))
                # Include the largest predicted constraint violations at this trial.
                viol=rows@(trial-c).ravel()-b
                ids=np.argpartition(viol,-least)[-least:]
                Krows.append(cost.dual(rows[ids]));Kmax.append(b[ids]+.035-.0003)
        A=np.vstack(Grows);rhs=-np.concatenate(Gbase)
        m=A.shape[1]
        A=np.column_stack((A,-np.ones(len(A))))
        if Krows:
            K=np.vstack(Krows)
            A=np.vstack((A,np.column_stack((K,np.zeros(len(K))))))
            rhs=np.r_[rhs,np.concatenate(Kmax)]
        projected = A
        bounds=[(-trust,trust)]*m+[(0,None)]
        Q=None
        if compact:
            from scipy.linalg import qr
            # Keep all priced inequalities; only restrict the primal displacement.
            # Give nearly active curvature rows and extremal metric rows exact representatives.
            row_scale=np.maximum(1e-14,np.linalg.norm(A[:,:-1],axis=1))
            normalized=A[:,:-1]/row_scale[:,None]
            rng=np.random.default_rng(733+inner)
            sketch=normalized.T@rng.normal(size=(len(A),compact))
            gram_n=sum(len(x) for x in Grows)
            gram_ids=np.argsort(rhs[:gram_n])[:12]
            cap_ids=np.argsort(rhs[gram_n:])[:12]+gram_n
            Q,_=qr(np.column_stack((sketch,normalized[np.r_[gram_ids,cap_ids]].T)),mode="economic")
            projected=np.column_stack((A[:,:-1]@Q,A[:,-1]))
            wall=np.column_stack((Q,np.zeros(m)))
            projected=np.vstack((projected,wall,-wall));rhs=np.r_[rhs,np.full(2*m,trust)]
            bounds=[(None,None)]*Q.shape[1]+[(0,None)]
        lp=linprog(np.r_[np.zeros(projected.shape[1]-1),1.],A_ub=projected,b_ub=rhs,
                   bounds=bounds,method="highs-ipm",options={"time_limit":45.})
        if not lp.success:
            print("solver",inner,lp.message,flush=True)
            break
        d=cost.primal(lp.x[:-1] if Q is None else Q@lp.x[:-1])
        scores=[]
        for alpha in (1.,.75,.5,.375,.25,.125,.0625,.03125,.015625,.0078125):
            cs=c+alpha*d
            diag=np.array([g.calc(cs,True)[:2] for g in grids])
            if np.all(diag[:,0]<old[:,0]) and np.all(diag[:,1]<cap):
                scores.append((diag[:,0].max(),alpha,cs,diag))
        if scores:
            option=min(scores,key=lambda q:q[0])
            if best is None or option[0]<best[0]:best=option
        trial=c+d
        metrics=[g.calc(trial,True)[:2] for g in grids]
        print("exchange",inner+1,A.shape,lp.fun,metrics,"line",[(v[1],v[0]) for v in scores[:2]],flush=True)
    return best

def main():
    parser=argparse.ArgumentParser()
    for s in ("parent","old","front","child","out"):parser.add_argument(s,type=Path)
    parser.add_argument("--width",type=float,default=.9);parser.add_argument("--decay",type=float,default=.35)
    parser.add_argument("--grid",type=int,default=51);parser.add_argument("--angles",type=int,default=39)
    parser.add_argument("--trust",type=float,default=.0007);parser.add_argument("--cap",type=float,default=2.6968)
    parser.add_argument("--prices",type=int,default=4);parser.add_argument("--steps",type=int,default=5)
    parser.add_argument("--count",type=int,default=48)
    parser.add_argument("--full-seams",action="store_true")
    parser.add_argument("--compact",type=int,default=0)
    o=parser.parse_args()
    with np.load(o.parent,allow_pickle=False) as f:
        co=f["c"].copy();body=F.H.C.F.Outer(int(f["spans"]),co)
    key=F.H.C.F.R.sha(co)
    src=(F.digest(o.old),F.digest(o.front),key,o.width,o.decay)
    model=F.Closed(body,o.old,o.front,o.width,o.decay)
    with np.load(o.child,allow_pickle=False) as d:
        if str(d["src"])!=str(src):raise ValueError("wrong fixed opening or parent")
        S=F.Shape(model,int(d["spans"]),int(d["modes"]));c=d["c"].copy()
    grids=[F.Grid(S,o.grid,o.angles,.5),F.Grid(S,o.grid+12,o.angles+10,.173)]
    if o.full_seams:
        grids.append(F.Grid(S,o.grid+3,o.angles+12,0.,include_ends=True))
    for j in range(o.steps):
        print("step",j+1,[g.calc(c,True) for g in grids],flush=True)
        best=subproblem(grids,c,o.trust,o.prices,o.cap,o.count,o.compact)
        if best is None:break
        peak,a,c,d=best
        np.savez(o.out,c=c,src=str(src),spans=S.spans,modes=S.modes,target="R395-original-angular-mean-and-original-inner-marks")
        print("accepted",j+1,a,d.tolist(),F.H.C.F.R.sha(c),flush=True)
if __name__=="__main__":main()

