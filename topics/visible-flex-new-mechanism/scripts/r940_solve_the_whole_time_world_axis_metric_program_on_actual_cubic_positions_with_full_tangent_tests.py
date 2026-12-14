"""Optimize three real world-axis scales jointly with material comparison tensors on whole time intervals."""
from r940_move_physical_positions_against_the_true_continuous_time_and_direction_stresses_of_every_link import *

AXIS_BUDGET=145.
MU=1.e-6


def original_controls(T):
    m=np.empty(T.shape[:-3]+(7,3,3))
    base=np.empty(T.shape[:-3]+(7,3))
    for k in range(7):
        u=np.zeros(T.shape[:-3]+(3,));v=u.copy();w=u.copy()
        for j in range(max(0,k-3),min(3,k)+1):
            l=k-j
            weight=comb(3,j)*comb(3,l)/comb(6,k)
            u+=weight*T[...,j,0,:]*T[...,l,0,:]
            v+=weight*T[...,j,1,:]*T[...,l,1,:]
            w+=weight*T[...,j,0,:]*T[...,l,1,:]
        m[...,k,:,:]=np.stack(((u+v)/2,(u-v)/2,w),axis=-1)
        base[...,k,:]=m[...,k,:,:].sum(axis=-2)
        base[...,k,0]-=1.
    return base/MU,m


def scaled_control(base,axis,b):
    # b has one quadratic Bernstein triple per physical arc in ppm of squared scale.
    out=np.zeros(base.shape[:-2]+(9,3))
    for k in range(9):
        for j in range(max(0,k-2),min(6,k)+1):
            l=k-j;weight=comb(6,j)*comb(2,l)/comb(8,k)
            out[...,k,:]+=weight*(base[...,j,:]+np.einsum('...ai,...a->...i',axis[...,j,:,:],b[...,l,:]))
    return out


def betas(b):
    return np.repeat(b[2*np.arange(142)[:,None]+np.arange(3)[None,:]],2,axis=0)


def assemble_record(T,j,eta,atoms):
    plus=np.zeros((285,3));minus=plus.copy();constant=0.;negative=0.;total=0.
    for signed,arc,s,theta in atoms:
        c=np.cos(theta);d=np.sin(theta)
        bez=np.array([comb(3,i)*s**i*(1-s)**(3-i) for i in range(4)])
        U=bez@(c*T[j,arc,:,0]+d*T[j,arc,:,1])
        squares=U*U;val=(squares.sum()-1.)/MU
        a=arc//2
        weight=signed if signed>0 else -signed/(1.+2*MU*eta)
        total+=weight
        if signed<0:negative+=weight*val
        constant+=np.sign(signed)*weight*val
        dest=plus if signed>0 else minus
        dest[2*a:2*a+3]+=weight*np.array([(1-s)**2,2*s*(1-s),s*s])[:,None]*squares
    return ((plus-minus).ravel()/total,minus.ravel()/total,constant/total,negative/total)


def candidates_each_grid(bank,angles,W,target=2.5):
    # Use the actual interior quarter and end times as a cheap spatial order.
    n=bank.shape[-2:];ratio=[comb(6,j)/64 for j in range(7)]
    mid=np.zeros_like(bank[:,0])
    for j,r in enumerate(ratio):mid+=r*bank[:,j]
    real=np.concatenate([bank[:,0],mid,bank[:,-1]],axis=0)
    hi,lo,A,lower,upper=cover(real,angles,W)
    del real,mid
    eps=lower.max();sites=[];used=set()
    coverupper=cover(bank.reshape(-1,3,*n),angles,W)[-1]
    ranked=[]
    for k in np.argsort(-coverupper):
        if coverupper[k]<eps-target:break
        a,p=np.unravel_index(k,n)
        val,up,unused=at_point(bank[:,:,:,a,p],angles,A,.007,True)
        ranked.append((val,int(a),int(p)));eps=max(eps,val)
    ranked.sort(reverse=True)
    for radius,cap in ((2,60),(1,60),(0,90)):
        added=0;skip=set()
        for eta,a,p in ranked:
            if eta<eps-target:break
            if (a,p) in skip or (a,p) in used:continue
            sites.append((a,p));used.add((a,p));added+=1
            skip.update((a+i,p+j) for i in range(-radius,radius+1) for j in range(-radius,radius+1))
            if added==cap:break
    print('WHOLE_TIME_AXIS_SITES',len(sites),eps,sites[:5],flush=True)
    return sites


