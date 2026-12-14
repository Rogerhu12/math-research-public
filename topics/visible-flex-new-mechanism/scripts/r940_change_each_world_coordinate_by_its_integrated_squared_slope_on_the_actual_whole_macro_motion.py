"""Fit time-dependent nonlinear world coordinate maps through their squared derivatives."""
from r940_solve_the_whole_time_world_axis_metric_program_on_actual_cubic_positions_with_full_tangent_tests import *

COORD_LIMIT=120.


def world_positions(D,old,plan,x,points):
    aa,pp=np.asarray(points).T
    samples=[]
    for i,t,Y,unused in corrected(D,basis(D,old,False),plan,x,6):
        samples.append([Y[0][:,aa,q].T for q in (pp,len(D.N.phi)-1-pp)])
    samples=np.asarray(samples);assert samples.shape==(427,2,len(points),3)
    t=np.arange(4)/3
    mat=np.array([[comb(3,j)*s**j*(1-s)**(3-j) for j in range(4)] for s in t])
    block=samples[np.arange(142)[:,None]*3+np.arange(4)[None,:]]
    return np.einsum('jl,alspc->pasjc',np.linalg.inv(mat),block,optimize=True).reshape(len(points),284,4,3)


def world_columns(T,P):
    raw,M=original_controls(T)
    space=[]
    for k in range(7):
        val=np.zeros(P.shape[:-2]+(3,))
        for j in range(max(0,k-3),min(3,k)+1):
            l=k-j
            val+=comb(3,j)*comb(3,l)/(4*comb(6,k))*P[...,j,:]*P[...,l,:]
        space.append(val)
    space=np.stack(space,axis=-2)
    elevated=[];axes=[]
    for k in range(13):
        origin=0.;inner=0.;outer=0.
        for j in range(max(0,k-6),min(6,k)+1):
            l=k-j;val=comb(6,j)*comb(6,l)/comb(12,k)
            origin+=val*raw[...,j,:]
            inner+=val*(1.-space[...,l,:,None])*M[...,j,:,:]
            outer+=val*space[...,l,:,None]*M[...,j,:,:]
        elevated.append(origin);axes.append(np.concatenate((inner,outer),axis=-2))
    return np.stack(elevated,axis=-2),np.stack(axes,axis=-3)


def world_scaled(base,axis,b):
    out=np.zeros(base.shape[:-2]+(15,3))
    for k in range(15):
        for j in range(max(0,k-2),min(12,k)+1):
            l=k-j;weight=comb(12,j)*comb(2,l)/comb(14,k)
            out[...,k,:]+=weight*(base[...,j,:]+np.einsum('...ai,...a->...i',axis[...,j,:,:],b[...,l,:]))
    return out


def coordinate_record(T,P,j,eta,atoms):
    plus=np.zeros((285,6));minus=plus.copy();constant=0.;negative=0.;total=0.
    for signed,arc,s,theta in atoms:
        c=np.cos(theta);d=np.sin(theta)
        bez=np.array([comb(3,i)*s**i*(1-s)**(3-i) for i in range(4)])
        U=bez@(c*T[j,arc,:,0]+d*T[j,arc,:,1])
        squares=U*U;val=(squares.sum()-1.)/MU
        s2=(bez@P[j,arc])**2/4.
        squares=np.r_[(1-s2)*squares,s2*squares]
        a=arc//2
        weight=signed if signed>0 else -signed/(1.+2*MU*eta)
        total+=weight
        if signed<0:negative+=weight*val
        constant+=np.sign(signed)*weight*val
        dest=plus if signed>0 else minus
        dest[2*a:2*a+3]+=weight*np.array([(1-s)**2,2*s*(1-s),s*s])[:,None]*squares
    return ((plus-minus).ravel()/total,minus.ravel()/total,constant/total,negative/total)


def coordinate_solve(T,P,angles,records_limit=22):
    raw,ax=world_columns(T,P)
    A=np.stack((np.ones(len(angles)),np.cos(2*angles),np.sin(2*angles)),axis=1)
    count=285*6;bounds=[(-COORD_LIMIT,COORD_LIMIT)]*count
    # Only the physical middle is fixed. Both exchanged chronological endpoints are free.
    bounds[-6:]=[(0.,0.)]*6
    eye0=eye(count,format='csr');seen=set();records=[]
    best=np.inf;b=np.zeros((285,6));bestb=b.copy();stalled=0
    for it in range(records_limit):
        current=world_scaled(raw,ax,betas(b)[None])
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
            seen.add(key);records.append(coordinate_record(T,P,j,lo,atoms))
        print('FULL_CLOCK_COORDINATE_SLOPES',it,'eta',peak,'best',best,'cuts',len(records),'max_squared_scale_ppm',abs(b).max(),flush=True)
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
            bounds=bounds+[(0.,2*COORD_LIMIT)]*count,method='highs')
        if not res.success:break
        b=res.x[:count].reshape(285,6)
        if np.max(abs(bestb-b))<1.e-6:break
    return bestb


