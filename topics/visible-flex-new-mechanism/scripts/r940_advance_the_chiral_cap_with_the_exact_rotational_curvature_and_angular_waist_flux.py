"""Use the genuine rotational comparison curvature and whole waist-arc prices in the physical update."""
import hashlib
import json
import sys
from pathlib import Path
import numpy as np
from scipy.linalg import solve
import r940_continue_the_actual_chiral_world_with_a_free_rotational_metric_and_true_generalized_curvature as parent

R=.28
W=np.pi*(1-.75/2.55)+.04


def orbit(grid,z,derivatives):
    seed,C,t,u=grid;nr,nu=len(t),len(u)
    D=seed+np.einsum("nxdp,p->nxd",C,z,optimize=True)
    X,U,V,UU,UV,VV=D
    r,r1,sr2,_,_,_,_,h1,_=parent.reference(t)
    v=np.hypot(r1,h1)
    def mean(q):return q.reshape((nr,nu)+q.shape[1:]).mean(axis=1)
    def dot(i,j):
        q=mean(np.einsum("nk,nk->n",D[i],D[j]))
        if not derivatives:return q[:,None]
        d=mean(np.einsum("nk,nkp->np",D[i],C[j])+np.einsum("nk,nkp->np",D[j],C[i]))
        return np.column_stack((q,d))
    def factor(o,k):return o*k[:,None]
    def mul(x,y):
        h=x[:,0,None]*y+y[:,0,None]*x
        h[:,0]=x[:,0]*y[:,0]
        return h
    def inv(x):
        y=-x/(x[:,0,None]**2);y[:,0]=1/x[:,0]
        return y
    def div(x,y):return mul(x,inv(y))
    def sqrt(x):
        y=x/(2*np.sqrt(x[:,0,None]));y[:,0]=np.sqrt(x[:,0])
        return y
    a=factor(dot(1,1),v*v);b=factor(dot(1,2),r*v);c=factor(dot(2,2),r*r)
    ac=factor(2*dot(1,3),v**3)
    bc=factor(dot(3,2),v*v*r)
    cp=factor(2*dot(2,4),v*r*r)
    cpp=factor(2*(dot(4,4)-dot(3,5)),v*v*r*r)
    B=div(b,c)
    E=a-mul(B,b)
    Ep=ac-2*mul(B,bc)+mul(mul(B,B),cp)
    K=-.5*div(cpp-.5*mul(cp,div(cp,c)+div(Ep,E)),mul(c,E))
    J=sqrt(c);Jp=.5*div(cp,J);Es=sqrt(E)
    dt=np.pi/2/nr
    def suffix(x):return dt*(np.cumsum(x[::-1],axis=0)[::-1]-.5*x)
    tv=suffix(Jp*np.sign(Jp[:,0,None]))
    spare=suffix(Es-R*R*mul(K,Es))
    charge=R*R*mul(J,K)-tv
    arc=W*(charge.copy())
    arc[:,0]-=W*R*.25
    arc-=spare
    vals=[R*R*K[:,0],charge[:,0],arc[:,0]]
    pr={"min_r2K":float(vals[0].min()),"max_r2K":float(vals[0].max()),
        "full_period_charge":float(vals[1].max()),"positive_arc_excess":float(np.max(np.where(vals[0]>0,vals[2],-np.inf))),
        "cap_radial_length":float(dt*Es[:,0].sum())}
    res=[];jac=[]
    for x,lim,weight,mask in [(R*R*K,.94,2.0,np.ones(nr,dtype=bool)),(-R*R*K,.94,2.,np.ones(nr,dtype=bool)),
                              (charge,R-.008,4.,K[:,0]>0),(arc,-.006,4.,K[:,0]>0)]:
        e=np.maximum(0,x[:,0]-lim)*mask
        scale=weight*np.sqrt(nu)
        res.append(scale*(np.sqrt(1+e)-1))
        if derivatives:
            jac.append((scale*.5*(e>0)/np.sqrt(1+e))[:,None]*x[:,1:])
    return np.concatenate(res),np.vstack(jac) if derivatives else None,pr


def ev(grid,z,derivatives,restoring):
    f,J,pr=parent.ev(grid,z,derivatives,restoring)
    g,K,prices=orbit(grid,z,derivatives)
    n=len(grid[2])*len(grid[3])
    f=f.reshape(-1,n)
    if derivatives:J=J.reshape(len(f),n,len(z))
    extras=[];rows=[]
    # Charge true nonlinear peaks as well as the bulk; the active addresses are reselected on every trial.
    for i,part in enumerate(f):
        count=max(36,n//35)
        chosen=np.argpartition(abs(part),-count)[-count:]
        w=2.0 if i<3 else (6.0 if i in (4,5) else 3.)
        extras.append(w*part[chosen])
        if derivatives:rows.append(w*J[i,chosen])
    vec=np.concatenate([f.ravel(),*extras,g])
    jac=None if not derivatives else np.vstack([J.reshape(-1,len(z)),*rows,K])
    pr.update(prices);pr["merit"]=float(np.mean(vec**2))
    return vec,jac,pr


def main(cfg,indir,out):
    f=next(Path(indir).rglob("actual-chiral-world-and-free-tensor-continuation.npz"))
    data=np.load(f)
    orig=data["base_coefficients"]
    z=data["correction"].copy()
    grid=parent.prepare(*cfg["working_grid"],.33,cfg,orig)
    before=ev(grid,z,False,False)[2]
    history=[]
    for mode,num in [(True,cfg["geometry_steps"]),(False,cfg["joint_steps"])]:
        for step in range(num):
            res,J,p=ev(grid,z,True,mode)
            H=J.T@J;gradient=J.T@res;diag=np.maximum(1e-9,np.diag(H))
            accepted=False
            for damping in (.002,.035,.28):
                stepdir=solve(H+np.diag(damping*diag+.0001),-gradient,assume_a="pos")
                for e in range(12):
                    alpha=2.**-e
                    trial=z+alpha*stepdir
                    _,_,pr=ev(grid,trial,False,mode)
                    if pr["merit"]<p["merit"]*(1-1e-7) and pr["jac_min"]>min(.10,.8*p["jac_min"]):
                        z=trial;accepted=True
                        history.append({"phase":"geometry" if mode else "joint","alpha":alpha,"damping":damping,"prices":pr});break
                if accepted:break
            if not accepted:break
    end=ev(grid,z,False,False)[2]
    del grid
    check=parent.prepare(*cfg["independent_grid"],.76,cfg,orig)
    ind=ev(check,z,False,False)[2]
    np.savez_compressed(out/"actual-chiral-world-with-rotational-curvature.npz",base_coefficients=orig,correction=z)
    summary={"parent_world_sha256":hashlib.sha256(f.read_bytes()).hexdigest(),"accepted_steps":len(history),
             "initial":before,"working":end,"independent":ind,"history":history}
    (out/"actual-joint-rotational-curvature-summary.json").write_text(json.dumps(summary,indent=2)+"\n")
    print(json.dumps({k:v for k,v in summary.items() if k!="history"}))


if __name__=="__main__":
    cfg=json.loads(Path(sys.argv[1]).read_text())
    out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True);main(cfg,sys.argv[2],out)
