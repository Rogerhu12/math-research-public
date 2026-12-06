"""Endpoint-only radial tests and coupled lifted positions on the actual stadium material surface."""
from pathlib import Path
import json
import warnings
import numpy as np
from scipy import sparse
from scipy.sparse.csgraph import dijkstra
import cvxpy as cp

SCALE=np.sqrt(1000001/999999)
R=.94634
DELTA_R=1.e-5

def recover_path(pred,first,last):
    vertex=int(last);result=[vertex]
    while vertex!=first:
        vertex=int(pred[vertex])
        if vertex<0 or len(result)>len(pred):return []
        result.append(vertex)
    return result[::-1]

def angles(graph,coords,file_data,fields,out):
    native=file_data['reference_labels']
    waist=file_data['waist_indices']
    hole=file_data['hard_indices']
    if not np.array_equal(waist,np.arange(len(native),len(native)+len(waist))):raise ValueError('unexpected waist order')
    # The six auxiliary exact points carry no measured value of the candidate scalar.
    # Their analytic chain is used in the free-position tests only.
    end=len(native)+len(waist)
    initial=sparse.triu(graph[:end,:end],k=1,format='coo')
    i,j,L=initial.row,initial.col,initial.data*SCALE
    hard=np.r_[hole,waist]
    H=file_data['terminal_hard'];rhard=np.linalg.norm(H,axis=1)
    U=H/rhard[:,None]
    cross=np.linalg.norm(np.cross(U[:,None,:],U[None,:,:]),axis=-1)
    alpha=np.arctan2(cross,U@U.T)
    results={}
    for name,a in fields.items():
        radial=np.r_[a[native],rhard[len(hole):]]
        if not np.all(radial>DELTA_R):raise ValueError('radius not positive')
        discrepancy=float(np.max(np.abs(radial[hard]-rhard)))
        if discrepancy>DELTA_R:raise ValueError((name,'hard mismatch',discrepancy))
        radial[hard]=rhard
        diff=np.maximum(0.,np.abs(radial[i]-radial[j])-2*DELTA_R)
        direct=diff-L
        m=int(np.argmax(direct))
        bad=direct>1.e-10
        slack=np.sqrt(np.maximum(0,L*L-diff*diff))
        den=2*np.sqrt((radial[i]-DELTA_R)*(radial[j]-DELTA_R))
        angle=2*np.arcsin(np.minimum(1,slack/den))+1.e-12
        # Use only independently admissible edges in angular chains. Direct
        # radius contradictions, if present, are separate evidence.
        i0=i[~bad];j0=j[~bad];w=angle[~bad]
        weighted=sparse.csr_matrix((np.r_[w,w],(np.r_[i0,j0],np.r_[j0,i0])),shape=(end,end))
        dist,pred=dijkstra(weighted,directed=False,indices=hard,return_predecessors=True)
        prices=alpha-dist[:,hard]-3.e-7
        np.fill_diagonal(prices,-np.inf)
        k,l=np.unravel_index(np.argmax(prices),prices.shape)
        route=recover_path(pred[k],int(hard[k]),int(hard[l]))
        summary=dict(name=name,hard_radius_discrepancy=discrepancy,source_radius_uncertainty=DELTA_R,
            direct_edge_violations=int(np.count_nonzero(bad)),maximum_direct_excess=float(direct[m]),
            direct_pair=[int(i[m]),int(j[m])],direct_lengths=[float(radial[i[m]]),float(radial[j[m]]),float(L[m])],
            angular_excess=float(prices[k,l]),hard_pair=[int(k),int(l)],hard_angle=float(alpha[k,l]),
            angular_upper=float(dist[k,hard[l]]),route=[int(x) for x in route],
            remaining_edges=int(len(w)),graph_vertices=end)
        results[name]=summary
        np.savez_compressed(out/('endpoint-directions-'+coords+'-'+name+'.npz'),true_hard_angles=alpha,
            admissible_chain_upper=dist[:,hard],material_route=route,
            direct_rejected_rows=np.flatnonzero(bad),max_direct_node_pair=[i[m],j[m]])
        print('TWO_REAL_ENDPOINT_RADIUS_AND_DIRECTION_PRICES',coords,json.dumps(summary),flush=True)
    return results

