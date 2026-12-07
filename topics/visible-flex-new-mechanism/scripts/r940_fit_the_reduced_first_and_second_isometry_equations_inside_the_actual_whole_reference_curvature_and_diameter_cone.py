"""Move a complete initial surface using its reduced strain and active geometric inequalities."""
import json
import sys
from pathlib import Path
import numpy as np
from scipy.linalg import cho_factor, cho_solve
from scipy.optimize import minimize
from scipy.spatial import ConvexHull, cKDTree
from scipy.spatial.distance import pdist, squareform
from r940_design_a_complete_closed_reference_by_projecting_its_marker_velocity_before_moving_the_initial_shape import (
    ProjectedShape, inner_geometry, physical_geometry, certify_trial_samples,
)

MU=.001
ETA=.0025
K_LIMIT=1/.815-.005
D_LIMIT=8.147


def raw_strain(T,v):
    A=T @ v.transpose(0,2,1)
    return A+A.transpose(0,2,1)


def reduced(model,C):
    Y=model.W[model.ids]+model.train.eval(C)
    T,W,orth=inner_geometry(Y)
    inv=W.transpose(0,2,1)@W
    A,solve=model.operators(Y,MU)
    Vc,stat1=solve(np.zeros(3*model.k),model.target[1])
    V=model.train.eval(Vc)
    v=V[:,1:3]
    wv=W@v
    forcing=-2*(wv@wv.transpose(0,2,1))
    rhs=np.r_[forcing[:,0,0],np.sqrt(2.)*forcing[:,0,1],forcing[:,1,1]]
    Ac,stat2=solve(A.T@rhs,model.target[2])
    a=model.train.eval(Ac)[:,1:3]
    E=raw_strain(T,v)
    F=raw_strain(T,a)+2*v@v.transpose(0,2,1)
    M=inv@E@inv
    L=inv@F@inv
    # The tangent velocity follows a KKT minimizer. This single marker-null
    # transpose solve differentiates its effect on the second-order forcing.
    load=np.zeros_like(Y)
    load[:,1:3]=4*L@v
    rz=model.train.transpose(load).T.ravel()
    Zc,stat3=solve(rz,np.zeros_like(model.target[1]))
    z=model.train.eval(Zc)[:,1:3]
    Ez=raw_strain(T,z)
    Mz=inv@Ez@inv
    cross=2*(Mz@v+M@z-(Mz@E@inv+M@Ez@inv)@T)
    load[:,1:3]=(2*(M@v-M@E@inv@T)+ETA*(2*(L@a-L@F@inv@T)-cross))/model.n
    grad=model.train.transpose(load)
    def cost(G,coeff):
        e=W@G@W.transpose(0,2,1)
        mem=np.sum(e*e)/(2*model.n)
        reg=MU*np.sum(coeff*(model.reg@coeff))/(2*model.n)+.5e-7*np.sum(coeff**2)
        return float(mem),float(reg)
    j1,h1=cost(E,Vc)
    j2,h2=cost(F,Ac)
    info=dict(j1=j1,j2=j2,h1=h1,h2=h2,objective=j1+h1+ETA*(j2+h2),
        max_kkt=float(max(stat1,stat2,stat3)),mark=float(max(np.max(abs(model.space.M@Vc-model.target[1])),
                 np.max(abs(model.space.M@Ac-model.target[2])))))
    return info,grad,Vc,Ac


