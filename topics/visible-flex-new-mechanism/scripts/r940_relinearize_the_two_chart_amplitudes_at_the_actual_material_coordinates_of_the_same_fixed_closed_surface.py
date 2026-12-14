"""Choose two actual chart amplitudes at each clock on the same fixed physical middle."""
from scipy.optimize import linprog
from r940_insert_spatial_knots_into_the_actual_caps_and_their_material_coordinates_without_changing_the_comparison import *

def reference(data,pts):
    setup,old,plan,table,records,flat,field,axis,chart=data
    v,p=np.asarray(pts).T
    Y=real_pose(setup,old,plan,table,records,v,p,71.)
    Y=field.map(flat.map(Y,v,p,71.),v,p,71.,1.)*axis.actual(71.,1.)[None,:,None]
    U,V=Y[1:3];e=np.linalg.norm(U,axis=0);h=(U*V).sum(0)/e
    return e,h,np.sqrt((V*V).sum(0)-h*h)

def chart_bound(chart):
    bounds=[]
    for c,J in zip(chart.coefficients,chart.transforms):
        z=np.einsum('kl,tlm->tkm',J,c,optimize=True)
        grad=3*np.diff(z,axis=1)/(chart.knots[4:-1]-chart.knots[1:-4])[None,:,None]
        bounds.append(float(abs(grad).max()+(1.875/.18+4*chart.spans/np.pi)*abs(z).max()))
    assert 1.7*max(bounds)<.8
    return bounds

def evaluate(data,pts,ref,t,scale):
    setup,old,plan,table,records,flat,field,axis,chart=data
    v,p=np.asarray(pts).T;(r,a),(rv,ra,av,aa)=chart.jets(v,p,t,1.)
    dr,da=r-v,a-p;rv=rv-1;aa=aa-1
    R=v+scale[0]*dr;A=p+scale[1]*da
    assert min(R.min(),A.min())> -1.e-12 and A.max()<=np.pi/2+1.e-12
    R=np.maximum(0.,R);A=np.clip(A,0.,np.pi/2)
    Y=real_pose(setup,old,plan,table,records,R,A,t)
    Y=field.map(flat.map(Y,R,A,t),R,A,t,1.)*axis.actual(t,1.)[None,:,None]
    F,G,H,I,J=Y[1:]
    x,y,z,w=1+scale[0]*rv,scale[0]*ra,scale[1]*av,1+scale[1]*aa
    U=x*F+z*G;V=y*F+w*G
    e,h,d=ref
    def normal(U,V):
        u=U/e;return u,(V-h*u)/d
    u,eta=normal(U,V)
    dot=lambda a,b:np.sum(a*b,axis=0)
    base=np.array([dot(u,u)-1,np.sqrt(2.)*dot(u,eta),dot(eta,eta)-1])*1.e6
    cols=[]
    for D1,D2,du,dv,which in ((dr*H,dr*I,rv,ra,F),(da*I,da*J,av,aa,G)):
        a,b=normal(x*D1+z*D2+du*which,y*D1+w*D2+dv*which)
        cols.append(1.e6*np.array([2*dot(a,u),np.sqrt(2.)*(dot(a,eta)+dot(b,u)),2*dot(b,eta)]))
    return base,np.stack(cols,axis=-1),float((x*w-y*z).min())

def prices(data):
    a,b,c=data
    gap=np.hypot(.5*(a-c),b/np.sqrt(2.))
    return np.stack((.5*(a+c)+gap,-.5*(a+c)+gap))

def linear(rows,cols,w):
    A=[];b=[];s=np.zeros(2);best=prices(rows).max();answer=s.copy()
    for _ in range(24):
        val=rows+np.einsum('cij,j->ci',cols,s)
        arg=.5*np.arctan2(np.sqrt(2.)*val[1],val[0]-val[2])
        pm=prices(val)
        for side in (0,1):
            ids=np.argsort(pm[side])[-10:]
            angle=arg[ids]+side*np.pi/2;xx=np.cos(angle);yy=np.sin(angle)
            coeff=(1-2*side)*np.stack((xx*xx,np.sqrt(2.)*xx*yy,yy*yy))
            obj=np.einsum('ci,ci->i',coeff,rows[:,ids])
            der=np.einsum('ci,cij->ij',coeff,cols[:,ids,:])
            A.extend(np.c_[der,-np.ones(len(ids))]);b.extend(-obj)
        opt=linprog([0.,0.,1.],A_ub=A,b_ub=b,
                    bounds=[(.5-w[0],1.7-w[0]),(.5-w[1],1.7-w[1]),(0.,None)],method='highs')
        if not opt.success:break
        s=opt.x[:2]
        actual=prices(rows+np.einsum('cij,j->ci',cols,s)).max()
        if actual<best:best,answer=actual,s.copy()
        if actual-opt.fun<.0002:break
    return answer

