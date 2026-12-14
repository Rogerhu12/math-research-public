"""Transport all physical cap positions from one genuine symmetric middle metric."""
from r940_combine_full_physical_position_fields_across_time_against_one_metric_on_the_macro_motion import *
from scipy.linalg import cho_factor, cho_solve


def squarej(x):
    return prod(x,x)


def transport_basis(base,previous=None):
    # Smooth material functions of the same fixed midpoint position extend
    # through both caps and all three mirrors. The factors use true two-jets.
    old,first=make_fields(base,None if previous is None else previous[0])
    mid=base[142]
    scalar=[mid[:,j]/1.5 for j in range(3)]
    windows=[squarej(a) for a in scalar]
    one=np.zeros_like(scalar[0]);one[0]=1.
    windows=[one]+windows
    data=[];trans=[]
    for c,src in enumerate(old):
        count=len(src)
        raw=np.stack([prod(field,w) for field in src for w in windows])
        if previous is None:
            sample=raw[:,1:3,::4,::4].reshape(len(raw),-1)
            u,s,_=np.linalg.svd(sample,full_matrices=False)
            keep=min(32,int(np.sum(s>.0001*s[0])))
            T=(u[:,:keep]/s[:keep]*np.sqrt(sample.shape[1])).T
        else:T=previous[1][c]
        G=(T@raw.reshape(len(raw),-1)).reshape(len(T),*raw.shape[1:])
        if c<2:assert np.abs(G[:,0,0,0 if c==0 else -1]).max()<1.e-6
        data.append(G);trans.append(T)
        del raw
    return data,(first,trans)


def position(base,j,fields,co):
    Z=base[j].copy()
    for c,(a,F) in enumerate(zip(np.split(co,np.cumsum([len(U) for U in fields])[:-1]),fields)):
        Z[:,c]+=(a@F.reshape(len(F),-1)).reshape(F.shape[1:])*1.e-6
    return Z


def normalized(Y,H):
    e,f,g=H[:3];b=f/e;root=np.sqrt(e);w=np.sqrt(g-f*b)
    U=Y[1]/root;V=(Y[2]-b*Y[1])/w
    return U,V


def errs(U,V):
    a=dot(U,U)-1.;b=dot(U,V);c=dot(V,V)-1.
    return 1.e6*np.stack((a,b,c))


def spec(X):
    return np.abs((X[0]+X[2])/2)+np.hypot((X[0]-X[2])/2,X[1])


def curvature(Y):
    e,f,g=gram(Y);b=f/e;z=g-f*b
    N=np.cross(Y[1],Y[2],axis=0);N/=np.sqrt(dot(N,N))
    A,M,C=[dot(N,W) for W in Y[3:]]
    a=A/e;m=(M-b*A)/np.sqrt(e*z);c=(C-2*b*M+b*b*A)/z
    tr=.5*(a+c);k=tr+np.where(tr>=0.,1.,-1.)*np.hypot(.5*(a-c),m)
    theta=np.arctan2(2*m,a-c)/2+np.where(tr<0,np.pi/2,0.)
    return k,theta,N,e,f,g


def solve_step(base,j,F,H,prior,prev,rate,mesh):
    Uo,Vo=normalized(prev,H)
    olderr=errs(Uo,Vo)
    e,f,g=H[:3];b=f/e;root=np.sqrt(e);w=np.sqrt(g-b*f)
    start=prior.copy();costs=[]
    for step in range(2):
        Z=position(base,j,F,prior)
        U,V=normalized(Z,H)
        # Exact polarization in the fixed target frame.
        up,vp=(U+Uo)/2,(V+Vo)/2;du=U-Uo;dv=V-Vo
        inc=1.e6*np.stack((2*dot(up,du),dot(up,dv)+dot(vp,du),2*dot(vp,dv)))
        rhs=inc+rate*olderr
        assert np.abs(inc+olderr-errs(U,V)).max()<.0002
        res=spec(rhs)
        far=np.argpartition(-res.ravel(),100)[:100];indices=np.unique(np.r_[mesh,far])
        rr,ss=np.unravel_index(indices,res.shape)
        A=U[:,rr,ss];B=V[:,rr,ss]
        matrix=[[],[],[]]
        for c,field in enumerate(F):
            P=field[:,1,rr,ss].T/root[rr,ss,None]
            Q=(field[:,2,rr,ss].T-b[rr,ss,None]*field[:,1,rr,ss].T)/w[rr,ss,None]
            for a,v in zip(matrix,(2*A[c,:,None]*P,A[c,:,None]*Q+B[c,:,None]*P,2*B[c,:,None]*Q)):
                a.append(v)
        design=[np.concatenate(c,axis=1) for c in matrix]
        weight=.12+.88*np.minimum(1.,res[rr,ss]/max(.4,res.max()))**2
        M=sum(B.T@(B*weight[:,None]) for B in (design[0],np.sqrt(2)*design[1],design[2]))
        v=-sum(B.T@(weight*p) for B,p in zip(design,(rhs[0,rr,ss],2*rhs[1,rr,ss],rhs[2,rr,ss])))
        # Penalize the speed increment, not the position measured from zero.
        M+=np.eye(len(prior))*.025
        v-=.025*(prior-start)
        k,ang,N,ee,ff,gg=curvature(Z)
        foc=.298672*np.abs(k);idx=np.argpartition(-foc.ravel(),80)[:80]
        a,q=np.unravel_index(idx,foc.shape);u=Z[1][:,a,q];v2=Z[2][:,a,q]
        p=ff[a,q]/ee[a,q];zz=gg[a,q]-ff[a,q]*p
        st=np.sin(ang[a,q]);ct=np.cos(ang[a,q])
        ca=ct/np.sqrt(ee[a,q])-p*st/np.sqrt(zz);sa=st/np.sqrt(zz);T=u*ca+v2*sa
        Y=Z[3][:,a,q]*ca*ca+2*Z[4][:,a,q]*ca*sa+Z[5][:,a,q]*sa*sa
        lv=(np.sum(v2*Y,axis=0)-p*np.sum(u*Y,axis=0))/zz;lu=(np.sum(u*Y,axis=0)-ff[a,q]*lv)/ee[a,q]
        pp=[]
        for c,field in enumerate(F):
            Fu,Fv=field[:,1,a,q],field[:,2,a,q]
            cov=field[:,3,a,q]*ca**2+2*field[:,4,a,q]*ca*sa+field[:,5,a,q]*sa**2-Fu*lu-Fv*lv
            pp.append((.298672*np.sign(k[a,q])*(N[c,a,q]*cov-2*k[a,q]*T[c]*(Fu*ca+Fv*sa))).T)
        C=np.concatenate(pp,axis=1)
        penalty=(.99989-foc[a,q])*1e6
        scale=1/np.maximum(1e-6,np.sqrt(M.diagonal()))
        def linear(M,v):
            Ch=cho_factor(M*scale[:,None]*scale[None,:]+1e-8*np.eye(len(scale)))
            return scale*cho_solve(Ch,scale*v)
        dc=linear(M,v)
        for ww in (.2,2.,12.):
            active=C@dc>penalty
            if active.any():
                P=C[active];dc=linear(M+ww*(P.T@P),v+ww*P.T@penalty[active])
        def test(factor):
            trial=position(base,j,F,prior+factor*dc)
            p=spec(errs(*normalized(trial,H))-(1-rate)*olderr)
            k=curvature(trial)[0]
            return p.max()+.012*np.sqrt(np.mean(p*p))+2.5e5*max(0.,.298672*np.abs(k).max()-.99996)
        opts=(0.,.20,.50,.80,1.)
        scores=[test(t) for t in opts]
        t=opts[int(np.argmin(scores))]
        prior=prior+t*dc
    return prior,position(base,j,F,prior)


