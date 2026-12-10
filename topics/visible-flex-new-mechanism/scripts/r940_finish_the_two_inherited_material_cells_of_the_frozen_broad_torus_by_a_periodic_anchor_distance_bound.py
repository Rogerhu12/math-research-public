"""Recover the exact two open addresses of one material disk and close only those cells."""
from pathlib import Path
import json
import numpy as np
from flint import arb,ctx
from forward_bounds import I,Spline
from initial_torus_regular import lower_stretch,wrapped,jet_splines
from true_compact_disks_and_initial_diameter import spatial_layers
from whole_common_field_with_measured_rotations import actual_parent
from endpoint_conformal_proof import DEN
from actual_integrable_bent_cylinder_torus_step import digest,report


def periodic_bump(z, a, radius):
    mid=(z.l+z.h)*.5
    if np.max(abs(mid))>2**35:raise ArithmeticError('lifted material argument')
    nearest=I(mid)-I(a)-np.rint(mid-a)
    err=(z-I(mid)).mag()
    lower=[];upper=[]
    for k in (-1,0,1):
        d=nearest+k
        v=np.minimum(abs(d.l),abs(d.h))
        lower.append(np.where((d.l<=0)&(d.h>=0),0.,v))
        upper.append(d.mag())
    lo=np.maximum(0,(I(np.minimum.reduce(lower))-I(err)).l)
    hi=np.minimum(.5,(I(np.minimum.reduce(upper))+I(err)).h)
    d=I(lo,hi)
    q=1-(d[:,0].sq()+d[:,1].sq())/I(radius).sq()
    w=I(np.maximum(0.,q.l),np.maximum(0.,q.h))
    # A whole box can cross the antipode and still be disjoint from the bump.
    # Its radial enclosure then gives w=0 before the signed wrapped factor enters.
    return w*w.sq(), -6*w.sq()[:,None]*wrapped(z,a)/I(radius).sq()


def main():
    ctx.prec=180;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    B,_,data=actual_parent(p)
    old=json.loads((p/'directed_regularity_of_the_true_single_initial_metric_after_all_selected_mixed_and_global_world_changes.json').read_text())
    broad=json.loads((p/'common_material_world_field_with_time_rotations_selected_from_the_complete_torus_stresses.json').read_text())
    if (B.bound['run']!=48488589008 or B.bound['sha256']!='01eddccb1e71b916204aa6293bee6b1e9755e1345a938f53be3caf5f8c496dc4'
            or old['raw_parent']!=digest(B.K) or broad['physically_selected']!=old['broad'] or old['broad']!=11
            or old['unresolved']!=2 or any(v['open'] for k,v in old['per_support'].items() if k!='2')):
        raise ArithmeticError('different frozen initial torus or different surviving supports')
    source=old['per_support']['2'];sf=float(old['physical_scale_lower'])
    prep,anchors,radius,beta=spatial_layers(B)
    layers=[(a,S,jet_splines(S),A) for a,S,A in prep];prepared=(layers,anchors,radius,beta)
    raw=jet_splines(Spline(I(B.K[0])/DEN));patch=B.patches[2];center=patch.center;hw=patch.ell
    required=float(source['required_upper'])
    def pay(x,level,updated):
        N=2**level
        edge=np.maximum(0,abs(2*x+1-N)-1);x=x[(edge*edge).sum(axis=1)<=N*N]
        closed=[];bad=[]
        for y in np.array_split(x,max(1,(len(x)+511)//512)):
            if not len(y):continue
            c=I(center)+I(hw)*(I(2*y+1)/N-1);width=I(np.full(c.l.shape,hw))/N
            try:
                kw=dict(weight=periodic_bump) if updated else {}
                val=lower_stretch(c,width,prepared,raw,sf,**kw)
            except ArithmeticError:val=np.zeros(len(y))
            good=val>required
            if good.any():closed.append(float(np.min(val[good])))
            bad.append(y[~good])
        return (np.vstack(bad) if bad else np.empty((0,2),np.int64)),closed
    nxt=lambda x:np.vstack([2*x+[a,b] for a in (0,1) for b in (0,1)])
    x=np.zeros((1,2),dtype=np.int64)
    for l,count in source['levels']:
        x,_=pay(x,l,False)
        if len(x)!=count:raise ArithmeticError(('different old material segmentation',l,len(x),count))
        if l<13:x=nxt(x)
    if len(x)!=2:raise ArithmeticError('expected exactly two inherited cells')
    incoming=x.tolist();levels=[];best=None
    for level in range(13,23):
        x,closed=pay(x,level,True)
        if closed:best=min(closed) if best is None else min(best,min(closed))
        levels.append([level,len(x)])
        if not len(x) or level==22:break
        x=nxt(x)
    rec=dict(parent=B.bound,raw_parent=old['raw_parent'],broad=11,disk=2,replayed_single_disk_ancestors=source['visits'],
             inherited_addresses=incoming,inherited_level=13,new_levels=levels,remaining_addresses=x.tolist(),least_new_lower=best,
             required=required,unresolved=len(x),initial_target_globally_embedded=(len(x)==0))
    report(o,'periodic_distance_completion_of_the_two_true_material_cells_of_the_frozen_initial_torus.json',rec)
    print('two genuine material descendants and global initial target',rec,flush=True)


if __name__=='__main__':main()
