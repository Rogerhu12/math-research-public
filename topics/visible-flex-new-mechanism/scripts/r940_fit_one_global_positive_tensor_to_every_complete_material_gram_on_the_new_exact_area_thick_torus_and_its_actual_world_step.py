"""One globally positive tensor for both full spectra at every working time.

For epsilon < 1 put J=(1-epsilon**2)H in the Cholesky frame of the
genuine initial surface. The two Loewner inequalities for each measured
A then become (1-epsilon)A <= J <= (1+epsilon)A, jointly affine in J
and epsilon. The field J uses one common periodic quintic control net.
Only the old zero-step field has a directed all-time thickness proof.
"""
from pathlib import Path
import numpy as np
from scipy.sparse import csr_matrix,vstack
from scipy.optimize import linprog
from geometry import Basis
from registered_harmonic_balanced import points,mix
from direct_positive_harmonic_torus import SH,DEN
from joint_true_area_material_torus import area_and_gradient
from verify_changed_exact_area_prefix import rebuilt
from constant_area_parallel_repair import report
SIZE=(9,11);N=int(np.prod(SIZE));Q=2**30

def sym(a):
    return a[..., [0,1,1,2]].reshape(*a.shape[:-1],2,2)

def actual_grams(K,f,ts,times,q):
    BA=Basis(points((73,83),.26),*SH,1);area0=area_and_gradient(K[0]/DEN,BA)
    T=Basis(q+f['registered_shift'][0],*SH,1).jets(K[0]/DEN)[:,1:3]
    W=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2)));out=[]
    for t in times:
        P=mix(ts,t,K)/DEN
        scale2=area0/area_and_gradient(P,BA)
        b=mix(f['shift_time'],t,f['registered_shift'])
        T=W@Basis(q+b,*SH,1).jets(P)[:,1:3]
        out.append(scale2*(T@T.swapaxes(1,2)))
    return np.asarray(out)

def normalized(A):
    return np.linalg.inv(np.linalg.cholesky(A))
def changed(W,G):
    return W@G@W.swapaxes(-1,-2)

def inequalities(B,site,v,ev,upper):
    val=np.stack((v[:,0]**2,2*v[:,0]*v[:,1],v[:,1]**2),axis=1)
    C=B[site].tocoo()
    i=np.repeat(C.row,3);j=(3*C.col[:,None]+np.arange(3)).ravel()
    y=(C.data[:,None]*val[C.row]).ravel()
    sg=1. if upper else -1.
    rows=np.r_[i,np.arange(len(site))];cols=np.r_[j,np.zeros(len(site),dtype=int)+3*N]
    data=np.r_[sg*y,-ev]
    return csr_matrix((data,(rows,cols)),shape=(len(site),3*N+1)),sg*ev
def positive_rows():
    rr=[];cc=[];vv=[];bb=[]
    # Sufficient strictly positive cone for each real control. All
    # convex B-spline combinations then have the same positive reserve.
    for i in range(N):
        for diag in (0,2):
            for s in (-1,1):
                k=len(bb);rr.extend([k,k]);cc.extend([3*i+diag,3*i+1]);vv.extend([-1.,s]);bb.append(-.026)
    return csr_matrix((vv,(rr,cc)),shape=(len(bb),3*N+1)),np.array(bb)

def fit(A,q):
    B=Basis(q,*SIZE,0).b[0].tocsr();ns=len(q);allq=np.arange(ns)
    W=normalized(A);rows=[];rhs=[];log=[]
    def add(s,v,ev,upper):
        a,b=inequalities(B,s,v,ev,upper);rows.append(a);rhs.append(b)
    cc,bb=positive_rows();rows.append(cc);rhs.append(bb)
    for theta in np.arange(6)*np.pi/6:
        v=np.array([np.cos(theta),np.sin(theta)]);a=v@A@v;V=np.broadcast_to(v,(ns,2))
        add(allq,V,a.min(0),True);add(allq,V,a.max(0),False)
    bounds=[(.026,16.),(-8.,8.),(.026,16.)]*N+[(0.,.995)]
    best=None
    for it in range(9):
        sol=linprog(np.r_[np.zeros(3*N),1.],A_ub=vstack(rows,format='csr'),b_ub=np.concatenate(rhs),
                    bounds=bounds,method='highs-ipm',options={'time_limit':180,'ipm_optimality_tolerance':3e-8})
        if sol.x is None:raise ArithmeticError('global SPD '+sol.message)
        coef=sol.x[:-1].reshape(N,3);ep=sol.x[-1];J=sym(B@coef)
        E,V=np.linalg.eigh(changed(W,J))
        upper=E[:,:,1].argmax(axis=0);lower=E[:,:,0].argmin(axis=0)
        phi=np.maximum(E[upper,allq,1]-1,1-E[lower,allq,0])
        mx=phi.max()
        if best is None or mx<best[0]:best=(mx,coef.copy())
        log.append([float(ep),float(mx),int(sum(len(v) for v in rhs))])
        print('one positive full tensor spectral exchange',it,log[-1],flush=True)
        if mx<=ep+.00015:break
        for hi,j,col in [(True,upper,1),(False,lower,0)]:
            err=(E[j,allq,col]-1)*(1 if hi else -1)
            ii=np.flatnonzero(err>ep+.00004)
            if len(ii)>72:ii=ii[np.argsort(-err[ii])[:72]]
            if len(ii)==0:continue
            t=j[ii];vv=(W[t,ii].swapaxes(1,2)@V[t,ii,:,col,None])[:,:,0]
            vv/=np.linalg.norm(vv,axis=1)[:,None]
            a=np.einsum('ni,nij,nj->n',vv,A[t,ii],vv)
            add(ii,vv,a,hi)
    return best[1],log

