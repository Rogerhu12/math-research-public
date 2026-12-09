"""Move material labels of the actual physical torus while holding its images and both marked trajectories."""
from inspect import getsource
from textwrap import dedent
from fractions import Fraction as Q
from pathlib import Path
import json
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import splu
import clarabel
import r940_continue_the_interpolated_true_world_and_tensor_at_the_new_off_grid_geometry_and_time_pair_contacts_on_the_accepted_torus as independent
import r940_relabel_the_actual_affine_torus_by_two_globally_positive_periodic_shears_fixing_both_certified_landmarks as shear

base=independent.base;field=independent.field;pair=independent.pair
OUT="actual-positive-material-return-with-all-time-pair-and-held-world-torus-prices"

def time_weights(t,knots):
    weights=np.zeros((len(t),len(knots)))
    for i,tt in enumerate(t):
        for k,a in field.knot_pair(tt,knots):weights[i,k]=a
    return weights

def ray_load(w,u,B,p):
    T=w[1:3];v=u@T;scale=2/(v@v)
    W=np.stack((u[0]*w[3]+u[1]*w[4],u[0]*w[4]+u[1]*w[5]))
    f=scale*(W@v);s=scale*(T@v)
    return (B[0][p,:,None]*f+(u[0]*B[1][p]+u[1]*B[2][p])[:,None]*s).ravel()

def quadrature_penalty(C,nk,nx,ny):
    select=C.floatM;diff=[]
    for i in range(nx):
        for j in range(ny):
            for q in ((((i+1)%nx)*ny+j),i*ny+(j+1)%ny):
                diff.append(select[i*ny+j]-select[q])
    sp=sparse.csr_matrix(np.asarray(diff))
    n=select.shape[1]
    spatial=sparse.kron(sp.T@sp+sparse.eye(n)*.1,sparse.eye(2),format="csc")
    dt=sparse.diags((-np.ones(nk-1),np.ones(nk-1)),(0,1),shape=(nk-1,nk),format="csc")
    return (sparse.kron(sparse.eye(nk),spatial)+.7*sparse.kron(dt.T@dt,sparse.eye(2*n))).tocsc()

def solve(model,W,H,z,t,knots,C,B,exact,basepeak,nx,ny):
    nk=len(knots);nc=2*len(C.free);n=nk*nc;rows=field.Rows(n+2);I=np.arange(n).reshape(nk,nc)
    L=np.linalg.inv(np.linalg.cholesky(H[:,0]))
    gaps,lo,hi,rays,_=exact
    masses=[]
    for i,(tt,w) in enumerate(zip(t,W,strict=True)):
        T=w[:,1:3];G=T@base.transpose(T);lam,E=base.spectral(G,L);logs=np.log(lam)
        weights=field.knot_pair(tt,knots)
        for side,sign in ((0,-1),(1,1)):
            for p in np.argsort(sign*logs[:,side])[-12:]:
                u=E[p,:,side];v=sign*ray_load(w[p],u,B,p)
                rows.add([*[I[k] for k,a in weights],[n]],[*[a*v for k,a in weights],[-1.]],-sign*logs[p,side])
    mid=len(rows.bounds);sites=np.unique(np.r_[np.argsort(gaps)[-170:],base.top_sites(gaps,z,100,.033)]).astype(int)
    for p in sites:
        ids=[];vals=[];u=rays[p]
        for i,sign in ((int(lo[p]),-1),(int(hi[p]),1)):
            vec=.5*sign*ray_load(W[i,p],u,B,p)
            for k,a in field.knot_pair(t[i],knots):ids.append(I[k]);vals.append(a*vec)
        rows.add(ids+[[n+1]],vals+[[-1.]],-gaps[p])
    A,b=rows.matrix();mass=quadrature_penalty(C,nk,nx,ny);gmat=A[:,:n]
    key=np.r_[np.argsort(b[:mid])[:420:6],mid+np.argsort(b[mid:])[:160:3]].astype(int)
    R=gmat[key].toarray().T;Y=splu(mass).solve(R);G=(R.T@Y+Y.T@R)/2
    ev,U=np.linalg.eigh(G);ok=ev>max(1e-10,ev[-1]*2e-10)
    V=Y@(U[:,ok]/np.sqrt(ev[ok]));S=np.zeros((n+2,V.shape[1]+2))
    S[:n,:-2]=V;S[-2:,-2:]=np.eye(2)
    upper=np.r_[np.full(n,.004),basepeak+1e-8,max(gaps)+1e-8];lower=np.r_[np.full(n,-.004),0.,0.]
    AA=sparse.vstack((A,sparse.eye(n+2),-sparse.eye(n+2)),format="csc");bb=np.r_[b,upper,-lower]
    zero=np.r_[np.zeros(n),basepeak,max(gaps)]
    if np.max(AA@zero-bb)>1e-7:raise ArithmeticError("incorrect zero material map")
    P=sparse.diags(np.r_[np.full(V.shape[1],.35),1e-9,1e-9],format="csc");cost=np.r_[np.zeros(V.shape[1]),1.,1.2]
    st=clarabel.DefaultSettings();st.verbose=False;st.time_limit=150.;st.max_iter=100
    sol=clarabel.DefaultSolver(P,cost,sparse.csc_matrix(AA@S),bb,[clarabel.NonnegativeConeT(len(bb))],st).solve()
    if sol.x is None:raise ArithmeticError(("no material response",str(sol.status)))
    co=S@np.asarray(sol.x);violation=float(np.max(AA@co-bb))
    if violation>1e-6:raise ArithmeticError(("material response infeasible",violation,str(sol.status)))
    print("TRUE LIE MATERIAL DERIVATIVE CONE",str(sol.status),V.shape,violation,co[-2:].tolist(),flush=True)
    return co[:n].reshape(nk,len(C.free),2),dict(status=str(sol.status),basis=V.shape[1],rows=A.shape[0],violation=violation,prediction=co[-2:].tolist())

