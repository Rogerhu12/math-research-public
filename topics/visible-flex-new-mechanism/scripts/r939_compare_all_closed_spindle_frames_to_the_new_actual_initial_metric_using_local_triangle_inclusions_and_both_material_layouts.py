"""Use existing physical vertices to evaluate facewise spectral bounds and spatial variations."""
import json, sys, time
from pathlib import Path
import numpy as np
from scipy.sparse.linalg import eigsh
import r939_use_elementwise_edge_mean_errors_in_a_closed_surface_eigenvalue_inclusion_and_its_full_spatial_first_variation as local
import r939_read_both_reflection_parities_and_the_unmarked_closed_spectral_intervals_from_the_new_spindle_family_without_resampling_its_surface as surface
import r939_bracket_closed_surface_eigenvalues_by_conforming_and_edge_mean_functions_on_one_entire_projected_triangle_mesh as old


def upper(X,F,n):
    _,(K,M),_,_=old.assemble(X,F,1.,1.,1.)
    v,X=eigsh(K,k=n,M=M,sigma=-.1,which='LM',tol=2e-12,
               v0=np.cos(np.arange(K.shape[0])*np.sqrt(2.))+np.sin(np.arange(K.shape[0])*np.sqrt(3.)))
    ix=np.argsort(v)
    return v[ix],X[:,ix]


def p1_load(P,V,lam):
    i=P['F'];v=V[i]
    d=v[:,1:]-v[:,:1]
    f=np.einsum('nij,nj->ni',P['inverse'],d)
    area=P['area']
    a=area*np.sum(d*f,axis=1)
    m=area*(v.sum(axis=1)**2+np.sum(v*v,axis=1))/12
    Q=.5*(a-lam*m)[:,None,None]*P['inverse']-area[:,None,None]*f[:,:,None]*f[:,None,:]
    F=2*Q@P['sides']
    g=np.zeros_like(P['X'])
    np.add.at(g,i[:,0],-F.sum(axis=1))
    np.add.at(g,i[:,1],F[:,0])
    np.add.at(g,i[:,2],F[:,1])
    return g


def readfile(path):
    with np.load(path) as z:
        return {s:z[s] for s in z.files}


def main():
    c=json.loads(Path(sys.argv[1]).read_text())
    op=c['facewise_spectrum']
    folder,out=map(Path,sys.argv[2:4])
    start=time.perf_counter()
    book=[]
    def emit(kind,**kw):
        row=dict(kind=kind,science_seconds=time.perf_counter()-start,**kw)
        book.append(row)
        (out/'summary.json').write_text(json.dumps(book,allow_nan=False))
        print('REGISTERED_LOCAL_CLOSED',kind,json.dumps(row,allow_nan=False),flush=True)
    emit('component_check',**local.check_kernel())
    ref={}; solves=[0,0]; cached=0
    for k in [0,1]:
        with np.load(folder/f'closed-shape-mesh-4-{k}.npz') as z:
            waist=int(np.sum(abs(z['X'][:,2])<1e-13))
        if waist<3 or 192%waist:raise ArithmeticError(('Unexpected source waist',waist))
        stride=192//waist
        for j in op['times']:
            if j in (4,7,8):
                with np.load(folder/f'closed-shape-mesh-{j}-{k}.npz') as z:
                    X,N,F,up,V = (z[name] for name in ('X','N','F','upper','p1_vectors'))
                up,V=up[:op['count']],V[:,:op['count']]
                cached+=1
            else:
                w=(f'new-initial-certified-size-reference-{k}.npz' if j==0 else f'shared-actual-{j}-{k}.npz')
                with np.load(folder/w) as a,np.load(folder/f'shared-hard-{j}.npz') as h:
                    X,N,F,meta=surface.build(a,h,192,29,stride)
                up,V=upper(X,F,op['count']);solves[1]+=1
            P=local.prepare(X,F,op['constant'])
            S=local.solve(P,op['count']);solves[0]+=1
            lo=S['lower_candidates']
            if not j: ref[k]=(lo.copy(),up.copy())
            L0,U0=ref[k]
            comparison=np.column_stack((lo[1:]/U0[1:],L0[1:]/up[1:]))
            order=np.argsort(-comparison.ravel())[:5]
            loads=[];modes=[]
            for ix in order:
                b,s=divmod(int(ix),2);i=b+1
                if s==0:g=local.spatial_load(P,S,i)[1]/U0[i]
                else:g=-comparison[b,s]*p1_load(P,V[:,i],up[i])/up[i]
                loads.append(g);modes.append([i,s])
            np.savez_compressed(out/f'facewise-new-reference-closed-{j}-{k}.npz',X=X,N=N,F=F,
                                CR=lo,P1=up,upper_fields=V,CR_edges=S['edge_fields'],
                                CR_broken=S['broken_fields'],projected_residual=S['reciprocal_residual'],
                                ratios=comparison,spatial_loads=loads,order=modes)
            emit('mesh',i=j,layout=k,vertices=len(X),faces=len(F),hard_stride=stride,
                 p1_reused=j in (4,7,8),first_local_pole=S['first_local_pole'],
                 max_reciprocal_residual=float(np.max(S['reciprocal_residual'])),
                 largest_ratio=float(comparison.max()),ordered=comparison.tolist(),
                 true_eigenvalue_inertia_certified=False,smooth_projection_certified=False)
    emit('complete',new_physical_points=0,new_facewise_comparison_pencils=solves[0],
         new_conforming_upper_pencils=solves[1],reused_conforming_upper_fields=cached,
         constant=op['constant'])
if __name__=='__main__':
    main()
