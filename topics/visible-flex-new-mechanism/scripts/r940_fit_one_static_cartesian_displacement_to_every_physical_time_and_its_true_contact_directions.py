"""One smooth exchange-equivariant addition to the coordinates at every physical time."""
from r940_fit_whole_cap_positions_against_the_true_continuous_quartic_contact_clocks import *


class StaticBasis:
    def __init__(self,knots,v,phi):
        self.L=knots;self.v=v;self.nm=23
        cut=np.r_[[0.]*4,knots[(knots>0)&(knots<.95)][::2],[1.]*4]
        B=BSpline(cut,np.eye(len(cut)-4),3,extrapolate=False)
        z=np.clip((v-.86)/.08,0.,1.)
        c=(1.-10*z**3+15*z**4-6*z**5)[:,None]
        cp=(-30.*z**2*(1.-z)**2/.08)[:,None]
        cpp=((-60*z+180*z*z-120*z**3)/.08**2)[:,None]
        self.r=[];self.a=[];self.size=(len(cut)-5)*self.nm
        for ax in range(3):
            mat=np.eye(len(cut)-4)[:,1:]
            if ax==2:
                dd=B(0.,nu=2)
                mat[2,0]=-dd[1]/dd[2];mat[:,1]=0.
            else:mat[0,0]=1.
            rr=[B(v,nu=j)@mat for j in range(3)]
            self.r.append((c*rr[0],cp*rr[0]+c*rr[1],cpp*rr[0]+2*cp*rr[1]+c*rr[2]))
            idx=np.arange(self.nm);m=(4*idx if ax==2 else 2*idx+1)
            # The same coefficients give the two exchanged horizontal coordinates.
            arg=phi[:,None]*m+(-np.pi/2 if ax==1 else 0.)
            sign=(-1.)**idx if ax==1 else 1.
            self.a.append((sign*np.cos(arg),-sign*m*np.sin(arg),-sign*m*m*np.cos(arg)))

    def rows(self,ir,ic):
        blocks=[]
        for ax in range(3):
            for i,j in ((0,0),(1,0),(0,1)):
                B=sparse.csr_matrix((self.r[ax][i][ir,:,None]*self.a[ax][j][ic,None,:]).reshape(len(ir),self.size))
                zero=sparse.csr_matrix(B.shape)
                blocks.append(sparse.hstack((zero,B) if ax==2 else (B,zero),format='csr'))
        return blocks

    def jet(self,co,D):
        co=co.reshape(2,-1,self.nm)
        field=np.empty((6,3,len(D.N.v),len(D.N.phi)))
        for ax in range(3):
            coef=co[int(ax==2)]*MU
            for k,(i,j) in enumerate(((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))):
                field[k,ax]=(self.r[ax][i]@coef@self.a[ax][j].T)/(D.N.L**i*(D.N.C*(1.-D.N.v[:,None]))**j)
        return field


class SharedContacts(ClockContacts):
    def __init__(self,D,arc):
        super().__init__(D,arc)
        B=StaticBasis(self.knots,D.N.v,D.N.phi)
        self.blocks=[B.rows(self.ir,j) for j in (self.ia,len(D.N.phi)-1-self.ia)]
        self.ns=2*B.size;self.nt=1;self.T=np.ones((285,1))
        u,v=[np.moveaxis(arc[-1,k],0,-1)[self.ir,self.ia] for k in (1,2)]
        e=np.linalg.norm(u,axis=-1);b=(u*v).sum(-1)/e;d=np.sqrt((v*v).sum(-1)-b*b)
        self.inject[:]=0.
        self.inject[:,:,:,0,:,1]=1./(D.N.L*e[None,None,:,None])
        self.inject[:,:,:,1,:,1]=-b[None,None,:,None]*self.inject[:,:,:,0,:,1]/d[None,None,:,None]
        self.inject[:,:,:,1,:,2]=np.array([1.,-1.])[None,:,None,None]/((D.N.C*(1.-D.N.v[self.ir])*d)[None,None,:,None])

    def fit(self):
        co=np.zeros((self.nt,self.ns));rows=[];bounds=[];best,contacts=self.costs(co,True)
        baseline=best
        print('CONTACT_CLOCK_INITIAL',baseline,[(self.ir[k],self.ia[k],v) for v,k,_ in contacts[:12]],flush=True)
        for it in range(12):
            best,contacts=self.costs(co,True)
            for val,k,atoms in contacts:
                a=self.row(k,atoms)
                bounds.append(float((a@co.ravel())[0])-val);rows.append(a)
            mat=sparse.vstack(rows,format='csr');use=np.unique(mat.indices)
            n=len(use);b=mat[:,use];old=co.ravel()[use];eye=sparse.eye(n,format='csr')
            block=sparse.vstack((sparse.hstack((b,sparse.csr_matrix((len(rows),n)),-np.ones((len(rows),1)))),
                                 sparse.hstack((eye,-eye,sparse.csr_matrix((n,1)))),
                                 sparse.hstack((-eye,-eye,sparse.csr_matrix((n,1))))),format='csr')
            limits=np.maximum(1.,np.asarray(abs(b).max(axis=0).toarray()).ravel())
            w=np.minimum(.15,(.3+.12*it)/limits)
            result=linprog(np.r_[np.zeros(n),.0007*np.ones(n),1.],
                           A_ub=block,b_ub=np.r_[bounds,old,-old],
                           bounds=[(a-z,a+z) for a,z in zip(old,w)]+[(0.,None)]*(n+1),method='highs')
            assert result.success,result.message
            target=co.copy();target.ravel()[use]=result.x[:n]
            prev=co.copy()
            for a in (1.,.3,.1,.03):
                test=(1-a)*prev+a*target
                val,_=self.costs(test,False)
                if val<best:best=val;co=test
            print('ACTIVE_PHYSICAL_CLOCK',it,baseline,best,len(rows),len(use),result.fun,flush=True)
        return self.knots,co,best


