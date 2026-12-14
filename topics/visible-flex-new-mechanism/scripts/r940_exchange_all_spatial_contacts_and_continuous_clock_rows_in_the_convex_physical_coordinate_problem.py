"""Exchange material sites and whole-clock metric contacts for the actual integrated world maps."""
from r940_change_each_world_coordinate_by_its_integrated_squared_slope_on_the_actual_whole_macro_motion import *


def cache_world(setup,old,plan,x,az,rad,prefix):
    D,poses=recover_positions(setup,old,plan,x,az,rad,prefix+'-poses.npy')
    g=raw_model(poses[142],D)
    del poses
    Path(prefix+'-poses.npy').unlink(missing_ok=True)
    n=len(D.N.phi)//2+1
    E,F,H=[q[:,:n] for q in g[:3]]
    alpha=F/E;root=np.sqrt(E);delta=np.sqrt(H-F*alpha)
    jets=np.lib.format.open_memmap(prefix+'-world.npy',mode='w+',dtype='float64',
                                  shape=(284,*E.shape,4,3,3))
    times=np.arange(4)/3
    inverse=np.linalg.inv([[comb(3,j)*t**j*(1.-t)**(3-j) for j in range(4)] for t in times])
    samples=[];pair=0
    for i,t,Y,unused in corrected(D,basis(D,old,False),plan,x,6):
        samples.append(Y[:3])
        if len(samples)!=4:continue
        ctl=np.tensordot(inverse,np.asarray(samples),axes=(1,0))
        for side,fields in ((0,ctl),(1,ctl[:,:,:,:,::-1])):
            arc=jets[2*pair+side]
            P=fields[:,0,:,:,:n]
            U=fields[:,1,:,:,:n]/root
            V=((1-2*side)*fields[:,2,:,:,:n]-alpha*fields[:,1,:,:,:n])/delta
            for k,data in enumerate((P,U,V)):
                arc[:,:,:,k,:]=data.transpose(2,3,0,1)
        pair+=1;samples=samples[-1:]
    assert pair==142 and np.isfinite(jets[::31]).all()
    jets.flush()
    return jets


