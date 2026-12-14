"""Export the true physical start, symmetric middle and exchanged endpoint with both material coordinates and all second derivatives."""
from r940_open_the_initial_and_terminal_shapes_and_recalibrate_the_three_arc_lengths_inside_the_full_metric_solve import *
from r940_evaluate_all_six_true_position_jets_on_an_arbitrary_material_waist_chart import compose_physical_jets
from r940_recover_all_eleven_quartic_footprints_and_enumerate_dominant_actual_material_pressure_directions import cylinders,blend


def angular_second(p,spans,odd):
    x=2*spans*np.asarray(p)/np.pi
    second=np.zeros((len(x),spans+1))
    for k in range(-2,spans+3):
        j=k%(2*spans);j=min(j,2*spans-j)
        if odd and j in (0,spans):continue
        sign=-1 if odd and (k<0 or k>spans) else 1
        q=abs(x-k)
        second[:,j]+=sign*(np.maximum(2.-q,0.)-4*np.maximum(1.-q,0.))*(2*spans/np.pi)**2
    return second[:,1:-1] if odd else second


def chart_with_two_jets(chart,v,p,t):
    raw=4*t;k=min(int(raw),283);a=raw-k
    dst,jac=chart.jets(v,p,t,1.)
    val,dv=cutoff(v);z=np.clip((v-.74)/.18,0.,1.)
    dd=-60*z*(1-z)*(1-2*z)/.18**2
    out=[]
    for axis in (0,1):
        co=(1-a)*chart.coefficients[axis][k]+a*chart.coefficients[axis][k+1]
        J=chart.transforms[axis]
        R=[chart.spline(v,nu=i)@J for i in range(3)]
        A,B=angle_basis(p,chart.spans,axis==1)
        C=angular_second(p,chart.spans,axis==1)
        rho=val[:,None]*R[0]
        d_rho=dv[:,None]*R[0]+val[:,None]*R[1]
        dd_rho=dd[:,None]*R[0]+2*dv[:,None]*R[1]+val[:,None]*R[2]
        out.append([np.sum((P@co)*Q,axis=1) for P,Q in ((dd_rho,A),(d_rho,B),(rho,C))])
    return dst,np.array(jac).reshape(2,2,-1),np.array(out)


def original_grid(setup,old,plan,table,records,v,p,t):
    k=min(int(t),70);s=t-k;w=np.asarray(blend(s))
    D,rv,ap=paired_domain(setup,v,p)
    F=original_at(D,plan,k,s)+basis(D,old,False).apply(w@table[4*k:4*k+5])
    local=cylinders(D,records)
    for j,alpha in enumerate(w):
        if not alpha:continue
        for u,a,Z in local.get(4*k+j,[]):F[:,:,u,a]+=alpha*Z
    fac=np.stack(np.broadcast_arrays(1.,D.N.L,(1-v)*D.N.C,D.N.L**2,
                                     (1-v)*D.N.C*D.N.L,((1-v)*D.N.C)**2))
    return np.take(np.take(F,rv,axis=2),ap,axis=3)*fac[:,None,:,None]


def swapped(Y):
    signs=np.array([1,1,-1,1,-1,1])
    return Y[:,[1,0,2],:,::-1]*signs[:,None,None,None]


def extract(setup,old,plan,table,records,flat,field,axis,chart,v,p,t,registered):
    out=[]
    scale=axis.actual(t,1.)
    for start in range(0,len(v),6):
        rad=v[start:start+6]
        rr,aa=np.meshgrid(rad,p,indexing='ij')
        r,a=rr.ravel(),aa.ravel()
        if registered and t!=71.:
            (R,A),J,H=chart_with_two_jets(chart,r,a,t)
            R=np.maximum(0.,R);A=np.clip(A,0.,np.pi/2)
            raw=real_pose(setup,old,plan,table,records,R,A,t)
            shape=field.map(flat.map(raw,R,A,t),R,A,t,1.)*scale[None,:,None]
            Y=compose_physical_jets(shape,J,H)
        else:
            raw=original_grid(setup,old,plan,table,records,rad,p,t).reshape(6,3,-1)
            Y=field.map(flat.map(raw,r,a,t),r,a,t,1.)*scale[None,:,None]
        out.append(Y.reshape(6,3,len(rad),len(p)))
        if start%36==0:print('EXPORTED_TRUE_RADIAL_RANGE',t,registered,start,start+len(rad),flush=True)
    return np.concatenate(out,axis=2)