def extrema(A,q,coef):
    J=sym(Basis(q,*SIZE,0).b[0]@coef);Z=changed(normalized(J),A)
    e=np.linalg.eigvalsh(Z)
    loc=[np.unravel_index(e[:,:,0].argmin(),e[:,:,0].shape),np.unravel_index(e[:,:,1].argmax(),e[:,:,1].shape)]
    return [float(e[:,:,0].min()),float(e[:,:,1].max())],loc

def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    f=np.load(p/'all_pair_compatible_physical_torus_and_one_material_translation_path_with_positive_density.npz')
    v=np.load(p/'full_direct_harmonic_world_simplex_with_same_certified_initial_surface_and_common_positive_tensor.npz')
    b=np.load(p/'released_initial_world_tori_and_their_exact_area_normalized_tails.npz')
    a=np.load(p/'all_world_mode_updates_of_the_changed_start_equal_area_movie_against_its_initial_metric.npz')
    ts=f['time'];K=f['world']+v['world_increment'];K[:int(b['prefix'])+1]=rebuilt(f,v,b,int(a['initial_world']))
    h=int(a['steps'][int(a['selected'])]);starts=list(dict.fromkeys((0,h)))
    q=points((25,29),.173);qh=points((39,43),.667)
    tt=np.unique(np.r_[ts,np.linspace(.002,.998,83)]);hh=np.unique(np.r_[0.,1.,(ts[1:]+ts[:-1])/2,(np.arange(131)+.423)/131])
    records=[];coeff=[];witness=[];groups=[]
    for step in starts:
        P=K+(step*a['increment']+128)//256
        data=actual_grams(P,f,ts,tt,q);J,hist=fit(data,q)
        val,loc=extrema(data,q,J)
        # This single dyadic scalar is shared by the whole domain/time.
        scale=(val[0]+val[1])/2;C=np.rint(Q*scale*J).astype(np.int64)
        reserve=int(np.minimum(C[:,0]-abs(C[:,1]),C[:,2]-abs(C[:,1])).min())
        if reserve<=0:raise ArithmeticError('rounded integer SPD control failed')
        eig=np.linalg.eigvalsh(sym(C.astype(float)/Q))
        if eig[:,0].min()<=.001:raise ArithmeticError('nonpositive common control')
        wr,wl=extrema(data,q,C.astype(float)/Q)
        held=actual_grams(P,f,ts,hh,qh);hv,hl=extrema(held,qh,C.astype(float)/Q)
        sites=[[float(t[x]),*map(float,z[y])] for t,z,pairs in [(tt,q,wl),(hh,qh,hl)] for x,y in pairs]
        print('true full positive fixed-material tensor after physical step',step,wr,hv,hist[-1],
              eig[:,0].min(),sites,flush=True)
        records.append(dict(step=step,work=wr,held=hv,exchange=hist,material_witness=sites,
                            min_control_eigenvalue=float(eig[:,0].min()),integer_diagonal_dominance=[reserve,Q]))
        coeff.append(C.reshape(*SIZE,3));witness.append(sites);groups.append(hist)
    np.savez_compressed(o/'one_common_positive_dyadic_metric_per_actual_released_start_world_step.npz',
      step=starts,C=coeff,denominator=Q,size=SIZE,working_time=tt,held_time=hh,witness=witness)
    report(o,'spectra_with_the_joint_global_positive_tensor_on_each_declared_released_start_world.json',
          dict(working=[len(tt),len(q)],held=[len(hh),len(qh)],source_initial=int(a['initial_world']),records=records))
if __name__=='__main__':main()
