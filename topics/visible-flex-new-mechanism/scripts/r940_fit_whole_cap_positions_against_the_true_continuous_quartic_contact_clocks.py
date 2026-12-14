"""Exchange continuous-time physical contact rows on the eleven-patch sphere."""
from r940_fit_three_coordinate_amplitudes_using_interior_times_and_every_quarter_of_the_actual_complete_motion import *


def working_sites(D, archive):
    angle, W = stress_matrix(16)
    na = len(D.N.phi)//2+1
    u,v = (np.moveaxis(archive[-1,k,:,:,:na],0,-1) for k in (1,2))
    e = np.linalg.norm(u,axis=-1); b=(u*v).sum(-1)/e; d=np.sqrt((v*v).sum(-1)-b*b)
    rows = np.lib.format.open_memmap('contact-screen.npy',mode='w+',dtype='float32',
                                      shape=(2*len(archive),3,len(e),na))
    for t,Y in enumerate(archive):
        u,v=(np.moveaxis(Y[k],0,-1) for k in (1,2))
        for side in (0,1):
            rows[2*t+side]=whitened(u,v,e,b,d,side,na)
    _,_,_,lo,hi=cover(rows,angle,W)
    points=[]
    for count,tab,sep in ((48,lo,2),(20,hi,1),(16,lo,0)):
        n=0
        for idx in np.argsort(-tab):
            i,j=map(int,np.unravel_index(idx,e.shape))
            if any(max(abs(i-r),abs(j-c))<=sep for r,c in points):continue
            points.append((i,j));n+=1
            if n==count:break
    del rows;Path('contact-screen.npy').unlink()
    rr,aa=np.array(points).T
    return rr,aa,e[rr,aa],b[rr,aa],d[rr,aa]


class ClockContacts:
    def __init__(self,D,arc):
        ir,ia,e,b,d=working_sites(D,arc)
        self.ir=ir;self.ia=ia
        self.knots=np.r_[D.N.v[::3],1.]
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

    def bank(self,co):
        coeff=self.T@co
        arrays=[]
        for side,blocks in enumerate(self.blocks):
            fields=np.stack([np.asarray(op@coeff.T).T for op in blocks],axis=-1)
            arrays.append(fields.reshape(285,len(self.ir),3,3))
        field=np.stack(arrays,axis=1)
        change=np.sum(self.inject*field[:,:,:,None,:,:],axis=-1)
        Q=(1-self.t)[None,:,None,None,None,None]*change[:-1,None]+self.t[None,:,None,None,None,None]*change[1:,None]
        ids=4*np.arange(284)[:,None]+np.arange(5)
        X=self.shape[ids]+MU*Q
        ctl=np.einsum('ij,tjskna->tiskna',self.inv,X)
        self.tangents=ctl
        gram=np.zeros((284,9,2,len(self.ir),3))
        for i in range(5):
            for j in range(5):
                u,v=ctl[:,i,:,:,0],ctl[:,i,:,:,1];y,z=ctl[:,j,:,:,0],ctl[:,j,:,:,1]
                a=(u*y).sum(-1);b=.5*((u*z).sum(-1)+(v*y).sum(-1));c=(v*z).sum(-1)
                gram[:,i+j]+=comb(4,i)*comb(4,j)/comb(8,i+j)*np.stack((.5*(a+c),.5*(a-c),b),axis=-1)
        gram[...,0]-=1.
        return (gram/MU).transpose(0,2,1,4,3).reshape(568,9,3,len(self.ir))

    def costs(self,co,with_rows):
        bank=self.bank(co)
        raw=bank.reshape(-1,3,len(self.ir),1)
        _,_,_,lower,upper=cover(raw,self.angle,self.W)
        best=-np.inf;contacts=[]
        for k in np.argsort(-upper):
            if len(contacts)>=(18 if with_rows else 1) and upper[k]<=best+.003:break
            val,ub,atoms=at_point(bank[:,:,:,k],self.angle,self.A,.002,active=True)
            best=max(best,ub);contacts.append((val,int(k),atoms))
        return best,contacts

    def row(self,site,atoms):
        coeffs={}
        for weight,link,s,ang in atoms:
            t,side=divmod(link,2)
            ww=np.array([comb(4,i)*s**i*(1-s)**(4-i) for i in range(5)])
            ray=np.array([np.cos(ang),np.sin(ang)])
            tangent=np.einsum('i,ina,n->a',ww,self.tangents[t,:,side,site],ray)
            for end,frac in ((t,1.-s),(t+1,s)):
                if frac==0:continue
                df=np.einsum('n,nag,a->ag',ray,self.inject[end,side,site],2*weight*frac*tangent)
                space=sum(op.getrow(site)*a for op,a in zip(self.blocks[side],df.ravel()))
                for ti in np.flatnonzero(self.T[end]):
                    c=self.T[end,ti]
                    for j,x in zip(space.indices,space.data):
                        col=int(ti*self.ns+j);coeffs[col]=coeffs.get(col,0.)+c*x
        j=np.fromiter(coeffs,dtype=int);v=np.fromiter(coeffs.values(),dtype=float)
        return sparse.csr_matrix((v,(np.zeros_like(j),j)),shape=(1,self.nt*self.ns))

    def fit(self):
        co=np.zeros((self.nt,self.ns));rows=[];bounds=[];best,contacts=self.costs(co,True)
        baseline=best
        print('CONTACT_CLOCK_INITIAL',baseline,[(self.ir[k],self.ia[k],v) for v,k,_ in contacts[:12]],flush=True)
        for it in range(getattr(self, "iterations", 9)):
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
            w=np.minimum(getattr(self, "coefficient_limit", .15),
                         getattr(self, "step_scale", 1.)*(.3+.12*it)/limits)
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
        fields=(self.T@co).reshape(285,3,self.S.shape[1],self.nm)*MU
        pol=np.zeros((285,3,4,len(self.knots)-1,self.nm))
        for j in range(4):
            r=self.kernel(self.knots[:-1],nu=j)@self.S/math.factorial(j)
            pol[:,:,3-j]=np.einsum('ki,taim->takm',r,fields)
        return self.knots,pol,best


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
    knots,poly,score=ClockContacts(D,Y).fit()
    np.savez_compressed('quarter-position-field.npz',knots=knots,coefficients=poly)
    del Y; Path('working-quart.npy').unlink()
    D,Y=archive(setup,old,plan,x,170,4,6,'held-quart.npy',records)
    held=evaluate_quarters(D,Y,knots,poly)
    eligible=[float(k) for k,a in held.items() if float(k)>0 and a['focal']<1 and a['maxmove']<.00005]
    result=dict(held=held,working_fit=score)
    if eligible:
        chosen=min(eligible,key=lambda a:held[str(a)]['price'][1]); result['selected']=chosen
        for amount in sorted(set((0.,.12,.5,chosen))):
            result['clock_'+str(amount)]=entire(setup,old,plan,x,D,Y,knots,poly,amount,records)
    Path('quarter-position-check.json').write_text(json.dumps(result,default=float))

if __name__=='__main__':main()
