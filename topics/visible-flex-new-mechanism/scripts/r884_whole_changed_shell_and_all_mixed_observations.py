"""Complete finite shell, mixed normal balls, and both ordered full-triangle distance witnesses."""
from types import SimpleNamespace
import numpy as np
from scipy.spatial import cKDTree
from r851_native_paid_book import aid
from r851_marked_closed_shell import sample,shell_read,mixed_circles,EPS
from r855_true_opposite_triangle_witness import nearest_triangle


def ordered_candidates(points,radius):
    a=cKDTree(points).query_pairs(2*radius*(1+2.e-12),output_type='ndarray')
    pair=np.vstack((a,a[:,::-1]));order=np.argsort(pair[:,0],kind='stable');pair=pair[order]
    cuts=np.searchsorted(pair[:,0],np.arange(0,len(points)+384,384));return pair,cuts


def near_block(points,normals,radius,pairs):
    if not len(pairs):return dict(count=0,bad=[0,0],worst=[None,None])
    first,second=pairs.T
    delta=points[second]-points[first];length=np.sum(delta*delta,axis=-1)
    if np.any(length<1.e-25):
        k=int(np.argmin(length))
        return dict(count=len(first),bad=[1,1],worst=[[float(1.e16),int(first[k]),int(second[k])]]*2,
                    coincident=[int(first[k]),int(second[k])])
    signed=2*radius*np.sum(normals[first]*delta,axis=-1)/length
    bad=[];worst=[]
    for sign in (1,-1):
        value=sign*signed;k=int(np.argmax(value))
        bad.append(int(np.count_nonzero(value>1+1.e-9)));worst.append([float(value[k]),int(first[k]),int(second[k])])
    return dict(count=len(first),bad=bad,worst=worst)


def full_shell(book,source,t,phi,six,phase,order,tau):
    # phi names fixed stationary marks; the body was actually evaluated at phi-phase.
    labels=np.mod(phi-phase,2*np.pi)
    key=[source,aid(np.asarray(t)),aid(np.asarray(phi)),float(phase),int(order),float(tau),aid(six)]
    P,N,K,L,F=book.unit('R884_closed_all_material_patches_mesh_and_six',key,
             lambda:sample(SimpleNamespace(t=t,s=labels),{'Y':six},order,phase=phase,static_angles=phi))
    pair,cuts=book.unit('R884_all_near_pairs_in_both_source_orders',key,lambda:ordered_candidates(P,tau))
    pairs=[]
    for j in range(len(cuts)-1):
        pairs.append(book.unit('R884_all_signed_ordered_same_phase_pairs',key+[j],
                     lambda j=j:near_block(P,N,tau,pair[cuts[j]:cuts[j+1]])))
    bare=np.flatnonzero(L<=1)
    nodes=np.unique(np.r_[0.,1.,EPS,1-EPS,np.linspace(0.,1.,max(23,len(t)))])
    pieces=[]
    for j in range(0,len(bare),384):
        ids=bare[j:j+384]
        pieces.append(book.unit('R884_changed_full_relative_angle_mixed_balls',key+[j],
                  lambda ids=ids:mixed_circles(P[ids],N[ids],tau,nodes,order)))
    rep=book.unit('R884_changed_curvature_clearance_grasp_and_full_diameter',key,
                  lambda:shell_read(P,N,K,L,pairs,tau,pieces))
    return dict(mesh=(P,N,K,L,F),report=rep,key=key,normal_pairs=pairs,mixed=pieces)


def opposite(book,left,right,witness_left,witness_right):
    results=[]
    for a,b,point in ((left,right,witness_left),(right,left,witness_right)):
        P,_,_,_,F=b['mesh']
        def get():
            lo,hi,iface,bary,lower_face,thin=nearest_triangle(point,P,F)
            return dict(lower=lo,upper=hi,upper_face=iface,upper_bary=bary,lower_face=lower_face,
                        thin_faces=thin,measured_witness=np.asarray(point),all_target_triangles=len(F))
        results.append(book.unit('R884_opposite_all_target_faces_from_one_source_hard_point',
                                 [a['key'],b['key'],aid(np.asarray(point))],get))
    return results


