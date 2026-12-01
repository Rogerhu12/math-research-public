"""Reuse the established removed part of a whole-material support cover for a genuinely changed endpoint."""
from fractions import Fraction
import numpy as np
from r938_outward_binary_intervals_for_the_actual_registered_strip import Box,total,up
from r938_outward_endpoint_images_and_moving_material_chords_of_the_complete_helical_time_field import (
    cylindrical,packed)
from r938_whole_image_circumradii_from_oriented_integer_normal_triangles import bounded_image,support_budget


def grouped_rectangles(frontier,maximum):
    # Each enclosing rectangle covers every old member of its group. A poor
    # partition can loosen supports; it cannot omit an unvisited material point.
    cells=np.asarray(frontier,dtype=float)[:,:4]
    work=[np.arange(len(cells))];out=[]
    limit=max(1,int(np.ceil(len(cells)/maximum)))
    while work:
        ids=work.pop();z=cells[ids]
        left,low=z[:,[0,2]].min(axis=0);right,high=z[:,[1,3]].max(axis=0)
        if len(ids)<=limit:
            out.append([left,right,low,high]);continue
        centers=np.column_stack(((z[:,0]+z[:,1])/2,(z[:,2]+z[:,3])/2))
        ax=0 if right-left>=.105*(high-low) else 1
        order=np.argsort(centers[:,ax],kind='stable');half=len(order)//2
        work.extend((ids[order[:half]],ids[order[half:]]))
    return out


def complete_changed_support(receipt,new_values,coefficients,source_anchor,d0,d1,sample,group_limit,initial_outer=None):
    N=np.asarray(receipt['normals'],dtype=np.int64);old_upper=receipt['support_upper']
    if old_upper is not None and not np.any(coefficients):
        hi=np.asarray(old_upper,dtype=float);outer,result=bounded_image(N,hi,np.mean(sample,axis=0))
        result.update(normals=N.tolist(),support_upper=hi.tolist(),enclosed_prior_pending=receipt['pending'],
                      enclosing_material_rectangles=0,identical_endpoint_supports_reused=True)
        return N,hi,outer,result
    fixed=np.asarray(receipt['established_on_removed'],dtype=float)
    V,_=bounded_image(N,fixed,np.mean(sample,axis=0))
    hi=support_budget(V,N,coefficients,source_anchor,d0,initial_outer)
    pending=receipt['frontier']
    if len(pending)!=receipt['pending']:raise ValueError('incomplete restored material frontier')
    rects=grouped_rectangles(pending,group_limit) if pending else []
    for start in range(0,len(rects),32):
        batch=np.asarray(rects[start:start+32])
        M=cylindrical(Box(batch[:,0],batch[:,1]),Box(batch[:,2],batch[:,3]))
        _,Y=new_values.positions(M,coefficients);P=packed(Y)
        for j in range(0,len(N),48):
            H=total(P[:,None,:]*N[None,j:j+48,:],axis=-1)
            hi[j:j+48]=np.maximum(hi[j:j+48],H.hi.max(axis=0))
    if old_upper is not None:
        full,_=bounded_image(N,old_upper,np.mean(sample,axis=0))
        hi=np.minimum(hi,support_budget(full,N,coefficients,source_anchor,d0,initial_outer))
    if not np.all(np.isfinite(hi)):raise ArithmeticError('nonfinite absolute target support')
    outer,result=bounded_image(N,hi,np.mean(sample,axis=0))
    result.update(normals=N.tolist(),support_upper=hi.tolist(),enclosed_prior_pending=len(pending),
                  enclosing_material_rectangles=len(rects))
    return N,hi,outer,result