def bounds(D0,L,delta):
    low=2*R*np.sin(np.minimum(np.pi/2,np.maximum(0,D0-2*delta)/(2*R*SCALE)))
    return low**2,(L*SCALE)**2

def spatial_relaxation(graph,data,selected,terminal):
    """One necessary PSD matrix, with no assumption of an ambient third-dimensional factor."""
    selected=np.asarray(selected,dtype=int)
    tar=data['target_indices'][selected]
    if len(tar)!=len(set(tar)):raise ValueError('duplicate material labels')
    X0=data['graph_points'][tar]
    H0=data['initial_hard'];N0=data['initial_N']
    H=data['terminal_hard'] if terminal else H0
    N=data['terminal_N'] if terminal else N0
    orig=data['graph_points']
    left=data['hard_indices'];waist=data['waist_indices']
    n=len(left)
    U=data['upper_distance'][:,selected]
    W=dijkstra(graph,directed=False,indices=left)[:,waist]
    # A reflected .30 hard anchor can be reached by first visiting the antipodal waist point.
    WR=W[:,np.r_[np.arange(n//2,n),np.arange(n//2)]]
    reflected_upper=np.min(WR[:,:,None]+U[None,n:,:],axis=1)
    U=np.vstack((U,reflected_upper))
    H0=np.vstack((H0,-H0[:n]));H=np.vstack((H,-H[:n]));N=np.vstack((N,-N[:n]))
    upper=U.T
    delta=float(data['initial_coordinate_allowance'])
    lower2,upper2=bounds(np.linalg.norm(X0[:,None,:]-H0[None,:,:],axis=2),upper,delta)
    active=np.arange(len(tar));m=len(tar)
    G=cp.Variable((3+2*m,3+2*m),symmetric=True)
    # 3 anchors are the fixed orthonormal world axes; each unknown has its actual position and unit normal.
    Y=G[3:3+m,:3];V=G[3+m:,:3];YY=G[3:3+m,3:3+m];VV=G[3+m:,3+m:];YV=G[3:3+m,3+m:]
    y2=cp.reshape(cp.diag(YY),(m,1),order='C')
    yv=cp.reshape(cp.diag(YV),(m,1),order='C')
    s=cp.Variable()
    cons=[G>>0,G[:3,:3]==np.eye(3),cp.diag(VV)==1.]
    h2=np.sum(H*H,axis=1)[None,:];hn=np.sum(H*N,axis=1)[None,:]
    D=y2+h2-2*(Y@H.T)
    dN=V@H.T-yv
    dM=hn-Y@N.T
    a=V@N.T
    cons += [lower2<=D+s,D<=upper2+s,D+s>=2*R*cp.abs(dN),D+s>=2*R*cp.abs(dM),
             D+s>=2*R**2*(1-a)+2*R*cp.abs(dN+dM)]
    # Normals turn by at most the terminal path length divided by the rolling radius.
    ids,jds=np.where(SCALE*upper < np.pi*R)
    if len(ids): cons.append(a[ids,jds]>=np.cos(SCALE*upper[ids,jds]/R)-s/R**2)
    i,j=np.triu_indices(m,1)
    L=data['pair_upper'][np.ix_(selected,selected)][i,j]
    l2,u2=bounds(np.linalg.norm(X0[i]-X0[j],axis=1),L,delta)
    P=cp.diag(YY)[i]+cp.diag(YY)[j]-2*YY[i,j]
    T=YV[j,i]-YV[i,i];Z=YV[j,j]-YV[i,j]
    cons += [P+s>=l2,P<=u2+s,P+s>=2*R*cp.abs(T),P+s>=2*R*cp.abs(Z),
             P+s>=2*R**2*(1-VV[i,j])+2*R*cp.abs(T+Z)]
    good=SCALE*L < np.pi*R
    if np.any(good):
        cons.append(VV[i[good],j[good]]>=np.cos(SCALE*L[good]/R)-s/R**2)
    # The extra star-shaped condition is imposed only in the dedicated second run.
    return G,s,cons,YV,dict(material=selected,hard=H,m=m,target=tar)

def solve_coupled(graph,data,selected,terminal,support,out,key):
    G,s,cons,YV,meta=spatial_relaxation(graph,data,selected,terminal)
    if support is not None:cons.append(cp.diag(YV)+s>=support)
    prob=cp.Problem(cp.Minimize(s),cons)
    try:
        prob.solve(solver='CLARABEL',max_iter=100,tol_feas=3.e-8,tol_gap_rel=3.e-8,tol_gap_abs=3.e-8)
    except cp.error.SolverError:
        prob.solve(solver='SCS',max_iters=6000,eps=1.e-5)
    if G.value is None:
        return dict(status=prob.status,slack=None)
    A=(G.value+G.value.T)/2
    eig=np.linalg.eigvalsh(A)
    m=meta['m']
    lift=A[3:,3:]-A[3:,:3]@A[:3,3:]
    ranks=np.linalg.eigvalsh(lift)
    np.savez_compressed(out/('joint-free-PSD-'+key+'.npz'),matrix=A,position_columns=A[3:3+m,:3],
        normal_columns=A[3+m:,:3],eigenvalues=eig,off_world_eigenvalues=ranks,
        selected_target_slots=selected,retained_targets=meta['target'],slack=float(s.value))
    return dict(status=prob.status,slack=float(s.value),solver=prob.solver_stats.solver_name,
        variables=int(len(A)),targets=int(m),n_hard=int(len(meta['hard'])),star=support,
        minimum_eigenvalue=float(eig[0]),rank_at_1em6=int(np.sum(eig>1.e-6)),
        maximum_extra_direction=float(ranks[-1]),maximum_relaxation_lift=float(np.max(np.diag(lift))),
        minimum_director_projection=float(np.min(np.linalg.norm(A[3+m:,:3],axis=1))),
        max_constraint_violation=float(max(np.max(np.asarray(x.violation())) for x in cons)))

def main():
    import argparse
    ap=argparse.ArgumentParser();ap.add_argument('--mode',choices=['angle','joint'],required=True);opt=ap.parse_args()
    out=Path('out');out.mkdir(exist_ok=True);results={}
    fields={}
    if opt.mode=='angle':
        for p in Path('scalars').glob('*.npz'):
            with np.load(p) as f:
                a=f['radial_two_jet'] if 'radial_two_jet' in f else f['r']
                fields[p.stem]=a[:,0]
        if len(fields)!=5:raise ValueError(list(fields))
    for src in sorted(Path('graphs').glob('true-blw-upper-paths-*.npz'),reverse=True):
        tag=src.stem.split('-')[-1]
        with np.load(src) as data:
            X=data['graph_points'];graph=sparse.csr_matrix((data['costs'],data['indices'],data['indptr']),shape=(len(X),len(X)))
            if opt.mode=='angle':
                results[tag]=angles(graph,tag,data,fields,out)
            else:
                chosen=[0,2,6,17,22,33,37,41,45,-9,-7,-5,-3,-1]
                chosen=[i%len(data['target_indices']) for i in chosen]
                for label,is_terminal,star in [('initial',False,None),('terminal',True,None),('star',True,.955)]:
                    key=tag+'-'+label
                    results[key]=solve_coupled(graph,data,chosen,is_terminal,star,out,key)
                    print('JOINT_TRUE_HARD_AND_FREE_GRAM_MATRIX',key,json.dumps(results[key]),flush=True)
                    (out/'joint-spatial-report.json').write_text(json.dumps(results,indent=2))
        (out/(opt.mode+'-summary.json')).write_text(json.dumps(results,indent=2))
if __name__=='__main__':main()
