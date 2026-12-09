"""Integrate exact-Gram tangent targets as smooth clamped Cartesian displacements of a complete disk."""
from pathlib import Path
import json
import time
import numpy as np
from scipy.interpolate import BSpline
from scipy.linalg import cho_factor,cho_solve
from scipy.optimize import linprog
import r940_fit_the_full_gamma20_cap_to_its_unfiltered_harmonic_area_moments_and_registered_metric_with_two_physical_dirichlet_adjoint_fields as physical
prior=physical.prior
current=prior.current
latest=prior.latest
OUT="actual-gamma20-stiefel-dirichlet-clamped-spatial-directions"

class Quintic:
    def __init__(self,m=26):
        self.m=m;self.k=m//2
        knots=np.r_[np.full(6,-1.),[(2*j-(m-5))/(m-5) for j in range(1,m-5)],np.ones(6)]
        self.Q=BSpline(knots,np.eye(m),5)
    def ingredients(self,x,y,ax):
        px=-1 if ax==0 else 1;py=-1 if ax==2 else 1
        X=[self.Q(x,d) for d in range(3)];Y=[self.Q(y,d) for d in range(3)]
        A=[a[:,:self.k]+px*a[:,::-1][:,:self.k] for a in X];B=[b[:,:self.k]+py*b[:,::-1][:,:self.k] for b in Y]
        z=x*x+y*y;o=1-z;v=z*z;delta=.009**2;den=v+delta
        # Order four at the regular Cartesian pole and order three on the physical outer rim.
        g=v/den;gz=2*z*delta/den**2;gzz=2*delta*(delta-3*v)/den**3
        f=g*o**3;fz=gz*o**3-3*g*o**2;fzz=gzz*o**3-6*gz*o**2+6*g*o
        return A,B,[f,2*x*fz,2*y*fz,2*fz+4*x*x*fzz,4*x*y*fzz,2*fz+4*y*y*fzz]
    def fields(self,x,y,ax,coefficients=None):
        A,B,F=self.ingredients(x,y,ax)
        def val(i,j):
            if coefficients is None:return (A[i][:,:,None]*B[j][:,None,:]).reshape(len(x),-1)
            return np.einsum("ni,kij,nj->nk",A[i],coefficients,B[j],optimize=True)
        f,fx,fy,fxx,fxy,fyy=[v[:,None] for v in F]
        p=val(0,0);px=val(1,0);py=val(0,1)
        return (f*p,fx*p+f*px,fy*p+f*py,fxx*p+2*fx*px+f*val(2,0),
                fxy*p+fx*py+fy*px+f*val(1,1),fyy*p+2*fy*py+f*val(0,2))

def rotate_to_cartesian(d):
    P,Q,D,z,A,B,ap,bp,e,S,ev,v=d.data
    T=np.stack((np.column_stack((np.cos(d.u),np.sin(d.u))),np.column_stack((-np.sin(d.u),np.cos(d.u)))),axis=1)
    H=D@S@D.swapaxes(-1,-2)
    return T.swapaxes(-1,-2)@P,T.swapaxes(-1,-2)@H@T,ev

