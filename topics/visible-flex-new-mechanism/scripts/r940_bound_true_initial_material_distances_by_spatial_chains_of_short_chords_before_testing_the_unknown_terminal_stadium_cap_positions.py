"""Replace thin-coordinate distance integration by initial reach and true spatial chords.

A graph edge gives an upper bound for an intrinsic distance on the complete
original sphere. The resulting route need not remain in the upper cap.
"""
from pathlib import Path
import json
import numpy as np
from scipy import sparse
from scipy.spatial import cKDTree
from scipy.sparse.csgraph import dijkstra
import audit
from nested import surf,h
R0=.955

def network(ref,old,voxel,edge_max,delta):
    n=len(ref.s);I=old['return_rows'];A=old['cap_rows'];cols=old['s_columns']
    ids=old['hard_stations'];shape=tuple(old['graph_shape'])
    native=ref.table[:,:3]
    target_ids=old['targets']
    center=np.flatnonzero(ref.labels==3)
    pole=center[np.argmin(np.linalg.norm(native[center][:,[0,2]],axis=1))]
    capstart=np.flatnonzero(ref.labels==1)[0]
    labels=[]
    for ti in target_ids:
        if ti==np.prod(shape):labels.append(pole);continue
        ir,islot=np.unravel_index(ti,shape)
        labels.append(I[ir]*n+cols[islot] if ir<len(I) else capstart+A[ir-len(I)+1]*n+cols[islot])
    labels=np.array(labels)
    # Take one genuine original point nearest each voxel center.
    bins=np.floor(native/voxel).astype(int)
    _,inverse=np.unique(bins,axis=0,return_inverse=True)
    d=np.linalg.norm(native-(bins+.5)*voxel,axis=1)
    order=np.lexsort((d,inverse))
    reps=order[np.r_[True,np.diff(inverse[order])!=0]]
    other=np.unique(np.r_[reps,labels,cols[ids]])
    hole=np.searchsorted(other,cols[ids])
    target=np.searchsorted(other,labels)
    waist_s=ref.s[cols[ids]]
    x0,z0,*_=surf.cap.circle(waist_s,0.)
    waist=np.column_stack((x0,0*x0,z0))
    waist_indices=np.arange(len(other),len(other)+len(waist))
    rim_n=len(waist_indices)
    Q=np.array([[0.,1.34,-87/65],[0.,3.692,-87/65],[0.,4.716,-.211],
                [0.,1.34,87/65],[0.,3.692,87/65],[0.,4.716,.211]])
    X=np.vstack((native[other],waist,Q))
    polar=np.searchsorted(other,pole)
    if np.linalg.norm(X[polar]-[0,4.716,0])>1.e-9:
        raise ValueError('wrong regular polar label')
    extra=[]
    for k in range(rim_n):
        extra.append((hole[k],waist_indices[k],.30))
    for side,sgn in enumerate((-1,1)):
        k=np.argmin(np.linalg.norm(waist-[0,0,sgn*87/65],axis=1))
        if np.linalg.norm(waist[k]-[0,0,sgn*87/65])>1.e-9:
            raise ValueError('initial weak material mark does not match its certified chain')
        j0=len(other)+rim_n+3*side
        for u,v,c in [(waist_indices[k],j0,1.4853),(j0,j0+1,2.352),
                      (j0+1,j0+2,1.763),(j0+2,polar,.211)]:
            extra.append((u,v,c))
    edges=cKDTree(X).query_pairs(edge_max,output_type='ndarray')
    i,j=edges.T;chords=np.linalg.norm(X[i]-X[j],axis=1)+2*delta
    length=2*R0*np.arcsin(chords/(2*R0))
    if np.max(chords)>=2*R0:raise ValueError('arcsine bound out of range')
    # Group duplicate edges before constructing CSR, keeping the shorter proved path.
    ee=np.array(extra)
    i=np.r_[i,ee[:,0].astype(int)];j=np.r_[j,ee[:,1].astype(int)]
    length=np.r_[length,ee[:,2]]
    code=np.minimum(i,j)*len(X)+np.maximum(i,j)
    order=np.lexsort((length,code))
    keep=order[np.r_[True,np.diff(code[order])!=0]]
    i=i[keep];j=j[keep];length=length[keep]
    G=sparse.csr_matrix((np.r_[length,length],(np.r_[i,j],np.r_[j,i])),shape=(len(X),len(X)))
    # Duplicate chart representations can have the same coordinates and
    # distinct labels. Positive delta keeps those edges in the graph.
    dist,pred=dijkstra(G,directed=False,indices=np.r_[hole,waist_indices],return_predecessors=True)
    if not np.all(np.isfinite(dist[:,target])):raise ValueError('a true point has no certified graph route')
    return other,hole,target,labels,dist[:len(hole)],dist[len(hole):],pred,X,G,waist_indices

