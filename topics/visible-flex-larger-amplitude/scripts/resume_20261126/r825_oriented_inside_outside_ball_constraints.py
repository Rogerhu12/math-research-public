#!/usr/bin/env python3
"""Both oriented ball sides of the complete R825 surface for the uniform sufficient README radius."""
import numpy as np
from scipy.spatial import cKDTree
from r808_balanced_two_caps_and_whole_graph import material
from r808_four_quarters_cauchy_full_metric import grids
from r808_whole_sphere_geometry_and_meshes import metric_values

R=.1821
def norm(v):return np.linalg.norm(v,axis=-1)
def normal(F):
    v=np.cross(F[...,1,:],F[...,2,:])
    return v/np.maximum(norm(v),1e-100)[...,None]

def chord_bound(dw,pre,r=R):
    c=(1-3*2.**-32 if pre else 1.)*np.sqrt(1-1e-6)
    return 2*r*np.sin(np.minimum(np.pi/2,c*abs(dw)/(2*r)))

def chord_neighbours(p,w,pre):
    tree=cKDTree(p);gap=np.zeros(len(p));dest=np.arange(len(p));count=0
    for start in range(0,len(p),128):
        groups=tree.query_ball_point(p[start:start+128],2*R);size=np.fromiter(map(len,groups),int,count=len(groups))
        i=np.repeat(np.arange(start,start+len(groups)),size);j=np.concatenate(groups).astype(int,copy=False)
        # Every source includes itself, so each reduction group is nonempty.
        v=chord_bound(w[i]-w[j],pre)-norm(p[i]-p[j]);ix=np.r_[0,np.cumsum(size)[:-1]]
        best=np.maximum.reduceat(v,ix);gap[start:start+len(groups)]=best
        hits=np.flatnonzero(v==np.repeat(best,size));first=np.r_[True,i[hits[1:]]!=i[hits[:-1]]]
        dest[start:start+len(groups)]=j[hits[first]];count+=int(np.sum(v>1e-11))
    return gap,dest,count

def between(F,G,r=R):
    p=F[...,0,:];q=G[...,0,:];ns=normal(F)+normal(G);diff=p-q
    return np.stack((2*r-norm(diff+r*ns),2*r-norm(diff-r*ns)),axis=-1)

def sides(p,n):
    outer=p+R*n;inner=p-R*n
    ti=cKDTree(inner);to=cKDTree(outer);tp=cKDTree(p)
    a,i=ti.query(outer);b,j=to.query(inner);c,k=tp.query(outer);d,l=tp.query(inner)
    return (2*R-a,2*R-b,R-c,R-d),(i,j,k,l)

def objective(solver,F):
    v=np.concatenate((F,solver.caps));n=normal(v)
    # Both shoulder transfers use increasing signed w. Cartesian x,z on the + cap
    # have the opposite orientation; on the - cap they have the signed outward orientation.
    n[len(F):len(F)+len(solver.caps)//2]*=-1
    gaps,_=sides(v[:,0],n);k=metric_values(F,solver.rf)[1]
    if not hasattr(solver,'chord_w'):
        axis=[t.W[solver.sub].ravel() for t in solver.ts]
        axis.append(np.tile(np.linspace(-material.B,material.B,13),len(solver.ts[0].s[::3])))
        cap=np.full(len(solver.caps)//2,material.B+material.T);solver.chord_w=np.concatenate([*axis,cap,-cap])
    chord,_,_=chord_neighbours(v[:,0],solver.chord_w,solver.ob.pre)
    rr=[1.4*np.maximum(z,0)/np.sqrt(len(z)) for z in (*gaps,chord)]
    rr.append(.3*np.arcsinh(np.maximum(k-1/R,0))/np.sqrt(len(k)))
    return np.concatenate(rr)

def orient(ch):
    if ch=='center':return 1
    if ch.startswith('disk'):return -1 if ch.endswith('+') else 1
    return 1 if ch.endswith('+') else -1

def all_charts(fn,lev,o,pre):
    pts=[];ns=[];addr=[];ws=[];bad=0;counts={}
    Q=material.quarter(o)
    def collect(ch,s,u):
        nonlocal bad
        for k in range(0,len(s),384):
            a=s[k:k+384];b=u[k:k+384];F=fn(ch,a,b);v=np.cross(F[:,1],F[:,2]);ln=norm(v)
            bad+=int(np.sum(ln<1e-13));pts.append(F[:,0]);ns.append(orient(ch)*v/np.maximum(ln,1e-100)[:,None])
            sg=1 if ch.endswith('+') else -1
            ws.append(b if ch=='center' else (sg*(material.B+b) if ch.startswith('roll') else np.full_like(b,sg*(material.B+material.T))))
            addr.extend((ch,float(x),float(y)) for x,y in zip(a,b))
    for ch,s,u in grids(lev,o,True,True):counts[ch]=len(s);collect(ch,s,u)
    ss=np.array([Q,3*Q])
    for side in (-1,1):
        suff='+' if side>0 else '-';collect('center',ss,np.full(2,side*material.B))
        collect('roll0'+suff,ss,np.full(2,material.T))
    p=np.concatenate(pts);n=np.concatenate(ns);gaps,indices=sides(p,n)
    names=('outer_to_inner','inner_to_outer','outer_to_surface','inner_to_surface')
    out={'radius':R,'point_count':len(p),'chart_counts':counts,'degenerate_normals':bad}
    for z,j,name in zip(gaps,indices,names):
        i=int(np.argmax(z));out[name]={'max_intrusion':float(max(0.,z[i])),
            'strict_overlaps_above_1e-11':int(np.sum(z>1e-11)),'worst_labels':[addr[i],addr[int(j[i])]]}
    out['max_opposite_ball_overlap']=max(out[n]['max_intrusion'] for n in names[:2])
    out['max_tangent_ball_intrusion']=max(out[n]['max_intrusion'] for n in names[2:])
    d,j,count=chord_neighbours(p,np.concatenate(ws),pre);i=int(np.argmax(d))
    out['intrinsic_chord_arc']={'max_deficit':float(max(0.,d[i])),'ordered_violations_above_1e-11':count,
        'worst_labels':[addr[i],addr[int(j[i])]]}
    return out
