"""Bound the actual initial point-pair diameter of a complete R453 position."""
import argparse
from fractions import Fraction as Q
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path

import numpy as np


def local(name):
    spec = spec_from_file_location(name, Path(__file__).with_name(name + '.py'))
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


N = local('3f95_r262_r447_candidate_normal_tube')
I, S, rat = N.I, N.S, N.rat
PI = S.D.PI


def world(position, cosine, sine):
    r, t, z = position
    return (r*cosine-t*sine, r*sine+t*cosine, z)


def collect(shape, radial, per_half):
    """Enclose nodes and the distance from the image to their convex hull."""
    knots = sorted({Q(i, radial) for i in range(radial+1)} |
                   {S.d, Q(21,100), Q(706,1000), Q(906,1000)} |
                   {x for l,h,*_ in shape.root.pieces for x in (l,h)})
    nodes, labels = [], []
    remainder = 0.
    for j in range(8):
        for half in (0,1):
            c, s = shape.angular(per_half, half, True)[0][:2]
            # Process individual intervals: native has distinct polynomial
            # germs at the four rational knots above.
            cells=list(reversed(list(zip(knots,knots[1:]))))
            while cells:
                l,h=cells.pop()
                try:
                    jets,_=shape.evaluate(j,[(l,h)],half,per_half,0,0)
                    radial_second=S.norm2(jets[3]).sqrt()
                    angular_second=S.norm2(jets[5]).sqrt()
                    error=(rat((h-l)**2)*radial_second+(PI/per_half).square()*angular_second)/8
                    bound=float(np.max(error.h))
                    if not np.isfinite(bound):
                        raise ArithmeticError('finite interpolation remainder required')
                except (AssertionError, ArithmeticError, FloatingPointError):
                    if h-l<Q(1,64000):
                        raise
                    mid=(l+h)/2
                    cells.extend([(mid,h),(l,mid)])
                    continue
                remainder=max(remainder,bound)
                pts=[l,h] if h==1 else [l]
                for v in pts:
                    jet,_=shape.evaluate(j,[(v,v)],half,per_half,0,0,points=True)
                    point=world(jet[0],c,s)
                    lo,hi=[np.stack(np.broadcast_arrays(*[getattr(a,name) for a in point]),axis=-1).reshape(-1,3)
                           for name in ('l','h')]
                    nodes.append(np.stack([lo,hi]))
                    labels.extend((j,str(v),half*per_half+k) for k in range(per_half))
    cloud = np.concatenate(nodes,axis=1)
    if cloud.shape != (2,len(labels),3) or not np.isfinite(cloud).all():
        raise ArithmeticError('incomplete initial image point cloud')
    return cloud, labels, remainder


def axes(m):
    return {(axis,i,j) for axis in range(3) for i in range(-m,m+1) for j in range(-m,m+1)}


def children(cell,m):
    axis,i,j=cell
    return {(axis,a,b) for a in range(max(-2*m,2*i-1),min(2*m,2*i+1)+1)
                        for b in range(max(-2*m,2*j-1),min(2*m,2*j+1)+1)}


def diameter(cloud,labels,interpolation_error,cap,mesh=4,levels=5):
    lo,hi=cloud
    center = (lo+hi)/2
    radii = [I(lo[:,k],hi[:,k])-I(center[:,k]) for k in range(3)]
    err = I(float(np.max(S.norm2(radii).sqrt().h)))+I(interpolation_error)
    if np.max(np.abs(center))>8 or mesh<1 or levels<1 or mesh*2**levels>65536:
        raise ValueError('cube dot product arithmetic range')
    todo=axes(mesh);paid=0.;lower=0.;witness=None;history=[]
    for _ in range(levels):
        ordered=sorted(todo);later=set();unpaid=0.;final=0.
        for k in range(0,len(ordered),12):
            cells=ordered[k:k+12];d=np.empty((len(cells),3))
            for idx,(axis,i,j) in enumerate(cells):
                d[idx,axis]=mesh;d[idx,(axis+1)%3]=i;d[idx,(axis+2)%3]=j
            # Three binary64 products with exact integer coefficients and at
            # most two additions; |center_k|<=8, |d_k|<=mesh. The allowance
            # per dot exceeds gamma_5*24*mesh even without fused operations.
            dot=center@d.T
            a=dot.argmin(axis=0);b=dot.argmax(axis=0)
            ix=np.arange(len(cells))
            doterr=rat(Q(128*mesh,2**52)+Q(1,10**299))
            lens=I(np.sum(d*d,axis=1)).sqrt()
            widths=(I(dot[b,ix])-I(dot[a,ix])+2*doterr)/lens+2*err
            upper=(widths/rat(1-Q(1,4*mesh**2))).h
            chord=[I(lo[a,v],hi[a,v])-I(lo[b,v],hi[b,v]) for v in range(3)]
            lowers=S.norm2(chord).sqrt().l
            i=int(np.argmax(lowers))
            if lowers[i]>lower:
                lower=float(lowers[i]);witness=[labels[a[i]],labels[b[i]]]
            for cell,bound in zip(cells,upper):
                if not np.isfinite(bound):raise ArithmeticError('nonfinite width')
                if Q(float(bound))<=cap:
                    paid=max(paid,float(bound))
                else:
                    unpaid+=1;final=max(final,float(bound));later.update(children(cell,mesh))
        history.append(dict(mesh=mesh,directions=len(ordered),unpaid=unpaid,lower=lower,upper=max(paid,final)))
        if not later or Q(lower)>cap:break
        mesh*=2;todo=later
    return dict(initial_pair_lower=lower,initial_diameter_upper=max(paid,final),pair=witness,
                cap=str(cap),proved_upper=Q(max(paid,final))<=cap,
                proved_lower_above_cap=Q(lower)>cap,node_and_interpolation_error=float(err.h),
                count=len(labels),levels=history)