def main():
    out=Path('out');out.mkdir(exist_ok=True);ref=surf.Reference(.95)
    d=np.load('prev/initial-material-paths-and-free-polar-duals-1.npz')
    source=json.loads(Path('prev/all-free-spatial-radius-windows.json').read_text())['1']
    names=[x['name'] for x in source['sites']]
    N=d['hard_normal'];H=d['hard_edge']
    cols=d['s_columns'];hs=d['hard_stations']
    J0=ref.raw[0,cols[hs]];H0=J0[:,0];N0=surf.unpack(J0)
    wa_s=ref.s[cols[hs]]
    def waist(fr,shift):
        x,z,ct,st,*_=surf.cap.circle(wa_s+shift,fr)
        Y=np.column_stack((x,0*x,z));norm=np.column_stack((st,0*x,-ct))
        return Y,norm
    W0,WN0=waist(0.,0.);W,WN=waist(.95,.32)
    Hc=np.vstack((H,W));Nc=np.vstack((N,WN))
    Hc0=np.vstack((H0,W0));Nc0=np.vstack((N0,WN0))
    scale=audit.f.SCALE;R=audit.R;report={}
    for width,edge in ((.095,.48),(.055,.38)):
        delta=.00010
        ids,first,tar,labels,D,Dwaist,pre,X,G,wi=network(ref,d,width,edge,delta)
        hd=np.vstack((D,Dwaist));results=[];details={}
        fname='true-blw-upper-paths-'+str(width)+'.npz'
        couple=dijkstra(G,directed=False,indices=tar)[:,tar]
        np.savez_compressed(out/fname,reference_labels=ids,hard_indices=first,waist_indices=wi,
            target_indices=tar,material_indices=labels,graph_points=X,indptr=G.indptr,indices=G.indices,
            costs=G.data,upper_distance=hd[:,tar],pair_upper=couple,terminal_waist=W,
            predecessors=pre,initial_hard=Hc0,initial_N=Nc0,terminal_hard=Hc,terminal_N=Nc,
            initial_coordinate_allowance=delta,closeness_radius=edge,initial_reach=R0)
        print('SAVED_SPATIAL_CHAINS',width,len(X),G.nnz,flush=True)
        for k,(name,tgt,mat) in enumerate(zip(names,tar,labels)):
            L=hd[:,tgt]*scale
            x=X[tgt]
            lower=2*R*np.sin(np.minimum(np.pi/2,np.maximum(0,np.linalg.norm(x-Hc0,axis=1)-2*delta)/(2*R*scale)))
            row=dict(name=name,material=int(mat),xyz=x.tolist())
            for tag,hard,norm in (('zero',Hc0,Nc0),('terminal',Hc,Nc)):
                rec=audit.audit(hard,norm,x,Hc0,L,lower,'AB')
                row[tag+'_slack']=rec['slack'];row[tag+'_lift']=[rec['Y'],rec['f']]
                dc=rec['dual'];row[tag+'_weighted']=dc['weighted_minimum']
                if k==0 or (tag=='terminal' and dc['weighted_minimum']>0):details[name+'-'+tag]=dc
            results.append(row)
        print('BLW_INITIAL_GRAPH_CONTROLS',json.dumps(dict(width=width,nodes=len(X),samples=len(tar),
            worst_known_initial=max(x['zero_slack'] for x in results),empty=sum(x['terminal_weighted']>1.e-7 for x in results),
            maximum_terminal=min((-x['terminal_weighted'],x['name']) for x in results),
            pole=results[0])),flush=True)
        report[str(width)]=dict(sites=results,active_witnesses=details)
        (out/'all-blw-free-position-tests.json').write_text(json.dumps(report,indent=2))
        # All individual squared-radius extrema now use these chord-chain bounds.
        # Solve only the actual root, actual four receivers, and the nine cut labels.
        chosen=[0,33,37,41,45]+list(range(len(names)-9,len(names)))
        import cvxpy as cp
        oo=np.vstack((Hc+R*Nc,Hc-R*Nc,-Hc+R*Nc,-Hc-R*Nc));zz=np.sum(oo**2,axis=1);hh=np.sum(Hc**2,axis=1)
        q=cp.Variable(3);F=cp.Variable();L2=cp.Parameter(len(Hc));ell=cp.Parameter(len(Hc))
        cons=[cp.sum_squares(q)<=2*F,F+(hh-L2)/2<=Hc@q,Hc@q<=F+(hh-ell)/2,oo@q<=F+(zz-R**2)/2]
        up=cp.Problem(cp.Maximize(F),cons);low=cp.Problem(cp.Minimize(F),cons)
        extrema={}
        for k in chosen:
            t=tar[k];L2.value=(hd[:,t]*scale)**2
            ell.value=(2*R*np.sin(np.minimum(np.pi/2,np.maximum(0,np.linalg.norm(X[t]-Hc0,axis=1)-2*delta)/(2*R*scale))))**2
            rr={}
            for tag,problem in (('min',low),('max',up)):
                problem.solve(solver='CLARABEL',max_iter=150,tol_feas=2.e-9,tol_gap_abs=2.e-8)
                rr[tag]=None if F.value is None else [float(np.sqrt(max(2*F.value,0))),q.value.tolist(),float(2*F.value-q.value@q.value)]
            extrema[names[k]]=rr
        print('BLW_POLE_AND_CUT_RANGES',width,json.dumps(extrema),flush=True)
        # Every original material site can reach each graph anchor by a
        # last certified short chord. A physical two-ball intersection gives
        # a radial upper bound without assigning any terminal radius.
        original=ref.table[:,:3]
        dist0,near=cKDTree(X).query(original,k=4)
        tail=2*R0*np.arcsin((dist0+2*delta)/(2*R0))
        all_radius=np.full(len(original),np.inf);lowest=np.inf
        half=len(H)//2
        xw,zw,*_=surf.cap.circle(ref.s[cols[hs]]+.32,.95)
        final_waist=np.column_stack((xw,0*xw,zw))
        for j in range(half):
            k=j+half
            L1=np.min(D[j,near]+tail,axis=1)*scale
            L2=np.min(D[k,near]+tail,axis=1)*scale
            midpoint=(H[j]+H[k])/2
            square=(L1**2+L2**2)/2-np.sum((H[j]-H[k])**2)/4
            lowest=min(lowest,float(min(square)))
            all_radius=np.minimum(all_radius,np.linalg.norm(midpoint)+np.sqrt(np.maximum(0,square)))
            Lw1=np.min(Dwaist[j,near]+tail,axis=1)*scale
            Lw2=np.min(Dwaist[k,near]+tail,axis=1)*scale
            center=(final_waist[j]+final_waist[k])/2
            square=(Lw1**2+Lw2**2)/2-np.sum((final_waist[j]-final_waist[k])**2)/4
            lowest=min(lowest,float(min(square)))
            all_radius=np.minimum(all_radius,np.linalg.norm(center)+np.sqrt(np.maximum(0,square)))

        original_j,xi,r0,_=h.reference_fields(ref,None,'reference')
        bound=h.Boundary(ref.raw[0],ref.hard.j)
        area,meta=h.weights(xi,bound)
        import focus
        aperture=abs(focus.solid_angle(ref.hard.j,surf.cap.PERIOD))
        I=float(area@(1/np.maximum(all_radius,1.e-6)**3))/scale**2
        cap_cost=dict(aperture=aperture,minimum_lens_square=lowest,
            sampled_integral=I,threshold_for_uniform_support=aperture/I,
            density_lower_at_955=.955*I,max_radius=float(max(all_radius)),
            finite_pole=float(all_radius[labels[0]]))
        print('FREE_GAUSSIAN_APERTURE_LOWER',width,json.dumps(cap_cost),flush=True)
        np.savez_compressed(out/('all-original-sites-free-radius-uppers-'+str(width)+'.npz'),
            material_labels=ref.labels,radius_upper=all_radius,area=area)
        report[str(width)]=dict(sites=results,active_witnesses=details,extrema=extrema,whole=cap_cost)

        (out/'all-blw-free-position-tests.json').write_text(json.dumps(report,indent=2))
if __name__=='__main__':main()
