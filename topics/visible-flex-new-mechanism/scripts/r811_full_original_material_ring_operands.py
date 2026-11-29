"""R811. Exact original material coordinates for the two genuine angular halves.

Source, reference, old affine increments and the eight prescribed variations
are kept separate. This lets tiny collar speed defects survive subtraction.
"""
import numpy as np

import r775_true_annulus_data as native
import r805_complete_angular_position as position
import r811_eight_marked_length_roots as roots
import r811_shifted_true_angular_displacements as transport


AXES=position.old.AXES


def compensated_original_gap(build,phase,ell,sigma):
    """Only the previously unarchived scalar h^2-|ref_sigma|^2 on old labels.

    The collar compensation below needs only Q and Q_sigma of each native
    pulse. There is no difference of two rounded unit norms or world points.
    """
    s=np.asarray(sigma)/build.ring.length
    if not phase:return np.zeros_like(s)
    src=build.ring.jets(s);dst=build.target(phase).jets(s)
    _,kind,v=build.ring.label(s)
    orient=np.where(kind==0,1.,np.where(kind==2,-1.,0.))
    w,wp,_=native.weak.physical.native_w(v)
    w=w*abs(orient);wp=wp*orient
    iw=np.where(abs(v)<.6,1.,-1.)*np.sign(v)*orient/native.weak.B0
    e=np.array([ell]);u=build.profile.read(build.radius_at(e))[1][0]
    psi=native.weak.physical.physical_psi(e,build.order)[0][0]
    U=u+psi*iw*w;Us=psi*iw*wp
    t=dst[1];n=dst[2];ks=src[3];kt=dst[3]
    ov=(1.+kt*U)[:,None]*t-Us[:,None]*n
    mix=native.scaled_step(e,.052,.598)[0][0]
    square=(1.-mix)*(ks-kt)*U*(2.+(ks+kt)*U)
    if 0.<mix<1.:
        iv=(1.+ks*U)[:,None]*src[1]-Us[:,None]*src[2]
        iv=iv@native.old.turn(phase)[1:,1:].T
        square+=mix*(1.-mix)*roots.vdot(ov-iv,ov-iv)
    if ell<=2*native.HC:
        f=1.-native.weak.fields.gate(ell/native.HC-1.)
        if f!=0.:
            tt,xx,_,_=native.weak.fields.time_from_x(e)
            tiny=np.zeros((len(s),3))
            for pulse in build.pulses(phase):
                ix=np.flatnonzero((abs(v)>pulse.lo)&(abs(v)<pulse.hi)&(w!=0.))
                if not len(ix):continue
                y=v[ix];sg=np.sign(y);dy=sg*orient[ix]
                signs=np.column_stack((np.ones(len(ix)),sg,sg))
                at=np.full(len(ix),tt[0])
                raw=pulse.raw_delta(at,abs(y),0,0)*signs
                raw[:,0]+=xx[0];raw[:,1:]+=(iw[ix]*psi)[:,None]*n[ix]
                der=pulse.raw_delta(at,abs(y),0,1)*signs*dy[:,None]
                der[:,1:]-=(iw[ix]*psi*kt[ix])[:,None]*t[ix]
                tiny[ix]+=f*(w[ix,None]*der+wp[ix,None]*raw)
            square-=2.*roots.vdot(ov,tiny[:,1:])+roots.vdot(tiny,tiny)
    return square


