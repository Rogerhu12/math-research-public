"""Optimize true whole-cap material diffeomorphisms against signed spectral contacts."""
from r940_fit_the_three_physical_metric_components_by_a_single_whole_cap_radial_material_diffeomorphism import *
from r940_true_continuous_direction_prices_for_all_sampled_material_and_physical_times import single
from scipy.optimize import linprog


def make_model(D,base,co):
    knots=np.r_[D.N.v[::6],1.]
    ix=np.arange(0,len(D.N.v),2)
    ia=np.arange(len(D.N.phi));vr=D.N.v[ix];phi=D.N.phi[ia]
    limits=np.r_[[0.]*4,knots[(knots>0)&(knots<.93)][::3],[1.]*4]
    rs=BSpline(limits,np.eye(len(limits)-4),3,extrapolate=False)
    active=np.flatnonzero((limits[:len(limits)-4]<.92)&(np.arange(len(limits)-4)>=3))
    modes=2*np.arange(17);angles=modes[:,None]*phi
    cs=sparse.csr_matrix(np.cos(angles).T);ds=sparse.csr_matrix((-modes[:,None]*np.sin(angles)).T)
    c,d=cutoff(vr);v=rs(vr)[:,active];vd=rs(vr,nu=1)[:,active]
    U=sparse.kron(sparse.csr_matrix(c[:,None]*v),cs,format='csr')
    Uv=sparse.kron(sparse.csr_matrix(d[:,None]*v+c[:,None]*vd),cs,format='csr')
    Ut=sparse.kron(sparse.csr_matrix(c[:,None]*v),ds,format='csr')
    knots_t=np.array([0,2,5,10,16,24,36,52,66,77,83,86,88,92,99,109,123,135,142])
    temporal=np.stack([np.interp(np.arange(143),knots_t,w) for w in np.eye(len(knots_t))],axis=1)
    temporal=temporal[:,:-1]
    banks=[];weights=[]
    for j in range(143):
        P,U0,V0=[np.moveaxis(base[j,k],0,-1)[ix][:,ia] for k in range(3)]
        if np.any(co[2*j]):
            C=co[2*j].reshape(3,4)
            U0=U0+MU*apply_derivative(P,U0,C);V0=V0+MU*apply_derivative(P,V0,C)
        dotp=lambda x,y:np.sum(x*y,axis=-1)
        banks.append([dotp(U0,U0),dotp(U0,V0),dotp(V0,V0)])
    ex,fx,gx=banks[-1];e=np.sqrt(ex);b=fx/e;d=np.sqrt(gx-b*b)
    values=[];gain=1/(1-vr[:,None]);dr=lambda a:np.gradient(a,vr,axis=0,edge_order=2)
    for E,F,G in banks:
        val=normalized(E,F,G,e,b,d);val[...,0]-=1.;values.append(val/MU)
        weights.append([normalized(dr(E),dr(F)-F*gain,dr(G)-2*G*gain,e,b,d),
                        normalized(2*E,F,0*G,e,b,d),
                        normalized(0*E,E*gain*(D.N.L/D.N.C),2*F*gain*(D.N.L/D.N.C),e,b,d)])
    return knots,rs,active,len(modes),temporal,(U,Uv,Ut),np.array(values),np.array(weights)


def pack_poses(a):
    n=a.shape[2]//2+1
    first=a[:,:,:n]
    second=a[:,:,::-1][:,:,:n].copy()
    second[...,2]*=-1
    return np.stack((first,second),axis=1).reshape(2*len(a),*first.shape[1:]).transpose(0,3,1,2)


def evaluate(base,factors,T,spatial,co):
    coeff=T@co
    out=base.copy()
    for j,M in enumerate(spatial):
        field=(M@coeff.T).T.reshape(out.shape[:-1])
        out+=factors[:,j]*field[...,None]
    return pack_poses(out)


