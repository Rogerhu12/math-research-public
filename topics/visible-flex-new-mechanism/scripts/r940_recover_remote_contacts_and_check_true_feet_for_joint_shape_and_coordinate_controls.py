"""Locate remote material contacts after a physical fit and re-evaluate their true displaced feet."""
from r940_move_three_real_cartesian_fields_and_both_material_coordinates_on_the_calibrated_sphere import *


def raw_units(Y,D):
    L=D.N.L
    T=(1-D.N.v[:,None])*D.N.C
    factors=np.stack(np.broadcast_arrays(1.+0*T,L+0*T,T,L*L+0*T,L*T,T*T))
    return (Y*factors[:,None,:,:]).reshape(6,3,-1)


def normalized(U,V,e,b,d):
    P=U/e;Q=(V-b*P)/d
    return np.stack(((P*P).sum(0)-1.,ROOT2*(P*Q).sum(0),(Q*Q).sum(0)-1.))/MU


def screen_all(setup,old,plan,table,records,axis,chart,field):
    D=Domain(setup,setup.sites,180,2)
    vv,pp=np.meshgrid(D.N.v,D.N.phi,indexing='ij');v=vv.ravel();p=pp.ravel()
    nr,na=vv.shape;n=len(v)
    V=basis(D,old,False)
    middle=original_at(D,plan,70,1.)+V.apply(table[284])
    mid=raw_units(middle,D)*axis.at(71.)[None,:,None]
    e=np.linalg.norm(mid[1],axis=0);b=(mid[1]*mid[2]).sum(0)/e
    d=np.sqrt((mid[2]*mid[2]).sum(0)-b*b)
    forms=np.zeros((3,n,285),dtype=np.float32)
    curvature_peak=(0.,0,0)
    for it,(k,t,Y,Z) in enumerate(position_stream(D,V,plan,table,records,4)):
        clock=k+t
        F=raw_units(Y,D)*axis.at(clock)[None,:,None]
        image=field.map(F,v,p,clock,1.)
        principal=curvature(image)
        if principal.max()>curvature_peak[0]:
            curvature_peak=(float(principal.max()),it,int(principal.argmax()))
        (u,phi),(rv,rp,pv,pa)=chart.jets(v,p,clock,1.)
        dr=u-v;da=phi-p
        X,U,W,A,B,C=F
        # This is a predictor only. Each reported extreme site is re-evaluated
        # below using the original physical evaluator at the actual new feet.
        shifted=np.stack((X+U*dr+W*da+.5*A*dr**2+B*dr*da+.5*C*da**2,
                           U+A*dr+B*da,W+B*dr+C*da,A,B,C))
        new=field.map(shifted,u,phi,clock,1.)
        U0,W0=new[1:3]
        forms[:,:,it]=normalized(U0*rv+W0*pv,U0*rp+W0*pa,e,b,d)
        if it%35==0:print('DENSE_CALIBRATED_POSITIONS',it,'of285',flush=True)
    assert it==284
    side= forms.reshape(3,nr,na,285)[:,:,::-1,:]*np.array([1.,-1.,1.],dtype=np.float32)[:,None,None,None]
    side=side.reshape(3,n,285)
    peak=np.zeros(n);hi=np.zeros(n,int);lo=hi.copy()
    for ang in np.arange(32)*np.pi/32:
        c=np.cos(ang);s=np.sin(ang)
        vals=np.concatenate((c*c*forms[0]+ROOT2*c*s*forms[1]+s*s*forms[2],
                             c*c*side[0]+ROOT2*c*s*side[1]+s*s*side[2]),axis=1)
        mn=vals.argmin(1);mx=vals.argmax(1)
        radius=(vals[np.arange(n),mx]-vals[np.arange(n),mn])/2
        sel=radius>peak
        peak[sel]=radius[sel];hi[sel]=mx[sel];lo[sel]=mn[sel]
    # Select different cells and neighborhoods, including mirror and polar sites.
    order=np.argsort(-peak);chosen=[]
    for index in order:
        ir,ia=divmod(int(index),na)
        if ia>na//2:continue
        if all(abs(ir-i)>2 or abs(ia-j)>2 for i,j in chosen):
            chosen.append((ir,ia))
        if len(chosen)==24:break
    picked=np.array([i*na+j for i,j in chosen])
    clocks=sorted(set(([0.,71.,21.411285846,43.5,38.5]+(np.r_[lo[picked],hi[picked]]%285/4).tolist())))
    actual_v=v[picked];actual_p=p[picked]
    feet_v=np.r_[actual_v,actual_v];feet_p=np.r_[actual_p,np.pi/2-actual_p]
    held=[]
    for t in clocks:
        (u,phi),(a,bb,c,dd)=chart.jets(feet_v,feet_p,t,1.)
        raw=real_pose(setup,old,plan,table,records,np.clip(u,0.,1.-1.e-14),np.clip(phi,0.,np.pi/2),t)
        raw*=axis.at(t)[None,:,None]
        F=field.map(raw,u,phi,t,1.)
        U0,V0=F[1:3];Ur=U0*a+V0*c;Vr=U0*bb+V0*dd
        l=len(picked)
        held.append(normalized(Ur[:,:l],Vr[:,:l],e[picked],b[picked],d[picked]))
        held.append(normalized(Ur[:,l:],-Vr[:,l:],e[picked],b[picked],d[picked]))
    held=np.array(held)
    intervals=[]
    for i in range(len(picked)):
        R=held[:,:,i]
        z=np.stack(((R[:,0]+R[:,2])/2,(R[:,0]-R[:,2])/2,R[:,1]/ROOT2),axis=1)
        guess=(z.max(0)+z.min(0))/2
        _,_,h,l=local_fit(z,0*z,np.zeros(len(z)),guess)
        intervals.append([float(l),float(h)])
    curv,ct,ix=curvature_peak
    ret=dict(cells=[(float(v[i]),float(p[i])) for i in picked],clocks=clocks,
             direction32=peak[picked].tolist(),exact=intervals,
             curvature=[curv,ct/4,float(v[ix]),float(p[ix])])
    print('DENSE_PROPOSAL_AND_EXACT',json.dumps(ret),flush=True)
    return ret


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
    axis=AxisCalibration(setup,old,plan,x,records)
    chart=SmoothChart(np.asarray(setup.sites))
    field=PhysicalField()
    with np.load('full-chart-controls.npz',allow_pickle=False) as z:
        assert np.array_equal(chart.knots,z['knots']) and z['spans']==chart.spans
        assert np.array_equal(field.knots,z['world_knots']) and z['world_az']==field.az
        chart.coefficients=[z['radial'],z['angular']]
        field.co=z['world']
    result=screen_all(setup,old,plan,x,records,axis,chart,field)
    Path('dense-calibrated-contact.json').write_text(json.dumps(result))


if __name__=='__main__':
    main()
