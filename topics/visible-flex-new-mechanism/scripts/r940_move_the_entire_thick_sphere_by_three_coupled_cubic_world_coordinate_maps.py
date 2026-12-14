"""Use honest cubic ambient positions and fit their physical Gram linearization with a global remainder."""
from r940_exchange_all_spatial_contacts_and_continuous_clock_rows_in_the_convex_physical_coordinate_problem import *


def apply_derivative(pos,vec,c):
    square=pos*pos/4
    diag=c[:,0]+square@c[:,1:].T
    return diag*vec+(pos/2)*((pos*vec)@c[:,1:].T)


def ambient_record(T,P,j,eta,atoms):
    plus=np.zeros((285,12));minus=plus.copy();constant=0.;negative=0.;total=0.
    for signed,arc,s,theta in atoms:
        bez=np.array([comb(3,i)*s**i*(1-s)**(3-i) for i in range(4)])
        U=bez@(np.cos(theta)*T[j,arc,:,0]+np.sin(theta)*T[j,arc,:,1])
        X=bez@P[j,arc];sq=U**2
        features=np.empty((3,4))
        features[:,0]=2*sq
        features[:,1:]=sq[:,None]*(X**2)[None,:]/2+(X*U)[:,None]*(X*U)[None,:]
        value=(sq.sum()-1)/MU
        w=signed if signed>0 else -signed/(1+2*MU*eta)
        total+=w;constant+=np.sign(signed)*w*value
        if signed<0:negative+=w*value
        dest=plus if signed>0 else minus
        aa=arc//2
        dest[2*aa:2*aa+3]+=w*np.array([(1-s)**2,2*s*(1-s),s*s])[:,None]*features.ravel()[None,:]
    return ((plus-minus).ravel()/total,minus.ravel()/total,constant/total,negative/total)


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
            c=(quad[j]@bc[a]).reshape(3,4)
            lu=apply_derivative(pos,u,c);lv=apply_derivative(pos,v,c)
            du=2*(lu*u).sum(-1);dv=2*(lv*v).sum(-1)
            cross=(lu*v+lv*u).sum(-1)
            add[:,:,j,0]=(du+dv)/2;add[:,:,j,1]=(du-dv)/2;add[:,:,j,2]=cross
        ctr=np.einsum('ij,xyjk->xyik',inverse,add)+np.einsum('ij,xyjk->xyik',inverse@lower,old)
        if a in (0,103,283):
            for i,j,tcheck in ((shape[0]//2,3,.317),(shape[0]-1,shape[1]-2,.513),(0,0,.723)):
                basis1=lambda n:np.array([comb(n,k)*tcheck**k*(1-tcheck)**(n-k) for k in range(n+1)])
                pos,u,v=np.einsum('k,krc->rc',basis1(3),jets[i,j])
                c=(basis1(2)@bc[a]).reshape(3,4)
                lu=apply_derivative(pos,u,c);lv=apply_derivative(pos,v,c)
                newu=u+MU*lu;newv=v+MU*lv
                el=(newu@newu)/MU-MU*(lu@lu);gl=(newv@newv)/MU-MU*(lv@lv)
                fl=(newu@newv)/MU-MU*(lu@lv)
                ref=np.array([(el+gl)/2-1/MU,(el-gl)/2,fl])
                assert np.max(abs(basis1(14)@ctr[i,j]-ref))<3.e-6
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
            row=ambient_record(jets[None,:,...,1:,:],jets[None,:,...,0,:],0,lo,atom)
            d,m,c,v=row
            # At this query, a dual contact must reproduce its own optimized price.
            own=(c+d@b.ravel())/(1.+2*MU*(v+m@b.ravel()))
            assert abs(lo-own)<.025,(lo,own,idx)
            sel.append((p,lo,atom,row))
    cv=lambda z:float(z/(1.+MU*z))
    return dict(lower=cv(best),upper=cv(max(best,upper.max())),point=sel[0][0],searched=len(checked)),sel


def coefficient_budget():
    template=np.zeros((6,3,4))
    for a in range(3):
        template[a,a,:]=[1.,3.,3.,3.]
        template[3+a,a,:]=1.
        template[3+a,:,1+a]+=2.
    from scipy.sparse import kron
    return kron(eye(285,format='csr'),csr_matrix(template.reshape(6,12)),format='csr')


def master(records,b,upper,stall):
    n=b.size
    d=csr_matrix(np.stack([r[0] for r in records]));m=csr_matrix(np.stack([r[1] for r in records]))
    c=np.asarray([r[2] for r in records]);v=np.asarray([r[3] for r in records])
    bounds=[(-70.,70.)]*n;bounds[-12:]=[(0.,0.)]*12
    I=eye(n,format='csr');Z=csr_matrix((n,n));B=coefficient_budget()
    kn=B.shape[0];K=csr_matrix((kn,n));C=csr_matrix((len(records),n))
    def constraints(eta):return d-2*MU*eta*m,eta*(1+2*MU*v)-c
    # z majorizes |c|; w majorizes the distance to the best complete-grid iterate.
    fixed=vstack((hstack((I,-I,Z)),hstack((-I,-I,Z)),hstack((K,B,K)),
                  hstack((I,Z,-I)),hstack((-I,Z,-I))),format='csr')
    fixedrhs=np.r_[np.zeros(2*n),np.full(kn,70.),b.ravel(),-b.ravel()]
    bounds=bounds+[(0.,70.)]*n+[(0.,140.)]*n
    for improvement in (.42,.20,.09,.035,.012):
        target=upper-improvement/(1.22**min(stall,6))
        rows,rhs=constraints(target);mat=vstack((hstack((rows,C,C)),fixed),format='csr')
        res=linprog(np.r_[np.zeros(2*n),np.ones(n)],A_ub=mat,b_ub=np.r_[rhs,fixedrhs],
                       bounds=bounds,method='highs')
        if res.success:
            new=res.x[:n].reshape(b.shape)
            assert np.max(B@abs(new).ravel())<=70.00001 and not new[-1].any()
            return new,target
        if res.status!=2:raise RuntimeError(res.message)
    return None,upper

def check_features():
    x=np.array((.62,-1.21,.84));v=np.array((.7,.61,-.41))
    c=(np.arange(12)-7.).reshape(3,4)
    def displacement(z):return z*(c[:,0]+(z*z/4)@c[:,1:].T)
    h=1.e-4
    diff=(displacement(x+h*v)-displacement(x-h*v))/(2*h)
    assert np.max(abs(diff-apply_derivative(x,v,c)))<3.e-8
    f=np.empty((3,4));f[:,0]=2*v*v
    f[:,1:]=(v*v)[:,None]*(x*x)[None,:]/2+(x*v)[:,None]*(x*v)[None,:]
    assert abs((f*c).sum()-2*(v@apply_derivative(x,v,c)))<1.e-10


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
    check_features()
    angles,W=stress_matrix(16);test_true_price(angles,W)
    grids=[(154,4),(196,5)]
    worlds=[cache_world(setup,old,plan,x,a,v,'cache-'+str(a)) for a,v in grids]
    records=[];seen=set();b=np.zeros((285,12));bestb=b.copy();best=np.inf;stall=0
    history=[]
    for it in range(10):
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
        print('COUPLED_AMBIENT_POSITION_EXCHANGE',it,measures,'best',best,'records',len(records),flush=True)
        np.savez_compressed('cap-controls-'+str(m)+'.npz',b=bestb)
        Path('axis-scales.json').write_text(json.dumps(bestb.tolist(),separators=(',',':')))
        new,lb=master(records,bestb,best/(1.-MU*best),stall)
        print('COUPLED_AMBIENT_MASTER',it,lb,'previous_trial',eta,flush=True)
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
            print('INDEPENDENT_COUPLED_AMBIENT_POSITION_EXCHANGE',a,v,scale,json.dumps(price),flush=True)
            result[str((a,v,scale))]=price;del bank
        del world;Path('unseen-world.npy').unlink()
    Path('weak-cap-'+str(m)+'.json').write_text(json.dumps(dict(history=history,held=result)))
if __name__=='__main__':main()