def whole_polys(world,b,where):
    shape=world.shape[1:3]
    res=np.lib.format.open_memmap(where,mode='w+',dtype='float32',shape=(284,15,3,*shape))
    # The identity residual is at most degree six. Evaluate just the added, affine
    # order-14 residual at Chebyshev--Lobatto sites, then convert it to Bernstein.
    t=(1-np.cos(np.pi*np.arange(15)/14))/2
    bern=lambda d:np.stack([comb(d,j)*t**j*(1-t)**(d-j) for j in range(d+1)],axis=1)
    cub=bern(3);quad=bern(2);lower=bern(6);higher=bern(14)
    inverse=np.linalg.inv(higher);bc=betas(b)
    for a,jets in enumerate(world):
        P=jets[...,0,:];T=jets[...,1:,:]
        old,axes=original_controls(T)
        add=np.empty(shape+(15,3))
        for j,tval in enumerate(t):
            fields=np.einsum('j,xyjrc->xyrc',cub[j],jets)
            pos,u,v=[fields[:,:,i] for i in range(3)]
            scale=quad[j]@bc[a];s0,s1=np.split(scale,2)
            d=s0+pos**2*(s1-s0)/4
            du=(d*u*u).sum(-1);dv=(d*v*v).sum(-1);cross=(d*u*v).sum(-1)
            add[:,:,j,0]=(du+dv)/2;add[:,:,j,1]=(du-dv)/2;add[:,:,j,2]=cross
        ctr=np.einsum('ij,xyjk->xyik',inverse,add)+np.einsum('ij,xyjk->xyik',inverse@lower,old)
        if a in (0,103,283):
            for i,j in ((shape[0]//2,3),(shape[0]-1,shape[1]-2),(0,0)):
                base,der=world_columns(T[i,j],P[i,j])
                exact=world_scaled(base,der,bc[a])
                assert np.max(abs(ctr[i,j]-exact))<3.e-6
        res[a]=ctr.transpose(2,3,0,1)
    res.flush()
    return res


def support_rows(world,bank,b,ang,W,cap=50,window=.85):
    shape=world.shape[1:3];poly=bank.reshape(284,15,3,-1)
    unused,unused,A,lower,upper=cover(bank.reshape(-1,3,*shape),ang,W)
    r=all_tangent_price(np.asarray(bank[:,0]),ang,W,.004)
    best=r['minimax_ppm'][0]/(1.-MU*r['minimax_ppm'][0])
    checked=[]
    for idx in np.argsort(-upper):
        if upper[idx]<best-window:break
        lo,up,atom=at_point(poly[:,:,:,idx],ang,A,.004,True)
        upper[idx]=min(upper[idx],up+3.e-5)
        best=max(best,lo)
        checked.append((lo,int(idx),atom))
    assert checked
    sel=[];taken=set()
    for radius,nmax in ((2,cap//2),(0,cap)):
        occupied=set()
        for lo,idx,atom in sorted(checked,key=lambda x:-x[0]):
            if lo<best-window or len(sel)>=nmax:break
            p=tuple(map(int,np.unravel_index(idx,shape)))
            if p in occupied or p in taken:continue
            i,j=p;occupied.update((i+k,j+l) for k in range(-radius,radius+1) for l in range(-radius,radius+1))
            taken.add(p);jets=world[:,i,j]
            row=coordinate_record(jets[None,:,...,1:,:],jets[None,:,...,0,:],0,lo,atom)
            d,m,c,v=row
            # At this query, a dual contact must reproduce its own optimized price.
            own=(c+d@b.ravel())/(1.+2*MU*(v+m@b.ravel()))
            assert abs(lo-own)<.025,(lo,own,idx)
            sel.append((p,lo,atom,row))
    cv=lambda z:float(z/(1.+MU*z))
    return dict(lower=cv(best),upper=cv(max(best,upper.max())),point=sel[0][0],searched=len(checked)),sel


def master(records,b,upper,stall):
    n=b.size
    d=csr_matrix(np.stack([r[0] for r in records]));m=csr_matrix(np.stack([r[1] for r in records]))
    c=np.asarray([r[2] for r in records]);v=np.asarray([r[3] for r in records])
    bounds=[(-120.,120.)]*n;bounds[-6:]=[(0.,0.)]*6
    def constraints(eta):return d-2*MU*eta*m,eta*(1+2*MU*v)-c
    lo,hi=0.,upper+1.e-6
    for _ in range(13):
        eta=(lo+hi)/2;rows,rhs=constraints(eta)
        res=linprog(np.zeros(n),A_ub=rows,b_ub=rhs,bounds=bounds,method='highs')
        if res.success:hi=eta
        elif res.status==2:lo=eta
        else:raise RuntimeError(res.message)
    if upper-lo<.014:return None,lo
    target=min(upper,max(hi+.015,upper-min(.48,.43*(upper-lo))/(1.3**min(6,stall))))
    rows,rhs=constraints(target);I=eye(n,format='csr')
    mat=vstack((hstack((rows,csr_matrix((len(records),n)))),hstack((I,-I)),hstack((-I,-I))),format='csr')
    res=linprog(np.r_[np.zeros(n),np.ones(n)],A_ub=mat,b_ub=np.r_[rhs,b.ravel(),-b.ravel()],
                bounds=bounds+[(0.,240.)]*n,method='highs')
    if not res.success:raise RuntimeError(res.message)
    return res.x[:n].reshape(b.shape),lo

def main():
    cfg,af=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
    setup=Files(cfg,af);plan=[]
    for filename in sys.argv[3:6]:plan.extend(json.loads(Path(filename).read_text()))
    raw=np.load('lifted-pressure.npz',allow_pickle=False)['x']
    assert hashlib.sha256(raw.astype('<f8').tobytes()).hexdigest()=='5104762fbc49e079f61bc4bfadbf184415fd3d77f9badbbc4a0fc6083cfa0566'
    x=np.zeros((143,raw.shape[1]));x[::2]=raw;x[1::2]=.5*(raw[1:]+raw[:-1])
    ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
    fine=sorted(set(ids+[int((i+j)//2) for i,j in zip(ids,ids[1:]) if j-i>2]))
    old=dict(knots=[setup.sites[i] for i in fine],angular=40);m=int(sys.argv[6])
    angles,W=stress_matrix(16);test_true_price(angles,W)
    grids=[(154,4),(196,5)]
    worlds=[cache_world(setup,old,plan,x,a,v,'cache-'+str(a)) for a,v in grids]
    records=[];seen=set();b=np.zeros((285,6));bestb=b.copy();best=np.inf;stall=0
    history=[]
    for it in range(12):
        measures=[]
        for z,(world,(a,v)) in enumerate(zip(worlds,grids)):
            bank=whole_polys(world,b,'trial.npy')
            price,sites=support_rows(world,bank,b,angles,W)
            measures.append(price)
            for p,lo,atoms,row in sites:
                key=(z,p,tuple((arc,round(t,5),round(phi,5),round(w,5)) for w,arc,t,phi in atoms))
                if key not in seen:records.append(row);seen.add(key)
            del bank
        current=max(q['upper'] for q in measures);eta=current/(1.-MU*current)
        if current<best-1.e-5:best=current;bestb=b.copy();stall=0
        else:stall+=1
        history.append(dict(round=it,measures=measures))
        print('GLOBAL_COORDINATE_EXCHANGE',it,measures,'best',best,'records',len(records),flush=True)
        np.savez_compressed('cap-controls-'+str(m)+'.npz',b=bestb)
        Path('axis-scales.json').write_text(json.dumps(bestb.tolist(),separators=(',',':')))
        new,lb=master(records,bestb,best/(1.-MU*best),stall)
        print('GLOBAL_COORDINATE_MASTER',it,lb,'previous_trial',eta,flush=True)
        if new is None or np.max(abs(new-b))<1.e-5:break
        b=new
    del worlds,world
    for a,v in grids:Path('cache-'+str(a)+'-world.npy').unlink(missing_ok=True)
    result={}
    for a,v in ((182,4),(232,6)):
        world=cache_world(setup,old,plan,x,a,v,'unseen')
        for scale in (0.,1.):
            bank=whole_polys(world,bestb*scale,'trial.npy')
            price=entire_scaled_price(bank,angles,W)
            print('INDEPENDENT_GLOBAL_COORDINATE_EXCHANGE',a,v,scale,json.dumps(price),flush=True)
            result[str((a,v,scale))]=price;del bank
        del world;Path('unseen-world.npy').unlink()
    Path('weak-cap-'+str(m)+'.json').write_text(json.dumps(dict(history=history,held=result)))
if __name__=='__main__':main()