def test_clock(base,D,F,coef,phase):
    H=raw_model(base[142],D);out=[];baseprice=[]
    for j in range(143):
        Z=position(base,j,F,coef[j])
        out.append(shape(Z,base[142],H,D))
        baseprice.append(shape(base[j],base[142],H,D))
    for tag,recs in (('OLD',baseprice),('NEW',out)):
        peaks=np.array([r['max_ppm'] for r in recs])
        print('ACTUAL_TRANSPORT',phase,tag,'max',peaks.max(),'arg',peaks.argmax(),
              'initial',peaks[0],'mean',peaks.mean(),'max_focal',max(p['focus'] for p in recs),
              'steps_at_most_1ppm',int(np.sum(peaks<=1.)),'samples',peaks[::16].tolist(),flush=True)
    return dict(original=baseprice,corrected=out)


def main():
    cfg,af=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
    setup=Files(cfg,af);plan=[]
    for filename in sys.argv[3:6]:plan.extend(json.loads(Path(filename).read_text()))
    raw=np.load('lifted-pressure.npz',allow_pickle=False)['x']
    assert hashlib.sha256(raw.astype('<f8').tobytes()).hexdigest()=='5104762fbc49e079f61bc4bfadbf184415fd3d77f9badbbc4a0fc6083cfa0566'
    x=np.zeros((143,raw.shape[1]));x[::2]=raw;x[1::2]=.5*(raw[1:]+raw[:-1])
    ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
    fine=sorted(set(ids+[int((i+j)//2) for i,j in zip(ids,ids[1:]) if j-i>2]))
    old=dict(knots=[setup.sites[i] for i in fine],angular=40)
    rate=float(sys.argv[6])
    D,base=recover_positions(setup,old,plan,x,96,3,'velocity-training.npy')
    F,T=transport_basis(base)
    coef=np.zeros((143,sum(len(s) for s in F)));Z=base[142].copy()
    H=raw_model(Z,D)
    v,t=np.indices(H[0].shape);nodes=np.flatnonzero((((v%4)==0)&((t%4)==0))|((v==0)&((t%3)==0)))
    for j in range(141,-1,-1):
        coef[j],Z=solve_step(base,j,F,H,coef[j+1],Z,rate,nodes)
        if j%15==0:
            p=shape(Z,base[142],H,D)
            print('VELOCITY_STEP',rate,j,p['max_ppm'],p['focus'],np.linalg.norm(coef[j]-coef[j+1]),flush=True)
    ans={'training':test_clock(base,D,F,coef,'FIT')}
    del D,base,F,Z
    D,base=recover_positions(setup,old,plan,x,172,5,'velocity-independent.npy')
    F,_=transport_basis(base,T)
    ans['independent']=test_clock(base,D,F,coef,'INDEPENDENT')
    stem=sys.argv[6]
    np.savez_compressed('cap-controls-'+stem+'.npz',co=coef,**{'a'+str(i):v for i,v in enumerate(T[0])},
                        **{'b'+str(i):v for i,v in enumerate(T[1])})
    Path('weak-cap-'+stem+'.json').write_text(json.dumps(ans,default=int))
if __name__=='__main__':main()
