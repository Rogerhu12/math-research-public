"""Both measured C2 representations; actual angular, radial and mixed residuals at three complete circles."""
import numpy as np
import r835_positive_triangular_material_map as gauge
import r835_full_material_geodesic_and_jacobi_shoot as geodesic
import r841_true_three_latitude_reference_fields as modes


def weights(s):
    ds=np.diff(s);return np.sqrt(np.r_[ds[0],ds[:-1]+ds[1:],ds[-1]]/2)

def circle_input(R,ph,d,ref,p,ring):
    u=modes.CENTRES[ring];s=R.grid(ref)['sigma'];r=np.full(len(s),u)
    key=R.key(ph,d,ref,p)+[ring,R.parent.array_id(s)];name='r841_one_actual_complete_physical_circle_and_its_original_fixed_metric'
    if R.p.filename(name,key).is_file():return R.p.get(name,key,None)
    # Use this true parent in the actual original material. Original native profiles use the very same labels.
    parent=parent_at(R,ph,d,ref,p,u,s)
    old=R.mat.rings;b,_=old.split(d,p)
    source=old.one(ph,d,ref,b,u,s,None,True,True)
    start=ring*modes.cols(d);cols=[]
    for j in range(start,start+modes.cols(d)):cols.append(R.one_mode(ph,d,ref,j,r,s,True))
    def collect():
        Xs=source[2];h=np.sqrt(np.sum(Xs*Xs,-1))
        return dict(s=s,source=source,original=parent,basis=np.stack(cols,-1),h=h,
                    interval=[start,start+modes.cols(d)])
    return R.p.get(name,key,collect)

def parent_at(R,ph,d,ref,p,u,s):
    old=R.mat.rings;b,v=old.split(d,p)
    if not np.any(v):return old.one(ph,d,ref,b,u,s,None,True)
    b,v,r,m,_,_=R.map_for(d,p,u,s)
    from r835_registered_world_position_and_columns import compose
    return compose(old.pulled(ph,d,ref,b,m,None,True),m,True)

def solve_circle(rec,d,amplitude):
    s=rec['s'];q=np.zeros(modes.cols(d));q[2*d+1]=amplitude
    A=rec['basis'];Y=rec['original'];target=rec['source'];h=rec['h'];ww=weights(s)
    # The bend stays a real independently variable seed. Fit every primary angular mode incl. true U mean.
    n=2*d+1;steps=[]
    def actual(z):return Y+np.einsum('ancj,j->anc',A,z)
    def metrics(Z):
        return np.stack((np.sum(Z[1]**2-target[1]**2,-1),np.sum(Z[1]*Z[2]-target[1]*target[2],-1),
                         np.sum(Z[2]**2-target[2]**2,-1)),-1)
    def reduced(z):return metrics(actual(z))[:,2]/(2*h)
    for it in range(4):
        current=actual(q);y=reduced(q);J=np.einsum('nc,ncj->nj',current[2],A[2,:,:,:n])/h[:,None]
        X=ww[:,None]*J;dy=ww*y;u,sv,vt=np.linalg.svd(X,full_matrices=False)
        tol=np.finfo(float).eps*max(X.shape)*sv[0]
        direction=-vt.T@((u.T@dy)*sv/(sv**2+max(1.e-12,1.e-7*sv[0])**2))
        before=np.linalg.norm(dy);selected=None;trials=[]
        for k in range(9):
            v=q.copy();v[:n]+=direction*2**-k;value=float(np.linalg.norm(ww*reduced(v)))
            trials.append([k,value])
            if value<before:selected=v;break
        steps.append(dict(J=J,s=sv,Vt=vt,rank=int(np.sum(sv>tol)),before=before,trials=trials))
        if selected is None:break
        q=selected
    z=actual(q);xs=z[2];h1=np.linalg.norm(xs,axis=-1)
    if np.min(h1)<=1.e-10:return dict(available=False,reason='Singular corrected angular curve.',steps=steps)
    unit=xs/h1[:,None];dr=z[1];w=dr-unit*np.sum(unit*dr,axis=-1)[:,None];wn=np.linalg.norm(w,axis=-1)
    if np.min(wn)<=1.e-10:return dict(available=False,reason='Radial projection has zero length.',steps=steps)
    # Source is exactly unit and orthogonal here, but the finite measured parent may have integration errors.
    delta=w/wn[:,None]-dr;D=A[1,:,:,n+1:]
    # These literal tangent lifts have zero position, angular derivative and second angular derivative on this circle.
    fixed=np.max(np.abs(A[[0,2,5],:,:,n+1:]),initial=0.)
    if fixed>1.e-11:return dict(available=False,reason='Finite tangent lift moved a true complete circle.',error=fixed,steps=steps)
    X=(ww[:,None,None]*D).reshape(-1,D.shape[-1])
    y=(ww[:,None]*delta).reshape(-1)
    u,sv,vt=np.linalg.svd(X,full_matrices=False);k=max(1.e-12,1.e-9*sv[0])
    q[n+1:]=vt.T@((u.T@y)*sv/(sv*sv+k*k))
    return dict(available=True,q=q,steps=steps,actual_original_gram=metrics(Y),
                fitted_angular_gram=metrics(z),whole_final_gram=metrics(actual(q)),tangent_lift_zero_trace=fixed,
                true_radial_vector_change=delta,actual_radial_velocity_fit=D@q[n+1:],radial_s=sv,radial_Vt=vt)

