"""Canonical three-window integrals of actual position increments and the five normalized material derivatives."""
import numpy as np
import r770_compensated_three_windows as triple

model=triple.model
radial=triple.original
PAIRS=(lambda x:x,lambda x:x+triple.OFFSET,lambda x:triple.REFLECT-x)


def inverse_labels(ell):
    return ell,ell-triple.OFFSET,triple.REFLECT-ell


def operational_grid(physics,build,r):
    lo,hi=triple.START,triple.END
    ell=model.space.ell_data(r)[0]
    off=build.radius_at(np.concatenate([f(np.array([lo,hi])) for f in PAIRS]))
    rr=physics.true_breaks(build,np.r_[off,r])
    knots=model.space.ell_data(rr)[0]
    clamped=[np.clip(v,lo,hi) for v in inverse_labels(ell)]
    marks=np.concatenate([np.r_[lo,hi,.062,.078],*inverse_labels(knots),*clamped])
    cuts=np.unique(marks[(marks>=lo)&(marks<=hi)])
    return cuts,[np.searchsorted(cuts,v) for v in clamped]


def actor(paid,build,phase,degree,q,u,ss,amps,identity):
    us,s=np.broadcast_arrays(u[:,None],ss[None,:])
    k=[phase,degree,identity(u),identity(ss)]
    common=k+[identity(q),identity(np.asarray(amps,float)),bool(build.r760_three_periods),bool(build.r760_small)]
    tag='r770_three_window_native_jets'
    if paid.filename(tag,common).is_file():return paid.get(tag,common,None)
    if build.r760_three_periods and 0<phase<=.08:
        sec=radial.implicit.lookup(paid,build,phase,ss)
    else:
        sec=np.zeros((len(ss),3))
    frames=[]
    for i,f in enumerate(PAIRS):
        which=k+[i,bool(build.r760_three_periods),bool(build.r760_small)]
        fr=paid.get('r770_actual_material_frame',which,
              lambda f=f:model.R760Frame(build,phase,build.radius_at(f(us.ravel())),s.ravel(),degree))
        frames.append(fr)
    def evaluate():
        result=triple.fields(build,phase,degree,q,us,s,frames,sec,amps)
        def reshape(a):return a.reshape(len(u),len(ss),3)
        # The arclength derivative of the third window uses decreasing u.
        return dict(deltas=tuple(tuple(reshape(x) for x in item) for item in result['canonical_increment']),
                    actual_curls=tuple(reshape(x) for x in result['normalized_three_curls']),
                    unit_vector_speed=[np.linalg.norm(reshape(x[1]),axis=2) for x in result['actual_unit_jets']],
                    unit_jet_defect=result['maximum_unit_jet_error'])
    return paid.get(tag,common,evaluate)


def primitive(paid,physics,build,phase,degree,q,r,ss,order,identity,side_amplitudes=None):
    r=np.asarray(r,float);ss=np.asarray(ss,float)
    if r.ndim!=1 or ss.ndim!=1 or not len(r) or not len(ss):
        raise ValueError('R770 requires actual nonempty radial and normalized angular material lists')
    implicit=bool(build.r760_three_periods and phase<=.08)
    A=triple.physical_amplitude(build,phase,implicit)
    amps=np.asarray([A,A] if side_amplitudes is None else side_amplitudes,float)
    if amps.shape!=(2,) or np.any(abs(amps)>A):
        raise ValueError('R770 numerical primitive uses only the proved scaled amplitude window')
    if np.any(amps<0):
        raise ValueError('the proved directed three-window construction moves the late vector toward the axis')
    d,kind,_=build.ring.label(ss)
    v=(d-np.where(kind==1,2.,4.+build.ring.LU))/build.ring.LU
    active=np.flatnonzero(np.isin(kind,(1,3))&(v>.10)&(v<.90))
    cuts,at=operational_grid(physics,build,r);ell,er,err=model.space.ell_data(r)
    key=[phase,degree,identity(q),identity(r),identity(ss),order,identity(cuts),identity(amps),
         bool(build.r760_three_periods),bool(build.r760_small)]
    tag='r770_three_window_position_six_jet'
    if paid.filename(tag,key).is_file():return paid.get(tag,key,None)
    point_count=len(cuts)-1
    val=np.zeros((6,len(r),len(ss),3));speed=np.zeros(3);peak=np.zeros(3);observed=0.
    closure=0.
    if np.any(amps) and len(active):
        points,wt=model.moments.rules(cuts,order)
        for off in range(0,len(active),6):
            cols=active[off:off+6];s=ss[cols];n=len(s)
            if implicit and phase:paid.ensure(phase,s)
            pieces=np.empty((3,point_count,n,3,3))
            for lo in range(0,point_count,3):
                hi=min(lo+3,point_count);scan=slice(lo*order,hi*order)
                rec=actor(paid,build,phase,degree,q,points[scan],s,amps,identity)
                observed=max(observed,rec['unit_jet_defect'])
                for i,g in enumerate(rec['deltas']):
                    data=np.stack([g[j] for j in (0,2,3)],axis=-2)
                    pieces[i,lo:hi]=np.einsum('ij,ijsab->isab',wt[scan].reshape(hi-lo,order),
                                            data.reshape(hi-lo,order,n,3,3))
                    speed[i]=max(speed[i],float(np.max(rec['unit_vector_speed'][i])))
                    peak[i]=max(peak[i],float(np.linalg.norm(rec['actual_curls'][i],axis=-1).max()))
            # d1+d2+d3=0 per shared Gauss node, including the second angular derivative.
            closure=max(closure,float(np.max(abs(pieces.sum(axis=0)))))
            weights=np.cumsum(pieces,axis=1)
            P=np.concatenate((np.zeros_like(weights[:,:1]),weights),axis=1)
            delta=P[0,at[0]]+P[1,at[1]]+P[2,-1]-P[2,at[2]]
            # Once all windows are complete their correction is identically zero.
            # Use the pointwise identity, and keep the separately integrated check.
            delta[(ell>=triple.REFLECT-triple.START)|(ell<=triple.START)]=0.
            for j,h in ((0,0),(2,1),(5,2)):
                val[j][:,cols]=delta[:,:,h]
            for i,x in enumerate(inverse_labels(ell)):
                use=np.flatnonzero((x>triple.START)&(x<triple.END))
                if not len(use):continue
                u,seq=np.unique(x[use],return_inverse=True)
                data=actor(paid,build,phase,degree,q,u,s,amps,identity)['deltas'][i]
                value,du,ds,_=[t[seq] for t in data]
                side=1. if i<2 else -1.
                val[1][use[:,None],cols]=er[use,None,None]*value
                val[3][use[:,None],cols]=err[use,None,None]*value+side*(er[use,None,None]**2)*du
                val[4][use[:,None],cols]=er[use,None,None]*ds
    return paid.get(tag,key,lambda:dict(increment=val,orders=[order],canonical_cuts=cuts,
        angular_active_indices=active,maximum_integrated_endpoint_roundoff=closure,
        actual_unit_speed_on_Gauss_nodes=speed,actual_three_curl_peak_on_windows=peak,
        unit_jet_defect=observed,true_original_radii=r,true_original_angles=ss,
        source_region='original R760 material and same real two R750 boundary bands',
        true_full_source_curvature_reach_and_all_phase_positions='open'))
