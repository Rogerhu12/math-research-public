"""Add genuine half-step material displacements to the accepted 36-phase canonical geometry."""
import numpy as np
from scipy.linalg import qr, solve_triangular, svd

import amplitude_canonical_material_F15_4f20805d as material
import amplitude_L2_fixed_material_F5_grid_4f20805d as canonical
from amplitude_radial_equilibrium_4f20805d import digest
from amplitude_multithickness_source_geometry_4f20805d import require

DEGREES=np.arange(2.5,180.,5.)
LD=np.longdouble


def interpolants(model):
    """Each midpoint is defined relative to the mean of two actual old material fields."""
    seeds=np.stack([model.phase_seed(float(t)) for t in np.arange(0.,180.,5.)])
    require(seeds.shape==(36,3009) and model.basis.size==2970 and
            not np.count_nonzero(seeds[:,:2970]),'Different original canonical dictionary')
    return (seeds[:,2970:]+np.roll(seeds[:,2970:],-1,axis=0))/2


def raw_at(model,chart,q,u,side,natural,markers,centers):
    # Compute the material displacement difference before conversion to binary64.
    exact=np.stack([material.material(model,chart,q,u,side,degree) for degree in DEGREES])
    shape=exact.shape
    values=np.asarray(exact,dtype=LD)-np.asarray(natural,dtype=LD)[None,...]
    residual=values.reshape(36,-1)-np.asarray(centers,dtype=LD)@np.asarray(markers,dtype=LD).reshape(39,-1)
    return residual.reshape(shape),np.max(abs(exact),axis=(2,3,4)),values


def native_parts(model,centers):
    g=model.grid
    for side in (1,-1):
        for chart in ('shoulder','cap'):
            rows=np.flatnonzero((g.side==side)&((g.dq<0)==(chart=='shoulder')))
            for i in range(0,len(rows),8):
                ids=rows[i:i+8]
                markers=np.stack([c[:,ids] for c in model.basis.extra])
                raw,scale,direct=raw_at(model,chart,g.q[ids],g.u,side,g.y0[:,ids],markers,centers)
                yield ids,markers,raw,scale,direct,chart,side


def native_chart(model):
    centers=interpolants(model)
    R=None
    for ids,markers,raw,*_ in native_parts(model,centers):
        w=np.sqrt(model.weights[ids]/model.area)[None,None,:,:,None]
        rows=np.concatenate((markers,np.asarray(raw,dtype=float)),axis=0)
        rows=(rows*w).reshape(75,-1).T
        R=qr(rows if R is None else np.vstack((R,rows)),mode='economic',check_finite=True)[1]
    P=solve_triangular(R[:39,:39],R[:39,39:])
    _,values,Vt=svd(R[39:,39:],full_matrices=False)
    # Same geometric resolution as canonical F5. All 36 unnormalized analytical
    # displacements are independently checked for reconstruction after this rank determination.
    floor=1e-11*max(1.,float(values[0]))
    use=values>floor
    rank=int(sum(use))
    T=Vt[use].T/values[use][None,:]
    inverse=values[use,None]*Vt[use]
    return dict(centers=centers,projection=P,transform=T,inverse=inverse,values=values,floor=floor,rank=rank)


def columns(raw,markers,scale,frame):
    v=raw.reshape(36,-1)-np.asarray(frame['projection'].T,dtype=LD)@np.asarray(markers,dtype=LD).reshape(39,-1)
    keep=np.asarray(np.asarray(frame['transform'].T,dtype=LD)@v,dtype=float)
    recovered=(np.asarray(frame['inverse'].T,dtype=LD)@np.asarray(keep,dtype=LD))
    error=np.max(abs((v-recovered).reshape(raw.shape)),axis=(2,3,4))/np.maximum(1.,scale)
    return keep.reshape((frame['rank'],)+raw.shape[1:]),np.asarray(error,dtype=float)


def composed_error(model,chart,q,u,side,direct,frame,actual):
    """Compose coefficients against independent analytic raw F fields, without sampling old normalized columns."""
    r=frame['rank']
    if not r:return np.empty((0,6)),np.empty((0,6))
    parent=model.parent
    natural=np.asarray(material.material(model,chart,q,u,side),dtype=LD)
    raw15=canonical.direct_raw_canonical(parent,chart,q,u,side,natural)
    at5=np.stack([np.asarray(material.material(model,chart,q,u,side,t),dtype=LD)-natural
                  for t in canonical.DEGREES]).reshape(24,-1)
    at15=np.stack([parent.phase_seed(float(t))[parent.basis.size:] for t in canonical.DEGREES],axis=1)
    projection=np.zeros((15,24),dtype=LD)
    projection[model.phase_marker_indices]=model.phase_marker_projection
    transform=np.asarray(frame['transform'],dtype=LD)
    old39=(np.asarray(frame['centers'].T,dtype=LD)+np.asarray(frame['projection'],dtype=LD))@transform
    weight24=np.asarray(model.phase_transform,dtype=LD)@old39[15:]
    weight15=canonical.raw_canonical_weights(parent,old39[:15]-(at15+projection)@weight24)
    reference=(transform.T@direct.reshape(36,-1)-weight24.T@at5-
               weight15.T@raw15.reshape(15,-1)).reshape(actual.shape)
    peak=np.max(abs(reference),axis=(2,3,4))
    error=np.asarray(np.max(abs(actual-reference),axis=(2,3,4))/np.maximum(1.,peak),dtype=float)
    return error,np.max(abs(actual),axis=(2,3,4))


def native_rows(model,frame):
    w=model.registration_weights/model.registration_weights.sum()
    center=np.sum(w[...,None]*model.grid.yr[0],axis=(0,1))
    er=np.column_stack((np.cos(model.grid.u),np.sin(model.grid.u),np.zeros_like(model.grid.u)))
    rings=set(map(int,model.rings))
    rows=np.zeros((8,frame['rank']))
    error=np.zeros((36,6))
    independent=np.zeros((frame['rank'],6));absmax=independent.copy()
    for ids,markers,raw,scale,direct,chart,side in native_parts(model,frame['centers']):
        v,e=columns(raw,markers,scale,frame)
        error=np.maximum(error,e)
        probe,mag=composed_error(model,chart,model.grid.q[ids],model.grid.u,side,direct,frame,v)
        independent=np.maximum(independent,probe);absmax=np.maximum(absmax,mag)
        weight=w[ids]
        arm=model.grid.yr[0,ids]-center
        f=[weight[...,None]*unit for unit in np.eye(3)]
        f+=[weight[...,None]*np.cross(unit,arm) for unit in np.eye(3)]
        is_ring=np.array([int(i) in rings for i in ids])
        for trig in (np.cos,np.sin):
            cf=er*(2*trig(2*model.grid.u)/(len(model.grid.u)*len(rings)))[:,None]
            f.append(is_ring[:,None,None]*cf[None,:,:])
        if frame['rank']:
            rows+=np.stack(f).reshape(8,-1)@v[:,0].reshape(frame['rank'],-1).T
    return rows,error,independent,absmax


def block_columns(model,b,chart,side,frame):
    markers=np.stack(b.basis.extra)
    raw,scale,direct=raw_at(model,chart,b.grid.q,b.grid.u,side,b.grid.y0,markers,frame['centers'])
    v,error=columns(raw,markers,scale,frame)
    independent,absmax=composed_error(model,chart,b.grid.q,b.grid.u,side,direct,frame,v)
    return v,error,independent,absmax
