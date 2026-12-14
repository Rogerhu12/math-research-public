"""Whole-sphere position secants and one common metric at every physical clock."""
from r940_price_all_143_physical_times_after_signed_parity_updates_to_the_same_complete_cap import *
from scipy.linalg import svd
from scipy.optimize import linprog
from scipy.sparse import coo_matrix

ANCHORS=(0,1,5,13,25,39,50,65,71,79,92,103,114,128,140)
CLOCKS=np.array([0,5,12,23,35,49,63,75,86,97,110,123,136,142])


def recover_positions(setup,legacy,plan,x,angular,radial,name):
    D=Domain(setup,setup.sites,angular,radial)
    V=basis(D,legacy,False)
    arr=None
    for j,(_,_,Y,_) in enumerate(corrected(D,V,plan,x,2)):
        if arr is None:
            arr=np.lib.format.open_memmap(name,mode='w+',dtype='float64',shape=(143,*Y.shape))
        arr[j]=Y
    assert j==142
    arr.flush()
    return D,arr


def make_fields(base,transforms=None):
    mid=base[142]
    fields=[];output=[]
    for c in range(3):
        end=0 if c==0 else -1
        ratios=np.array([base[i,0,c,0,end]/mid[0,c,0,end] if c<2 else 1. for i in ANCHORS])
        raw=np.stack([base[i,:,c]-r*mid[:,c] for i,r in zip(ANCHORS,ratios)])
        if transforms is None:
            sample=np.ascontiguousarray(raw[:,1:3,::6,::6]).reshape(len(ANCHORS),-1)
            U,s,_=svd(sample,full_matrices=False,check_finite=False)
            keep=s>s[0]*1.e-6
            T=(U[:,keep]/s[keep]*np.sqrt(sample.shape[1])).T
        else:
            T=transforms[c]
        field=(T@raw.reshape(len(ANCHORS),-1)).reshape(len(T),*raw.shape[1:])
        if c<2:
            assert np.abs(field[:,0,0,end]).max()<1e-7
        fields.append(field)
        output.append(T)
    return fields,output


def corrections(fields,co):
    offsets=np.cumsum([len(g) for g in fields])
    moves=[]
    for idx,pars in enumerate(co):
        V=np.stack([x@M.reshape(len(M),-1) for M,x in zip(fields,np.split(pars,offsets[:-1]))])
        V=V.reshape(3,*fields[0].shape[1:]).swapaxes(0,1)*1.e-6
        if idx==len(co)-1:
            V=.5*(V+swap(V))
        assert np.abs(V[0,:,0,[0,-1]]).max()<1.e-10
        moves.append(V)
    return moves


def current(base,moves,j):
    return base[j]+interpolate(j,CLOCKS,moves)


def full_test(base,moves,D,tag):
    ref=base[142]
    layers=[(CLOCKS,moves,1.)]
    H=actual_center(base,layers,raw_model(ref,D),32)
    all_prices,_,summary=scan(base,layers,ref,H,D)
    print(tag,json.dumps(summary),flush=True)
    return H,summary,all_prices


