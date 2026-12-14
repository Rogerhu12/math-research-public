"""Solve jointly for the actual symmetric comparison and all moving physical caps with their three lengths recalibrated."""
from r940_open_the_initial_and_terminal_shapes_and_recalibrate_the_three_arc_lengths_inside_the_full_metric_solve import *


def exchange_columns(field):
    shape=(3,len(field.knots)-6,field.az+1)
    ids=np.arange(np.prod(shape)).reshape(shape)
    rows=[];cols=[];index=0
    for r in range(shape[1]):
        for a in range(shape[2]):
            rows.extend((ids[0,r,a],ids[1,r,field.az-a]))
            cols.extend((index,index))
            index+=1
        for a in range(field.az//2+1):
            rows.append(ids[2,r,a]);cols.append(index)
            if a!=field.az-a:
                rows.append(ids[2,r,field.az-a]);cols.append(index)
            index+=1
    return sparse.csr_matrix((np.ones(len(rows)),(rows,cols)),shape=(field.n*3,index))


def gram_product(B,E,S,C,F,T,W):
    # (B + ES)^T W (C + FT). The expensive spatial products are sparse.
    WC=C.multiply(W[:,None]).tocsr()
    WF=F*W[:,None]
    return ((B.T@WC).toarray()+(B.T@WF)@T+
            S.T@(WC.T@E).T+S.T@(E.T@WF)@T)


def move(B,E,S,z):
    return B@z+E@(S@z)


def pull(B,E,S,rhs):
    return B.T@rhs+S.T@(E.T@rhs)


class SharedPhysicalMiddle:
    def __init__(self, Bs, Es, Ss, L, w):
        self.Bs=Bs;self.Es=Es;self.Ss=Ss
        self.L=L
        self.D=(Bs[-1]@L).tocsr();self.F=Es[-1];self.T=np.asarray(L.T@Ss[-1].T).T
        self.w=w;self.factors=[];self.coupling=[]
        leading=gram_product(self.D,self.F,self.T,self.D,self.F,self.T,w)
        schur=len(Bs[:-1])*leading
        self.inverse_coupling=[]
        for i,(B,E,S) in enumerate(zip(Bs[:-1],Es[:-1],Ss[:-1])):
            A=gram_product(B,E,S,B,E,S,w)
            A.flat[::len(A)+1]+=(.004 if i==0 else .001)*np.maximum(5.,A.diagonal())
            factor=cho_factor((A+A.T)/2,lower=True)
            C=gram_product(B,E,S,self.D,self.F,self.T,w)
            solved=cho_solve(factor,C)
            schur-=C.T@solved
            self.factors.append(factor)
            self.coupling.append(C)
            self.inverse_coupling.append(solved)
        # Penalize the actual first derivative of the shared physical pose.
        # The material comparison is induced by this single symmetric surface.
        schur.flat[::len(schur)+1]+=.0008*len(self.factors)*np.maximum(5.,leading.diagonal())
        self.shared=cho_factor((schur+schur.T)/2,lower=True)

    def fit(self,rhs):
        wr=self.w[:,None]*rhs[:,:-1]
        b=-pull(self.D,self.F,self.T,wr.sum(1))
        free=[]
        for j,(B,E,S) in enumerate(zip(self.Bs[:-1],self.Es[:-1],self.Ss[:-1])):
            out=cho_solve(self.factors[j],pull(B,E,S,wr[:,j]))
            b+=self.coupling[j].T@out
            free.append(out)
        center=cho_solve(self.shared,b)
        scale=min(1.,36./max(1.e-30,abs(center).max()))
        center*=scale
        target=move(self.D,self.F,self.T,center)
        world=np.empty((self.Bs[0].shape[1],len(free)+1))
        difference=np.empty_like(rhs)
        for j,(B,E,S) in enumerate(zip(self.Bs[:-1],self.Es[:-1],self.Ss[:-1])):
            val=free[j]+self.inverse_coupling[j]@center
            if j==0:
                val*=min(1.,32./max(1.e-30,np.max(abs(val))))
            world[:,j]=val
            difference[:,j]=move(B,E,S,val)-target
        world[:,-1]=self.L@center
        difference[:,-1]=0.
        return world,difference

def training_domain(setup):
    s=np.array(setup.sites)
    cells=[(6,50),(93,60),(30,50),(95,55),(99,60),(3,60),(96,55),(99,76),(96,92),(118,50),(97,92),(31,50),(41,58),(46,58),(93,92),(40,60),(94,60),(92,92),(111,58),(103,59),(104,59),(46,22),(66,58)]
    left=set(np.linspace(0,np.pi/4,46))
    v=set(s[:-1])
    for j,k in cells:
        v.add(.5*(s[k]+s[k+1]))
        left.add((j+.5)*np.pi/480)
    left.update([.034,.0610865238,.005,.016,.062,.085,.225])
    v.update([.00001,.004,.013,.028])
    left.add((6+(1-.306890212)/2)*np.pi/480)
    v.add(s[50]+.103048978*(s[51]-s[50]))
    ang=np.array(sorted(left))
    ph=np.r_[ang,np.pi/2-ang[-2::-1]]
    raw=geometry.Nodes.__init__
    b=textwrap.dedent(inspect.getsource(raw))
    marker='self.phi=phi=np.linspace(0.,np.pi/2,st["az"]+1)'
    assert b.count(marker)==1
    ns=dict(raw.__globals__,angles=ph)
    exec(b.replace(marker,'self.phi=phi=angles.copy()'),ns)
    geometry.Nodes.__init__=ns['__init__']
    try:
        D=Domain(setup,np.r_[np.array(sorted(v)),1.],len(ph)-1,1)
    finally:
        geometry.Nodes.__init__=raw
    return D,cells



def solve_three(D,trace,chart,field,axis,flat):
    nr,na=len(D.N.v),len(D.N.phi);n=nr*na
    clocks=np.unique(np.r_[np.arange(0,285,8),4*np.array([1,5,12,13,20,21,26,35,38,39,43,44,45,46,47,49,52,55,57,59,68]),86,154,186,284]).astype(int)
    vv,pp=np.meshgrid(D.N.v,D.N.phi,indexing='ij')
    v,p=vv.ravel(),pp.ravel();L=D.N.L;C=(1-D.N.v[:,None])*D.N.C
    factors=np.stack(np.broadcast_arrays(1+0*C,L+0*C,C,L**2+0*C,L*C,C**2))
    def current(k):
        Y=(trace[k]*factors[:,None]).reshape(6,3,n)
        Y=flat.map(Y,v,p,k/4.)*axis.base(k/4.)[0][None,:,None]
        return Y
    mid=current(284).reshape(6,3,nr,na)/factors[:,None]
    A,e,b,d=prepare_operator(chart,D.N.v,D.N.phi,mid,D.N.L,D.N.C)
    Z,Zr,Za=field.operators(D)
    Zr=Zr.multiply((1/e)[:,None]).tocsr()
    Za=(Za-Zr.multiply(b[:,None])).multiply((1/d)[:,None]).tocsr()
    K=[];global_rows=[];recalibration=[];raw=np.empty((3*n,len(clocks)))
    for i,k in enumerate(clocks):
        Y=current(k);F=Y[0];P=Y[1]/e;Q=(Y[2]-P*b)/d
        E=np.vstack((2*P.T**2,2*ROOT2*(P*Q).T,2*Q.T**2))
        global_rows.append(E)
        recalibration.append(axis.base(k/4.)[1])
        raw[:,i]=np.r_[(P*P).sum(0)-1,ROOT2*(P*Q).sum(0),(Q*Q).sum(0)-1]/MU
        K.append(world_operator(F,P,Q,Z,Zr,Za).astype(np.float32))
    _,peak=spectral(raw,0.);base=peak.max();goal=base-48.
    W=np.zeros((A.shape[1],len(clocks)));world=np.zeros((field.n*3,len(clocks)))
    addition=np.zeros_like(raw);best=(base,W.copy(),world.copy())
    dual=np.zeros_like(raw);T,_=spectral(raw,goal)
    L=exchange_columns(field)
    print('SHARED_POSITION_FIT',base,goal,'material_dofs',A.shape[1],
          'physical_dofs',K[0].shape[1],'symmetric_real_middle_dofs',L.shape[1],flush=True)
    for it in range(28):
        if it in (0,9,18):
            if it:
                dual.fill(0.)
                T,_=spectral(raw+A@W+addition,goal)
            _,peak=spectral(raw+A@W+addition,goal)
            w=1.+np.minimum(500.,(np.maximum(peak.max(1)-goal+5.,0.)/3.)**3)
            w=.5*(w.reshape(nr,na)+w.reshape(nr,na)[:,::-1]).ravel()
            ww=np.tile(w,3)
            Aw=A.multiply(np.sqrt(ww)[:,None]).tocsr()
            M=(Aw.T@Aw).tocsc()
            fa=splu(M+sparse.diags(.000025*np.maximum(1.,M.diagonal()),format='csc'))
            central=SharedPhysicalMiddle(K,global_rows,recalibration,L,ww)
        rhs=T-dual-raw
        for sweep in range(2):
            W=fa.solve(A.T@(ww[:,None]*(rhs-addition)))
            W[:,-1]=0.
            world,addition=central.fit(rhs-A@W)
        residual=raw+A@W+addition
        T,_=spectral(residual+dual,goal);dual+=residual-T
        _,peak=spectral(residual,goal);value=peak.max()
        if value<best[0]:best=(value,W.copy(),world.copy())
        print('FULL_SCHUR_PHYSICAL_MIDDLE',it,value,np.quantile(peak,.999),best[0],flush=True)
    for model,data in zip((chart,field),best[1:]):
        model.set(np.array([np.interp(np.arange(285),clocks,row) for row in data]))
    print('NEW_MIDDLE_WORLD_COEFFICIENTS',field.co[-1].min(),field.co[-1].max(),flush=True)
    return best[0],clocks.tolist()

def shape_screen(field,axis,flat,setup,old,plan,table,records,chart,points):
    vv,pp=np.array(points).T
    left=np.r_[vv,vv];angle=np.r_[pp,np.pi/2-pp]
    clocks=sorted(set([0.,1.,5.,12.,13.5,20.,21.+.411285846,26.5,35.,39.,43.,43.5,44.,
                       45.,46.75,47.75,49.,52.,55.,57.75,59.,68.,71.]))
    initial_middle=flat.map(real_pose(setup,old,plan,table,records,vv,pp,71.),vv,pp,71.)
    results=[]
    for step in (0.,.25,.6,1.):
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
    D,cells=training_domain(setup)
    trace=stored(D,old,plan,x,records,4,6,'two-coordinate-training.npy')
    chart=SmoothChart(np.array(setup.sites))
    best,clocks=solve_three(D,trace,chart,field,axis,flat)
    np.savez_compressed('real-middle-and-caps.npz',radial=chart.coefficients[0],angular=chart.coefficients[1],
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
    Path('real-middle-and-caps.json').write_text(json.dumps(dict(linear=best,clocks=clocks,actual=results),default=float))


if __name__=='__main__':
    main()
