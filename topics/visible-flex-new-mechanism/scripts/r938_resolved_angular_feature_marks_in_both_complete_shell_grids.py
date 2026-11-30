"""Represent the direction-dependent angular features of the actual repaired axis on both complete shell grids."""
from contextlib import contextmanager
from functools import lru_cache
from unittest.mock import patch
import numpy as np
from r938_characteristic_shear_and_six_endpoint_shooting_coordinates import corrected,E
import r938_take_two_field_steps_on_the_entire_registered_shell as assemble
import r938_common_descent_for_both_complete_registered_meshes as joint

ordinary_offsets=assemble.offsets
ordinary_nets=joint.nets


@lru_cache(maxsize=1)
def layers():
    r=corrected();s=np.unique(np.r_[r.guide,(r.guide[:-1]+r.guide[1:])/2])
    G=r.generator_at(s);lam=(2*G[:,0]**2+G[:,1]**2+G[:,2]**2)/(2*E**2)
    # d[sin y/(1+lambda*(1-cos y))]/dy=0 precisely when
    # cos y=lambda/(1+lambda). atan2 keeps small nonzero angles measurable.
    y=np.arctan2(np.sqrt(1+2*lam),lam);pool=np.flatnonzero((y>0.)&(y<.20))
    if not len(pool):return dict(work=[],independent=[],sources=[],positive_feature_above_point_two=True)
    order=pool[np.argsort(y[pool])];rows=[]
    def select(ranks,factors):
        chosen=[]
        for quant,factor in zip(ranks,factors,strict=True):
            i=int(order[round(quant*(len(order)-1))]);v=float(factor*y[i])
            if v!=0. and v<.25:
                chosen.append(v)
                rows.append(dict(s=float(s[i]),lambda_value=float(lam[i]),true_offset=float(y[i]),
                                 applied_multiplier=factor,requested_offset=v))
        return np.unique(np.r_[-np.array(chosen),chosen]).tolist()
    w=select([0.,.33,.75],[1.,1.,1.])
    i=select([0.,0.,.17,.50,.90],[.5,1.5,1.,1.,1.])
    return dict(work=w,independent=i,sources=rows,maximum_sampled_generator=float(np.max(np.sqrt(2*E**2*lam))),
                angular_enclosure_between_probed_source_rows=False)


def extras(which):
    return np.asarray(layers()['independent' if which else 'work'],dtype=float)


def nets(which):
    s,p=ordinary_nets(which)
    return s,np.unique(np.r_[p,np.pi/2,np.pi/2+extras(which)])


@contextmanager
def include_layers():
    original_merge=assemble.merge;shape={}
    def offsets(which):
        old=ordinary_offsets(which);new=extras(which)
        shape.update(width=len(old)+len(new),original=len(old))
        return np.r_[old,new]
    def merge(original,additional):
        rows=np.asarray(additional,float).reshape(-1,shape['width']);n=shape['original']
        # Run the original spatial registration rule on the original requested nodes,
        # then insert the new named addresses. No existing physical mark is discarded.
        base=original_merge(original,rows[:,:n].ravel())
        return np.unique(np.r_[base,rows[:,n:].ravel()])
    with patch.object(assemble,'offsets',offsets),patch.object(assemble,'merge',merge),patch.object(joint,'nets',nets):
        yield