def worst_points(base,moves,H,n):
    e,f,g=H[:3]
    b=f/e;w=np.sqrt(g-f*b);s=np.sqrt(e)
    worst=np.zeros(e.shape)
    for j in range(143):
        Y=current(base,moves,j)
        P=Y[1]/s;Q=(Y[2]-b*Y[1])/w
        a=dot(P,P)-1;c=dot(Q,Q)-1;o=dot(P,Q)
        val=(np.abs((a+c)/2)+np.hypot((a-c)/2,o))*1e6
        worst=np.maximum(worst,np.maximum(val,val[:,::-1]))
    half=worst[:,:worst.shape[1]//2+1].copy()
    points=[]
    for i in range(n):
        a,j=np.unravel_index(half.argmax(),half.shape)
        points.append((a,j))
        half[max(0,a-2):a+3,max(0,j-2):j+3]=-np.inf
    return points


def clock_terms(j):
    k=np.searchsorted(CLOCKS,j)
    if CLOCKS[k]==j:return [(k,1.)]
    s=(j-CLOCKS[k-1])/(CLOCKS[k]-CLOCKS[k-1])
    return [(k-1,1-s),(k,s)]


def linear_step(base,moves,fields,H,points,trust,audit):
    count=sum(len(x) for x in fields)
    bound=len(CLOCKS)*count
    num_vars=bound+3*len(points)+1
    row=[];col=[];data=[];rhs=[]
    e,f,g=H[:3]
    nt=32
    t=np.arange(nt)*np.pi/nt
    cv,sv=np.cos(t),np.sin(t)
    # Keep the two largest and the two smallest physical values of each
    # fixed tangent direction. New clocks and directions enter at each update.
    bank=[np.concatenate([field[:,k] for field in fields]) for k in (1,2)]
    comp=np.repeat(np.arange(3),[len(field) for field in fields])
    coef_id=np.arange(count)
    # The middle control is made even before any multiplication with true tangents.
    def column_derivative(P,V,ci,a,theta,reflected):
        result=np.empty(count)
        offsets=np.cumsum([0]+[len(x) for x in fields])
        other=V.shape[-1]-1-theta
        for c,field in enumerate(fields):
            cc=(1,0,2)[c]
            value=P[c]*(ci[0]*field[:,1,a,theta]+ci[1]*field[:,2,a,theta])
            if reflected:
                value=.5*(value+P[cc]*(ci[0]*field[:,1,a,other]-ci[1]*field[:,2,a,other]))
            result[offsets[c]:offsets[c+1]]=2*value
        return result
    for pi,(a,theta) in enumerate(points):
        mb=f[a,theta]/e[a,theta]
        A=cv/np.sqrt(e[a,theta])-mb*sv/np.sqrt(g[a,theta]-mb*f[a,theta])
        B=sv/np.sqrt(g[a,theta]-mb*f[a,theta])
        vals=np.zeros((286,nt));first=[]
        # Read only the two jets needed at these two points. The full Hessians
        # enter the actual focal retests after the linear solve.
        for jj in range(143):
            terms=clock_terms(jj)
            for side in range(2):
                q=theta if not side else e.shape[1]-1-theta
                U=base[jj,1,:,a,q].copy();V=base[jj,2,:,a,q].copy()
                for k,v in terms:
                    U+=v*moves[k][1,:,a,q]
                    V+=v*moves[k][2,:,a,q]
                W=U[:,None]*A+(1-2*side)*V[:,None]*B
                i=2*jj+side
                vals[i]=(np.sum(W*W,axis=0)-1)*1e6
                first.append(W)
        for sign in (1,-1):
            active=np.argpartition(-sign*vals,2,axis=0)[:2]
            for l in range(nt):
                for i in active[:,l]:
                    jj,side=divmod(int(i),2)
                    q=theta if not side else e.shape[1]-1-theta
                    P=first[i][:,l];aa,bb=A[l],(1-2*side)*B[l]
                    deriv=2*P[comp]*(aa*bank[0][:,a,q]+bb*bank[1][:,a,q])
                    krow=len(rhs)
                    for k,v in clock_terms(jj):
                        if k==len(CLOCKS)-1:
                            der=column_derivative(P,base[jj],(aa,bb),a,q,True)
                        else:der=deriv
                        row.extend([krow]*count);col.extend(k*count+coef_id);data.extend(sign*v*der)
                    row.extend([krow]*4);col.extend([bound+3*pi+i0 for i0 in range(3)]+[num_vars-1])
                    data.extend([-sign,-sign*np.cos(2*t[l]),-sign*np.sin(2*t[l]),-1.])
                    rhs.append(-sign*vals[i,l])
    A=coo_matrix((data,(row,col)),shape=(len(rhs),num_vars)).tocsr()
    obj=np.zeros(num_vars);obj[-1]=1.
    solution=linprog(obj,A_ub=A,b_ub=rhs,bounds=[(-trust,trust)]*bound+[(-45.,45.)]*(num_vars-bound-1)+[(0.,None)],method='highs')
    if not solution.success:raise RuntimeError(solution.message)
    print('CONTACT_DIRECTION',audit,len(rhs),num_vars,solution.fun,flush=True)
    return solution.x[:bound].reshape(len(CLOCKS),count)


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
    results={}
    D,base=recover_positions(setup,old,plan,x,112,3,'training.npy')
    fields,T=make_fields(base)
    co=np.zeros((len(CLOCKS),sum(len(x) for x in fields)))
    moves=corrections(fields,co)
    H,summary,_=full_test(base,moves,D,'ORIGINAL_TRAINING')
    for index,trust in enumerate((1.5,1.25,.9)):
        points=worst_points(base,moves,H,70)
        dc=linear_step(base,moves,fields,H,points,trust,index)
        candidates=[]
        for scale in (.12,.4,.75,1.):
            trial=corrections(fields,co+scale*dc)
            h,s,_=full_test(base,trial,D,'NONLINEAR_TRAINING_'+str(index)+'_'+str(scale))
            if s['worst_focal']<.99995:
                candidates.append((s['peak'],scale,h,s))
            del trial
        if not candidates:continue
        val,sc,h,s=min(candidates,key=lambda x:x[0])
        if val>=summary['peak']:continue
        co+=sc*dc;H,summary=h,s;moves=corrections(fields,co)
    print('FROZEN_CONTROLS',co.tolist(),flush=True)
    del fields,moves,base,D,H
    D,base=recover_positions(setup,old,plan,x,196,5,'retest.npy')
    fields,_=make_fields(base,T)
    zero=corrections(fields,np.zeros_like(co))
    H0,before,_=full_test(base,zero,D,'INDEPENDENT_ORIGINAL')
    moves=corrections(fields,co)
    Hf,after,_=full_test(base,moves,D,'INDEPENDENT_CHANGED')
    fixed,_,rep=scan(base,[(CLOCKS,moves,1.)],base[142],H0,D)
    print('INDEPENDENT_ORIGINAL_TARGET',rep,flush=True)
    np.savez_compressed('cap-controls-'+str(m)+'.npz',co=co,clocks=CLOCKS,anchors=ANCHORS,
                        **{'transform_'+str(i):v for i,v in enumerate(T)})
    Path('weak-cap-'+str(m)+'.json').write_text(json.dumps(dict(before=before,after=after,original_target=rep,training=summary),
                                                               default=int))
if __name__=='__main__':main()
