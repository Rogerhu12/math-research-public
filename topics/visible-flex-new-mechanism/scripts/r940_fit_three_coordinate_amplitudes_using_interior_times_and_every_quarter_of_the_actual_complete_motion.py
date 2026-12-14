"""Fit actual coordinate changes on the complete cap at all 285 quarter-link positions."""
from r940_move_the_true_positions_at_clock_corners_in_two_neighboring_secant_directions import *
from r940_cover_the_complete_clock_after_true_radial_registration_across_spatial_knots import full_price, product


def position_stream(D,G,plan,x,records,steps):
    if records is None:
        return corrected(D,G,plan,x,steps)
    from r940_recover_all_eleven_quartic_footprints_and_enumerate_dominant_actual_material_pressure_directions import actual
    return actual(D,G,plan,x,records,steps)


def archive(setup, old, plan, x, az, rad, jets, name, records=None, steps=4):
    domain = Domain(setup, setup.sites, az, rad)
    shape = (71*steps+1, jets, 3, len(domain.N.v), len(domain.N.phi))
    base = np.lib.format.open_memmap(name, mode='w+', dtype='float64', shape=shape)
    for i, (_, _, Y, _) in enumerate(position_stream(domain,basis(domain,old,False),plan,x,records,steps)):
        base[i] = Y[:jets]
    assert i == 71*steps
    base.flush()
    return domain, base


def bases(D, knots, v, phi):
    bounds = np.r_[[0.]*4, knots[(knots>0)&(knots<.93)][::3], [1.]*4]
    kernel = BSpline(bounds, np.eye(len(bounds)-4), 3, extrapolate=False)
    ids = np.flatnonzero(bounds[:-4]<.92)
    # Equal endpoint coefficients give the even extension a zero first derivative.
    S = np.eye(len(bounds)-4)[:, ids[1:]]
    S[0,0] = 1.
    nm = 13
    modes = 2*np.arange(nm)
    cs = sparse.csr_matrix(np.cos(phi[:,None]*modes))
    ds = sparse.csr_matrix(-modes*np.sin(phi[:,None]*modes))
    chi, cp = cutoff(v)
    r = kernel(v)@S
    dr = kernel(v, nu=1)@S
    A = sparse.csr_matrix(chi[:,None]*r)
    B = sparse.csr_matrix(cp[:,None]*r + chi[:,None]*dr)
    element = [sparse.kron(A,cs,format='csr'), sparse.kron(B,cs,format='csr'),
               sparse.kron(A,ds,format='csr')]
    empty = sparse.csr_matrix(element[0].shape)
    blocks = [sparse.hstack([op if k==j else empty for k in range(3)],format='csr')
              for j in range(3) for op in element]
    return kernel, S, nm, blocks


def fit_field(D, base):
    knots = np.r_[D.N.v[::3],1.]
    ix = np.arange(0,len(D.N.v),2)
    v,phi = D.N.v[ix],D.N.phi
    kernel,S,nm,blocks = bases(D,knots,v,phi)
    upr,az = D.N.L, D.N.C*(1.-v[:,None])
    view = lambda Y: np.moveaxis(Y,1,-1)[:,ix]
    _,U,V = view(base[-1])
    dot = lambda A,B: np.sum(A*B,axis=-1)
    e = np.sqrt(dot(U,U)); b = dot(U,V)/e; d = np.sqrt(dot(V,V)-b*b)
    shape = e.shape
    raw = np.empty((len(base),*shape,3))
    gains = np.empty((len(base),9,*shape,3),dtype='float64')
    for j in range(len(base)):
        P,U,V = view(base[j])
        val = normalized(dot(U,U),dot(U,V),dot(V,V),e,b,d)
        val[...,0] -= 1.
        raw[j] = val/MU
        for a in range(3):
            p,u,w = P[...,a],U[...,a],V[...,a]
            gains[j,3*a] = normalized(2*u*u,2*u*w,2*w*w,e,b,d)
            gains[j,3*a+1] = normalized(2*p*u/upr,p*w/upr,0*p,e,b,d)
            gains[j,3*a+2] = normalized(0*p,p*u/az,2*p*w/az,e,b,d)
    sites = np.unique(np.r_[np.arange(0,285,10),[2,4,7,14,24,32,34,40,86,147,163,167,170,173,176,179,185,205,239,265,284]])
    T = np.stack([np.interp(np.linspace(0,284,len(base)),sites,k) for k in np.eye(len(sites))],axis=1)[:,:-1]
    C,score = solve_common_contacts(raw,gains,T,blocks)
    assert len(base)==569
    allcoef = (T[::2]@C).reshape(285,3,S.shape[1],nm)*MU
    out = np.zeros((285,3,4,len(knots)-1,nm))
    for i in range(4):
        mat = kernel(knots[:-1],nu=i)@S/math.factorial(i)
        out[:,:,3-i] = np.einsum('ri,thim->thrm',mat,allcoef)
    return knots,out,score