def seed(R,ph,d,ref,p,amp):
    key=R.key(ph,d,ref,p)+[amp];name='r841_three_simultaneous_real_closed_ring_correctors'
    if R.p.filename(name,key).is_file():return R.p.get(name,key,None)
    q=np.zeros(modes.count(d));rows=[]
    for ring in range(3):
        rec=circle_input(R,ph,d,ref,p,ring)
        r=R.p.get('r841_full_circular_angular_fit_then_true_radial_frame_projection',
                  key+[ring],lambda:solve_circle(rec,d,amp))
        if not r['available']:return R.p.get(name,key,lambda:dict(available=False,ring=ring,reason=r['reason']))
        lo,hi=rec['interval'];q[lo:hi]=r['q']
        rows.append(np.max(abs(r['whole_final_gram']),axis=0))
    return R.p.get(name,key,lambda:dict(available=True,q=q,actual_circle_gram=np.stack(rows)))

def refreshed_registered_flow(R,ph,d,ref,p,x):
    # R835 now acts on the truly changed field X832+V, not the pre-correction parent. Install it with t=1.
    b,v=R.mat.rings.split(d,p);key=R.key(ph,d,ref,b)+[R.parent.array_id(x)]
    name='r841_changed_physical_shape_registered_geodesic_fit'
    if R.p.filename(name,key).is_file():return R.p.get(name,key,None)
    if not np.any(x):return R.mat.rings.shoot(ph,d,ref,b)
    e=geodesic.radial_nodes(ref);s=R.grid(ref)['sigma'];actual=[];source=[]
    for u in e:
        r=np.full(len(s),u);k=key+[float(u).hex(),R.parent.array_id(s)]
        primary=R.mat.rings.one(ph,d,ref,b,u,s,None,True);inc=R.field(ph,d,ref,x,r,s,True)
        src=R.mat.rings.one(ph,d,ref,b,u,s,None,True,True)
        def connection(z):
            try:return dict(available=True,connection=geodesic.geometry(z))
            except ValueError as exc:
                if str(exc)!='Degenerate measured normal chart.':raise
                return dict(available=False,reason=str(exc),ell=float(u))
        raw=R.p.get('r841_corrected_exact_parent_connection_and_curvature',k,lambda:connection(primary+inc))
        fixed=R.p.get('r835_literal_source_or_parent_connection_and_curvature',
          [R.level,ref,float(u).hex(),R.parent.array_id(s),True],lambda:connection(src))
        for record in (raw,fixed):
            if not record['available']:return R.p.get(name,key,lambda:record)
        actual.append(raw['connection']);source.append(fixed['connection'])
    def flow():
        try:return geodesic.trace(e,s,np.stack(actual),np.stack(source),64 if ref==1 else 96)
        except (ValueError,FloatingPointError) as exc:return dict(available=False,reason=str(exc))
    result=R.p.get('r841_all_shooting_rays_on_actual_changed_shape',key,flow)
    def fitted():
        if not result.get('available'):return dict(available=False,reason=result.get('reason','Actual ray/return failure.'))
        try:return geodesic.fit(result,d)
        except (np.linalg.LinAlgError,FloatingPointError) as exc:return dict(available=False,reason=str(exc))
    return R.p.get(name,key,fitted)
