"""Freeze the already induced symmetric metric and re-solve every physical quarter with its own material derivative."""
from scipy import linalg
from scipy.optimize import linprog, minimize_scalar
from r940_move_the_symmetric_physical_comparison_and_both_endpoint_surfaces_in_one_calibrated_schur_step import *


def material_matrix(chart,v,p,Y,e,h,d):
    nr,na=len(v),len(p)
    U,V,UU,UV,VV=Y[1:]
    dot=lambda a,b:np.einsum('ci,ci->i',a,b)
    cols=[]
    for axis in (0,1):
        z,dz,da=chart.operators(v,p,axis)
        X=U if axis==0 else V
        Xu=UU if axis==0 else UV
        Xa=UV if axis==0 else VV
        def row(c,Z):return Z.multiply(c[:,None]).tocsr()
        E=2*(row(dot(U,Xu),z)+row(dot(U,X),dz))
        F=row(dot(Xu,V)+dot(U,Xa),z)+row(dot(V,X),dz)+row(dot(U,X),da)
        G=2*(row(dot(V,Xa),z)+row(dot(V,X),da))
        a=row(1/e**2,E);b=row(1/(e*d),F)-row(h/d,a)
        c=row(1/d**2,G)-row(h*h/d**2,a)-row(2*h/d,b)
        cols.append(sparse.vstack((a,ROOT2*b,c),format='csr'))
    return sparse.hstack(cols,format='csr')


def position_matrix(F,P,Q,P0,Q0,Z,Zr,Za):
    def row(v,J):return J.multiply(v[:,None]).tocsr()
    out=[]
    for f,p,q,u,v in zip(F,P,Q,P0,Q0):
        a=row(2*p*u,Z)+row(2*p*f,Zr)
        b=row(p*v+q*u,Z)+row(q*f,Zr)+row(p*f,Za)
        c=row(2*q*v,Z)+row(2*q*f,Za)
        out.append(sparse.vstack((a,ROOT2*b,c),format='csr'))
    return sparse.hstack(out,format='csr')


class RankThreeLeastSquares:
    def __init__(self,B,E,S,w,na):
        self.B,self.E,self.S,self.w=B,E,S,w
        WB=B.multiply(w[:,None]).tocsr()
        H=(B.T@WB).tocsc()
        self.reg=np.r_[np.full(na,.000025),np.full(B.shape[1]-na,.001)]*np.maximum(1.,H.diagonal())
        self.lu=splu(H+sparse.diags(self.reg,format='csc'))
        C=WB.T@E
        G=E.T@(E*w[:,None])
        self.V=np.c_[C,S.T]
        self.Z=self.lu.solve(self.V)
        inv=np.block([[-G,np.eye(3)],[np.eye(3),np.zeros((3,3))]])
        low=inv+self.V.T@self.Z
        self.small=linalg.lu_factor(low)
    def solve(self,rhs,warm):
        r=self.w*rhs
        g=self.B.T@r+self.S.T@(self.E.T@r)+self.reg*warm
        z=self.lu.solve(g)
        return z-self.Z@linalg.lu_solve(self.small,self.V.T@z)


