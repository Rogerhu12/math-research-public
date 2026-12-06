"""Position-only conditional necessary reach tests on the retained bare material grids."""
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
import json
import sys
import time
import numpy as np
from scipy.optimize import linprog
from scipy.spatial import cKDTree
import r940_read_both_signed_extrema_of_a_complete_spindle_contact_cloud_by_a_single_target_box_traversal as rolling


def sqrt_up(q,bits=90):
    scale=1<<bits;n=q.numerator*scale**2
    k=isqrt(n//q.denominator)
    return Q(k+int(k*k*q.denominator<n),scale)


def exact_certificate(points,i,ids,weights,r,delta):
    keep=np.flatnonzero(weights>2e-10)
    if len(keep)<3:return None
    numerators=[max(1,round(10**12*float(weights[k]))) for k in keep];total=sum(numerators)
    rows=[];M=[[Q() for _ in range(3)] for _ in range(3)]
    for k,v in zip(keep,numerators):
        j=int(ids[k]);weight=Q(v,total)
        d=[Q(float(points[j,b]))-Q(float(points[i,b])) for b in range(3)]
        length=sqrt_up(sum(u*u for u in d));b=(length+2*delta)**2/(2*r)+2*delta
        a=[x/b for x in d]
        for t in range(3):
            for m in range(3):M[t][m]+=weight*a[t]*a[m]
        rows.append(dict(target=j,weight=str(weight),norm_upper=str(length),normal_constraint_bound=str(b)))
    for t in range(3):M[t][t]-=1
    minors=[M[0][0],M[0][0]*M[1][1]-M[0][1]**2,
            sum(M[0][k]*(M[1][(k+1)%3]*M[2][(k+2)%3]-M[1][(k+2)%3]*M[2][(k+1)%3]) for k in range(3))]
    if min(minors)<=0:return None
    return dict(source=int(i),radius=str(r),point_uncertainty=str(delta),chords=rows,
                weighted_matrix_minus_identity=[[str(x) for x in row] for row in M],
                leading_minors=[str(x) for x in minors],leading_minor_float=[float(x) for x in minors])


def candidate(points,normals,tree,i,delta,r):
    p=points[i]
    ids=np.asarray(tree.query_ball_point(p,.30),int)
    d=points[ids]-p;length=np.linalg.norm(d,axis=1)
    use=length>=1.e-4;ids=ids[use];d=d[use];length=length[use]
    if len(ids)<4:return ids,np.zeros(len(ids))
    n=normals[i]/np.linalg.norm(normals[i]);v=np.eye(3)[np.argmin(abs(n))]
    v=np.cross(v,n);v/=np.linalg.norm(v);w=np.cross(n,v)
    A=(d@np.stack((v,w,n)).T)/(((length+2*delta)**2/(2*r)+2*delta)[:,None])
    # Keep both longitudinal signs. A sparse supporting solution usually has
    # at most seven nonzero weights, so a few hundred targets suffice.
    ang=np.mod(np.arctan2(A[:,1],A[:,0]),2*np.pi)
    rays=np.floor(ang*24/(2*np.pi)).astype(int)
    shell=np.digitize(length,[.006,.013,.028,.055,.105,.18])
    subset=[]
    for tag in np.unique(24*shell+rays):
        group=np.flatnonzero(24*shell+rays==tag)
        subset.extend((group[np.argmin(A[group,2])],group[np.argmax(A[group,2])]))
    take=np.unique(subset);ids=ids[take];A=A[take]
    x,y,z=A.T
    eq=np.asarray([np.ones(len(x)),x*z,y*z]);b=np.array([1.,0.,0.])
    for row in eq[1:]:row/=max(1.,abs(row).max())
    B=np.stack([-x*x+x*y,-x*x-x*y,-y*y+x*y,-y*y-x*y]);bound=np.full(4,-1.15)
    scale=np.maximum(1.,abs(B).max(axis=1))
    sol=linprog(-z**2, A_eq=eq,b_eq=b,A_ub=B/scale[:,None],b_ub=bound/scale,bounds=(0,1),method='highs')
    if sol.success and np.linalg.eigvalsh(A.T@(sol.x[:,None]*A))[0]>1.000001:return ids,sol.x
    # General 3x3 positive pencil search. Only its rational witness is used.
    rays=np.vstack((np.eye(3),np.array([[1,1,0],[1,-1,0],[0,1,1],[0,1,-1],[1,0,1],[1,0,-1]])/np.sqrt(2)))
    for _ in range(14):
        mat=-(rays@A.T)**2;scale=np.maximum(1.,abs(mat).max(axis=1))
        sol=linprog(np.zeros(len(A)),A_eq=np.ones((1,len(A))),b_eq=[1.],A_ub=mat/scale[:,None],
                    b_ub=-np.full(len(rays),1.001)/scale,bounds=(0,1),method='highs')
        if not sol.success:break
        eig,V=np.linalg.eigh(A.T@(sol.x[:,None]*A))
        if eig[0]>1.000001:return ids,sol.x
        rays=np.vstack((rays,V[:,0]))
    return ids,np.zeros(len(ids))


def run(j,src,out,cfg,tree_reader):
    r=Q(cfg['necessary_radius'])
    with np.load(src/f'bare-and-complete-physical-area-nodes-{j}.npz') as a:
        X=a['W'][0];N=a['N'];K=a['K'];ix=a['ids'];u=a['u'];x=a['x']
    n=len(X);mirror=np.array([1.,1.,-1.])
    points=np.vstack((X,X*mirror));normals=np.vstack((N,N*mirror))
    tree=cKDTree(points)
    info=tree_reader.read(points,normals,float(r))
    (out/f'both-complete-signed-extrema-of-the-bare-area-grid-{j}.json').write_text(json.dumps(info,allow_nan=False))
    found=[]
    for sign in info['signs']:
        for key in ('ratio_witness','gap_witness'):
            found.append(int(sign[key]['source'])%n)
    for k in np.argsort(np.max(abs(K),axis=1))[::-1]:
        if all(np.linalg.norm(X[k]-X[b])>.022 for b in found):found.append(int(k))
        if len(found)>=cfg['separated_sites']:break
    rows=[]
    for i in dict.fromkeys(found):
        for choice in cfg['point_error_trials']:
            delta=Q(choice);ids,weights=candidate(points,normals,tree,i,float(delta),float(r))
            cert=exact_certificate(points,i,ids,weights,r,delta)
            if cert is None:continue
            def material(k):
                cell=ix[k%n];return dict(material=[float(x[cell//len(u)]).hex(),float(u[cell%len(u)]).hex()],
                       reflected=bool(k>=n),position=[float(t).hex() for t in points[k]])
            cert['source_definition']=material(i)
            for e in cert['chords']:e['target_definition']=material(e['target'])
            rows.append(cert);break
    rows.sort(key=lambda item:Q(item['point_uncertainty']),reverse=True)
    (out/f'rational-position-only-rolling-obstructions-on-the-complete-spindle-area-grid-{j}.json').write_text(json.dumps(rows,allow_nan=False))
    return dict(index=j,geometry_evaluations=0,bare_upper_points=n,complete_points=len(points),separated_sources=len(found),
                both_numeric_ratios=[v['maximum_inverse_radius'] for v in info['signs']],both_numeric_penetrations=[v['maximum_penetration'] for v in info['signs']],
                target_boxes=info['target_boxes'],compared_pairs=info['eligible_pair_comparisons_including_seed'],tree_seconds=info['seconds'],
                strict_conditional_certificates=len(rows),strongest=None if not rows else
                {k:rows[0][k] for k in ('source','point_uncertainty','leading_minor_float','source_definition')})


def main(cfg,src,out):
    tic=time.perf_counter();kernel=rolling.RollingPairs();f=kernel.fixture()
    results=[]
    for j in cfg['anchors']:
        row=run(j,src,out,cfg,kernel);results.append(row)
        (out/'summary.json').write_text(json.dumps(dict(anchors=results,fixture=f,elapsed=time.perf_counter()-tic),allow_nan=False))
        print('REGISTERED_POSITION_ONLY_ROLLING_EXCLUSION',json.dumps(row,allow_nan=False),flush=True)

if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
