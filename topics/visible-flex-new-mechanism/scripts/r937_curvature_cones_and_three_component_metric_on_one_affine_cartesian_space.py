"""Finite affine Cartesian steps with a common R937 metric and R938 curvature cones on actual marked sites."""
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,vstack,hstack,eye
from r938_finite_curvature_and_ordered_ball_polynomials_for_registered_Cartesian_steps import square_envelope,pieces
from r937_fixed_chart_gram_cones_and_joint_rolling_spectral_planes import PolarSamples


def selected(records,count):
    # The global peaks and each nonempty band/sector contribute true labels.
    values=records.r*np.max(abs(records.k),axis=1)
    ix=list(np.argsort(values)[-count:])
    for grp in np.array_split(np.argsort(records.t,kind='stable'),12):
        if len(grp):ix.append(grp[np.argmax(values[grp])])
    for j in range(12):
        binid=(records.p%(2*np.pi))*(12/(2*np.pi))
        g=np.flatnonzero((binid>=j)&(binid<j+1))
        if len(g):ix.append(g[np.argmax(values[g])])
    return np.unique(ix)


def active_envelopes(S,dense,delta):
    # The physical trial has exactly the same fixed registration throughout.
    # Columns of delta label the coefficient combinations in this solve.
    Q=delta.reshape(*S.q.shape,-1)
    measures=[];seen=set()
    for n,d in enumerate(dense):
        ids=selected(d,22);cells=S.basis(d.t[ids],d.p[ids])
        jac=np.einsum('nij,jwl->niwl',cells,Q,optimize=True)
        for idx,j in enumerate(ids):
            tag=(float(d.t[j]),float(d.p[j]))
            if tag in seen:continue
            seen.add(tag);rec=square_envelope(d.Y[j],jac[idx])
            measures.append((n,tag,float(d.r),rec))
    return measures


def signed_geometry(space,records,x):
    out=[];worst=-np.inf
    for mesh,label,r,rec in records:
        cap=max(1./r,float(np.max(abs(rec['k'])))*(1.+1.e-10))
        old=float(np.max(abs(rec['k'])))/cap
        # An interior fixed reference is essential near the curvature cap.
        rho=1.-.16*max(0.,1.-old)
        lo,dlo,upper,dupper=pieces(rec,x)
        values=np.r_[rho-lo,r*upper-r*cap*rho*rho];J=np.vstack((-dlo,r*dupper))
        if not (np.isfinite(values).all() and np.isfinite(J).all()):raise ArithmeticError('nonfinite finite curvature cone')
        worst=max(worst,float(values.max()))
        out.append((values,J,dict(mesh=mesh,label=label,radius=r,curvature_cap=cap,reference_singular_floor=rho,
                                 old_principal_range=rec['k'].tolist(),minimum_new_frame=float(lo),finite_norms=upper.tolist())))
    return out,worst


class NamedPolar(PolarSamples):
    def __init__(self,grid,space):
        L=np.linalg.inv(np.linalg.cholesky(grid.P))
        self.B=L@(grid.Y[:,1:3]+grid.columns@space.q)
        self.J=L@grid.columns
        ev,V=np.linalg.eigh(self.B@self.B.swapaxes(1,2))
        if not np.isfinite(ev).all() or ev.min()<=0:raise ArithmeticError('singular fixed-latitude centre')
        self.U=((V/np.sqrt(ev)[:,None,:])@V.swapaxes(1,2))@self.B
        self.eta=float(np.max(abs(ev-1)));self.full_size=space.q.size


def solve(space,C,M,nets,dense,obstacles,directions,goal=.04,max_cuts=15):
    D=np.asarray(directions);n=D.shape[1]
    if D.shape[0]!=space.q.size:raise ValueError('Cartesian basis misalignment')
    frozen=[NamedPolar(g,space) if hasattr(g,'material_r') else PolarSamples(g,space,C,M) for g in nets];physical=active_envelopes(space,dense,D)
    x=np.zeros(n);frac=0.;A=[];b=[];history=[];accepted=[]
    for h in obstacles:
        if h.name=='fixed_metric':continue
        # Actual worst ordered-ball tangent planes are retained as necessary
        # local models, followed by the full signed physical replay.
        A.append(np.column_stack((h.jac@D,np.zeros(len(h.value)))))
        b.append(max(0.,h.bound)+1.e-6-h.value)
    for k in range(max_cuts):
        before=len(A);full=D@x;metric=[];worst=-np.inf
        for mesh in frozen:
            X,low,upper,u,v=mesh.values(full,'polar')
            e=mesh.eta;new=e*(1-goal)
            a0,a1=np.sqrt(max(0.,1.-e)),np.sqrt(max(0.,1.-new))
            b0,b1=np.sqrt(1.+e),np.sqrt(1.+new)
            metric.append(float(np.max(abs(np.linalg.eigvalsh(X@X.swapaxes(1,2))-1.))))
            for lower,excess,axes in ((True,a0+(a1-a0)*frac-low,u),(False,upper-b0-(b1-b0)*frac,v)):
                worst=max(worst,float(excess.max()))
                ix=np.argsort(excess)[-28:]
                if k:ix=ix[excess[ix]>1.e-9]
                if not len(ix):continue
                z=axes[ix]
                U=np.einsum('ni,nij->nj',z,mesh.U[ix] if lower else X[ix])
                if not lower:U/=np.linalg.norm(U,axis=1)[:,None]
                grad=mesh.plane(ix,z,U)@D
                J=np.column_stack((-grad if lower else grad,np.full(len(ix),a1-a0 if lower else b0-b1)))
                A.append(J);b.append(J[:,:-1]@x+J[:,-1]*frac-excess[ix])
        checks,geometry=signed_geometry(space,physical,x)
        for v,j,_ in checks:
            inds=np.flatnonzero(v>1.e-9) if k else np.argsort(v)[-2:]
            if not len(inds):continue
            rows=j[inds]
            A.append(np.column_stack((rows,np.zeros(len(inds)))));b.append(rows@x-v[inds])
        info=dict(iteration=k,relative_improvement=frac,metric=metric,
                  metric_cone_excess=worst,curvature_cone_excess=geometry)
        history.append(info)
        if k and np.any(x) and max(worst,geometry)<3.e-8:
            accepted.append((full,info,[z[2] for z in checks]));break
        if k and len(A)==before:break
        rows=csr_matrix(np.vstack(A));right=np.concatenate(b)
        I=eye(n,format='csr');N=csr_matrix((n,1))
        constraints=vstack((hstack((rows[:,:n],csr_matrix((rows.shape[0],n)),rows[:,-1:])),
                            hstack((I,-I,N)),hstack((-I,-I,N))),format='csr')
        rhs=np.r_[right,np.zeros(2*n)]
        lp=linprog(np.r_[np.zeros(n),np.full(n,1.e-7),-1.],A_ub=constraints,b_ub=rhs,
                   bounds=[(-1.,1.)]*n+[(0.,1.)]*n+[(0.,1.)],method='highs')
        info['solver']=lp.message
        if not lp.success:break
        x=lp.x[:n];frac=lp.x[-1]
    return accepted,dict(full_cartesian_dimension=space.q.size,subspace_dimension=n,physical_sites=len(physical),
                         true_fixed_metric=True,all_angle_curvatures_at_selected_sites=True,continuous_shell_verified=False,
                         cuts=history)