def refine_clock(k):
    D,chart,field,axis,flat,trace,r,p,fac,e,h,d,Z,Zr,Za=state
    t=k/4.
    old_co=field.co[k].reshape(3,-1)
    prior=np.concatenate([a[k].ravel()/MU for a in chart.coefficients])
    if k==284:return k,prior,old_co.ravel()/MU,0.
    scale,S=axis.length(t,old_co,True)
    native=(trace[k]*fac[:,None]).reshape(6,3,-1)
    Fraw=flat.map(native,r,p,t)*scale[None,:,None]
    F=field.map(Fraw,r,p,t,1.)
    P=F[1]/e;Q=(F[2]-P*h)/d
    P0=Fraw[1]/e;Q0=(Fraw[2]-P0*h)/d
    A=material_matrix(chart,D.N.v,D.N.phi,F,e,h,d)
    K=position_matrix(Fraw[0],P,Q,P0,Q0,Z,Zr,Za)
    E=np.vstack((2*P.T**2,2*ROOT2*(P*Q).T,2*Q.T**2))
    S=np.c_[np.zeros((3,A.shape[1])),S]
    B=sparse.hstack((A,K),format='csr')
    raw=np.r_[(P*P).sum(0)-1.,ROOT2*(P*Q).sum(0),(Q*Q).sum(0)-1]/MU
    warm=np.r_[prior,np.zeros(K.shape[1])]
    def forward(z):return raw+B@z+E@(S@z)
    base_form=forward(warm)
    na=A.shape[1];nvar=B.shape[1];ns=base_form.size//3
    candidate=np.zeros(nvar)
    def peaks(res):
        a,b,c=res.reshape(3,-1)
        gap=np.hypot(.5*(a-c),b/ROOT2)
        return np.stack((.5*(a+c)+gap,-.5*(a+c)+gap))
    def price(res):
        return float(peaks(res).max())
    initial=price(base_form)
    best=(initial,candidate.copy()); active_rows=[];active_rhs=[]
    # Solve over all real Cartesian components and both material components.
    # Exact length-response rows enter as three sparse equality multipliers.
    eq=sparse.hstack((-sparse.csr_matrix(S),sparse.eye(3),
                      sparse.csr_matrix((3,1+nvar))),format='csr')
    ident=sparse.eye(nvar,format='csr')
    zero=sparse.csr_matrix((nvar,4))
    tabs=sparse.vstack((sparse.hstack((ident,zero,-ident)),sparse.hstack((-ident,zero,-ident))),format='csr')
    bounds=([(-16.,16.)]*na+[(-12.,12.) if k==0 else (-40.,40.)]*(nvar-na)+
            [(None,None)]*3+[(0.,None)]+[(0.,None)]*nvar)
    objective=np.r_[np.zeros(nvar+3),1.,np.full(na,.0006),np.full(nvar-na,.0015)]
    seen=set()
    for cycle in range(12):
        result=base_form+B@candidate+E@(S@candidate)
        rates=peaks(result);a,b,c=result.reshape(3,-1)
        # Keep one unit vector for each sign, including both eigendirections
        # at points that are active on both sides of the fixed comparison.
        theta=.5*np.arctan2(ROOT2*b,a-c)
        added=0
        for side in (0,1):
            sel=np.argsort(rates[side])[-320:][::-1]
            sel=sel[rates[side,sel]>=min(initial-9.,rates[side,sel[0]]-3.)]
            dirs=theta[sel]+side*np.pi/2
            keys=[(side,int(i),int(np.rint(1e4*ang))) for i,ang in zip(sel,dirs)]
            keep=np.array([j for j,q in enumerate(keys) if q not in seen],dtype=int)
            if not keep.size:continue
            seen.update(keys[j] for j in keep)
            sel=sel[keep];dirs=dirs[keep]
            x,y=np.cos(dirs),np.sin(dirs)
            w=(1-2*side)*np.stack((x*x,ROOT2*x*y,y*y))
            AR=sum(B[sel+d*ns].multiply(w[d,:,None]) for d in range(3)).tocsr()
            ER=sum(E[sel+d*ns]*w[d,:,None] for d in range(3))
            target=sum(base_form[sel+d*ns]*w[d] for d in range(3))
            active_rows.append(sparse.hstack((AR,sparse.csr_matrix(ER),
                                sparse.csr_matrix(-np.ones((len(sel),1))),
                                sparse.csr_matrix((len(sel),nvar))),format='csr'))
            active_rhs.append(-target)
            added+=len(sel)
        if not added:break
        H=sparse.vstack([tabs,*active_rows],format='csc');rhs=np.r_[np.zeros(2*nvar),np.concatenate(active_rhs)]
        opt=linprog(objective,A_ub=H,b_ub=rhs,A_eq=eq,b_eq=np.zeros(3),bounds=bounds,
                        method='highs',options={'time_limit':24.,'presolve':True})
        if opt.x is None:break
        target=opt.x[:nvar]
        # A scalar search on every spatial constraint always retains the
        # preceding feasible state if the finite ray list grows too slowly.
        update=target-best[1];root=base_form+B@best[1]+E@(S@best[1])
        direction=B@update+E@(S@update)
        q=minimize_scalar(lambda v:price(root+v*direction),bounds=(0.,1.),method='bounded',
                          options={'xatol':1.e-6})
        rate=1. if price(root+direction)<q.fun else q.x
        newcost=price(root+rate*direction)
        if newcost<best[0]:best=(newcost,best[1]+rate*update)
        candidate=target
        if opt.success and best[0]-opt.x[nvar+3]<.05:break
    z=warm+best[1]
    print('TRUE_TENSOR_EXCHANGE',k,initial,best[0],len(seen),flush=True)
    return k,z[:na],old_co.ravel()/MU+z[na:],best[0]


