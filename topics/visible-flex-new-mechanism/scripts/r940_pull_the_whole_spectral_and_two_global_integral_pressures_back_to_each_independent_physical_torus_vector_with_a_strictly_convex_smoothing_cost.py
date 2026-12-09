"""Full registered spectral and global-integral derivatives for a physical Gaussian vector space."""
import numpy as np
from scipy import sparse
from scipy.spatial import cKDTree
from types import SimpleNamespace
import clarabel
import r940_solve_the_actual_torus_at_every_gaussian_world_center_and_time_knot_in_all_three_vector_components_under_both_real_rolling_systems as field

base=field.base
def instantaneous(w,H,z,centers,h,quad):
    T,G,N,B,K,U=base.shape(w);area=np.linalg.norm(np.cross(T[:,0],T[:,1]),axis=1)
    weights=area*quad;inv=np.linalg.inv(G);pin=base.transpose(T)@inv
    shape=pin@B@base.transpose(pin)
    curvature=K.mean(axis=1)
    L=np.linalg.inv(np.linalg.cholesky(H[:,0]));values,axes=base.spectral(G,L)
    logs=np.log(values)
    metric=np.zeros((len(centers),3));volume=metric.copy();mean=metric.copy();normal=metric.copy()
    for start in range(0,len(w),160):
        ix=slice(start,start+160);n=N[ix];wt=weights[ix]
        b,y=field.jets(w[ix,0],centers,h)
        gn=np.einsum("pjc,pc->pj",y,n,optimize=True)
        yt=y-gn[:,:,None]*n[:,None,:]
        yt2=np.einsum("pjc,pjc->pj",yt,yt)
        trh=b*(yt2-np.einsum("pj,pj->p",b,yt2)[:,None])
        projected_grad=b[:,:,None]*yt
        raw=curvature[ix,None,None]*projected_grad-np.einsum("pab,pjb->pja",shape[ix],projected_grad,optimize=True)
        raw+=.5*(trh+2*curvature[ix,None]*b*gn)[:,:,None]*n[:,None,:]
        volume+=np.einsum("p,pjc->jc",wt,projected_grad,optimize=True)
        mean+=np.einsum("p,pjc->jc",wt,raw,optimize=True)
        normal-=np.einsum("p,pj,pc->jc",wt*np.prod(K[ix],axis=1),b,n,optimize=True)
        for a in range(2):
            u=axes[ix,:,a];v=np.einsum("pi,pic->pc",u,T[ix])
            slope=b*np.einsum("pjc,pc->pj",y,v,optimize=True)
            metric+=np.einsum("p,pj,pc->jc",2*quad[ix]*logs[ix,a]/values[ix,a],slope,v,optimize=True)
    material=-np.einsum("p,pa,pia,pja->pij",quad,logs,axes,axes,optimize=True)
    return metric,material,volume,mean,normal,np.array([weights.sum(),weights@curvature]),logs
def graph_penalty(model,size):
    n=model.n;m=model.nj;nk=model.nk
    rows=[];cols=[];data=[]
    def edge(a,b,w):
        row=0 if not rows else rows[-1]+1
        rows.extend((row,row));cols.extend((a,b));data.extend((w,-w))
    anchors=model.z[model.centers_idx];tree=cKDTree(anchors,boxsize=1.)
    pairs={tuple(sorted((i,int(j)))) for i,js in enumerate(tree.query(anchors,k=6)[1]) for j in js if i!=j}
    for k in range(nk):
        for i,j in pairs:
            for c in range(3):edge(3*(k*m+i)+c,3*(k*m+j)+c,.45)
        if k:
            dt=model.knots[k]-model.knots[k-1]
            for x in range(3*m):edge(3*k*m+x,3*(k-1)*m+x,.12/np.sqrt(dt))
    Z=sparse.coo_matrix((data,(rows,cols)),shape=(max(rows)+1,n)).tocsc()
    diag=np.r_[np.full(model.nw,.06),np.full(model.nh,2.),1.,1e-6]
    return (size*(Z.T@Z+sparse.diags(diag))).tocsc()