def physical_coordinate_bank(D,old,plan,x,h,b,path):
    n=len(D.N.phi)//2+1;E,F,H=[q[:,:n] for q in h[:3]]
    B=F/E;root=np.sqrt(E);vv=np.sqrt(H-F*B)
    result=np.lib.format.open_memmap(path,mode='w+',dtype='float32',shape=(284,15,3,*E.shape))
    ts=np.arange(4)/3.;mat=np.array([[comb(3,j)*t**j*(1-t)**(3-j) for j in range(4)] for t in ts])
    inv=np.linalg.inv(mat);samples=[];idx=0
    for i,t,Y,unused in corrected(D,basis(D,old,False),plan,x,6):
        samples.append(Y[:3])
        if len(samples)<4:continue
        control=np.tensordot(inv,np.asarray(samples),axes=(1,0))
        for side in (0,1):
            dirs=control if side==0 else control[:,:,:,:,::-1]
            P=dirs[:,0,:,:,:n].transpose(2,3,0,1)
            U=dirs[:,1,:,:,:n]/root
            V=((1-2*side)*dirs[:,2,:,:,:n]-B*dirs[:,1,:,:,:n])/vv
            T=np.stack((U,V),axis=1).transpose(3,4,0,1,2)
            orig,axis=world_columns(T,P)
            scaled=world_scaled(orig,axis,b[2*idx:2*idx+3])
            result[2*idx+side]=scaled.transpose(2,3,0,1)
        samples=samples[-1:];idx+=1
    assert idx==142
    result.flush()
    return result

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
    positions=world_positions(D,old,plan,x,points)
    assert np.max(np.linalg.norm(positions,axis=-1))<2.05
    raw,ax=original_controls(T)
    for idx,(a,p) in enumerate(points):
        assert np.max(np.abs(raw[idx]-bank[:,:,:,a,p]))<.001
    # A flat identity change elevates degree but must leave the entire range unchanged.
    raw,ax=world_columns(T,positions)
    trial=np.zeros((285,6));trial[5:9]=np.array([.23,-.42,.71,-.31,.64,-.19])
    split=world_scaled(raw,ax,betas(trial)[None])
    for k,t in enumerate((.19,.37,.68)):
        arc=4+k;idx=arc//2
        quad=np.array([(1-t)**2,2*t*(1-t),t*t])
        bc=np.array([comb(3,j)*t**j*(1-t)**(3-j) for j in range(4)])
        bc8=np.array([comb(14,j)*t**j*(1-t)**(14-j) for j in range(15)])
        U=np.einsum('j,pjrc->prc',bc,T[:,arc])
        X=np.einsum('j,pjc->pc',bc,positions[:,arc]);sigma=X**2/4.
        s0,s1=np.split(quad@trial[2*idx:2*idx+3],2)
        U*=np.sqrt(1.+MU*((1.-sigma)*s0+sigma*s1))[:,None,:]
        e=(U[:,0]**2).sum(1);g=(U[:,1]**2).sum(1);f=(U[:,0]*U[:,1]).sum(1)
        real=np.stack(((e+g)/2.-1.,(e-g)/2.,f),axis=-1)/MU
        assert np.max(abs(real-np.einsum('j,pjr->pr',bc8,split[:,arc])))<1.e-7
    del raw,ax,split,grid,bank,base,zeros
    b=coordinate_solve(T,positions,angles);del T,positions
    assert np.max(abs(b))<=COORD_LIMIT+1.e-7 and not b[-1].any()
    Path('axis-scales.json').write_text(json.dumps(b.tolist(),separators=(',',':')))
    print('COORDINATE_SQUARED_DERIVATIVE_CONTROL',abs(b).max(),np.count_nonzero(abs(b)>1.e-9),flush=True)
    np.savez_compressed('cap-controls-'+str(m)+'.npz',b=b)
    results={}
    for az,rad in ((154,4),(196,5),(182,4)):
        D,base=recover_positions(setup,old,plan,x,az,rad,'axis-holdout.npy')
        h=raw_model(base[142],D);del base
        for scale in (0.,1.):
            bank=physical_coordinate_bank(D,old,plan,x,h,scale*b,'axis-controlled.npy')
            s=entire_scaled_price(bank,angles,W)
            print('NONLINEAR_COORDINATES_TRUE_ALL_TIME',az,rad,scale,json.dumps(s),flush=True)
            results[str((az,rad,scale))]=s;del bank
    Path('weak-cap-'+str(m)+'.json').write_text(json.dumps(results))
if __name__=='__main__':main()