def material_row(job,phase,degree,ref,e,s):
    """Copy exact intersections from already resident old sample rectangles.

    For a new rectangle pay its source and its reference once. For old
    rectangles only the missing compensated scalar is a new conversion.
    """
    tag=[phase,job.level,float(e).hex(),job.array_id(s)]
    name='r811_exact_folded_material_input_row'
    if job.p.filename(name,tag).exists():return job.p.get(name,tag,None)
    ne=len(s);have=np.zeros(ne,bool);plan=[]
    for (ph,d,purpose,rf),(_,sample,_) in job.fields.items():
        if ph!=phase:continue
        known=sample['source'];er=np.flatnonzero(known['ell']==e)
        if not len(er):continue
        open_ids=np.flatnonzero(~have)
        _,j,k=np.intersect1d(s[open_ids],known['sigma'],return_indices=True)
        if not len(j):continue
        i=open_ids[j];have[i]=True
        plan.append((known,int(er[0]),i,k,d,purpose,rf))
    oi=np.flatnonzero(have);ni=np.flatnonzero(~have)
    layer=None
    if len(ni):
        erow=np.array([e]);sub=s[ni];key=[job.array_id(erow),job.array_id(sub)]
        layer=job.reader.get('r796_fixed_source_complete_orthogonal_metric',key,
                             lambda:native.fixed_layer(job.build,erow,sub))
    def make():
        g=dict(ell=np.array([e]),sigma=s,perimeter=job.build.ring.length)
        for k in ('source','ref'):g[k]=np.empty((6,1,ne,3))
        for k in ('sleeve_weight','sleeve_weight_s','sleeve_weight_ss'):g[k]=np.empty(ne)
        for k in ('h','a','b'):g[k]=np.empty((1,ne))
        gap=np.empty(ne);old_labels=[]
        def put(i,z,ri,si):
            for k in ('source','ref'):g[k][:,0,i]=z[k][:,ri,si]
            for k in ('sleeve_weight','sleeve_weight_s','sleeve_weight_ss'):g[k][i]=z[k][si]
            for k in ('h','a','b'):g[k][0,i]=z[k][ri,si]
        # These are all literal, transferable original arrays, independent of
        # degree and of which refinement of the displacement field is chosen.
        for known,ri,i,k,d,purpose,rf in plan:
            put(i,known,ri,k)
            old_labels.append(dict(degree=d,purpose=purpose,refinement=rf,row=ri,new=i,old=k))
        if len(oi):gap[oi]=compensated_original_gap(job.build,phase,e,s[oi])
        if len(ni):
            data=native.native(job.build,phase,g['ell'],s[ni],layer)
            put(ni,data,0,np.arange(len(ni)))
            # native.angular_gap is for the transverse partial only.
            gap[ni]=data['angular_gap'][0]-data['ref'][2,0,:,0]**2
        return dict(source=g,reference_square_gap=gap,reused_six_jet_blocks=old_labels,new_native_indices=ni)
    return job.p.get(name,tag,make)


def folded(grid):
    s=grid['sigma'];half=grid['half'];plus=s<=half
    labels=np.where(plus,s,s-half)
    u,reverse=np.unique(labels,return_inverse=True)
    return u,reverse,plus


def common(job,phase,degree,ref,ell,grid):
    u,ix,plus=folded(grid);e=np.asarray([ell])
    data=material_row(job,phase,degree,ref,ell,u)
    smp=dict(source=dict(data['source']))
    key=[phase,ref,job.level,job.array_id(e),job.array_id(u)]
    rep=job.registration(phase,ref)
    extra=job.p.get('r802_five_actual_position_columns_with_all_six_jets',key,
                    lambda:position.old.columns(rep,e,u,phase))
    job.attach(phase,ref,smp,extra)
    return smp,extra,job.setup(phase,ref),ix,plus,data['reference_square_gap']


def increment(smp,spec,degree,q,extra,side):
    b,a,c=position.split(q,degree,smp['source']['perimeter']/2.)
    x=b[:-5];old=position.old.parent.evaluate(smp,spec,degree,x,False,x)
    weight=b[-5:].copy();weight[-2:]*=side
    old+=np.einsum('erscj,j->ersc',extra[:3],weight,optimize=True)
    if np.any(a) or np.any(c):old+=side*position.odd_field(smp,degree,a,c,False)
    return old


def assemble(job,phase,degree,ref,e,grid,q,prepared=None):
    if prepared is None:prepared=common(job,phase,degree,ref,e,grid)
    smp,extra,spec,ix,plus,gap=prepared
    g=smp['source'];n=len(ix)
    y=np.empty((n,3));vr=np.empty_like(y);di=np.empty_like(y)
    for side,active in ((1,plus),(-1,~plus)):
        i=ix[active];inc=increment(smp,spec,degree,q,extra,side)
        orient=AXES if side==-1 else np.ones(3)
        y[active]=(g['ref'][0,0,i]+inc[0,0,i])*orient
        if side==-1:y[active,1:]+=2.*job.build.target(phase).origin
        vr[active]=g['ref'][2,0,i]*orient;di[active]=inc[2,0,i]*orient
    raw,speed,delta=roots.compensated_speed_gap(g['h'][0,ix],vr,di,gap[ix])
    return dict(raw_position=y,raw_angular_velocity=raw,raw_speed=speed,
                source_speed=g['h'][0,ix],source_minus_raw_speed=delta,
                forced=g['sleeve_weight'][ix]==0.,physical_ell=float(e))


def true_directions(job,phase,degree,ref,e,grid,first,stop,prepared=None):
    if prepared is None:prepared=common(job,phase,degree,ref,e,grid)
    smp,extra,spec,ix,plus,_=prepared
    d=np.empty((2,len(ix),3,stop-first))
    for side,active in ((1,plus),(-1,~plus)):
        z=position.column_array(smp,spec,degree,extra,side,first,stop)[[0,2],0]
        d[:,active]=z[:,ix[active]]
        if side==-1:d[:,active]*=AXES[None,None,:,None]
    return d
