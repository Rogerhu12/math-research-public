"""Recover whole registered cap positions before any reference-world updates."""
from r940_export_the_three_full_open_endpoint_spheres_with_their_registered_cartesian_two_jets import *
from pathlib import Path

def export_time_slices(setup,old,plan,table,records,flat,field,axis,chart):
    knots=np.asarray(setup.sites)
    radius=np.unique(np.r_[0.,flat.eps/2,flat.eps,3*flat.eps,.0011,.005,
                           flat.half,2*flat.half,knots[:100:3],knots[100],.989,.996])
    angle=np.linspace(0.,np.pi/2,61)
    clocks=np.array([0.,5.,10.,17.,21.411285846,26.5,31.,35.5,39.,43.5,49.,54.,60.,65.,69.,71.])
    poses=[]
    for t in clocks:
        Y=extract(setup,old,plan,table,records,flat,field,axis,chart,radius,angle,t,True)
        assert np.all(np.isfinite(Y))
        print('REGISTERED_REFERENCE_KNOT',t,'axis difference',
              Y[0,0,0,0]-Y[0,1,0,-1],'max radius',np.linalg.norm(Y[0],axis=0).max(),flush=True)
        poses.append(Y)
    assert np.max(abs(poses[-1]-swapped(poses[-1])))<3.e-8
    assert poses[0][0,0,0,0]-poses[0][0,1,0,-1]>.896
    data=np.stack(poses)
    np.savez_compressed('actual-calibrated-time-slices.npz',radius=radius,angle=angle,
                        time=clocks,registered=data)
    print('FIXED_MIDDLE_SAMPLE_DIGEST',hashlib.sha256(data[-1].astype('<f8').tobytes()).hexdigest(),flush=True)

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
    saved=np.load('real-cap-exchange.npz',allow_pickle=False)
    field.co=saved['world']
    chart=SmoothChart(np.array(setup.sites))
    chart.coefficients=[saved['radial'],saved['angular']]
    assert np.array_equal(chart.knots,saved['knots']) and np.array_equal(field.knots,saved['world_knots'])
    export_time_slices(setup,old,plan,x,records,flat,field,axis,chart)

if __name__=="__main__":
    main()