class Geometry:
    def __init__(self,model,field):
        self.model=model
        self.field=field
        self.p=field[:,0]
        self.T,self.white,orth=inner_geometry(field)
        self.inv=self.white.transpose(0,2,1)@self.white
        self.N=np.cross(orth[:,0],orth[:,1])
        b=np.einsum("nki,ni->nk",field[:,3:],self.N)[:,[0,1,1,2]].reshape(-1,2,2)
        self.k,self.frame=np.linalg.eigh(self.white@b@self.white.transpose(0,2,1))
        self.bits=self.white.transpose(0,2,1)@self.frame
        self.r=model.rho
        self.ci=self.p-self.r*self.N
        self.co=self.p+self.r*self.N
        self.storage=[]
        self.rows=[]
        self.gaps=[]
        self.names=[]

    def add_rows(self,k,loads):
        return sum(m.getrow(k).toarray().ravel()[:,None]*v[None,:]
                   for m,v in zip(self.model.all.matrices,loads))

    def n_pull(self,i,f):
        # The coefficient of the world-normal perturbation is f.
        return -(self.inv[i]@(self.T[i]@f))[:,None]*self.N[i]

    def record(self,item,row,price,limit):
        self.names.append(item)
        self.rows.append(row)
        self.gaps.append(limit-price)
        self.storage.append(price)

    def make(self,k_limit=K_LIMIT,d_limit=D_LIMIT):
        # The possible double eigenvalue at an umbilic only affects the local
        # prediction. Each accepted trial is independently repriced.
        ids=np.argsort(abs(self.k).ravel())[::-1]
        selected=[]
        for ix in ids:
            i,j=divmod(int(ix),2)
            k=self.k[i,j];sg=np.sign(k);p=abs(k)
            if p<k_limit-.11 or len(selected)>=72:
                break
            if any(j==oj and np.linalg.norm(self.p[i]-self.p[oi])<.10 for oi,oj in selected):
                continue
            selected.append((i,j))
            a=self.bits[i,:,j]
            v=a@self.T[i]
            h=np.array([a[0]**2,2*a[0]*a[1],a[1]**2])
            z=h@self.field[i,3:]
            grad=np.zeros((6,3))
            grad[1:3]=self.n_pull(i,z)-2*k*a[:,None]*v
            grad[3:]=h[:,None]*self.N[i]
            self.record(("k",i,j),sg*self.add_rows(i,grad),p,k_limit)
        hull=ConvexHull(self.ci).vertices
        dist=squareform(pdist(self.ci[hull]))
        dist[np.tril_indices(len(hull))]=0
        top=np.argpartition(dist.ravel(),-600)[-600:]
        top=top[np.argsort(dist.ravel()[top])[::-1]]
        picked=[]
        for v in top:
            ii,jj=np.unravel_index(v,dist.shape)
            i,j=hull[ii],hull[jj]
            p=dist[ii,jj]+2*self.r
            if p<d_limit-.10 or len(picked)>=40:
                break
            if any(np.linalg.norm(self.p[i]-self.p[a])+np.linalg.norm(self.p[j]-self.p[b])<.22
                   for a,b in picked):
                continue
            picked.append((i,j))
            direction=(self.ci[i]-self.ci[j])/dist[ii,jj]
            row=self.center(i,-self.r,direction)-self.center(j,-self.r,direction)
            self.record(("d",int(i),int(j)),row,p,d_limit)
        gd,jd=cKDTree(self.ci).query(self.co,k=10)
        order=np.argsort(gd.ravel())
        count=0
        for v in order:
            i,ind=divmod(int(v),10)
            j=int(jd[i,ind]);length=float(gd[i,ind])
            if length>2*self.r+.012 or count>=40:break
            if np.linalg.norm(self.p[i]-self.p[j])<.4:continue
            direction=(self.co[i]-self.ci[j])/length
            row=self.center(j,-self.r,direction)-self.center(i,self.r,direction)
            self.record(("b",i,j),row,2*self.r-length,0.)
            count+=1
        return np.stack(self.rows),np.array(self.gaps)

    def center(self,i,h,v):
        grad=np.zeros((6,3))
        grad[0]=v
        grad[1:3]=self.n_pull(i,h*v)
        return self.add_rows(i,grad)

    def subset_value(self,name):
        t,i,j=name
        if t=="k":return abs(self.k[i,j])
        if t=="b":return 2*self.r-np.linalg.norm(self.co[i]-self.ci[j])
        return np.linalg.norm(self.ci[i]-self.ci[j])+2*self.r


class Riesz:
    def __init__(self,m):
        a=m.train.matrices
        H=(.5*(a[0].T@a[0])+.20*(a[1].T@a[1]+a[2].T@a[2])+.04*m.reg).toarray()/m.n
        H.flat[::len(H)+1]+=1e-6
        self.factor=cho_factor(H,check_finite=False)
        self.M=m.space.M
        self.R=cho_solve(self.factor,self.M.T,check_finite=False)
        self.schur=cho_factor(self.M@self.R,check_finite=False)

    def apply(self,U):
        original=U.shape
        u=U.reshape(len(self.M.T),-1)
        q=cho_solve(self.factor,u,check_finite=False)
        z=cho_solve(self.schur,self.M@q,check_finite=False)
        return (q-self.R@z).reshape(original)

    def direction(self,m,grad,J,slack,max_move):
        basic=-self.apply(grad)
        amp=float(np.linalg.norm(m.all.matrices[0]@basic,axis=1).max())
        basic*=max_move/max(amp,1e-16)
        s=self.apply(J.transpose(1,2,0)).transpose(2,0,1)
        K=J.reshape(len(J),-1)@s.reshape(len(J),-1).T
        factor=np.sqrt(np.maximum(K.diagonal(),1e-14))
        K=K/factor[:,None]/factor
        load=(np.einsum("nki,ki->n",J,basic)-.83*slack)/factor
        def fun(x):
            kx=K@x
            return .5*x@kx-load@x,kx-load
        ans=minimize(fun,np.zeros(len(J)),jac=True,method='L-BFGS-B',
                     bounds=[(0,None)]*len(J),options=dict(maxiter=800,ftol=5e-15,gtol=1e-10))
        change=basic-np.einsum("n,nki->ki",ans.x/factor,s)
        return change,dict(active=int(np.count_nonzero(ans.x>1e-8)),
                   max_predicted_excess=float(np.max(np.einsum("nki,ki->n",J,change)-slack)),
                   dual_iterations=int(ans.nit))