def separate(raw,angles,W):
    hi,lo,A,lower,upper=cover(raw,angles,W)
    out=[];tab=raw.reshape(len(raw),3,-1);nr,na=raw.shape[-2:]
    for thresh,list0 in ((2,lower),(1,upper),(0,lower)):
        count=0
        for idx in np.argsort(-list0):
            i,j=np.unravel_index(idx,(nr,na))
            if any(abs(i-a)<=thresh and abs(j-b)<=thresh for _,a,b,_ in out):continue
            low,up,wit=single(tab[:,:,idx],angles,A,hi[:,idx],lo[:,idx],.004)
            out.append((low,int(i),int(j),wit));count+=1
            if count>=12:break
    return all_tangent_price(raw,angles,W,.004),out


def stress_cut(i,j,record,base,factors,T,spatial,reference):
    nr,na=base.shape[1:3];nt=T.shape[1];cols=spatial[0].shape[1]
    const=0.;cost=0.;slices={}
    for sign,t,ang,w in record:
        h=t//2;side=t%2;ax=na-1-j if side else j
        ray=np.array([1.,np.cos(2*ang),(-1 if side else 1)*np.sin(2*ang)])
        val=base[h,i,ax]@ray
        const+=w*sign*val;cost+=w*(1.+(2*MU*val if sign<0 else 0.))
        local=sum((factors[h,k,i,ax]@ray)*M.getrow(i*na+ax) for k,M in enumerate(spatial))
        scale=w*sign*(1+2*MU*reference if sign<0 else 1.)
        for tau in np.flatnonzero(T[h]):
            a=T[h,tau]*scale
            for col,v in zip(local.indices,local.data):
                idx=tau*cols+col;slices[idx]=slices.get(idx,0.)+a*v
    idx=np.fromiter(slices,dtype=np.int64);vec=np.fromiter(slices.values(),dtype=float)/cost
    row=sparse.csr_matrix((vec,(np.zeros(len(idx),dtype=int),idx)),shape=(1,nt*cols))
    return row,const/cost


def solve_common_contacts(raw,factors,T,spatial):
    nt=T.shape[1];ns=spatial[0].shape[1];M=nt*ns
    angles,W=stress_matrix(16);best=np.inf
    current=np.zeros((nt,ns));bestc=current.copy();rows=[];rhs=[]
    # Estimate the largest differential effect of each basis coefficient.
    # Polar scaling and the very short waist intervals have distinct units.
    effects=np.zeros(ns)
    for j,Q in enumerate(spatial):
        magnitude=np.max(abs(factors[:,j]),axis=(0,3)).reshape(-1,1)
        worst=abs(Q).multiply(magnitude).max(axis=0).toarray().ravel()
        effects+=worst
    step=1./np.maximum(1.,effects)
    counts=[2.,3.,4.,5.,6.,8.,10.,12.,14.,16.,18.,20.]
    for it,box in enumerate(counts):
        H=evaluate(raw,factors,T,spatial,current)
        price,contacts=separate(H,angles,W);peak=price['minimax_ppm'][1]
        if peak<best:
            best=peak;bestc=current.copy()
        for val,i,j,w in contacts:
            a,c=stress_cut(i,j,w,raw,factors,T,spatial,val)
            own=float((a@current.ravel())[0])+c
            assert abs(own-val)<.08,(own,val)
            rows.append(a);rhs.append(c)
        A=sparse.vstack(rows,format='csr');use=np.unique(A.indices);B=A[:,use]
        old=bestc.ravel()[use];m=len(use);I=sparse.eye(m,format='csr');zero=sparse.csr_matrix((m,m))
        block=sparse.vstack((sparse.hstack((B,sparse.csr_matrix((len(rows),m)),-np.ones((len(rows),1)))),
                             sparse.hstack((I,-I,sparse.csr_matrix((m,1)))),
                             sparse.hstack((-I,-I,sparse.csr_matrix((m,1))))),format='csr')
        width=np.minimum(.9,box*step[use%ns])
        bounds=[(max(-6.,v-w),min(6.,v+w)) for v,w in zip(old,width)]+[(0.,None)]*m+[(0.,None)]
        result=linprog(np.r_[np.zeros(m),.0004*np.ones(m),1.],A_ub=block,b_ub=np.r_[-np.array(rhs),old,-old],
                       bounds=bounds,method='highs')
        assert result.success,result.message
        print('MATERIAL_CONTACT_MASTER',it,round(float(peak),6),round(float(best),6),len(rows),
              m,round(float(result.x[-1]),6),box,flush=True)
        trial=bestc.copy();trial.ravel()[use]=result.x[:m]
        # A large failed proposal supplies new separating rows, while only
        # the best whole-grid price along its segment is permitted to survive.
        Z0=evaluate(raw,factors,T,spatial,bestc)
        Z1=evaluate(raw,factors,T,spatial,trial)
        basec=bestc.copy();baseval=best;bestfrac=0.
        for alpha in (1.,.25,.0625,.015625,.00390625,.0009765625):
            score=all_tangent_price(Z0+alpha*(Z1-Z0),angles,W,.004)['minimax_ppm'][1]
            if score<best:
                best=score;bestfrac=alpha
        if bestfrac:
            bestc=(1.-bestfrac)*basec+bestfrac*trial
        print('MATERIAL_TRUE_GRID_LINE',it,baseval,best,bestfrac,flush=True)
        current=trial if it%2==0 else bestc.copy()
    # The final proposal must be tested before it may become the accepted field.
    last=all_tangent_price(evaluate(raw,factors,T,spatial,current),angles,W,.004)
    if last['minimax_ppm'][1]<best:bestc=current;best=last['minimax_ppm'][1]
    print('MATERIAL_CONTACT_FIT',float(best),float(np.max(abs(bestc))),flush=True)
    return bestc,best