class IntegralPressure:
    def __init__(self,model):
        self.model=model
        z=model.z;q=field.global_field.weights(z)
        t=model.t;dt=np.r_[t[1]-t[0],t[2:]-t[:-2],t[-1]-t[-2]]/2
        self.gradient=np.zeros(model.n);mass=[];energy=0.;mom=[];checks=[]
        for i,(tt,w) in enumerate(zip(t,model.w,strict=True)):
            per=[]
            for loop,(k,a) in enumerate(field.knot_pair(tt,model.knots)):
                data=instantaneous(w,model.h,z,model.centers[k],model.width,q)
                dG,ds,dA,dM,normal,integrals,logs=data
                self.gradient[model.kcols[k]]+=dt[i]*a*dG.ravel()
                per.append((k,a,dA,dM))
                if loop==0:
                    energy+=dt[i]*np.sum(q[:,None]*logs*logs)/2
                    self.gradient[model.hcols]+=dt[i]*np.einsum("pij,pijc->c",ds,model.basis[:,0],optimize=True)
                    if i in (0,len(t)//2,len(t)-1):
                        rng=np.random.default_rng(183+i);v=rng.normal(size=dM.shape)*.02
                        step=2e-5;dw=field.global_field.unit_field(w,model.centers[k],v,model.width)
                        diff=(field.global_field.moments(w+step*dw,q)-field.global_field.moments(w-step*dw,q))/(2*step)
                        raw_gram=(np.sum(q[:,None]*np.log(np.linalg.eigvalsh(model.white@(w[:,1:3]+step*dw[:,1:3])@base.transpose(w[:,1:3]+step*dw[:,1:3])@base.transpose(model.white)))**2)
                                 -np.sum(q[:,None]*np.log(np.linalg.eigvalsh(model.white@(w[:,1:3]-step*dw[:,1:3])@base.transpose(w[:,1:3]-step*dw[:,1:3])@base.transpose(model.white)))**2))/(4*step)
                        errors=np.abs([diff[0]-np.sum(v*dA),diff[1]-np.sum(v*dM),raw_gram-np.sum(v*dG)])
                        if errors.max()>2e-6:raise ArithmeticError(("global derivatives",i,errors.tolist()))
                        checks.append(dict(time=float(tt),FD=errors.tolist(),closed_surface_normal_comparison=float(np.sum(v*(dM-normal)))))
            mass.append(integrals);mom.append(per)
        mass=np.asarray(mass);avg=dt@mass
        if min(avg)<=0:raise ValueError("positive oriented global integrals required on this selected input")
        rms=np.sqrt(energy);self.gradient*=.35/(2*max(rms,1e-9))
        # Derivative of a dimensionless squared discrepancy to the time average.
        # The derivative of the subtracted mean cancels. The varying denominator
        # contributes minus the averaged square of the relative deviation.
        dif=(mass-avg)/avg
        dif=dif-dt@(dif*dif)
        for i,per in enumerate(mom):
            for k,a,dA,dM in per:
                self.gradient[model.kcols[k]]+=.30*dt[i]*a*(dif[i,0]*dA/avg[0]+dif[i,1]*dM/avg[1]).ravel()
        self.report=dict(weighted_log_rms=float(rms),average_integrals=avg.tolist(),ranges=np.ptp(mass,axis=0).tolist(),
                         FD=checks,maximum_objective_gradient=float(max(abs(self.gradient))))
        self.P=graph_penalty(model,.006)
    def solve(self,c,**kw):
        A=kw["A_ub"].tocsc();b=np.asarray(kw["b_ub"]);n=len(c);bounds=kw["bounds"]
        upper=np.array([x[1] for x in bounds]);lower=np.array([x[0] for x in bounds])
        I=sparse.eye(n,format="csc");AA=sparse.vstack((A,I,-I),format="csc");bb=np.r_[b,upper,-lower]
        settings=clarabel.DefaultSettings();settings.verbose=False;settings.time_limit=590.;settings.max_iter=130
        s=clarabel.DefaultSolver(sparse.triu(self.P,format="csc"),c+self.gradient,AA,bb,[clarabel.NonnegativeConeT(len(bb))],settings).solve()
        status=str(s.status)
        if s.x is None or status not in ("Solved","AlmostSolved","MaxIterations","MaxTime"):
            return SimpleNamespace(x=None,status=2,message=status)
        x=np.array(s.x)
        if not np.all(np.isfinite(x)) or np.max(AA@x-bb)>2e-6:return SimpleNamespace(x=None,status=3,message=status)
        return SimpleNamespace(x=x,status=0,message=status)