def main(src,out):
    out=Path(out)
    out.mkdir(parents=True,exist_ok=True)
    data=np.load(next(Path(src).rglob("actual-analytic-complete-closed-reference-and-material-markers.npz")))
    model=ProjectedShape(data,.815)
    pre=Riesz(model)
    C=model.initial.copy()
    rng=np.random.default_rng(276533)
    history=[]
    checks=[]
    states=[]
    info,grad,Vc,Ac=reduced(model,C)
    first=certify_trial_samples(model,C,Vc,Ac,data,out,"constrained-initial")
    states.append(first)
    print("REDUCED_STATE",json.dumps(first),flush=True)
    for it in range(22):
        field=model.W+model.all.eval(C)
        geom=Geometry(model,field)
        J,slack=geom.make()
        if it in (0,5):
            dc=model.space.variation(rng.normal(size=grad.shape))
            dc/=np.linalg.norm(dc)
            delta=model.all.eval(dc)
            for h in (.0003,.0001):
                ip=reduced(model,C+h*dc)[0]["objective"]
                im=reduced(model,C-h*dc)[0]["objective"]
                fd=(ip-im)/(2*h)
                pred=float(np.sum(grad*dc))
                gp,gm=Geometry(model,field+h*delta),Geometry(model,field-h*delta)
                gf=np.array([(gp.subset_value(tag)-gm.subset_value(tag))/(2*h)
                             for tag in geom.names])
                ga=np.einsum("nki,ki->n",J,dc)
                result=dict(it=it,step=h,fd=fd,exact=pred,absolute_error=abs(fd-pred),
                            price_errors=float(np.max(abs(gf-ga))))
                checks.append(result)
                print("ACTUAL_CHECK",json.dumps(result),flush=True)
            if checks[-1]["absolute_error"]>1.6e-5 or checks[-1]["price_errors"]>2e-5:
                raise ArithmeticError("physical re-solved derivative failed its complete check")
        accepted=[]
        for step in (.065,.16):
            dc,dual=pre.direction(model,grad,J,slack,step)
            if np.sum(grad*dc)>=0:continue
            dy=model.all.eval(dc)
            for s in (1.,.6,.3,.12,.04,.01):
                new=physical_geometry(field+s*dy,model.rho)
                if (new["curvature"]>=K_LIMIT or new["inward_ball_diameter"]>=D_LIMIT
                    or new["minimum_area"]<.77 or new["opposite_margin"]< -2.e-9):continue
                vals=reduced(model,C+s*dc)
                if vals[0]["objective"]>=info["objective"]:continue
                accepted.append((vals[0]["objective"],C+s*dc,vals,
                     dict(iteration=it,scale=s,raw_scale=step,dual=dual,
                          actual_displacement=float(s*np.linalg.norm(dy[:,0],axis=1).max()),
                          rows=len(J),fit=vals[0],geometry=new)))
                break
        if not accepted:
            history.append(dict(iteration=it,stop="no sampled-feasible descent at six tested lengths"))
            break
        _,C,values,item=min(accepted,key=lambda t:t[0])
        info,grad,Vc,Ac=values
        history.append(item)
        print("CONE_STEP",json.dumps(item),flush=True)
        if it in (5,12):
            state=certify_trial_samples(model,C,Vc,Ac,data,out,"constrained-"+str(it+1))
            states.append(state)
    final=certify_trial_samples(model,C,Vc,Ac,data,out,"constrained-final")
    states.append(final)
    print("REDUCED_STATE",json.dumps(final),flush=True)
    summary=dict(mu=MU,eta=ETA,curvature_limit=K_LIMIT,diameter_limit=D_LIMIT,history=history,
                 tests=checks,states=states,whole_metric_preserved=False)
    (out/"actual-second-variation-and-geometric-cone.json").write_text(json.dumps(summary,indent=2)+"\n")


if __name__=="__main__":main(*sys.argv[1:])
