"""Outward graph path upper bounds on the true smooth initial surface and endpoint height windows."""
import argparse
import json
import math
import time
from fractions import Fraction as Q
from pathlib import Path

import numpy as np
from flint import arb,ctx
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
from scipy.spatial import cKDTree
import r939_enclose_actual_path_vertices_on_the_certified_common_jet_initial_spindle_and_its_two_marked_hard_rims as geom

I=geom.I
f=geom.f
ar=geom.ar
SCALE=2**30
def concatenate(v):
    return I(np.concatenate([x.l for x in v]),np.concatenate([x.h for x in v]))


def charge(d):
    # Radius 19/64 is below the proved initial reach 2979/10000. Bound
    # 2r asin(d/2r) by ten Taylor terms plus the entire positive tail.
    x=d/(2*19/64);u=x.sq()
    if x.h.max()>=1:raise ArithmeticError('An initial chord reaches the comparison diameter')
    coef=Q(1);val=I(0.);power=I(1.)
    for j in range(10):
        val+=f.wrap(coef)*power;power*=u
        coef*=Q((2*j+1)**2,2*(j+1)*(2*j+3))
    return d*(val+f.wrap(coef)*power/(1-u))


def graph(X,ids,cut):
    pairs=cKDTree(X.mid()).query_pairs(cut,output_type='ndarray')
    left,right=pairs.T;weight=np.empty(len(left),dtype=np.int64)
    for p in range(0,len(left),10000):
        s=slice(p,p+10000);D=X[left[s]]-X[right[s]]
        d=sum((D[...,j].sq() for j in range(3)),I(0.)).sqrt()
        # The tree only proposes edges. Drop every edge with unresolved true upper length.
        valid=d.h<.58;weight[s]=0
        weight[np.arange(p,min(len(left),p+10000))[valid]]=np.maximum(1,np.ceil(charge(d[valid]).h*SCALE)).astype(np.int64)
    keep=weight>0;left,right,weight=left[keep],right[keep],weight[keep]
    edges=coo_matrix((np.r_[weight,weight],(np.r_[left,right],np.r_[right,left])),shape=(len(X.l),len(X.l))).tocsr()
    # Accepted path weights are exact integers below 2^53 in binary64. Verify
    # each returned path upper against its actual predecessor edges.
    dist,parent=dijkstra(edges,directed=True,indices=ids,return_predecessors=True)
    if not np.isfinite(dist).all() or dist.max()>2**52:raise ArithmeticError('Path graph disconnected or exceeds the integer domain')
    for i,source in enumerate(ids):
        v=np.flatnonzero(np.arange(len(X.l))!=source);pa=parent[i,v]
        if np.any(dist[i,v]!=dist[i,pa]+np.asarray(edges[pa,v]).ravel()):raise ArithmeticError('Unverified graph predecessor')
    return dist[:,ids].astype(np.int64),len(weight)


def normalize(D):
    M=np.linalg.norm(D,axis=-1);D=D/np.maximum(1.e-25,M)[...,None]
    # Divide unit-vector suggestions by a directed upper bound of their norm.
    W=I(D);return W/geom.vdot(W,W).sqrt().h[...,None]


def minloss(N,W,U):
    # The test path in the comparison metric gives an upper bound U on the
    # later intrinsic distance. The admissible projected travel is increasing
    # in U. With a shortest-curve initial direction somewhere in the known
    # tangent plane use only U/2 at each end. A simple rational lower on the
    # turn loss avoids a trigonometric evaluation on each tentative pair.
    dn=geom.vdot(W,N)
    sinlo=np.maximum(0,np.maximum(dn.l,-dn.h))
    # asin(s) >= s+s^3/6+3s^5/40+5s^7/112; cap angles by an exact
    # lower bound on U/(2r) so the paid halves never overlap.
    s=I(np.minimum(1.,sinlo))
    v=s.sq();aa=s*(1+v*(I(1)/6+v*(I(3)/40+v*(I(5)/112))))
    r=I(147)/512
    a=I(np.minimum(aa.l,(U/(2*r)).l));a2=a.sq()
    # a-sin(a) >= a^3/6-a^5/120 on [0,pi/2].
    return r*a*a2*(I(1)/6-a2/120)