def local_gram_qualifier(body,M,D):
    # Genuine bounds on both target eigenvalues enclose all true values at this sampled material point.
    scales=[]
    for j in (0,1):
        mat=np.stack((body[1]/M[:,j,None,None],body[2]/D[:,j,None,None]),axis=-2)
        scales.append(np.linalg.eigvalsh(mat@np.swapaxes(mat,-1,-2)))
    eta=np.maximum(abs(scales[1][...,0]-1),abs(scales[0][...,1]-1))
    return dict(eta=eta,peak=float(np.max(eta)),rms=float(np.sqrt(np.mean(eta**2))))


def selected_geometry(state,t,phi,six,order):
    P,N,K,L,F=state['mesh'];pairs=state['normal_pairs'];pieces=state['mixed']
    tags=[['curvature',int(i)] for i in np.argsort(-K)[:14]]
    for j,sign in enumerate((1,-1)):
        items=sorted([p['worst'][j] for p in pairs if p['worst'][j] is not None],reverse=True)
        tags.extend([['chord',int(v[1]),int(v[2]),sign] for v in items[:12]])
    bare=np.flatnonzero(L<=1)
    for j,sign in enumerate((-1,1)):
        for kind in range(6):
            v,block=min([(p[j][kind],i) for i,p in enumerate(pieces)],key=lambda e:e[0][0])
            tags.append(['round',int(bare[block*384+v[1]]),sign,kind,v[2] if len(v)>2 else -1])
    tags.append(['witness',int(state['report']['nearest_label_index'])])
    return tags


def physical_rows(state,t,phi,six,direction,tags,order,tau):
    """Freeze the active original measurement labels for this one derivative."""
    from r851_marked_closed_shell import bend,rim,RB,ZTOP
    from r851_geometry_rows import observations
    P,N,K,L,F=state['mesh']
    names=sorted({int(v[1]) for v in tags}|{int(v[2]) for v in tags if v[0]=='chord'})
    first=int(np.flatnonzero(L==1)[0]);active=[v for v in names if L[v]==1]
    ids=np.asarray([(v-first)//len(phi) for v in active],int)
    js=np.asarray([(v-first)%len(phi) for v in active],int)
    nodes=np.unique(np.r_[0.,1.,EPS,1-EPS,np.linspace(0.,1.,max(23,len(t)))])
    r,z=rim(nodes,order);a,_=bend(nodes)
    v=dict(indices=names,active=active,ij=np.column_stack((ids,js)),Y=six[:,ids,js],
           P=P[names],N=N[names],K=K[names],label=L[names],rings=np.r_[RB,r],z=np.r_[ZTOP,z],
           mr=np.r_[0.,np.sin(a)],mz=np.r_[1.,np.cos(a)])
    values=np.asarray(observations(v,tags,tau))
    eps=1.e-6
    pieces=[]
    for col in np.moveaxis(direction[:,ids,js],-1,0):
        pieces.append((observations(v,tags,tau,v['Y']+eps*col)-observations(v,tags,tau,v['Y']-eps*col))/(2*eps))
    return values,np.stack(pieces,axis=-1) if pieces else np.empty((len(values),0))


def diameter_interval(book,mesh):
    """Both-sided full PL diameter enclosure using only vertices incident to an actual face."""
    from math import isqrt
    P,_,_,_,F=mesh['mesh'];refs=np.unique(F)
    x=P[refs];scale=1<<24
    if not np.isfinite(x).all() or np.max(abs(x))>=16:raise ValueError('coordinate range outside the exact int64 diameter kernel')
    z=np.rint(x*scale).astype(np.int64)
    units=[]
    for start in range(0,len(z),96):
        def calc():
            d=z[start:start+96,None,:]-z[None,:,:]
            sq=np.sum(d*d,axis=-1)
            i,j=np.unravel_index(np.argmax(sq),sq.shape)
            return [int(sq[i,j]),int(refs[start+i]),int(refs[j])]
        units.append(book.unit('R884_full_actual_PL_integer_diameter_block',[mesh['key'],start,scale],calc))
    maximum,i,j=max(units)
    k=isqrt(maximum)
    return dict(lower_numerator=max(0,k-2),upper_numerator=k+3,scale=scale,vertices=[i,j],rounded_square=maximum)


def euclidean_separation(book,left,right):
    a=diameter_interval(book,left);b=diameter_interval(book,right)
    floor=max(0,a['lower_numerator']-b['upper_numerator'],b['lower_numerator']-a['upper_numerator'])
    return dict(first=a,second=b,full_PL_rigid_and_reflected_Hausdorff_lower=[floor,2*a['scale']],
                continuous_world_transfer_error_unpaid=True)
