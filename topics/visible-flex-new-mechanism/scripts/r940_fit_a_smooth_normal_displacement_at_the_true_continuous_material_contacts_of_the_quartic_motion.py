"""Fit true Cartesian normal displacements at continuous clocks on both material grids."""
from r940_fit_the_true_continuous_physical_positions_with_the_sharp_material_pair_included import *


class NormalAtlas:
    """One fixed material basis for the smooth direction fields on all evaluation grids."""
    def __init__(self,D,archive):
        sites=np.asarray(D.f.sites)
        self.knots=np.r_[[0.]*4,sites[1:-1:2][sites[1:-1:2]<.95],[1.]*4]
        self.spline=BSpline(self.knots,np.eye(len(self.knots)-4),3,extrapolate=False)
        self.modes=48
        self.material={}
        radial,angular=self.matrices(D)
        wr=np.sqrt(np.gradient(D.N.v))
        wt=np.sqrt(np.gradient(D.N.phi))
        wt[[0,-1]]/=np.sqrt(2.)
        rr=[np.linalg.pinv(wr[:,None]*r[0],rcond=1.e-8)*wr for r in radial]
        aa=[np.linalg.pinv(wt[:,None]*a[0],rcond=1.e-8)*wt for a in angular]
        self.coeff=[]
        for Y in archive[::4]:
            normal=np.cross(Y[1],Y[2],axisa=0,axisb=0,axisc=0)
            normal/=np.linalg.norm(normal,axis=0)
            self.coeff.append(np.array([rr[k]@normal[k]@aa[k].T for k in range(3)]))
        self.coeff=np.array(self.coeff)
        assert len(self.coeff)==285

    def matrices(self,D):
        key=id(D)
        if key in self.material:
            return self.material[key][1:]
        B=self.spline
        radial=[];angular=[]
        for axis in range(3):
            mat=np.eye(len(self.knots)-4)[:,1:]
            if axis==2:
                dd=B(0.,nu=2)
                mat[2,0]=-dd[1]/dd[2];mat[:,1]=0.
            else:
                mat[0,0]=1.
            radial.append([B(D.N.v,nu=i)@mat for i in range(3)])
            modes=2*np.arange(self.modes)+(axis!=2)
            arg=D.N.phi[:,None]*modes+( -np.pi/2 if axis==1 else 0.)
            angular.append([np.cos(arg),-modes*np.sin(arg),-modes**2*np.cos(arg)])
        self.material[key]=(D,radial,angular)
        return radial,angular

    def selected(self,D,ir,cols):
        radial,angular=self.matrices(D)
        pieces=[]
        for i,j in ((0,0),(1,0),(0,1)):
            value=np.stack([np.einsum('pr,trm,pm->tp',radial[a][i][ir],
                          self.coeff[:,a],angular[a][j][cols],optimize=True) for a in range(3)],axis=-1)
            denom=D.N.L**i*(D.N.C*(1-D.N.v[ir]))**j
            pieces.append(value/denom[None,:,None])
        return pieces

    def change(self,D,k,knots,poly):
        radial,angular=self.matrices(D)
        which=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
        lam=D.N.C*(1.-D.N.v[:,None])
        direction=[]
        for i,j in which:
            plane=np.array([radial[a][i]@self.coeff[k,a]@angular[a][j].T for a in range(3)])
            direction.append(plane/(D.N.L**i*lam**j))
        h=[v/(D.N.L**i*lam**j) for v,(i,j) in zip(scalar_jets(knots,poly[0],D.N.v,D.N.phi),which)]
        n,nu,nv,nuu,nuv,nvv=direction
        return np.stack((h[0]*n,h[1]*n+h[0]*nu,h[2]*n+h[0]*nv,
                         h[3]*n+2*h[1]*nu+h[0]*nuu,
                         h[4]*n+h[1]*nv+h[2]*nu+h[0]*nuv,
                         h[5]*n+2*h[2]*nv+h[0]*nvv))


def normal_rows(train,D,arc,normals):
    ir,ia=train.ir,train.ia
    U,V=[np.moveaxis(arc[-1,k],0,-1)[ir,ia] for k in (1,2)]
    e=np.linalg.norm(U,axis=-1)
    b=np.sum(U*V,axis=-1)/e
    d=np.sqrt(np.sum(V*V,axis=-1)-b*b)
    lam=D.N.C*(1.-D.N.v[ir])
    train.inject[:]=0.
    for side,cols in enumerate((ia,len(D.N.phi)-1-ia)):
        n,nu,nv=normals.selected(D,ir,cols)
        sign=1-2*side
        radial=nu/e[None,:,None]
        radial_grad=n/(D.N.L*e[None,:,None])
        train.inject[:,side,:,0,:,0]=radial
        train.inject[:,side,:,0,:,1]=radial_grad
        train.inject[:,side,:,1,:,0]=(sign*nv-b[None,:,None]*radial)/d[None,:,None]
        train.inject[:,side,:,1,:,1]=-b[None,:,None]*radial_grad/d[None,:,None]
        train.inject[:,side,:,1,:,2]=sign*n/(d*lam)[None,:,None]
        # The three Cartesian components use the same scalar height and its gradient.
        train.blocks[side]=train.blocks[side][:3]*3
    return train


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
    D,Y=archive(setup,old,plan,x,160,3,3,'uniform-normal-train.npy',records,16)
    normals=NormalAtlas(D,Y)
    train=normal_rows(CombinedContacts(D,Y),D,Y,normals)
    del Y
    Path('uniform-normal-train.npy').unlink()
    target,i,j=material_grid(setup)
    arc=stored(target,old,plan,x,records,16,3,'sharp-normal-train.npy')
    fine=normal_rows(CombinedContacts(target,arc,train.knots,((i,j),)),target,arc,normals)
    train.join(fine)
    del fine,arc
    Path('sharp-normal-train.npy').unlink()
    train.step_scale=6.
    train.coefficient_limit=1.5
    train.iterations=13
    knots,pol,score=train.fit()
    del train
    np.savez_compressed('normal-contact-control.npz',knots=knots,coefficients=pol[:,0],
                        normal_knots=normals.knots,normal_coefficients=normals.coeff)
    assert np.abs(pol[:,1:]).max()==0.
    base=stored(target,old,plan,x,records,4,6,'sharp-normal-held.npy')
    result=dict(score=score,sharp_pair=sharp_pair(target,base,knots,pol,i,j,field=normals.change))
    for a in (0.,.12,.35,1.):
        result['near_'+str(a)]=entire(setup,old,plan,x,target,base,knots,pol,a,records,field=normals.change)
    del base
    Path('sharp-normal-held.npy').unlink()
    held,Y=archive(setup,old,plan,x,170,4,6,'uniform-normal-held.npy',records,4)
    for a in (0.,.12,.35,1.):
        result['uniform_'+str(a)]=entire(setup,old,plan,x,held,Y,knots,pol,a,records,field=normals.change)
    Path('normal-contact-result.json').write_text(json.dumps(result,default=float))


if __name__=='__main__':
    main()