def near_antipodes(shape,per_half):
    """Genuine initial chords of the two outer charts; a lower bound alone suffices to reject a cap."""
    from scipy.spatial import cKDTree
    pts,labels=[],[]
    subs=[(Q(i,100),Q(i,100)) for i in range(34,61)]
    for j in (0,5):
        for half in (0,1):
            c,s=shape.angular(per_half,half,True)[0][:2]
            for k in range(0,len(subs),8):
                sub=subs[k:k+8]
                jets,_=shape.evaluate(j,sub,half,per_half,0,0,points=True)
                point=world(jets[0],c,s)
                lo,hi=[np.stack(np.broadcast_arrays(*[getattr(p,n) for p in point]),axis=-1).reshape(-1,3)
                       for n in ('l','h')]
                pts.append(np.stack([lo,hi]))
                labels.extend((j,str(v),half*per_half+i) for v,_ in sub for i in range(per_half))
    lo,hi=np.concatenate(pts,axis=1)
    center=(lo+hi)/2
    # The tree selects candidate pairs; the final directed Euclidean chord
    # uses the original point boxes without assuming that this search is optimal.
    hull=local_hull(center)
    tree=cKDTree(center[hull])
    opposite=tree.query(-center[hull],k=min(12,len(hull)))[1]
    a=np.repeat(hull,opposite.shape[1]);b=hull[opposite.ravel()]
    lower=S.norm2([I(lo[a,k],hi[a,k])-I(lo[b,k],hi[b,k]) for k in range(3)]).sqrt().l
    idx=int(np.argmax(lower))
    # Additional arbitrary support directions locate non-antipodal farthest pairs.
    # The exact lower is again evaluated at just the nominated two material points.
    val=float(lower[idx]);pair=(a[idx],b[idx])
    dirs=np.unique(np.round(center[hull]/np.linalg.norm(center[hull],axis=1)[:,None],2),axis=0)
    for i in range(0,len(dirs),32):
        d=center[hull]@dirs[i:i+32].T
        a=hull[d.argmax(axis=0)];b=hull[d.argmin(axis=0)]
        lows=S.norm2([I(lo[a,k],hi[a,k])-I(lo[b,k],hi[b,k]) for k in range(3)]).sqrt().l
        ix=int(np.argmax(lows))
        if lows[ix]>val:val=float(lows[ix]);pair=(a[ix],b[ix])
    return dict(initial_pair_lower=val,pair=[labels[i] for i in pair],
                point_boxes=[[float(lo[i,k]),float(hi[i,k])] for i in pair for k in range(3)],
                per_half=per_half,points=len(labels))


def local_hull(x):
    from scipy.spatial import ConvexHull
    return ConvexHull(x).vertices


def main(a):
    exact=local('3f95_r262_fixed_waist_exact_sum')
    _,controls,identity=exact.load(a.factory,a.exterior,a.reference,a.discovery,a.fixed)
    digest=local('3f95_r262_fixed_waist_certify').control_digest(controls)
    definition=dict(native_physical=identity['native_physical'],corotation_rate=1,
                    canonical_basis=identity['basis'],shape=list(controls.shape),exact_controls=digest)
    physical=sha256(json.dumps(definition,sort_keys=True,separators=(',',':')).encode()).hexdigest()
    shape=N.Shape(a.exterior,a.arc,controls)
    probe=near_antipodes(shape,a.angles)
    if Q(probe['initial_pair_lower'])>Q(a.cap) and not a.force_upper:
        report=dict(probe,proved_lower_above_cap=True,cap=a.cap)
    else:
        cloud,labels,remainder=collect(shape,a.radial,a.angles)
        report=diameter(cloud,labels,remainder,Q(a.cap),a.mesh,a.levels)
        report['outer_chords']=probe
    print(json.dumps(dict(stage='actual-fixed-initial-point-pair-diameter',physical=physical,
        fixed_metric=identity['fixed_metric'],fixed_archive=exact.digest(a.fixed),
        exterior=exact.digest(a.exterior),source=exact.digest(__file__),per_half=a.angles,
        radial=a.radial,measurement=report),allow_nan=False,sort_keys=True),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for name in ('factory','exterior','reference','discovery','fixed'):
        p.add_argument('--'+name,type=Path,required=True)
    p.add_argument('--arc',type=int,default=16000)
    p.add_argument('--angles',type=int,default=128)
    p.add_argument('--radial',type=int,default=80)
    p.add_argument('--mesh',type=int,default=8)
    p.add_argument('--levels',type=int,default=4)
    p.add_argument('--cap',default='3.63632')
    p.add_argument('--force-upper',action='store_true')
    main(p.parse_args())