def export_args(setup,old,plan,table,records,flat,field,axis,chart):
    original=np.array(setup.sites)
    # Each regular node is evaluated on the native spatial input. At the
    # coordinate pole the six raw jets are degree <=5 in the last radial span.
    # Signed extrapolation recovers their radial limits without dividing by 1-v.
    h=1-original[-2]
    pole_nodes=1-np.arange(1,7)*h/7
    r=np.unique(np.r_[original[:-1],pole_nodes,.5*flat.eps,flat.eps,flat.half,2*flat.half])
    p=np.linspace(0.,np.pi/2,121)
    coeff=np.array([6.,-15.,20.,-15.,6.,-1.])
    idx=np.searchsorted(r,pole_nodes)
    assert np.array_equal(r[idx],pole_nodes)
    data=dict(v=np.r_[r,1.],theta=p,
              derivatives=np.array(['Y','Y_v','Y_theta','Y_vv','Y_vtheta','Y_thetatheta']),
              native_scales=np.stack((axis.actual(0.,1.),axis.actual(71.,1.))),
              clocks=np.array([0.,71.,142.]),coordinate_axes=np.array(['x','y','z']))
    for mode in (False,True):
        name='registered' if mode else 'physical'
        poses=[]
        for t in (0.,71.):
            if mode and t==71.:
                poses.append(data['physical'][1])
                continue
            Y=extract(setup,old,plan,table,records,flat,field,axis,chart,r,p,t,mode)
            limit=np.einsum('i,dcij->dcj',coeff,Y[:,:,idx,:])
            poses.append(np.concatenate((Y,limit[:,:,None,:]),axis=2))
        data[name]=np.stack((poses[0],poses[1],swapped(poses[0])))
    raw,fit=data['physical'],data['registered']
    print('DIRECT_COORDINATE_CHANGE',np.max(abs(raw[0,0]-fit[0,0])),
          'middle_exchange',np.max(abs(raw[1]-swapped(raw[1]))),
          'waist_cross_chord',raw[0,0,0,0,0]-raw[0,0,1,0,-1],flush=True)
    assert np.max(abs(raw[1]-swapped(raw[1])))<3e-8
    assert np.max(abs(raw[0,0,:,0,[0,-1]]-fit[0,0,:,0,[0,-1]]))<3e-12
    assert np.all(np.isfinite(raw)) and np.all(np.isfinite(fit))
    for name in ('physical','registered'):
        print('SIX_JET_TABLE',name,data[name].shape,
              hashlib.sha256(data[name].astype('<f8').tobytes()).hexdigest(),flush=True)
    np.savez_compressed('three-complete-spheres.npz',**data)

def main():
    cfg,af = [json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
    setup = Files(cfg,af); plan=[]
    for name in sys.argv[3:6]:plan.extend(json.loads(Path(name).read_text()))
    raw=np.load('lifted-pressure.npz',allow_pickle=False)['x']
    assert hashlib.sha256(raw.astype('<f8').tobytes()).hexdigest()=='5104762fbc49e079f61bc4bfadbf184415fd3d77f9badbbc4a0fc6083cfa0566'
    x=np.zeros((143,raw.shape[1])); x[::2]=raw; x[1::2]=.5*(raw[:-1]+raw[1:])
    ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
    ids=sorted(set(ids+[(i+j)//2 for i,j in zip(ids,ids[1:]) if j-i>2]))
    old=dict(knots=[setup.sites[i] for i in ids],angular=40)
    records=None
    if Path('belt-quartic.npz').is_file():
        from r940_recover_all_eleven_quartic_footprints_and_enumerate_dominant_actual_material_pressure_directions import restore
        x=np.load('belt-quartic.npz',allow_pickle=False)['x']
        assert x.shape==(285,5649)
        assert hashlib.sha256(x.astype('<f8').tobytes()).hexdigest()=='214acae57f4ed950b02fa58f86b5bc578573c91ce4bbfd79df39c1a2a85adafe'
        records=restore()
        assert len(records)==11 and sum(map(len,records.values()))==68
    flat=AxialChange(setup,old,plan,x,records)
    field=FreeField()
    axis=OpenCalibration(setup,old,plan,x,records,flat,field)
    saved=np.load('full-chart-controls.npz',allow_pickle=False)
    field.co=saved['world']
    chart=SmoothChart(np.array(setup.sites))
    chart.coefficients=[saved['radial'],saved['angular']]
    assert np.array_equal(chart.knots,saved['knots']) and np.array_equal(field.knots,saved['world_knots'])
    export_args(setup,old,plan,x,records,flat,field,axis,chart)

if __name__=="__main__":
    main()