def fit(d,qs,x,q,h):
    d.evaluate(x,q,h);P,H,ev=rotate_to_cartesian(d)
    L=np.linalg.cholesky(H);I=np.linalg.inv(L)
    X=d.r*np.cos(d.u);Y=d.r*np.sin(d.u)
    radii=np.unique(d.r);edges=np.r_[0.,(radii[:-1]+radii[1:])/2,1.]
    area=np.repeat(np.diff(edges**2)/2,len(d.u)//len(radii));area/=area.sum()
    worst=np.max(abs(np.log(ev)),axis=1);mx=max(worst)
    shape=[];evaluation=[]
    for stiffness,emphasis in ((.025,0),(.08,0),(.035,5),(.105,5),(.018,16)):
        weight=area*(1+emphasis*(worst/mx)**4);weight/=weight.sum()
        operators=[];derivs=[];solvers=[]
        for ax in range(3):
            F=qs.fields(X,Y,ax)
            V=np.stack((F[1],F[2]),axis=1);Z=I@V
            # This integral penalizes physical-coordinate Hessians of these clamped displacement
            # functions on the fixed Cartesian unit disk. It is a proposal norm, not a curvature proof.
            ridge=sum(a*np.einsum("ni,n,nj->ij",F[t],area,F[t],optimize=True) for t,a in ((3,1.),(4,2.),(5,1.)))
            normal=np.einsum("nij,n,nik->jk",Z,weight,Z,optimize=True)
            normal+=stiffness**2*ridge
            normal+=np.eye(len(normal))*(3.e-8*np.trace(normal)/len(normal)+1.e-13)
            operators.append(np.einsum("nij,n->jni",Z,weight,optimize=True).reshape(Z.shape[-1],-1))
            derivs.append(V);solvers.append(cho_factor(normal,lower=True,check_finite=False))
        now=P.copy();history=[];cs=None
        for loop in range(5):
            U,s,Vh=np.linalg.svd(I@now,full_matrices=False);star=L@(U@Vh)
            exact=float(np.max(abs(star@star.swapaxes(-1,-2)-H)))
            if exact>1.e-10*np.max(abs(H)):raise ArithmeticError(("projected frame Gram error",exact))
            Y0=I@(star-P)
            cs=[cho_solve(solvers[a],operators[a]@Y0[:,:,a].ravel(),check_finite=False) for a in range(3)]
            now=P+np.stack([derivs[a]@cs[a] for a in range(3)],axis=-1)
            wh=I@now;ev1=np.linalg.eigvalsh(wh@wh.swapaxes(-1,-2));lr=np.log(ev1)
            history.append(dict(iteration=loop,exact_frame_gram_error=exact,
                integrable_position_log_peak=float(np.max(abs(lr))),integrable_position_log_rms=float(np.sqrt(np.mean(lr**2))),
                integration_loss=float(np.sqrt(np.sum(weight[:,None,None]*(I@(now-star))**2)))))
        shape.append(np.asarray(cs).reshape(3,qs.k,qs.k));evaluation.append(dict(stiffness=stiffness,emphasis=emphasis,steps=history))
    return np.array(shape),evaluation

class ActualWorld:
    def __init__(self,w,z):
        self.prior=w;self.base=w.base;self.C=w.C;self.S=w.S;self.z=z;self.n=w.n+len(z)
        self.qs=Quintic(z.shape[-1]*2)
    def pole(self,x):return self.prior.pole(x[:self.prior.n])
    def fields(self,s,u,orders=(0,1,2,3,4,5)):
        r=1-s/self.S;c=np.cos(u);a=np.sin(u);x=r*c;y=r*a
        xs=(-c/self.S)[:,None];ys=(-a/self.S)[:,None];xu=-y[:,None];yu=x[:,None]
        result=[]
        for i in range(3):
            F,X,Y,XX,XY,YY=self.qs.fields(x,y,i,self.z[:,i])
            P=(F,xs*X+ys*Y,xu*X+yu*Y,xs**2*XX+2*xs*ys*XY+ys**2*YY,
               xs*xu*XX+(xs*yu+ys*xu)*XY+ys*yu*YY+a[:,None]*X/self.S-c[:,None]*Y/self.S,
               xu**2*XX+2*xu*yu*XY+yu**2*YY-x[:,None]*X-y[:,None]*Y)
            result.append(np.stack([P[k] for k in orders],axis=1))
        return np.concatenate((self.prior.fields(s,u,orders),np.stack(result,axis=2)),axis=-1)

def restore():
    w,sh,H,_,q0,q1,_,_,reg,_=physical.restore()
    [f]=list(Path("actual-moment").rglob(physical.OUT+".npz"))
    with np.load(f) as z:
        x=np.r_[z["world"],z["quintic_world"],z["latest_curvature_coefficients"]]
        if len(x)!=w.n:raise ArithmeticError("lost actual moment endpoint")
        return w,sh,H,x,q0,q1,z["second_pair_disk_shears"],z["target"],reg,{k:z[k].copy() for k in z.files}

def proposal(d,v,g,x,q,h,learned):
    d.evaluate(x,q,h,True);v.evaluate(x,q,h)
    ex=v.subset(current.active_held(v));ex.evaluate(x,q,h,True)
    a,X,Q,H=[np.concatenate((f,j)) for f,j in zip(d.rows(),ex.rows())]
    k=len(x);nc=len(q);nh=len(h);N=k+nc+nh
    row=np.c_[X,Q,H];one=np.ones(len(a))
    A=[np.c_[row,-one],np.c_[-row,-one]];B=[-a,a]
    _,K,Kb=d.target.curvature(h);A.append(np.c_[np.zeros((len(K),k+nc)),K,np.zeros(len(K))]);B.append(Kb)
    g.values(x);G,Gb=g.linear();A.append(np.c_[G,np.zeros((len(G),nc+nh+1))]);B.append(Gb)
    lim=np.r_[np.full(g.W.base.n,.013),np.full(k-g.W.base.n-learned,.032),
              np.full(learned,.8),np.full(nc,.016),np.full(nh,.08)]
    A=np.vstack(A);B=np.concatenate(B);bounds=list(zip(-lim,lim))+[(0,None)]
    z=linprog(np.r_[np.zeros(N),1.],A_ub=A,b_ub=B,bounds=bounds,method="highs")
    if not z.success:return None,z.message
    cap=z.x[-1]+min(.00023,max(.00002,.016*(max(abs(a))-z.x[-1])))
    L=np.vstack((np.c_[A[:,:-1],np.zeros(len(A))],np.c_[np.eye(N),-lim],np.c_[-np.eye(N),-lim]))
    u=linprog(np.r_[np.zeros(N),1.],A_ub=L,b_ub=np.r_[B-A[:,-1]*cap,np.zeros(2*N)],bounds=bounds[:-1]+[(0,1.000001)],method="highs")
    y=u.x if u.success else z.x
    return (y[:k],y[k:k+nc],y[k+nc:N],float(z.x[-1])),z.message

def whole_axes(bank,w,x):
    # Retain the entire material radius on both actual mirror curves, neighbouring rays on
    # both sides, and every radial polynomial seam. The previously missed point had r=.47444.
    rr=np.unique(np.r_[np.linspace(.0006,.9999,813),np.clip(1-w.C.s/w.S,.0002,.99995)])
    u0=np.unique(np.r_[0.,.001,.003,.006,.012,.022,.035,.052,.074,.1])
    u0=np.r_[u0,np.pi/2-u0];r,u=np.meshgrid(rr,u0,indexing="ij")
    bank.add(w,x,w.S*(1-r.ravel()),u.ravel())

def main():
    start=time.perf_counter();original,sh,H,x,q0,q1,q,h,reg,data=restore();shear=prior.parent.Shears()
    [r]=list(Path("actual-moment").rglob(physical.OUT+".json"));saved=json.loads(r.read_text())
    active=saved["geometry"]["worst_focal_s_u"]
    w0,x,oldbank,oldg,newcenters,recovery=prior.repair_parent(original,x,sh,q,(H,h),reg,q0,q1,shear,
                                                              known_foot=active,additional_bank=whole_axes)
    del oldbank,oldg
    print("INITIAL GLOBAL AXIS FOCAL RECOVERY",json.dumps(recovery,separators=(",",":")),flush=True)
    base=current.Evaluator(w0,H,reg,q0,q1,shear,48,88,False)
    fields,report=fit(base,Quintic(),x,q,h)
    del base
    w=ActualWorld(w0,fields);x=np.r_[x,np.zeros(len(fields))]
    # Check all mixed and pure two-jets of the projected position, independently of the feed geometry.
    rng=np.random.default_rng(221);s=w.S*rng.uniform(.005,.996,60);u=rng.uniform(.04,1.53,len(s))
    coeff=np.r_[np.zeros(w0.n),rng.normal(size=len(fields))]
    F=lambda a,b:w.fields(a,b)@coeff
    eps=2.e-6;ds=(F(s+eps,u)-F(s-eps,u))/(2*eps);du=(F(s,u+eps)-F(s,u-eps))/(2*eps)
    f=F(s,u);fd=float(max(np.max(abs(ds[:,[0,1,2]]-f[:,[1,3,4]])),np.max(abs(du[:,[0,1,2]]-f[:,[2,4,5]]))))
    if fd>2.e-5:raise ArithmeticError(("true C2 projected shape",fd))
    d=current.Evaluator(w,H,reg,q0,q1,shear,58,108,True);v=current.Evaluator(w,H,reg,q0,q1,shear,91,158,False)
    bank=latest.Bank(w,x);physical.radial_bank(bank,w,x);whole_axes(bank,w,x)
    g=current.short.Geometry(w,sh,313);s,u,k=bank.top(100);s,u,k=latest.refine(w,x,s,u,12);bank.add(w,x,s,u);current.local.append_stations(g,s,u)
    money=physical.CompleteDisk(w,H.rad,48,92)
    initial=v.evaluate(x,q,h);am=money.evaluate(x);g0=g.values(x);g0["balls"]=g.balls();hist=[]
    print("COMPLETE CLAMPED STIEFEL RESTORATION",json.dumps(report,separators=(",",":")),fd,initial,flush=True)
    for it in range(8 if recovery["actual_final_focal"]<.9998 else 0):
        b=d.evaluate(x,q,h);bh=v.evaluate(x,q,h);delta,msg=proposal(d,v,g,x,q,h,len(fields))
        if delta is None:hist.append(dict(ok=False,status=msg));break
        dx,dq,dh,pred=delta;Y=bank.delta(w,dx);accepted=False;trials=[]
        for i in range(12):
            a=2.**-i;X=x+a*dx;Q=q+a*dq;HH=h+a*dh
            if min(shear.positive(Q))<.03:continue
            try:tt=d.evaluate(X,Q,HH);ht=v.evaluate(X,Q,HH);cur=H.curvature(HH)[0]
            except (ValueError,np.linalg.LinAlgError):continue
            V=bank.F+a*Y;ks=latest.pointscore(V);peak=float(ks.max());dia=float(2*max(np.linalg.norm(V[:,0],axis=1)))
            if peak>=.9998 or dia>=10.0998 or ht["log_peak"]>=bh["log_peak"]-1.e-6 or tt["log_peak"]>=b["log_peak"]-1.e-6 or max(map(abs,cur.values()))>.97/1.01**2:
                trials.append(dict(a=a,peak=peak,diameter=dia,train=tt["log_peak"],held=ht["log_peak"]));continue
            anew=money.evaluate(X)
            if anew["flux_six_norm"]>1.018*am["flux_six_norm"] or anew["norm"]>1.018*am["norm"]:continue
            ids=latest.feet(bank.s,bank.u,ks,72);s,u,k=latest.refine(w,X,bank.s[ids],bank.u[ids],10);current.local.append_stations(g,s,u)
            geo=g.values(X);geo["balls"]=g.balls()
            accepted=max(peak,float(max(k)),geo["focal"])<.9998 and geo["centered_diameter"]<10.0998 and max(geo["balls"])<1.
            trials.append(dict(a=a,held=ht["log_peak"],geometry=geo,area_norm=anew["norm"],flux_norm=anew["flux_six_norm"],ok=bool(accepted)))
            if accepted:x,q,h=X,Q,HH;am=anew;bank.F=V;bank.add(w,x,s,u);break
        hist.append(dict(it=it,status=msg,predicted=pred,accepted=bool(accepted),new_world_amplitudes=x[-len(fields):].tolist(),trials=trials))
        print("TRUE SMOOTH CLAMPED COFRAME AND COMPLETE METRIC TRIAL",json.dumps(hist[-1],separators=(",",":")),flush=True)
        if not accepted:break
    del d,v,money
    final=current.Evaluator(w,H,reg,q0,q1,shear,147,244,False).evaluate(x,q,h)
    ms=physical.CompleteDisk(w,H.rad,79,154).evaluate(x)
    geo=current.short.Geometry(w,sh,323);s,u,k=bank.top(96);s,u,k=latest.refine(w,x,s,u,14);current.local.append_stations(geo,s,u)
    stats=geo.values(x);stats["balls"]=geo.balls()
    n0=original.prior.prior.n;n1=original.prior.n
    data.update(world=x[:n0],quintic_world=x[n0:n1],latest_curvature_coefficients=x[n1:original.n],
                curvature_repair68_centers=newcenters,curvature_repair68_coefficients=x[original.n:w0.n],
                stiefel_clamped_cap_coefficients=fields,stiefel_amplitudes=x[w0.n:],second_pair_disk_shears=q,target=h)
    np.savez_compressed(OUT+".npz",**data)
    record=dict(parent=48352936532,geometric_recovery=recovery,initial=initial,initial_geom=g0,final=final,area_and_flux=ms,geometry=stats,
       minimum_shear=shear.directed_lower(q),target_K=H.curvature(h)[0],geometry_search=float(max(k)),spatial_difference=fd,
       inner_projection_iterations=report,accepted_history=hist,seconds=time.perf_counter()-start)
    Path(OUT+".json").write_text(json.dumps(record,separators=(",",":"),allow_nan=False))
    print("ACTUAL FULL PRIOR AND INTEGRABLE CARTESIAN STIEFEL END",json.dumps(record,separators=(",",":"),allow_nan=False),flush=True)
if __name__=="__main__":main()
