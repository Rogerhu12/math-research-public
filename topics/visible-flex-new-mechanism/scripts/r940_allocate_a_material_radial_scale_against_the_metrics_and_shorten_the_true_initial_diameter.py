"""Allocate the derivative of a true scalar position multiplier before measuring the full clock."""
from r940_fit_whole_cap_positions_against_the_true_continuous_quartic_contact_clocks import *


def design(D,arc):
    n=len(D.N.phi)//2+1
    U,V=[np.moveaxis(arc[-1,k,:,:,:n],0,-1) for k in (1,2)]
    e=np.linalg.norm(U,axis=-1); b=(U*V).sum(-1)/e; d=np.sqrt((V*V).sum(-1)-b*b)
    lo=np.full((2,*e.shape),np.inf);hi=-lo.copy()
    bank=np.lib.format.open_memmap('scale-direction-screen.npy',mode='w+',dtype='float32',
                 shape=(2*len(arc),3,*e.shape))
    for t,Y in enumerate(arc):
        P,U,V=[np.moveaxis(q,0,-1) for q in Y[:3]]
        for side,cols in enumerate((slice(0,n),slice(-1,-n-1,-1))):
            bank[2*t+side]=whitened(U,V,e,b,d,side,n)
            u=U[:,cols]/e[:,:,None]
            v=((1-2*side)*V[:,cols]-b[:,:,None]*u)/d[:,:,None]
            q=np.stack(((P[:,cols]*u).sum(-1),(P[:,cols]*v).sum(-1)))
            lo=np.minimum(lo,q);hi=np.maximum(hi,q)
    angles,W=stress_matrix(16)
    _,_,_,lower,upper=cover(bank,angles,W)
    del bank
    Path('scale-direction-screen.npy').unlink()
    cov=np.sqrt(1+(b/d)**2)/(D.N.L*e)
    movement=np.linalg.norm(hi-lo,axis=0)*cov
    lower=lower.reshape(e.shape)
    upper=upper.reshape(e.shape)
    v=D.N.v;sites=np.asarray(D.f.sites)
    # A smooth slope supported below the first possible outer-radius cells.
    end=sites[79]
    nodes=np.r_[[0.]*4,sites[4:79:3],[end]*4]
    B=BSpline(nodes,np.eye(len(nodes)-4),3,extrapolate=False)
    sharp=np.array([50,55,60])
    keep=np.ones(len(nodes)-4,dtype=bool)
    scores=[]
    for k in range(len(keep)):
        test=(v>=nodes[k])&(v<=nodes[k+4])
        if k<2 or k>=len(keep)-3 or np.any((sites[sharp]<nodes[k+4])&(sites[sharp+1]>nodes[k])):
            keep[k]=False
        if not test.any():
            keep[k]=False;scores.append(0.);continue
        # The upper directional screen can be conservative; use the separating
        # directions for placement and always measure the true transformed tensors.
        sign_room=np.maximum(.35,74.3-lower[test])
        ratio=sign_room/(.0001+movement[test])
        scores.append(float(np.clip(np.min(ratio),.02,700.)))
    co=np.asarray(scores)*keep
    assert co.sum()>0
    spline=BSpline(nodes,co,3,extrapolate=False)
    anti=spline.antiderivative()
    mass=float(anti(end)-anti(0.))
    co/=mass
    print('RADIAL_SCALE_ALLOCATION',dict(kept=int(keep.sum()),end=end,mass=mass,
           center_screen=[float(lower.max()),float(upper.max())]),flush=True)
    return nodes,co,end


def scale_jets(D,nodes,coef,end,amt):
    v=D.N.v
    b=BSpline(nodes,coef,3,extrapolate=False)
    u=np.clip(v,0.,end)
    anti=b.antiderivative()
    h=anti(u)-anti(0.)
    dh=np.where(v<end,b(u),0.)
    ddh=np.where(v<end,b(u,nu=1),0.)
    s=np.exp(-amt*h)
    return [s[:,None],(-amt*dh*s/D.N.L)[:,None],
            ((amt**2*dh**2-amt*ddh)*s/D.N.L**2)[:,None]]


def apply(Y,f):
    s,sr,srr=f
    P,U,V,A,B,C=Y
    return np.stack((s*P,s*U+sr*P,s*V,s*A+2*sr*U+srr*P,s*B+sr*V,s*C))


def replay(D,arc,nodes,coef,end,amt):
    n=len(D.N.phi)//2+1
    U,V=[np.moveaxis(arc[-1,k,:,:,:n],0,-1) for k in (1,2)]
    e=np.linalg.norm(U,axis=-1);b=(U*V).sum(-1)/e;d=np.sqrt((V*V).sum(-1)-b*b)
    bank=np.lib.format.open_memmap('actual-scaled-quartic.npy',mode='w+',dtype='float32',
                               shape=(142,9,3,len(D.N.v),n))
    x=np.arange(5)/4
    inv=np.linalg.inv([[comb(4,j)*q**j*(1-q)**(4-j) for j in range(5)] for q in x])
    f=scale_jets(D,nodes,coef,end,amt)
    diameter=2*np.linalg.norm(apply(arc[0],f)[0],axis=0).max()
    initial_motion=np.linalg.norm(apply(arc[0],f)[0]-arc[0,0],axis=0).max()
    focus=0.;move=0.
    for link in range(71):
        out=[]
        for j in range(5):
            Y=arc[4*link+j]
            Z=apply(Y,f)
            focus=max(focus,curvature(Z))
            move=max(move,np.linalg.norm(Z[0]-Y[0],axis=0).max())
            out.append(np.moveaxis(Z[1:3],1,-1))
        ctl=np.einsum('ij,jkrac->ikrac',inv,out)
        for side,cols in enumerate((slice(0,n),slice(-1,-n-1,-1))):
            u=ctl[:,0,:,cols,:]/e[None,:,:,None]
            v=((1-2*side)*ctl[:,1,:,cols,:]-b[None,:,:,None]*u)/d[None,:,:,None]
            gram=product(u,v,u,v)
            gram[...,0]-=1.
            bank[2*link+side]=(gram/MU).transpose(0,3,1,2)
    out=full_price(bank)
    out.update(scale_parameter=amt,initial_diameter=float(diameter),initial_position_change=float(initial_motion),
               full_position_change=float(move),sampled_focal_at_point_one_diameter=float(focus*.1*diameter),
               sampled_focal_at_previous_radius=float(focus*.29866))
    print('ACTUAL_SCALED_POSITION',json.dumps(out),flush=True)
    del bank
    Path('actual-scaled-quartic.npy').unlink()
    return out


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
    D,Y=archive(setup,old,plan,x,128,3,3,'scale-train.npy',records,4)
    nodes,co,end=design(D,Y)
    del D,Y
    Path('scale-train.npy').unlink()
    np.savez_compressed('material-contraction.npz',nodes=nodes,coef=co,end=end)
    D,Y=archive(setup,old,plan,x,170,4,6,'scale-evaluation.npy',records,4)
    result=[replay(D,Y,nodes,co,end,a) for a in (0.,.000003,.000010,.000028,.000045)]
    Path('material-contraction.json').write_text(json.dumps(result))

if __name__=='__main__':
    main()