def refine(D,trace,chart,field,axis,flat):
    vv,pp=np.meshgrid(D.N.v,D.N.phi,indexing='ij');r,p=vv.ravel(),pp.ravel()
    C=(1-D.N.v[:,None])*D.N.C;L=D.N.L
    fac=np.stack(np.broadcast_arrays(1+0*C,L+0*C,C,L**2+0*C,L*C,C**2))
    native=(trace[284]*fac[:,None]).reshape(6,3,-1)
    mid=field.map(flat.map(native,r,p,71.),r,p,71.,1.)*axis.actual(71.,1.)[None,:,None]
    e=np.linalg.norm(mid[1],axis=0);h=np.sum(mid[1]*mid[2],axis=0)/e
    d=np.sqrt(np.sum(mid[2]*mid[2],axis=0)-h*h)
    Z,Zr,Za=field.operators(D);Zr=Zr.multiply((1/e)[:,None]).tocsr()
    Za=(Za-Zr.multiply(h[:,None])).multiply((1/d)[:,None]).tocsr()
    global state
    state=(D,chart,field,axis,flat,trace,r,p,fac,e,h,d,Z,Zr,Za)
    # All quarter-clocks use the exact same real H. Batches keep memory
    # bounded independently of the number of temporal controls.
    W=[];C=[];maximum=0.
    import multiprocessing as mp
    clocks=sorted({0,1,4,20,36,48,54,60,74,76,80,85,86,100,105,106,107,108,120,131,
                   140,154,156,159,172,174,176,180,187,191,196,208,220,231,236,250,272,283,284})
    with mp.get_context('fork').Pool(2) as pool:
        for k,w,c,res in pool.imap(refine_clock,clocks):
            W.append(w);C.append(c)
            maximum=max(maximum,res)
    priorW=np.concatenate([a.reshape(285,-1) for a in chart.coefficients],axis=1)/MU
    priorC=field.co.reshape(285,-1)/MU
    def interpolated(prior,matched):
        shifts=np.asarray(matched)-prior[clocks]
        t=np.arange(285);j=np.clip(np.searchsorted(clocks,t,side='right')-1,0,len(clocks)-2)
        grid=np.asarray(clocks)
        a=(t-grid[j])/(grid[j+1]-grid[j])
        return prior+(1-a[:,None])*shifts[j]+a[:,None]*shifts[j+1]
    W=interpolated(priorW,W);C=interpolated(priorC,C)
    old=field.co[-1].copy()
    chart.set(np.array(W).T);field.set(np.array(C).T)
    assert np.max(abs(field.co[-1]-old))<1.e-18
    axis.actual.cache_clear()
    print('ALL_QUARTER_MAX',maximum,flush=True)
    return maximum,clocks