def main():
    model=independent.Model();raw=Path("fresh-pair-contacts")/independent.OUT
    r=json.loads(raw.with_suffix(".json").read_text())
    with np.load(raw.with_suffix(".npz")) as f:
        W,H,z,t,knots=[f[k] for k in ("final_six","final_common_two","material","phases","real_knot_times")]
    ticks=np.rint(t*independent.CLOCK).astype(int);nx,ny=12,9;nk=len(knots)
    scope=dict(shear.__dict__,NX=nx,NY=ny,NT=nk);exec(dedent(getsource(shear.TwoAnchors)),scope)
    C=scope["TwoAnchors"](z[:2]);B=C.basis(z);weights=time_weights(t,knots)
    L=np.linalg.inv(np.linalg.cholesky(H[:,0]))
    def logs(T):
        G=T@base.transpose(T)
        return np.log(np.linalg.eigvalsh(L@G@base.transpose(L)))
    exact=pair.all_pairs(W);baseline=float(abs(logs(W[:,:,1:3])).max());bound=float(exact[0].max())
    free,info=solve(model,W,H,z,t,knots,C,B,exact,baseline,nx,ny)
    rng=np.random.default_rng(391713);test=rng.normal(size=(len(C.free),2))*.001;fd=[]
    for i,p in ((0,0),(len(t)//2,len(z)//3),(len(t)-1,914)):
        u=exact[3][p];v=[]
        for sg in (-1.,1.):
            point,J,_=C.map(z[p:p+1],sg*2e-4*test)
            moved=model.at(int(ticks[i]),point)
            tangent=u@(J[0]@moved[0,1:3]);v.append(np.log(tangent@tangent))
        exact_slope=ray_load(W[i,p],u,B,p)@test.ravel()
        fd.append(float(abs((v[1]-v[0])/4e-4-exact_slope)))
    if max(fd)>2e-5:raise ArithmeticError(("independent pullback slope",fd))
    info["physical_nonlinear_pullback_FD"]=fd
    rec=dict(complete=False,accepted=0,shape_parent=r["accepted_parent"],inherited_directed_endpoint=r["directed_endpoint"],endpoint_certificate=r["directed_endpoint"],
        baseline=[baseline,bound],solver=info,proposals=[],actual=[],marks=z[:2].tolist())
    def save():Path(OUT+".json").write_text(json.dumps(rec,separators=(",",":")))
    def chart(a,i):
        c=np.einsum("k,kvj->vj",weights[i],a*free)
        return C.map(z,c)
    needed=[]
    for a in (1.,.5,.25,.125,.0625):
        lower=C.positive(a*free)
        if min(lower)<=0:continue
        # The differential predicts which actual full field to evaluate. No predicted field can be accepted.
        approx=np.copy(W[:,:,1:3])
        for i in range(len(t)):
            q,J,_=chart(a,i);dq=(q-z+.5)%1-.5;w=W[i];T=w[:,1:3]
            if np.max(abs(dq[:2]))>1e-12:raise ArithmeticError("registered mark moved")
            second=np.stack((w[:,3],w[:,4],w[:,4],w[:,5]),axis=1).reshape(len(z),2,2,3)
            approx[i]=J@(T+np.einsum("pj,pajc->pac",dq,second,optimize=True))
        local_max=abs(logs(approx)).max(axis=(1,2));lin=float(local_max.max())
        idx=np.arange(len(z));ray=exact[3];v=np.einsum("pi,pic->pc",ray,approx[exact[2],idx])
        u=np.einsum("pi,pic->pc",ray,approx[exact[1],idx]);bb=float(.5*np.log(np.sum(v*v,1)/np.sum(u*u,1)).max())
        rec["proposals"].append(dict(alpha=a,local_six_prediction=[lin,bb],directed_partial_minima=[str(v) for v in lower]))
        needed.append((max((lin-baseline)/baseline,(bb-bound)/bound),a,np.argsort(-local_max).tolist()));del approx
    save()
    np.savez_compressed(OUT+"-proposal.npz",material_free_coefficients=free,real_knot_times=knots,pivot_ids=C.piv)
    for _,a,order in sorted(needed,key=lambda item:item[0])[:2]:
        # The old and new images coincide exactly at every time. New material points must still be evaluated on the true surface.
        new=np.lib.format.open_memmap(OUT+"-candidate.npy",mode="w+",dtype=float,shape=W.shape)
        peak=0.;markerr=0.;seen=0
        for i in order:
            stamp=ticks[i];seen+=1
            q,J,K=chart(a,i);off=model.at(int(stamp),q);new[i]=shear.pullback(off,J,K)
            Glog=logs(new[i,:,1:3]);peak=max(peak,float(abs(Glog).max()))
            markerr=max(markerr,float(np.max(abs(new[i,:2,0]-W[i,:2,0]))))
            if seen%32==1:print("TRUE NEW MATERIAL RETURN",a,seen,i,len(ticks),peak,markerr,flush=True)
            if peak>=baseline-2e-7:break
        if seen<len(ticks):
            rec["actual"].append(dict(alpha=a,table_rejection_at_phase=int(i),phases_priced=seen,measured_peak_lower=peak,anchored_position_difference=markerr))
            del new;Path(OUT+"-candidate.npy").unlink();save();continue
        other=pair.all_pairs(new);val=pair.describe(other)
        rec["actual"].append(dict(alpha=a,peak=peak,pair=val,independent_mark_position_error=markerr))
        if markerr>2e-6:raise ArithmeticError("new complete material evaluator did not reproduce the anchored worlds")
        if peak<baseline-2e-7 and val["half_log"]<bound-2e-7:
            rec.update(accepted=1,selected_alpha=a,selected_peak=peak,selected_pair=val)
            np.savez_compressed(OUT+".npz",final_six=new,final_common_two=H,material=z,phases=t,
                material_free_coefficients=a*free,real_knot_times=knots,material_pivot_ids=C.piv)
        del new;Path(OUT+"-candidate.npy").unlink();save()
        if rec["accepted"]:break
    rec["complete"]=True;save()
    print("FINAL REGISTERED TRUE THREE-GRAM AND ENTIRE TIME-PAIR RESULT",rec["accepted"],rec["actual"],flush=True)
if __name__=="__main__":main()
