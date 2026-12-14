"""Recover whole registered cap positions before any reference-world updates."""
from r940_export_the_three_full_open_endpoint_spheres_with_their_registered_cartesian_two_jets import *
from pathlib import Path

def export_time_slices(setup,old,plan,table,records,flat,field,axis,chart):
    knots=np.asarray(setup.sites)
    radius=np.unique(np.r_[0.,.25*flat.eps,.75*flat.eps,1.5*flat.eps,5*flat.eps,.00048,.00265,
                     .8*flat.half,1.6*flat.half,.5*(knots[1:99:3]+knots[2:100:3]),.986,.994,.999])
    angle=np.r_[0.,(np.arange(64,dtype=float)+.5)*(np.pi/128.),np.pi/2]
    clocks=np.unique(np.r_[np.arange(143,dtype=float)/2,13.25,13.75,21.411285846,26.25,
                           43.25,43.75,46.75,47.75,54.25,57.75])
    lane=int(sys.argv[-1]);assert lane in (0,1)
    clocks=clocks[lane::2]
    M=extract(setup,old,plan,table,records,flat,field,axis,chart,radius,angle,71.,True)
    assert np.max(abs(M-swapped(M)))<3.e-8
    e=np.linalg.norm(M[1],axis=0);c=(M[1]*M[2]).sum(axis=0)/e
    d=np.sqrt((M[2]**2).sum(axis=0)-c*c)
    poses=[];summary=[]
    for t in clocks:
        Y=M if t==71. else extract(setup,old,plan,table,records,flat,field,axis,chart,radius,angle,t,True)
        assert np.all(np.isfinite(Y))
        U=Y[1]/e;V=(Y[2]-c*U)/d
        g11=(U*U).sum(axis=0)-1;g12=(U*V).sum(axis=0);g22=(V*V).sum(axis=0)-1
        err=(abs(.5*(g11+g22))+np.hypot(.5*(g11-g22),g12))*1.e6
        idx=np.unravel_index(np.argmax(err),err.shape)
        N=np.cross(Y[2].transpose(1,2,0),Y[1].transpose(1,2,0)).transpose(2,0,1)
        N/=np.linalg.norm(N,axis=0)
        flow=(N*np.array([1.,1.,.0491648])[:,None,None]*(Y[0]-.298648*N)).sum(axis=0)
        item=dict(t=float(t),peak=float(err[idx]),v=float(radius[idx[0]]),
                  angle=float(angle[idx[1]]),flow=float(flow.min()),
                  marked=float(Y[0,0,0,0]-Y[0,1,0,-1]))
        summary.append(item)
        print('ACTUAL_LINK_RETEST',json.dumps(item),flush=True)
        poses.append(Y)
    np.savez_compressed('real-link-slices-'+str(lane)+'.npz',radius=radius,angle=angle,
                        fixed_middle=M,time=clocks,registered=np.stack(poses))
    Path('real-link-slices-'+str(lane)+'.json').write_text(json.dumps(summary,indent=2))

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
