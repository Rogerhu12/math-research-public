"""Retain the true worst material pair while updating the positions of the whole cap."""
from r940_replay_continuous_quartic_position_changes_at_the_original_sharp_two_pose_witness import *
from r940_fit_whole_cap_positions_against_the_true_continuous_quartic_contact_clocks import working_sites, ClockContacts


class CombinedContacts(ClockContacts):
    def __init__(self,D,arc,knots=None,extra=()):
        ir,ia,e,b,d=working_sites(D,arc)
        known=set(zip(ir,ia))
        for i,j in extra:
            if (i,j) in known:
                continue
            U,V=arc[-1,1:3,:,i,j]
            E=np.linalg.norm(U)
            B=U@V/E
            ir=np.r_[ir,i];ia=np.r_[ia,j]
            e=np.r_[e,E];b=np.r_[b,B];d=np.r_[d,np.sqrt(V@V-B*B)]
            known.add((i,j))
        self.ir=ir;self.ia=ia
        self.knots=np.r_[D.N.v[::3],1.] if knots is None else np.asarray(knots)
        kernel,self.S,self.nm,blocks=bases(D,self.knots,D.N.v,D.N.phi)
        self.kernel=kernel
        self.blocks=[]
        data=[]
        for side,cols in enumerate((ia,len(D.N.phi)-1-ia)):
            self.blocks.append([h[ir*len(D.N.phi)+cols] for h in blocks])
            # Rows have shape (true time, true material point, derivative, coordinate).
            data.append(np.moveaxis(np.asarray(arc[:,:3,:,ir,cols]),(1,2), (2,3)))
        arr=np.stack(data,axis=1)
        assert arr.shape==(1137,2,len(ir),3,3),arr.shape
        x=arr[:,:,:,0]
        u=arr[:,:,:,1]/e[None,None,:,None]
        side=np.array([1.,-1.])[None,:,None,None]
        v=(side*arr[:,:,:,2]-b[None,None,:,None]*u)/d[None,None,:,None]
        self.shape=np.stack((u,v),axis=3)
        self.inject=np.zeros((285,2,len(ir),2,3,3))
        self.inject[:,:,:,:,:,0]=self.shape[::4]
        self.inject[:,:,:,0,:,1]=x[::4]/(D.N.L*e[None,None,:,None])
        self.inject[:,:,:,1,:,1]=-b[None,None,:,None]*self.inject[:,:,:,0,:,1]/d[None,None,:,None]
        self.inject[:,:,:,1,:,2]=side*x[::4]/((D.N.C*(1.-D.N.v[ir])*d)[None,None,:,None])
        self.ntimes=np.unique(np.r_[np.arange(0,285,8),[1,2,3,4,6,10,14,24,32,34,40,86,147,163,167,170,173,176,179,185,205,239,265,284]])
        self.T=np.stack([np.interp(np.arange(285),self.ntimes,z) for z in np.eye(len(self.ntimes))],axis=1)[:,:-1]
        self.nt=self.T.shape[1];self.ns=blocks[0].shape[1]
        self.angle,self.W=stress_matrix(16)
        self.A=np.column_stack((np.ones(16),np.cos(2*self.angle),np.sin(2*self.angle)))
        self.t=np.arange(5)/4.
        self.inv=np.linalg.inv(np.array([[comb(4,j)*s**j*(1-s)**(4-j) for j in range(5)] for s in self.t]))


    def join(self, other):
        assert np.array_equal(self.knots,other.knots)
        assert self.ns==other.ns and np.array_equal(self.ntimes,other.ntimes)
        self.ir=np.r_[self.ir,other.ir]
        self.ia=np.r_[self.ia,other.ia]
        self.shape=np.concatenate((self.shape,other.shape),axis=2)
        self.inject=np.concatenate((self.inject,other.inject),axis=2)
        self.blocks=[[sparse.vstack((a,b),format='csr') for a,b in zip(z,w)]
                     for z,w in zip(self.blocks,other.blocks)]


def stored(D,old,plan,x,records,steps,jets,path):
    base=np.lib.format.open_memmap(path,mode='w+',dtype='float64',
           shape=(71*steps+1,jets,3,len(D.N.v),len(D.N.phi)))
    for i,(_,_,Y,_) in enumerate(position_stream(D,basis(D,old,False),plan,x,records,steps)):
        base[i]=Y[:jets]
    assert i==71*steps
    base.flush()
    return base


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
    D,Y=archive(setup,old,plan,x,160,3,3,'uniform-train.npy',records,16)
    train=CombinedContacts(D,Y)
    del Y,D
    Path('uniform-train.npy').unlink()
    target,i,j=material_grid(setup)
    arc=stored(target,old,plan,x,records,16,3,'sharp-train.npy')
    fine=CombinedContacts(target,arc,train.knots,((i,j),))
    train.join(fine)
    del fine,arc
    Path('sharp-train.npy').unlink()
    knots,pol,score=train.fit()
    del train
    np.savez_compressed('combined-sharp-control.npz',knots=knots,coefficients=pol)
    base=stored(target,old,plan,x,records,4,6,'sharp-held.npy')
    result=dict(score=score,sharp_pair=sharp_pair(target,base,knots,pol,i,j))
    for a in (0.,.25,.5,1.):
        result['near_'+str(a)]=entire(setup,old,plan,x,target,base,knots,pol,a,records)
    del base
    Path('sharp-held.npy').unlink()
    D,Y=archive(setup,old,plan,x,170,4,6,'uniform-held.npy',records,4)
    for a in (0.,.25,.5,1.):
        result['independent_'+str(a)]=entire(setup,old,plan,x,D,Y,knots,pol,a,records)
    Path('combined-sharp-result.json').write_text(json.dumps(result,default=float))


if __name__=='__main__':
    main()