def fixed_share_solve(T,angles,records_limit=24):
    raw,ax=original_controls(T)
    A=np.stack((np.ones(len(angles)),np.cos(2*angles),np.sin(2*angles)),axis=1)
    count=285*3;bounds=[(-AXIS_BUDGET,AXIS_BUDGET)]*count
    # Both ends and the first physical link and its exchanged terminal copy are exactly unchanged.
    bounds[:15]=[(0.,0.)]*15;bounds[-3:]=[(0.,0.)]*3
    eye0=eye(count,format='csr');seen=set();records=[]
    best=np.inf;b=np.zeros((285,3));bestb=b.copy();stalled=0
    for it in range(records_limit):
        current=scaled_control(raw,ax,betas(b)[None])
        selected=[]
        for j,poly in enumerate(current):
            lo,up,atoms=at_point(poly,angles,A,.003,True)
            selected.append((lo,j,up,atoms))
        peak=max(item[2] for item in selected)
        if peak<best-1.e-7:best=peak;bestb=b.copy();stalled=0
        else:stalled+=1
        for lo,j,up,atoms in sorted(selected,reverse=True):
            if lo<peak-3.:break
            key=(j,tuple((arc,round(s,6),round(t,5),round(v,6)) for v,arc,s,t in atoms))
            if key in seen:continue
            seen.add(key);records.append(assemble_record(T,j,lo,atoms))
        print('FULL_CLOCK_WORLD_AXES',it,'eta',peak,'best',best,'cuts',len(records),'max_squared_scale_ppm',abs(b).max(),flush=True)
        first=csr_matrix(np.stack([q[0] for q in records]));second=csr_matrix(np.stack([q[1] for q in records]))
        const=np.array([q[2] for q in records]);neglow=np.array([q[3] for q in records])
        low,high=0.,best
        for repeat in range(12):
            goal=(low+high)/2
            rows=first-2*MU*goal*second;rhs=goal*(1+2*MU*neglow)-const
            res=linprog(np.zeros(count),A_ub=rows,b_ub=rhs,bounds=bounds,method='highs')
            if res.success:high=goal
            elif res.status==2:low=goal
            else:raise RuntimeError(res.message)
        if best-low<.018:break
        target=max(high+.025,best-min(.60,.37*(best-low))/(1.5**min(5,stalled)))
        target=min(target,best)
        rows=first-2*MU*target*second;rhs=target*(1+2*MU*neglow)-const
        mat=vstack((hstack((rows,csr_matrix((rows.shape[0],count)))),hstack((eye0,-eye0)),
                    hstack((-eye0,-eye0))),format='csr')
        res=linprog(np.r_[np.zeros(count),np.ones(count)],A_ub=mat,b_ub=np.r_[rhs,bestb.ravel(),-bestb.ravel()],
            bounds=bounds+[(0.,2*AXIS_BUDGET)]*count,method='highs')
        if not res.success:break
        b=res.x[:count].reshape(285,3)
        if np.max(abs(bestb-b))<1.e-6:break
    return bestb


def actual_scaled_bank(D,old,plan,x,h,b,path):
    n=len(D.N.phi)//2+1;E,F,H=[q[:,:n] for q in h[:3]]
    B=F/E;root=np.sqrt(E);vv=np.sqrt(H-F*B)
    result=np.lib.format.open_memmap(path,mode='w+',dtype='float32',shape=(284,9,3,*E.shape))
    ts=np.arange(4)/3.;mat=np.array([[comb(3,j)*t**j*(1-t)**(3-j) for j in range(4)] for t in ts])
    inv=np.linalg.inv(mat);samples=[];idx=0
    for i,t,Y,unused in corrected(D,basis(D,old,False),plan,x,6):
        samples.append(Y[1:3])
        if len(samples)<4:continue
        control=np.tensordot(inv,np.asarray(samples),axes=(1,0))
        for side in (0,1):
            dirs=control if side==0 else control[:,:,:,:,::-1]
            U=dirs[:,0,:,:,:n]/root
            V=((1-2*side)*dirs[:,1,:,:,:n]-B*dirs[:,0,:,:,:n])/vv
            T=np.stack((U,V),axis=1).transpose(3,4,0,1,2)
            orig,axis=original_controls(T)
            scaled=scaled_control(orig,axis,b[2*idx:2*idx+3])
            result[2*idx+side]=scaled.transpose(2,3,0,1)
        samples=samples[-1:];idx+=1
    assert idx==142
    result.flush()
    return result

