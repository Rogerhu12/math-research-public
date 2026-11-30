"""Swept rotating PL triangles versus an entire registered base shell, with all-yaw upper and lower bounds."""
from fractions import Fraction
from math import gcd, isqrt
import numpy as np
from scipy.spatial import cKDTree
from r893_complete_directed_vertices_and_opposite_triangles import SCALE,integer_mesh,nearest


def ceil_sqrt(x):
    n=isqrt(int(x))
    return n+(n*n<x)


def rotations(n):
    # 2 atan(j/n) covers a quadrant with gaps at most 2/n. Keep unique end rotations.
    if not 1<=n<=256:raise ValueError('yaw subdivision count must be between 1 and 256')
    for quadrant in range(4):
        for j in range(n):
            i,k,d=n*n-j*j,2*j*n,n*n+j*j
            for _ in range(quadrant):i,k=-k,i
            g=gcd(gcd(abs(i),abs(k)),d)
            yield (quadrant,j),(i//g,k//g,d//g)


def directed_sweep(points,faces,labels,subdivisions):
    p=np.asarray(points,dtype=float);f=np.asarray(faces,dtype=np.int64);labels=np.asarray(labels)
    if labels.shape!=(len(p),):raise ValueError('missing real R910 shell piece labels')
    target=integer_mesh(dict(mesh=(p,None,None,labels,f)))
    moving=f[np.all(labels[f]<=1,axis=1)];ids=np.unique(moving)
    if len(ids)==0 or set(np.unique(labels[ids]))!={0,1}:
        raise ValueError('complete disk and all moving annular pieces are required')
    ids_all=target['incident'];v=target['vertices'];mv=v[ids];tree=cKDTree(v[ids_all])
    incidence=np.full(len(v),-1,dtype=np.int64)
    for a in range(3):incidence[f[:,a]]=np.arange(len(f))
    edges=v[moving]-v[np.roll(moving,1,axis=1)]
    max_edge=ceil_sqrt(np.sum(edges*edges,axis=2).max())+2
    max_radius=ceil_sqrt(np.sum(mv[:,:2]**2,axis=1).max())+1
    best=None;count=0;checked=0;excluded=0;attained=[]
    for address,(c,s,d) in rotations(subdivisions):
        pos=mv.copy()
        pos[:,0]=(2*(c*mv[:,0]-s*mv[:,1])+d)//(2*d)
        pos[:,1]=(2*(s*mv[:,0]+c*mv[:,1])+d)//(2*d)
        _,hint=tree.query(pos);nearby=ids_all[hint]
        diff=pos-v[nearby];sq=np.sum(diff*diff,axis=1)
        local=None;tested=0
        for i in np.argsort(-sq,kind='stable'):
            if local is not None and int(sq[i])*local['den']<=local['num']:break
            face=int(incidence[nearby[i]])
            if face<0:raise ArithmeticError('nearest hint has no target face')
            (num,den,bar,bd,which),opened,pruned=nearest(pos[i].tolist(),target,face)
            checked+=1;tested+=1
            if local is None or num*local['den']>local['num']*den:
                local=dict(num=int(num),den=int(den),source_vertex=int(ids[i]),target_face=int(which),
                           barycentric_numerators=list(bar),barycentric_denominator=bd,
                           rotation_cos_sin_den=[c,s,d],yaw_address=list(address))
        count+=len(ids);excluded+=len(ids)-tested
        if local is None:raise ArithmeticError('no incident source vertex was tested')
        attained.append(local)
        if best is None or local['num']*best['den']>best['num']*local['den']:best=local
    d2=0;diam=(0,0)
    for start in range(0,len(ids_all),64):
        diff=v[ids_all[start:start+64],None,:]-v[ids_all][None,:,:]
        ds=np.sum(diff*diff,axis=-1);i,j=np.unravel_index(np.argmax(ds),ds.shape)
        if int(ds[i,j])>d2:d2=int(ds[i,j]);diam=(int(ids_all[start+i]),int(ids_all[j]))
    flo=isqrt(best['num']//best['den']);ceil=flo+(flo*flo*best['den']<best['num'])
    # Each binary source moves <=sqrt(3)/2 units at first quantization and <=sqrt(2)/2
    # at rational rotation rounding. Every binary target face moves <=sqrt(3)/2. Sum <3.
    lower=Fraction(max(0,flo-3),SCALE)
    upper=Fraction(ceil+3,SCALE)+Fraction(2*max_edge,3*SCALE)+Fraction(max_radius,subdivisions*SCALE)
    dlow=Fraction(max(0,isqrt(d2)-2),SCALE);dup=Fraction(ceil_sqrt(d2)+2,SCALE)
    return dict(quantity='all-yaw orbit of moving PL triangles to entire phase-zero target PL',
                lower=str(lower),upper=str(upper),reference_PL_D_lower=str(dlow),reference_PL_D_upper=str(dup),
                PL_ratio_lower=str(lower/dup),PL_ratio_upper=None if not dlow else str(upper/dlow),
                PL_ratio_meets_three_tenths=(lower*10>=3*dup),source_axis_action='positive constant gamma and full insertion',
                diameter_vertices=list(diam),scale=SCALE,source_face_count=len(moving),all_target_faces=len(f),
                per_yaw=attained,best=best,vertex_yaw_comparisons=count,exact_nearest_queries=checked,
                safely_excluded_by_attainable_target_vertex=excluded,max_moving_edge_with_rounding=str(Fraction(max_edge,SCALE)),
                yaw_radius_bound=str(Fraction(max_radius,SCALE)),subdivisions_per_quadrant=subdivisions,
                smooth_source_target_errors_required=True,continuous_qualification=False)