def physical_change(D,Y,knots,pol):
    p,u,v,uu,uv,vv = Y
    Q = np.zeros_like(Y)
    L = D.N.L
    lam = D.N.C*(1.-D.N.v)[:,None]
    for a in range(3):
        f,fr,ft,frr,frt,ftt = scalar_jets(knots,pol[a],D.N.v,D.N.phi)
        fr /= L; ft /= lam; frr /= L*L; frt /= L*lam; ftt /= lam*lam
        Q[:,a] = [p[a]*f, u[a]*f+p[a]*fr, v[a]*f+p[a]*ft,
                  uu[a]*f+2*u[a]*fr+p[a]*frr,
                  uv[a]*f+u[a]*ft+v[a]*fr+p[a]*frt,
                  vv[a]*f+2*v[a]*ft+p[a]*ftt]
    return Q


def evaluate_quarters(D,base,knots,pol):
    amounts = [0.,.12,.25,.5,1.]
    n = len(D.N.phi)//2+1
    u,v = [np.moveaxis(base[-1,k,:,:,:n],0,-1) for k in (1,2)]
    e = np.sqrt((u*u).sum(-1)); b = (u*v).sum(-1)/e; d = np.sqrt((v*v).sum(-1)-b*b)
    arrays = [np.lib.format.open_memmap('quad-'+str(i)+'.npy',mode='w+',dtype='float32',
                    shape=(570,3,len(D.N.v),n)) for i in range(len(amounts))]
    moved = np.zeros(len(amounts)); focused = moved.copy()
    for j,Y in enumerate(base):
        Q = physical_change(D,Y,knots,pol[j])
        for i,amt in enumerate(amounts):
            Z = Y+amt*Q
            U,V = [np.moveaxis(Z[k],0,-1) for k in (1,2)]
            for side in (0,1): arrays[i][2*j+side] = whitened(U,V,e,b,d,side,n)
            focused[i] = max(focused[i],.29866*curvature(Z))
            moved[i] = max(moved[i],amt*np.max(np.sqrt(np.sum(Q[0]**2,axis=0))))
    angles,W = stress_matrix(16)
    result = {}
    for i,amt in enumerate(amounts):
        arrays[i].flush()
        q = all_tangent_price(arrays[i],angles,W,.004)
        result[str(amt)] = dict(price=q['minimax_ppm'],point=q['point'],focal=focused[i],maxmove=moved[i])
        print('ACTUAL_CARTESIAN_QUARTERS',amt,result[str(amt)],flush=True)
    del arrays
    for i in range(len(amounts)): Path('quad-'+str(i)+'.npy').unlink()
    return result


def entire(setup,old,plan,x,D,base,knots,pol,amt,records=None,field=None):
    def delta(j):
        if field is None:
            return physical_change(D,base[j],knots,pol[j])
        return field(D,j,knots,pol[j])
    n = len(D.N.phi)//2+1
    u,v = [np.moveaxis(base[-1,k,:,:,:n],0,-1) for k in (1,2)]
    e = np.sqrt((u*u).sum(-1)); b = (u*v).sum(-1)/e; d = np.sqrt((v*v).sum(-1)-b*b)
    deg = 4 if records is not None else 3
    bank = np.lib.format.open_memmap('all-quarter-curves.npy',mode='w+',dtype='float32',
                                     shape=(568,2*deg+1,3,len(D.N.v),n))
    t = np.arange(deg+1)/deg
    inv = np.linalg.inv(np.array([[comb(deg,j)*s**j*(1.-s)**(deg-j) for j in range(deg+1)] for s in t]))
    shapes = []; j = 0; focus = 0.; Q0 = amt*delta(0)
    for _,_,Y,_ in position_stream(D,basis(D,old,False),plan,x,records,4*deg):
        shapes.append(Y)
        if len(shapes)<deg+1:continue
        Q1 = amt*delta(j+1)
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
    D,Y=archive(setup,old,plan,x,120,3,3,'working-quart.npy',records,8)
    knots,poly,score=fit_field(D,Y)
    np.savez_compressed('quarter-position-field.npz',knots=knots,coefficients=poly)
    del Y; Path('working-quart.npy').unlink()
    D,Y=archive(setup,old,plan,x,170,4,6,'held-quart.npy',records)
    held=evaluate_quarters(D,Y,knots,poly)
    eligible=[float(k) for k,a in held.items() if float(k)>0 and a['focal']<1 and a['maxmove']<.00005]
    result=dict(held=held,working_fit=score)
    if eligible:
        chosen=min(eligible,key=lambda a:held[str(a)]['price'][1]); result['selected']=chosen
        result['unchanged']=entire(setup,old,plan,x,D,Y,knots,poly,0.,records)
        result['changed']=entire(setup,old,plan,x,D,Y,knots,poly,chosen,records)
    Path('quarter-position-check.json').write_text(json.dumps(result,default=float))

if __name__=='__main__':main()
