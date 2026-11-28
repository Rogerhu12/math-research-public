"""The original R760 radial primitive's angular Hessian on the entire support of the R765 change."""
import numpy as np
import r765_circular_radial_hessian as radial

model=radial.model


def old_u_position_ss(paid,physics,build,phase,degree,q,r,s,order,source_ss,identity):
    """Take two analytic angular derivatives under the actual primitive, including the centre correction."""
    d,kind,_=build.ring.label(s)
    v=(d-np.where(kind==1,2.,4.+build.ring.LU))/build.ring.LU
    use=np.flatnonzero(np.isin(kind,(1,3))&(v>.09)&(v<.91))
    out=np.empty((len(r),len(use),3))
    if not len(use):return use,out
    mark=np.asarray(build.radius_at(np.array([model.old.FLAT_START,model.moments.START])))
    rf,ro=mark
    cuts=physics.true_breaks(build,np.r_[r,mark]);cuts=cuts[(cuts>=rf)&(cuts<=ro)]
    points,weights=model.moments.rules(cuts,order)
    query=np.clip(r,rf,ro);ri=np.searchsorted(cuts,query)
    if not np.array_equal(cuts[ri],query):raise ArithmeticError('missing actual radial boundary in U primitive')
    zero_index=0 # At r=0 the source polar point is angle-independent.
    tail=physics.tail_weight(r)[0];Q=model.old.turn(phase)
    for off in range(0,len(use),8):
        inds=use[off:off+8];ss=s[inds];n=len(ss)
        pss=radial.implicit.lookup(paid,build,phase,ss)
        params=[phase,degree,identity(q),identity(cuts),order,identity(ss)]
        endkey=params+[identity(r)]
        if paid.filename('r765_complete_original_U_position_ss',endkey).is_file():
            out[:,off:off+n]=paid.get('r765_complete_original_U_position_ss',endkey,None)
            continue
        pieces=[]
        for lo in range(0,len(cuts)-1,4):
            hi=min(lo+4,len(cuts)-1);sl=slice(lo*order,hi*order)
            def integrate_block():
                rr,zz=np.broadcast_arrays(points[sl,None],ss[None,:])
                frame=model.R760Frame(build,phase,rr,zz,degree)
                Lss=radial.radial_jets(build,phase,frame,q,pss)[2]
                ell,er,_=model.space.ell_data(frame.r)
                o=model.moments.original(build,ell-model.moments.START)[0]
                _,_,N,k,_=build.ring.jets(frame.s)
                source=np.column_stack((np.zeros_like(er),
                         (np.sin(o)*(k*build.ring.length)**2)[:,None]*N))
                vals=(er[:,None]*(Lss-source)).reshape(hi-lo,order,n,3)
                return np.einsum('ij,ijsa->isa',weights[sl].reshape(hi-lo,order),vals)
            pieces.append(paid.get('r765_original_U_second_radial_panels',params+[lo,hi],integrate_block))
        def finish():
            vals=np.concatenate(pieces);end=np.zeros((1,n,3))
            tails=np.concatenate((np.cumsum(vals[::-1],axis=0)[::-1],end))
            # The whole open vertical/core region has zero Euler controls and the
            # same constant Q, so integrate its differential exactly at the endpoints.
            boundary=build.geometry(np.full(n,rf),ss)[0][5]
            below=r<rf;extra=np.zeros((len(r),n,3))
            extra[below]=(boundary[None]-source_ss[below][:,inds])@(Q-np.eye(3)).T
            inner_total=tails[zero_index]+boundary@(Q-np.eye(3)).T
            # Outer given U is a translation, hence zero boundary *change* in ss.
            return source_ss[:,inds]-tails[ri]-extra+tail[:,None,None]*inner_total[None]
        out[:,off:off+n]=paid.get('r765_complete_original_U_position_ss',endkey,finish)
    return use,out
