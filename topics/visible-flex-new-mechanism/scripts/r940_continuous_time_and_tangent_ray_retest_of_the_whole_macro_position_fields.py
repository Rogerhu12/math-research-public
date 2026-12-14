"""Reconstruct each cubic half-link, then optimize the full relative tensor price in continuous time."""
from math import comb
from r940_stabilize_the_global_stress_updates_and_reprice_the_actual_full_tangent_circle import *
from r940_true_continuous_direction_prices_for_all_sampled_material_and_physical_times import cover
from r940_restore_the_successful_macro_update_in_native_position_secants_and_physical_tangent_jets import raw_secants


def pack_arcs(setup,old,plan,x,G,co,scale,path):
    D=G.D
    move=corrections(G.fields,scale*co)
    ref=G.h
    n=G.nhalf;e,f,g=[v[:,:n] for v in ref[:3]]
    b=f/e;z=g-b*f;se=np.sqrt(e);sz=np.sqrt(z)
    result=np.lib.format.open_memmap(path,mode='w+',dtype='float32',shape=(284,7,3,*e.shape))
    times=np.arange(4)/3.
    mat=np.array([[comb(3,k)*t**k*(1-t)**(3-k) for k in range(4)] for t in times])
    inv=np.linalg.inv(mat)
    regular=basis(D,old,False);samples=[];idx=0
    for i,t,base,unused in corrected(D,regular,plan,x,6):
        clock=2*(i+t)
        Y=base[1:3]+interpolate(clock,CLOCKS,[m[1:3] for m in move])
        samples.append(Y)
        if len(samples)<4:continue
        controls=np.tensordot(inv,np.asarray(samples),axes=(1,0))
        for side in (0,1):
            dirs=controls if side==0 else controls[:,:,:,:,::-1]
            U=dirs[:,0,:,:,:n]/se
            V=((1-2*side)*dirs[:,1,:,:,:n]-b*dirs[:,0,:,:,:n])/sz
            aa=2*idx+side
            for k in range(7):
                u=np.zeros_like(e);v=np.zeros_like(e);w=np.zeros_like(e)
                for j in range(max(0,k-3),min(3,k)+1):
                    l=k-j;ww=comb(3,j)*comb(3,l)/comb(6,k)
                    u+=ww*dot(U[j],U[l]);v+=ww*dot(V[j],V[l]);w+=ww*dot(U[j],V[l])
                result[aa,k]=1.e6*np.stack(((u+v)/2-1,(u-v)/2,w))
        samples=samples[-1:];idx+=1
    assert idx==142 and len(samples)==1
    result.flush()
    return result


def bern_split(polys):
    left=[polys[:,0]];right=[polys[:,-1]]
    stage=polys
    while stage.shape[1]>1:
        stage=.5*(stage[:,1:]+stage[:,:-1])
        left.append(stage[:,0]);right.append(stage[:,-1])
    left=np.stack(left,axis=1);right=np.stack(right[::-1],axis=1)
    return left,right


def find_deviation(polys,h,eta,sign,tol):
    scale=(1+2.e-6*eta) if sign<0 else 1.
    def value(points):
        q=sign*(scale*points-h)
        return q[...,0]+np.hypot(q[...,1],q[...,2])-eta
    best=-np.inf;at=None;clock=None;A=polys
    ids=np.arange(len(A));left=np.zeros(len(A));right=np.ones(len(A))
    for depth in range(28):
        first,second=bern_split(A)
        true=np.stack((first[:,0],first[:,-1],second[:,-1]),axis=1)
        costs=value(true)
        a,j=np.unravel_index(costs.argmax(),costs.shape)
        if costs[a,j]>best:
            best=float(costs[a,j]);at=true[a,j].copy()
            clock=(int(ids[a]),float((1.-j/2)*left[a]+(j/2)*right[a]))
        upper=value(A).max(1)
        bound=max(best,max(upper))
        if bound<=best+tol:break
        keep=upper>best+tol
        mid=(left+right)/2
        A=np.concatenate((first[keep],second[keep]))
        ids=np.r_[ids[keep],ids[keep]]
        left,right=np.r_[left[keep],mid[keep]],np.r_[mid[keep],right[keep]]
    # Dropped branches were bounded by a previous real maximum plus tolerance.
    return best,max(best+tol,bound),at,clock