def entire_scaled_price(bank,angles,W):
    raw=bank.reshape(-1,3,*bank.shape[-2:]);res=cover(raw,angles,W)
    upper=res[-1]
    # The initial lower comparison uses 284 actual half-link endpoints.
    sampled=np.asarray(bank[:,0])
    r0=all_tangent_price(sampled,angles,W,.003)
    eps=r0['minimax_ppm'][0];best=eps/(1-1.e-6*eps)
    at=np.ravel_multi_index(tuple(r0['point']),bank.shape[-2:]);account=None
    arrays=bank.reshape(284,bank.shape[1],3,-1)
    count=0
    for j in np.argsort(-upper):
        if upper[j]<best+.0001:break
        lo,up,rec=at_point(arrays[:,:,:,j],angles,res[2])
        count+=1;upper[j]=min(upper[j],up+2.e-5)
        if lo>=best-2.e-6:
            if lo>=best-2.e-6:at=j;account=rec
            best=max(best,lo)
    p=lambda z:z/(1+1.e-6*z)
    return dict(all_time_ppm=[p(best),p(max(best,float(upper.max())))],solved_sites=count,
                point=list(map(int,np.unravel_index(at,bank.shape[-2:]))),last_separators=account,
                endpoint_price=r0)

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
    az,rad=154,4;D,base=recover_positions(setup,old,plan,x,az,rad,'axes-origin.npy')
    angles,W=stress_matrix(16);test_true_price(angles,W)
    h=raw_model(base[142],D)
    zeros=[np.zeros((1,6,len(D.N.v),len(D.N.phi))) for c in range(3)]
    grid=MaterialGrid(D,base,zeros,h,angles)
    bank=pack_arcs(setup,old,plan,x,grid,np.zeros((len(CLOCKS),3)),0.,'axis-start.npy')
    points=candidates_each_grid(bank,angles,W)
    T=real_tangents(D,old,plan,x,points,h)
    raw,ax=original_controls(T)
    for idx,(a,p) in enumerate(points):
        assert np.max(np.abs(raw[idx]-bank[:,:,:,a,p]))<.001
    # A flat identity change elevates degree but must leave the entire range unchanged.
    trial=np.zeros((285,3));trial[5:9]=np.array([.23,-.42,.71])
    split=scaled_control(raw,ax,betas(trial)[None])
    for k,t in enumerate((.19,.37,.68)):
        arc=4+k;idx=arc//2
        quad=np.array([(1-t)**2,2*t*(1-t),t*t])
        bc=np.array([comb(3,j)*t**j*(1-t)**(3-j) for j in range(4)])
        bc8=np.array([comb(8,j)*t**j*(1-t)**(8-j) for j in range(9)])
        U=np.einsum('j,pjrc->prc',bc,T[:,arc])
        U*=np.sqrt(1.+MU*(quad@trial[2*idx:2*idx+3]))
        e=(U[:,0]**2).sum(1);g=(U[:,1]**2).sum(1);f=(U[:,0]*U[:,1]).sum(1)
        real=np.stack(((e+g)/2.-1.,(e-g)/2.,f),axis=-1)/MU
        assert np.max(abs(real-np.einsum('j,pjr->pr',bc8,split[:,arc])))<1.e-7
    del raw,ax,split,grid,bank,base,zeros
    b=fixed_share_solve(T,angles);del T
    assert np.max(abs(b))<=AXIS_BUDGET+1.e-7 and not b[:5].any() and not b[-1].any()
    Path('axis-scales.json').write_text(json.dumps(b.tolist(),separators=(',',':')))
    print('REAL_AXIS_SCALE_CONTROL',abs(b).max(),np.count_nonzero(abs(b)>1.e-9),flush=True)
    np.savez_compressed('cap-controls-'+str(m)+'.npz',b=b)
    results={}
    for az,rad in ((154,4),(196,5),(182,4)):
        D,base=recover_positions(setup,old,plan,x,az,rad,'axis-holdout.npy')
        h=raw_model(base[142],D);del base
        for scale in (0.,1.):
            bank=actual_scaled_bank(D,old,plan,x,h,scale*b,'axis-controlled.npy')
            s=entire_scaled_price(bank,angles,W)
            print('AXIS_TRUE_ALL_TIME_ALL_DIRECTIONS',az,rad,scale,json.dumps(s),flush=True)
            results[str((az,rad,scale))]=s;del bank
    Path('weak-cap-'+str(m)+'.json').write_text(json.dumps(results))
if __name__=='__main__':main()