def minimax_fit(D,base,co):
    knots,rs,active,nm,T,spatial,raw,factors=make_model(D,base,co)
    bestc,best=solve_common_contacts(raw,factors,T,spatial)
    coeff=(T@bestc).reshape(143,len(active),nm)*MU
    pol=np.zeros((143,4,len(knots)-1,nm))
    for k in range(4):
        values=rs(knots[:-1],nu=k)[:,active]/math.factorial(k)
        pol[:,3-k]=np.einsum('ri,tim->trm',values,coeff)
    h=np.diff(knots)[:,None];bound=[]
    for j,(a,b,c,d) in enumerate(pol):
        Dv=np.array((c,c+b*h,c+2*b*h+3*a*h*h))
        Uv=np.array((d,d+c*h/3,d+2*c*h/3+b*h*h/3,d+h*(c+h*(b+a*h))))
        size=np.max(np.sum(abs(Dv),axis=-1))+11.*np.max(np.sum(abs(Uv),axis=-1))+1.e-9
        factor=1/max(1.,20.*size);pol[j]*=factor;bound.append((size,factor))
    print('MATERIAL_CONTACT_FIT',float(best),float(np.max(abs(bestc))),flush=True)
    return knots,pol,np.array(bound)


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
    co=np.zeros((285,12))
    if Path('world-cubic-start.npz').is_file():
        co=np.load('world-cubic-start.npz',allow_pickle=False)['b']
    assert co.shape==(285,12) and np.max(coefficient_budget()@abs(co).ravel())<70.00001
    a,base=recover_positions(setup,old,plan,x,120,6,'material-source.npy')
    knots,splines,limits=minimax_fit(a,base,co)
    sig=hashlib.sha256(splines.astype('<f8').tobytes()).hexdigest()
    print('FITTED_RADIAL_MAPS',sig,float(limits[:,0].max()),float(limits[:,1].min()),flush=True)
    scales=[0.,.25,.5,.8,1.]
    data={'train':scan(a,base,knots,splines,co,scales,'train')}
    order=sorted(scales,key=lambda t:data['train'][str(t)]['minimax_ppm'][1])
    selected=next(t for t in order if t>0)
    del a,base;Path('material-source.npy').unlink()
    a,base=recover_positions(setup,old,plan,x,158,6,'material-unseen.npy')
    data['held']=scan(a,base,knots,splines,co,sorted(set((0.,selected,.12,1.))),'held')
    data.update(selected=selected,spline_sha=sig,derivative_bound=limits[:,0].max())
    np.savez_compressed('material-map.npz',knots=knots,splines=splines)
    Path('physical-material-result.json').write_text(json.dumps(data,default=float))
if __name__=='__main__':main()