def entire(setup,old,plan,x,D,base,field,amt,records=None):
    n = len(D.N.phi)//2+1
    u,v = [np.moveaxis(base[-1,k,:,:,:n],0,-1) for k in (1,2)]
    e = np.sqrt((u*u).sum(-1)); b = (u*v).sum(-1)/e; d = np.sqrt((v*v).sum(-1)-b*b)
    deg = 4 if records is not None else 3
    bank = np.lib.format.open_memmap('all-quarter-curves.npy',mode='w+',dtype='float32',
                                     shape=(568,2*deg+1,3,len(D.N.v),n))
    t = np.arange(deg+1)/deg
    inv = np.linalg.inv(np.array([[comb(deg,j)*s**j*(1.-s)**(deg-j) for j in range(deg+1)] for s in t]))
    shapes = []; j = 0; focus = 0.; Q0 = amt*field
    for _,_,Y,_ in position_stream(D,basis(D,old,False),plan,x,records,4*deg):
        shapes.append(Y)
        if len(shapes)<deg+1:continue
        Q1 = Q0
        controls = []
        for i,s in enumerate(t):
            Z = shapes[i] + (1.-s)*Q0+s*Q1
            focus = max(focus,.29866*curvature(Z))
            controls.append(np.moveaxis(Z[1:3],1,-1))
        out = np.einsum('ij,jkrac->ikrac',inv,np.array(controls))
        for side,k in enumerate((slice(0,n),slice(-1,-n-1,-1))):
            U = out[:,0,:,k,:]/e[None,:,:,None]
            V = ((1-2*side)*out[:,1,:,k,:]-U*b[None,:,:,None])/d[None,:,:,None]
            gram=product(U,V,U,V)
            gram[...,0]-=1.
            bank[2*j+side]=(gram/MU).transpose(0,3,1,2)
        shapes = shapes[-1:]; j += 1; Q0=Q1
    assert j==284
    angles,W = stress_matrix(16)
    result = full_price(bank)
    result['all_time_ppm'] = result.pop('proxy_grid_ppm')
    result['sampled_max_focal'] = focus
    result['focal_samples_in_independent_half'] = 284*deg+1
    result['gram_degree'] = 2*deg
    print('ACTUAL_CARTESIAN_ALL_TIMES',amt,json.dumps(result),flush=True)
    del bank
    Path('all-quarter-curves.npy').unlink()
    return result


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
    D,Y=archive(setup,old,plan,x,160,3,3,'working-quart.npy',records,16)
    knots,coef,score=SharedContacts(D,Y).fit()
    del Y;Path('working-quart.npy').unlink()
    np.savez_compressed('quarter-position-field.npz',knots=knots,coefficients=coef)
    D,Y=archive(setup,old,plan,x,170,4,3,'held-quart.npy',records)
    field=StaticBasis(knots,D.N.v,D.N.phi).jet(coef,D)
    result={'training_ppm':score,'max_position_change':float(np.linalg.norm(field[0],axis=0).max()),
            'initial_diameter_sample':2.*float(np.linalg.norm(Y[0,0]+field[0],axis=0).max())}
    for amount in (0.,.15,.5,1.):
        result[str(amount)]=entire(setup,old,plan,x,D,Y,field,amount,records)
    Path('quarter-position-check.json').write_text(json.dumps(result))
if __name__=='__main__':main()
