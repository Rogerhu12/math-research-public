"""Two physical material moments in the finite positive space-time kernel span."""
import numpy as np
from scipy.optimize import minimize
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def fresh_pair(R,K,X,Y,u,B):
    # Columns of R represent the initial and moving signed moment, after all locks.
    a,c,b=(R.T@K@R)[[0,0,1],[0,1,1]]
    u=u/np.linalg.norm(u)
    def residual(v):
        return R[:,1,None]*u-R[:,0,None]*v
    def norm(F):
        return np.sqrt(max(0.,float(np.sum(F*(K@F)))))
    def f(v):
        return float(u@Y-v@X+B*np.sqrt(max(0.,b+a*(v@v)-2*c*(u@v))))
    def df(v):
        den=np.sqrt(max(0.,b+a*(v@v)-2*c*(u@v)))
        return -X+B*(a*v-c*u)/max(1.e-12,den)
    cons=dict(type='ineq',fun=lambda v:1.-v@v,jac=lambda v:-2*v)
    V=[np.zeros(3),X/max(1.e-14,np.linalg.norm(X)),u,-u]
    sol=minimize(f,V[1],jac=df,method='SLSQP',bounds=[(-1.,1.)]*3,constraints=[cons],
                 options=dict(ftol=1.e-12,maxiter=120))
    if np.isfinite(sol.x).all():V.append(sol.x/max(1.,np.linalg.norm(sol.x)))
    V=[v/max(1.,np.linalg.norm(v)) for v in V]
    candidates=[np.zeros((len(K),3))]
    for v in V:
        H=residual(v);n=norm(H)
        if n>1.e-12:candidates.append(H*(B/n))
    if a>1.e-16 and np.linalg.norm(X)<=B*np.sqrt(a):
        # Feasible even when the dual maximizing representer vanishes.
        H=-R[:,0,None]*X/a;k=R[:,1]-(c/a)*R[:,0]
        n=np.sqrt(max(0.,float(k@K@k)))
        if n>1.e-12:H+=k[:,None]*u*np.sqrt(max(0.,B*B-X@X/a))/n
        candidates.append(H)
    def read(H):
        # This radial shortening also handles roundoff after a near-singular Gram solve.
        H=H*min(1.,B/max(1.e-14,norm(H)));xy=R.T@K@H
        return float(u@(Y+xy[1])-np.linalg.norm(X+xy[0])),H,xy
    best=max((read(H) for H in candidates),key=lambda z:z[0])
    upper=min(f(v) for v in V)
    return best[1],dict(moment_gram=[[float(a),float(c)],[float(c),float(b)]],budget=B,
          actual_RKHS_norm=norm(best[1]),original_initial=X,original_moving=Y,displacements=best[2],
          finite_directional_primal=best[0],finite_directional_dual_upper=upper,
          optimization_gap=upper-best[0],signed_physical_norm_lower=float(np.linalg.norm(Y+best[2][1])-np.linalg.norm(X+best[2][0])),
          dual_solve_status=int(sol.status))


@measured('R940C_nonnegative_kernel_energy_remaining_after_true_jet_repair_and_both_material_moment_updates')
def signed_moves(active,kernel,coef,D,macro_bound):
    K=kernel.matrix;co=coef.reshape(-1,3);R=[]
    # Hold the existing curvature repair exactly at these nodes; its full continuous field elsewhere can change.
    for i,node in enumerate(active.nodes):
        if node['curvature']:R.extend(range(6*i,6*i+6))
    for i,j,_ in active.contacts:
        R.extend(range(6*i,6*i+3));R.extend(range(6*j,6*j+3))
    R=np.unique(R).astype(int)
    # Riesz vectors also include the three components of the old repair. This keeps all cross-energies zero.
    Q=np.column_stack((np.eye(len(K))[:,R],co))
    KQ=K@Q;A=(Q.T@KQ);w,V=np.linalg.eigh((A+A.T)/2);ix=w>max(1e-13,1e-10*np.max(w,initial=0.))
    P=Q@(V[:,ix]/np.sqrt(w[ix]))
    KM=K@co;oldnorm=float(np.sum(co*KM));ans=[]
    for xi,yi,weights,u in active.chords:
        w=np.asarray(weights).copy();w[0]-=np.sum(w);w/=np.sum(abs(w))
        C=np.zeros((len(K),2));np.add.at(C[:,0],6*np.array(xi),w);np.add.at(C[:,1],6*np.array(yi),w)
        C0=C-P@(P.T@(K@C));X=w@np.array([active.nodes[i]['y'][0] for i in xi]);Y=w@np.array([active.nodes[i]['y'][0] for i in yi])
        add=C.T@KM;X+=add[0];Y+=add[1]
        u=Y/np.linalg.norm(Y) if np.linalg.norm(Y)>1.e-12 else u
        H,stat=fresh_pair(C0,K,X,Y,u,macro_bound);delta=K@H
        lock=float(np.max(abs(delta[R]),initial=0.));orth=float(np.max(abs(co.T@delta),initial=0.))
        if not np.isfinite([lock,orth,stat['optimization_gap']]).all() or lock>1.e-6 or orth>1.e-6 or stat['optimization_gap']< -1.e-6:continue
        # For the original, unprojected physical functionals compare to the model using C0.
        actual=C.T@delta;discrep=float(np.max(abs(actual-stat['displacements'])))
        lower=float(np.linalg.norm(Y+actual[1])-np.linalg.norm(X+actual[0]))
        if not np.isfinite(lower) or discrep>1.e-6:continue
        combined=co+H;fullnorm=float(np.sum(combined*(K@combined)))
        stat.update(actual_locked_jet_error=lock,old_repair_cross_energy=orth,original_readout_discrepancy=discrep,
                    finite_physical_lower=lower,finite_sample_D_for_design=D,remaining_target=.3*D-lower,
                    full_RKHS_norm_squared=fullnorm,initial_repair_RKHS_norm_squared=oldnorm,locked_rows=R,
                    raw_indices=(xi,yi),weights=w,free_rank_removed=int(ix.sum()))
        ans.append((combined.reshape(coef.shape),stat))
    return sorted(ans,key=lambda z:-z[1]['finite_physical_lower'])