def both(pts):
    p=np.asarray(pts);return np.concatenate((p,np.c_[p[:,0],np.pi/2-p[:,1]]))

def conduct(data):
    setup,old,plan,table,records,flat,field,axis,chart=data
    limits=chart_bound(chart)
    vlist=[0.,.000007,.000024,.00014,.0011,.0042,.009,.017,.033,.071,.119,.206,.322,.464,.684,.871,.958]
    plist=[.0035,.012,.027,.044,.069,.093,.151,.262,.415,.536,.674,.780]
    pts=[(v,p) for v in vlist for p in plist]
    pts.extend([(0.12645,.19962203319685),(.00003,.0610865238),(.0123,.037),(.103,.124),(.45,.44)])
    train=both(pts)
    hold=both([(v,p) for v in (.0000035,.00005,.00045,.00265,.0068,.0126,.0237,.0509,.09,.109,.13,.172,.261,.377,.53,.738,.916,.976)
                     for p in (.002,.0075,.019,.035,.055,.082,.121,.194,.31,.47,.625,.735)])
    rt=reference(data,train);rh=reference(data,hold)
    clocks=np.array([0.,1.,5.,12.,13.5,20.,21.411285846,26.5,35.,39.,43.,43.5,44.,
                     45.,46.75,47.75,49.,52.,55.,57.75,59.,68.,71.])
    pars=[];report=[]
    for t in clocks:
        w=np.ones(2);rows,cols,j=evaluate(data,train,rt,t,w)
        start=best=float(prices(rows).max())
        for _ in range(2):
            if t==71.:break
            change=linear(rows,cols,w)
            if abs(change).max()<.0001:break
            for fraction in (1.,.33):
                nxt=w+fraction*change
                a,b,j1=evaluate(data,train,rt,t,nxt)
                cost=float(prices(a).max())
                if cost<best-.0001:
                    rows,cols,w,best,j=a,b,nxt,cost,j1;break
            else:break
        hp0=float(prices(evaluate(data,hold,rh,t,np.ones(2))[0]).max())
        hp=float(prices(evaluate(data,hold,rh,t,w)[0]).max()) if abs(w-1).max() else hp0
        report.append(dict(t=float(t),old_training=start,new_training=best,old_held=hp0,new_held=hp,scale=w.tolist(),jac=j))
        pars.append(w);print('ACTUAL_NONLINEAR_CHART',json.dumps(report[-1]),flush=True)
    pars=np.asarray(pars)
    other=[]
    for t in (.5,8.5,17.,23.75,30.,37.,41.5,44.55,48.25,53.75,61.5,69.5):
        w=np.array([np.interp(t,clocks,pars[:,k]) for k in range(2)])
        a=evaluate(data,hold,rh,t,np.ones(2))[0];b=evaluate(data,hold,rh,t,w)[0]
        other.append((t,float(prices(a).max()),float(prices(b).max())))
        print('UNFITTED_REAL_TIME',other[-1],flush=True)
    np.savez_compressed('fixed-shape-chart-amplitudes.npz',clock=clocks,scale=pars)
    Path('fixed-shape-chart-amplitudes.json').write_text(json.dumps(dict(global_row_bounds=limits,fit=report,interior=other),indent=2))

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
    saved=np.load("nested-real-caps.npz",allow_pickle=False)
    field=FreeField()
    field.knots=saved["world_knots"];field.az=int(saved["world_az"])
    field.n=(len(field.knots)-6)*(field.az+1)
    field.spl=BSpline(field.knots,np.eye(len(field.knots)-4),3)
    field.co=saved["world"]
    axis=OpenCalibration(setup,old,plan,x,records,flat,field)
    chart=SmoothChart(np.asarray(setup.sites),spans=int(saved['spans']))
    assert np.array_equal(chart.knots,saved['knots'])
    chart.coefficients=[saved['radial'],saved['angular']]
    conduct((setup,old,plan,x,records,flat,field,axis,chart))

if __name__=='__main__':
    main()