def at_point(polys,angles,A,tol=.004,active=False):
    polys=np.asarray(polys,dtype=np.float64)
    left,right=bern_split(polys)
    sample=np.concatenate((polys[:,0],left[:,-1],polys[:,-1]))
    val=sample@A.T;hi=val.max(0);lo=val.min(0)
    mu=1.e-6
    cols=list(np.vstack((A,-A)));rhs=list(np.r_[hi,-lo]);coef=list(np.r_[np.ones(len(A)),1+2*mu*lo])
    cmin=min(1.,float(np.min(1+2*mu*(polys[:,:,0]-np.hypot(polys[:,:,1],polys[:,:,2])))))
    assert cmin>.98
    ns=len(polys)
    axes=list(np.r_[val.argmax(0),val.argmin(0)])
    owners=[(int(i%ns),float(i//ns)/2) for i in axes]
    argu=None
    for it in range(60):
        mat=np.column_stack((np.asarray(cols),coef))
        sol=linprog([0.,0.,0.,1.],A_ub=-mat,b_ub=-np.asarray(rhs),
                    bounds=[(None,None)]*3+[(0.,None)],method='highs',
                    options={'primal_feasibility_tolerance':1.e-9,'dual_feasibility_tolerance':1.e-9})
        if not sol.success:
            sol=linprog([0.,0.,0.,1.],A_ub=-mat,b_ub=-np.asarray(rhs),
                        bounds=[(None,None)]*3+[(0.,None)],method='highs-ipm',
                        options={'presolve':False,'primal_feasibility_tolerance':1.e-7,
                                 'dual_feasibility_tolerance':1.e-7})
        if not sol.success:
            origin=np.r_[sample.mean(0),0.]
            sol=linprog([0.,0.,0.,1.],A_ub=-mat,b_ub=mat@origin-np.asarray(rhs),
                        bounds=[(None,None)]*3+[(0.,None)],method='highs-ds',
                        options={'presolve':False,'primal_feasibility_tolerance':5.e-7,
                                 'dual_feasibility_tolerance':5.e-7})
            if sol.success:sol.x+=origin
        assert sol.success,sol.message
        h=sol.x[:3];eta=sol.fun;ub=eta;argu=[]
        for sign in (1,-1):
            val,bound,y,clock=find_deviation(polys,h,eta,sign,.00018)
            ub=max(ub,eta+max(0.,bound)/(1. if sign==1 else cmin))
            argu.append([sign,clock[0],clock[1],val])
            if val<tol/20:continue
            gain=1. if sign>0 else 1.+2*mu*eta
            v=sign*(gain*y[1:]-h[1:]);nv=np.linalg.norm(v)
            u=v/nv if nv>0 else np.array([1.,0.])
            line=np.r_[1.,u];value=float(line@y)
            owners.append(clock)
            cols.append(sign*line);rhs.append(sign*value);coef.append(1. if sign>0 else 1.+2*mu*value)
        if ub-eta<tol:break
    if active:
        atom=[]
        for j in np.flatnonzero(-sol.ineqlin.marginals>1.e-7):
            s=int(cols[j][0]);d=s*np.asarray(cols[j][1:]);a,t=owners[j]
            weight=-sol.ineqlin.marginals[j]*s*(1. if s>0 else 1.+2*mu*eta)
            atom.append((float(weight),int(a),t,float(.5*np.arctan2(d[1],d[0]))))
        return float(eta),float(ub),atom
    return float(eta),float(ub),argu


def entire_time_price(bank,angles,W):
    raw=bank.reshape(-1,3,*bank.shape[-2:]);res=cover(raw,angles,W)
    upper=res[-1]
    # The initial lower comparison uses 284 actual half-link endpoints.
    sampled=np.asarray(bank[:,0])
    r0=all_tangent_price(sampled,angles,W,.003)
    eps=r0['minimax_ppm'][0];best=eps/(1-1.e-6*eps)
    at=np.ravel_multi_index(tuple(r0['point']),bank.shape[-2:]);account=None
    arrays=bank.reshape(284,7,3,-1)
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
    payload=Path('native-macro-update.json').read_bytes()
    assert hashlib.sha256(payload).hexdigest()=='676714616f252dad1665f4ba49a566998cd0e8a8469196e945041ba3476240e6'
    table=json.loads(payload)
    centers=np.array(table['centers']);co=np.array(table['co'])
    assert np.array_equal(table['clocks'],CLOCKS) and list(ANCHORS)==table['anchors']
    angles,W=stress_matrix(16);test_true_price(angles,W)
    az,n=[(154,4),(196,5)][m]
    D,base=recover_positions(setup,old,plan,x,az,n,'physical-reference.npy')
    fields=localized_fields(D,raw_secants(base),centers)
    grid=MaterialGrid(D,base,fields,raw_model(base[142],D),angles)
    results={}
    for alpha in (0.,1.):
        bank=pack_arcs(setup,old,plan,x,grid,co,alpha,'time-bank.npy')
        summary=entire_time_price(bank,angles,W)
        results[str(alpha)]=summary
        print('WHOLE_CLOCK_AND_FULL_TANGENT',az,n,alpha,json.dumps(summary),flush=True)
        del bank
    Path('weak-cap-'+str(m)+'.json').write_text(json.dumps(results,default=int))
    np.savez_compressed('cap-controls-'+str(m)+'.npz',co=co,centers=centers,clocks=CLOCKS)
if __name__=='__main__':main()