def window(U,Z,Nu,L,Nl,side):
    # L is the fixed lower shoulder point. Z is the moving pole-relative cap
    # point. Physical pole height H appears only through side*H. For cross-
    # hemisphere tests reflect the lower shoulder, retaining the upper cap.
    D=Z[None,:,:]-L[:,None,:]*I(np.array([1.,1.,side]))
    NN=Nl[:,None,:]*I(np.array([1.,1.,side]))
    lower=-np.inf;upper=np.inf;wlo=whi=None
    k=f.wrap(Q(1000002,1000000))  # > sqrt((1+1e-6)/(1-1e-6)).
    U=(I(U)/SCALE)*k
    for z0 in (-1.,-.4,.25,.6,1.,1.2,1.4,1.6,1.8,2.2):
        off=np.array([0.,0.,z0])
        vv=D.mid()+off
        vv[np.linalg.norm(vv,axis=-1)<1.e-8]=[0.,0.,1.]
        W=normalize(vv);w=W[...,2]
        rest=U-minloss(NN,W,U)-minloss(Nu[None,:,:],W,U)-geom.vdot(W,D)
        for sign in (1,-1):
            ids=np.where(w.l>.02) if sign>0 else np.where(w.h<-.02)
            if not len(ids[0]):continue
            h=rest[ids]/w[ids]
            t=int(h.h.argmin()) if sign>0 else int(h.l.argmax())
            i,j=[int(q[t]) for q in ids]
            if sign>0 and h.h[t]<upper:upper=float(h.h[t]);whi=[i,j,z0]
            if sign<0 and h.l[t]>lower:lower=float(h.l[t]);wlo=[i,j,z0]
    return dict(lower=lower,upper=upper,lower_witness=wlo,upper_witness=whi)


def main(args,cfg):
    tic=time.perf_counter();ctx.prec=224;op=cfg['initial_path_catalog'];n=op['rim_angles'];X0=geom.Initial(args,cfg)
    sec=f.Angular(n).sectors;c,s=sec.co,sec.si
    def save(name,**v):
        path=args.out/name;np.savez_compressed(path,**v)
        return f.donor.digest(path)
    doc=dict(status='preparing',rim_angles=n,radial_levels=op['normalized_heights'])
    def flush():
        doc['seconds']=time.perf_counter()-tic
        (args.out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    flush()
    rows=[];special={}
    def add(x,key=None):
        if key:special[key]=len(rows)
        rows.append(x)
    for i in (0,12,X0.ring):
        X,N=geom.hard_native(X0.wide,i,n,Q(0))
        if (X[...,2]-.30*N[...,2]).h.max()>=float(X0.zl):raise ArithmeticError('A native-mark node is outside the retained shoulder')
        add(X,'shoulder' if i==X0.ring else None)
    for i in range(op['normalized_heights']+1):
        z=X0.zl+X0.L*Q(i,op['normalized_heights']);add(X0.outer(z,c,s))
    for i,factor in enumerate((1.,.82,.60,.35,0.)):
        X,N=geom.cap_sites(n,Q(0),1.10,.69,float(X0.H),arb(.83)*factor,0.)
        if (X[...,2]-.30*N[...,2]).l.min()<=float(X0.zr):raise ArithmeticError('A cap-mark node is outside the retained receiver')
        add(X,'cap' if i==0 else None)
    A=concatenate(rows);S=I(np.array([1.,1.,-1.]));full=concatenate([A,A*S])
    ids=np.r_[np.arange(n)+n*special['shoulder'],np.arange(n)+n*special['cap']]
    ids=np.r_[ids,ids+len(A.l)]
    doc.update(status='vertices',n_vertices=len(full.l),max_position_box=float((full.h-full.l).max()),
               native_newton=[X0.lower.ok,X0.lower.calls],
               vertices=save('certified-initial-hard-and-interior-vertices.npz',lo=full.l,hi=full.h,marks=ids))
    flush()
    distances,edges=graph(full,ids,op['proposal_radius'])
    doc.update(status='paths',edges=edges,path_pairs=len(ids)**2,maximum_path=float(distances.max()/SCALE),
               paths=save('exact-integer-marked-path-upper-costs.npz',upper=distances,scale=SCALE,ids=ids))
    flush()
    windows=[]
    for t0,h,angle in op['phase_height_tests']:
        t=Q(str(t0));L,Nl=geom.hard_native(X0.wide,X0.ring,n,t)
        Z,Nu=geom.cap_sites(n,t,1.10,h,0.,.83,angle)
        own=window(distances[:n,n:2*n],Z,Nu,L,Nl,1.)
        cross=window(distances[2*n:3*n,n:2*n],Z,Nu,L,Nl,-1.)
        windows.append(dict(t=t0,h=h,spatial_yaw=angle,same_hemisphere=own,reflected_lower=cross))
        doc['phase_windows']=windows;flush()
    at0=windows[0]
    for z in (at0['same_hemisphere'],at0['reflected_lower']):
        assert z['lower']<=X0.H<=z['upper']
    doc['status']='complete';flush()

if __name__=='__main__':
    cli=argparse.ArgumentParser()
    for k in ['input','out','config']:cli.add_argument('--'+k,type=Path,required=True)
    args=cli.parse_args();args.out.mkdir(exist_ok=True);main(args,json.loads(args.config.read_bytes()))
