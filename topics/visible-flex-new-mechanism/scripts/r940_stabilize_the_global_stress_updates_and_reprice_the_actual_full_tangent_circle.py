"""Keep a short physical step near the best whole-grid price and recover the full relative tensor optimum."""
from r940_move_local_material_tangent_jets_at_the_global_four_contact_maxima_of_the_macro_motion import *
from r940_true_continuous_direction_prices_for_all_sampled_material_and_physical_times import all_tangent_price
from scipy.linalg import eigvalsh


def test_true_price(angles,W):
    rng=np.random.default_rng(462019)
    for i in range(4):
        R=rng.normal(size=(2,3))*70
        mats=[np.eye(2)+1.e-6*np.array([[m+d,c],[c,m-d]]) for m,d,c in R]
        ratios=eigvalsh(mats[0],mats[1])
        k=max(ratios[-1],1/ratios[0]);exact=1.e6*(k-1)/(k+1)
        got=all_tangent_price(R[:,:,None,None],angles,W,.0001)['minimax_ppm']
        assert got[0]-.00001<exact<got[1]+.00001 and got[1]-got[0]<.0003,(exact,got)
    print('EXACT_GENERALIZED_EIGENVALUE_PAIR_TESTS',flush=True)


def bounded_step(grids,W,count,trust,steps):
    size=len(CLOCKS)*count
    master=Master(count,0)
    for G in grids:
        zero=corrections(G.fields,np.zeros((len(CLOCKS),count)))
        focal_constraints(master,G.base,zero,G.fields,G.D)
    focal=coo_matrix((master.val,(master.row,master.col)),shape=(len(master.rhs),size+1)).tocsr()
    costs=list(master.rhs);rows=[];seen=set();co=np.zeros(size);best=np.inf;bestco=co.copy();stalls=0
    unit=eye(size,format='csr');aux=csr_matrix((size,1))
    for it in range(steps+1):
        peaks=[]
        for idx,G in enumerate(grids):
            v,sites=G.scan(co.reshape(len(CLOCKS),count),W);peaks.append(v)
            for a,p,value,atoms in sites:
                k=(idx,a,p,tuple(atoms))
                if k in seen:continue
                seen.add(k);d=G.derivative((a,p,value,atoms))
                rows.append(np.r_[d,-1.]);costs.append(d@co-value)
        price=max(peaks)
        if price<best-1.e-7:best=price;bestco=co.copy();stalls=0
        else:stalls+=1
        print('NEAREST_GLOBAL_LEVEL',it,peaks,'best',best,'cuts',len(rows),flush=True)
        if it==steps:break
        A=vstack((focal,csr_matrix(np.asarray(rows))),format='csr')
        bounds=[(-trust,trust)]*size+[(0.,None)]
        master=linprog(np.r_[np.zeros(size),1.],A_ub=A,b_ub=costs,bounds=bounds,method='highs')
        assert master.success,master.message
        gap=best-master.fun
        if gap<.012:break
        # A small expected decrease, measured from the best actually tested point.
        step=min(.38,.23*gap)/max(1.,min(15.,1.5**stalls))
        target=max(master.fun+1.e-6,best-step)
        matrix=vstack((hstack((A,csr_matrix((A.shape[0],size)))),hstack((unit,aux,-unit)),
                       hstack((-unit,aux,-unit))),format='csr')
        rhs=np.r_[costs,bestco,-bestco]
        trial=linprog(np.r_[np.zeros(size+1),np.ones(size)],A_ub=matrix,b_ub=rhs,
                      bounds=bounds[:-1]+[(0.,target)]+[(0.,2*trust)]*size,method='highs')
        assert trial.success,trial.message
        co=trial.x[:size]
        print('CLOSEST_LEVEL_STEP',master.fun,target,np.linalg.norm(co-bestco),flush=True)
    return bestco.reshape(len(CLOCKS),count)


def true_retest(D,base,fields,co,angles,W,tag):
    h=raw_model(base[142],D)
    n=h[0].shape[1]//2+1
    e,f,g=[v[:,:n] for v in h[:3]]
    b=f/e;z=g-b*f;w=np.sqrt(e*z)
    raw=np.empty((286,3,*e.shape),dtype='float64')
    moves=corrections(fields,co)
    maxfocus=0.;maxmove=0.
    for j in range(143):
        Y=current(base,moves,j);P,Q=Y[1:3]
        maxmove=max(maxmove,float(np.sqrt(dot(Y[0]-base[j,0],Y[0]-base[j,0])).max()))
        a,t,c=gram(Y)
        bb=t/a;zz=c-bb*t
        N=np.cross(P,Q,axis=0);N/=np.sqrt(dot(N,N))
        ax,ay,az=[dot(N,jet) for jet in Y[3:]]
        k=ax/a;l=(ay-bb*ax)/np.sqrt(a*zz);m=(az-2*bb*ay+bb*bb*ax)/zz
        maxfocus=max(maxfocus,.298672*float((abs((k+m)/2)+np.hypot((k-m)/2,l)).max()))
        for side in (0,1):
            aa,tt,cc=(a,t,c) if side==0 else (a[:,::-1],-t[:,::-1],c[:,::-1])
            aa,tt,cc=[v[:,:n] for v in (aa,tt,cc)]
            t0=aa/e-1.;t1=(tt-b*aa)/w;t2=(cc-2*b*tt+b*b*aa)/z-1.
            raw[2*j+side]=1.e6*np.stack(((t0+t2)/2,(t0-t2)/2,t1))
    summary=all_tangent_price(raw,angles,W)
    summary.update(worst_focal=maxfocus,position_move=maxmove)
    print(tag,json.dumps(summary),flush=True)
    return summary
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
    grids=[];retained=[];transforms=None
    angles,W=stress_matrix(m);verify_supports(angles,W);test_true_price(angles,W)
    for az,rad in ((112,3),(196,5)):
        D,base=recover_positions(setup,old,plan,x,az,rad,'local-prices-'+str(az)+'.npy')
        fields,transforms=make_fields(base,transforms)
        retained.append((D,base,fields))
    centers=stress_regions(retained,angles,W)
    for D,base,oldfields in retained:
        fields=localized_fields(D,oldfields,centers)
        grids.append(MaterialGrid(D,base,fields,raw_model(base[142],D),angles))
    del retained,oldfields,fields
    count=sum(grids[0].counts)
    co=bounded_step(grids,W,count,2.8,28)
    np.savez_compressed('cap-controls-'+str(m)+'.npz',co=co,clocks=CLOCKS,centers=centers)
    report={}
    for grid in grids:
        for scale in (0.,.5,1.):
            s=true_retest(grid.D,grid.base,grid.fields,scale*co,angles,W,'TRUE_RELATIVE_'+str(grid.e.shape)+'_'+str(scale))
            report[str(grid.e.shape)+'_'+str(scale)]=s
    del grids,grid,D,base
    D,base=recover_positions(setup,old,plan,x,154,4,'untrained-local-prices.npy')
    secants,_=make_fields(base,transforms)
    fields=localized_fields(D,secants,centers)
    for scale in (0.,.5,1.):
        s=true_retest(D,base,fields,scale*co,angles,W,'INDEPENDENT_TRUE_RELATIVE_'+str(scale))
        report['untrained_'+str(scale)]=s
    Path('weak-cap-'+str(m)+'.json').write_text(json.dumps(report,default=int))
if __name__=='__main__':main()