def shape_screen(field,axis,flat,setup,old,plan,table,records,chart,points):
    vv,pp=np.array(points).T
    left=np.r_[vv,vv];angle=np.r_[pp,np.pi/2-pp]
    clocks=sorted(set([0.,1.,5.,12.,13.5,20.,21.+.411285846,26.5,35.,39.,43.,43.5,44.,
                       45.,46.75,47.75,49.,52.,55.,57.75,59.,68.,71.]))
    initial_middle=flat.map(real_pose(setup,old,plan,table,records,vv,pp,71.),vv,pp,71.)
    results=[]
    for step in (1.,):
        reference=field.map(initial_middle,vv,pp,71.,step)*axis.actual(71.,step)[None,:,None]
        U,V=reference[1:3]
        e=np.linalg.norm(U,axis=0);b=(U*V).sum(0)/e;d=np.sqrt((V*V).sum(0)-b*b)
        values=[];minjac=1.;pair=[];maxcurvature=0.
        for t in clocks:
            (v,p),(a,h,c,j)=chart.jets(left,angle,t,step)
            # Floating-point sine roundoff at the meridian endpoints.
            assert v.min()>-1.e-13 and p.min()>-1.e-13 and p.max()<np.pi/2+1.e-13
            v=np.maximum(0.,v);p=np.clip(p,0.,np.pi/2)
            minjac=min(minjac,(a*j-h*c).min())
            jets=flat.map(real_pose(setup,old,plan,table,records,v,p,t),v,p,t)
            jets=field.map(jets,v,p,t,step)*axis.actual(t,step)[None,:,None]
            maxcurvature=max(maxcurvature,float(curvature(jets).max()))
            uu,vv0=jets[1],jets[2]
            rawU=uu*a+vv0*c;rawV=uu*h+vv0*j
            for side in (0,1):
                cut=slice(side*len(e),(side+1)*len(e))
                u=rawU[:,cut]/e;z=((1-2*side)*rawV[:,cut]-u*b)/d
                rows=coordinates((u*u).sum(0)-1.,(u*z).sum(0),(z*z).sum(0)-1.)/MU
                values.append(rows)
                if (side==0 and abs(t-21.411285846)<1.e-8) or (side==1 and t==0):
                    pair.append((rawU[:,cut][:,0],(1-2*side)*rawV[:,cut][:,0]))
        forms=np.array(values);prices=[]
        fixed=np.abs(forms[:,:,0])+np.linalg.norm(forms[:,:,1:],axis=-1)
        li,lj=np.unravel_index(np.argmax(fixed),fixed.shape)
        print('FIXED_REAL_MIDDLE_RET',step,'ppm',float(fixed[li,lj]),'clock',clocks[li//2],
              'side',li%2,'site',int(lj),'v',float(points[lj][0]),'angle',float(points[lj][1]),flush=True)
        for l in range(len(e)):
            z=forms[:,l];target=(z.max(0)+z.min(0))/2
            _,_,hi,lo=local_fit(z,0.*z,np.zeros(len(z)),target)
            prices.append((lo,hi))
        g0=np.asarray(pair[0])@np.asarray(pair[0]).T;g1=np.asarray(pair[1])@np.asarray(pair[1]).T
        eig=eigvalsh(g1,g0);pairprice=1.e6*np.max(np.abs(eig-1)/(eig+1))
        row=dict(fixed_real_middle=float(fixed.max()),fraction=step,max_principal=maxcurvature,sites=len(e),poses=len(forms),jacobian=float(minjac),sharp_pair=pairprice,
                 sampled_price=np.max(prices,axis=0).tolist(),worst=int(np.argmax(np.array(prices)[:,1])))
        print('EXACT_FOOT_REPLAY',json.dumps(row),flush=True)
        results.append(row)
    return results





def refine_angle(coeff,odd):
    """Exact dyadic cardinal cubic refinement with the component mirror parity."""
    if odd:
        coeff=np.pad(coeff,[(0,0)]*(coeff.ndim-1)+[(1,1)])
    spans=coeff.shape[-1]-1
    indices=np.arange(-1,spans+2)
    mapped=np.minimum(indices%(2*spans),2*spans-indices%(2*spans))
    reflected=coeff[...,mapped].copy()
    if odd:
        reflected[...,[0,-1]]*=-1
    out=np.empty(coeff.shape[:-1]+(2*spans+1,))
    out[...,::2]=(reflected[...,:-2]+6*reflected[...,1:-1]+reflected[...,2:])/8
    out[...,1::2]=(coeff[...,:-1]+coeff[...,1:])/2
    return out[...,1:-1] if odd else out


def nested_world(co,field):
    oldfield=FreeField()
    full=np.concatenate((np.repeat(co[:,:,:1,:],3,axis=2),co[:,:,1:,:]),axis=2)
    radial=BSpline(oldfield.knots,np.eye(len(oldfield.knots)-4),3)
    for v in (.008,.018,.0725,.1375,.1975,.2475,.30,.38,.51,.68,.86):
        radial=radial.insert_knot(v)
    field.knots=radial.t
    field.spl=BSpline(field.knots,np.eye(len(field.knots)-4),3)
    field.az=2*oldfield.az
    field.n=(len(field.knots)-6)*(field.az+1)
    full=np.einsum('ij,tcja->tcia',radial.c,full,optimize=True)
    assert np.max(abs(full[:,:,0]-full[:,:,1]))<5.e-18
    assert np.max(abs(full[:,:,1]-full[:,:,2]))<5.e-18
    return refine_angle(full[:,:,2:,:],False)


def verify_nesting(field,chart,saved,sites):
    coarse=FreeField();coarse.co=saved['world']
    charts=SmoothChart(np.array(sites))
    charts.coefficients=[saved['radial'],saved['angular']]
    rng=np.random.default_rng(3265)
    v=np.r_[0.,.00001,.008,.018,.0180001,.905,rng.uniform(0,.999,67)]
    p=np.r_[0.,.034,.061,np.pi/2,0.,.512,rng.uniform(0,np.pi/2,67)]
    test=rng.normal(size=(6,3,len(v)))
    errors=np.zeros(6);chart_errors=np.zeros(2)
    for clock in (0.,21.411285846,26.5,43.125,71.):
        errors=np.maximum(errors,np.max(abs(coarse.map(test,v,p,clock,1)-
                                             field.map(test,v,p,clock,1)),axis=(1,2)))
        old=charts.jets(v,p,clock,1.);new=chart.jets(v,p,clock,1.)
        chart_errors=np.maximum(chart_errors,[np.max(abs(np.array(a)-np.array(b))) for a,b in zip(old,new)])
    assert errors.max()<2.e-11 and chart_errors.max()<3.e-14
    print('NESTING_IN_TRUE_POSITION_AND_CHART',errors.tolist(),chart_errors.tolist(),flush=True)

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
    saved=np.load("real-cap-exchange.npz",allow_pickle=False)
    field=FreeField()
    field.co=nested_world(saved["world"],field)
    axis=OpenCalibration(setup,old,plan,x,records,flat,field)
    new_grid=inspect.getsource(training_domain).replace('v=set(s[:-1])', 'v=set(s[:-1]); v.update([.000005,.00001,.00003,.0007,.002,.005,.014,.028])').replace('v.add(s[50]', 'left.update([.008,.017,.019,.034,.052,.0610865238,.083,.131]); v.add(s[50]')
    grid_space=dict(training_domain.__globals__)
    exec(new_grid,grid_space)
    D,cells=grid_space['training_domain'](setup)
    trace=stored(D,old,plan,x,records,4,6,'two-coordinate-training.npy')
    chart=SmoothChart(np.array(setup.sites),spans=2*int(saved['spans']))
    chart.coefficients=[refine_angle(saved['radial'],False),refine_angle(saved['angular'],True)]
    verify_nesting(field,chart,saved,setup.sites)
    assert np.array_equal(saved['knots'],chart.knots)
    best,clocks=refine(D,trace,chart,field,axis,flat)
    np.savez_compressed('nested-real-caps.npz',radial=chart.coefficients[0],angular=chart.coefficients[1],
                        knots=chart.knots,spans=chart.spans,world=field.co,world_knots=field.knots,world_az=field.az)
    del trace
    Path('two-coordinate-training.npy').unlink()
    sites=np.asarray(setup.sites)
    points=[(sites[50]+.103048978*(sites[51]-sites[50]),(6+.5*(1-.306890212))*np.pi/480)]
    for j,k in cells:
        points.append((.5*(sites[k]+sites[k+1]),(j+.5)*np.pi/480))
    for j,k in ((35,72),(45,46),(96,51),(5,51),(93,59),(111,75),(2,49),(7,50),(96,56)):
        points.append((.37*sites[k]+.63*sites[k+1],(j+.62)*np.pi/480))
    for v0 in (0.,flat.eps/2.,flat.eps,3*flat.eps,.005,flat.half,2*flat.half):
        for p0 in (0.,.5*flat.width,flat.width,.0610865238):points.append((v0,p0))
    feet=np.array([0.,np.pi/2]);ve=np.zeros(2)
    for clock in (0.,21.411285846,38.5,71.):
        Y=flat.map(real_pose(setup,old,plan,x,records,ve,feet,clock),ve,feet,clock)
        scale=axis.actual(clock,1.)
        Y=field.map(Y,ve,feet,clock,1.)*scale[None,:,None]
        U,V,A,B,C=Y[1:];normal=np.cross(U.T,V.T).T
        det=(normal*normal).sum(0)
        K=((normal*A).sum(0)*(normal*C).sum(0)-(normal*B).sum(0)**2)/det**2
        print('ACTUAL_TWO_AXIS_CURVATURES',clock,K.tolist(),'scale_ppm',((scale-1)*1e6).tolist(),flush=True)
    results=shape_screen(field,axis,flat,setup,old,plan,x,records,chart,points)
    hold=[(v,phi) for v in (0.,.000007,.000024,.00014,.0011,.0042,.009,.017,.033,.071,.119,.206,.322,.464,.684,.871,.958) for phi in (.0035,.012,.027,.044,.069,.093,.151,.262,.415,.536,.674,.780)]
    hold.extend(points[:1]);hold=[points[0]]+hold[:-1]
    results+=shape_screen(field,axis,flat,setup,old,plan,x,records,chart,hold)
    Path('nested-real-caps.json').write_text(json.dumps(dict(linear=best,clocks=clocks,actual=results),default=float))


if __name__=='__main__':
    main()
