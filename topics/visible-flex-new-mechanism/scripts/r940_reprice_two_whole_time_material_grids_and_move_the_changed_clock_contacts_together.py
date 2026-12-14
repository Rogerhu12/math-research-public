"""Retain the successful whole-clock half step and include nearby material sites on two distinct grids."""
from r940_solve_the_whole_time_world_axis_metric_program_on_actual_cubic_positions_with_full_tangent_tests import *
def solve_all(data,angles,W,focus,count,initial):
    size=len(CLOCKS)*count
    focal=coo_matrix((focus.val,(focus.row,focus.col)),shape=(len(focus.rhs),size+1)).tocsr()
    cuts=[];rhs=list(focus.rhs);seen=set()
    best=np.inf;bestco=initial.ravel().copy();co=bestco.copy();stall=0
    unit=eye(size,format='csr');col=csr_matrix((size,1));trust=3.
    A=np.stack((np.ones(len(angles)),np.cos(2*angles),np.sin(2*angles)),axis=1)
    for it in range(23):
        phys,grams=data.state(co.reshape(len(CLOCKS),count))
        items=[]
        for j,polys in enumerate(grams):
            lo,hi,atoms=at_point(polys,angles,A,.003,True)
            items.append((lo,j,hi,atoms))
        peak=max(q[2] for q in items)
        if peak+1.e-7<best:best=peak;bestco=co.copy();stall=0
        else:stall+=1
        for lo,j,hi,atoms in sorted(items,reverse=True):
            if lo<peak-2.8:break
            key=(j,tuple((arc,round(t,6),round(theta,5),round(wt,5)) for wt,arc,t,theta in atoms))
            if key in seen:continue
            seen.add(key);grad=data.slope(phys,j,atoms)
            cuts.append(np.r_[grad,-1.]);rhs.append(grad@co-lo)
        print('WHOLE_TIME_MOVING_CONTACTS',it,peak,best,len(cuts),'model_norm',np.linalg.norm(co),flush=True)
        if it==22:break
        mat=vstack((focal,csr_matrix(np.asarray(cuts))),format='csr')
        bounds=[(-trust,trust)]*size+[(0.,None)]
        low=linprog(np.r_[np.zeros(size),1.],A_ub=mat,b_ub=rhs,bounds=bounds,method='highs')
        if not low.success:raise RuntimeError(low.message)
        diff=best-low.fun
        if diff<.012:break
        target=max(low.fun+1.e-5,best-min(.32,.3*diff)/(1.5**min(6,stall)))
        Ct=vstack((hstack((mat,csr_matrix((mat.shape[0],size)))),
                   hstack((unit,col,-unit)),hstack((-unit,col,-unit))),format='csr')
        ans=linprog(np.r_[np.zeros(size+1),np.ones(size)],A_ub=Ct,b_ub=np.r_[rhs,bestco,-bestco],
                    bounds=bounds[:-1]+[(0.,target)]+[(0.,2*trust)]*size,method='highs')
        if not ans.success:raise RuntimeError(ans.message)
        co=ans.x[:size]
    return bestco.reshape(len(CLOCKS),count)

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
    angles,W=stress_matrix(16);test_true_price(angles,W)
    seed=np.load('prior-clock-control.npz',allow_pickle=False)
    centers=list(map(tuple,seed['centers'].tolist()));oldn=len(centers)
    c0=.5*seed['co'];old_count=2*oldn
    packed=json.dumps(dict(centers=centers,clocks=CLOCKS.tolist(),previous_doubled_control=seed['co'].tolist()),separators=(',',':'))
    print('PREVIOUS_NATIVE_PHYSICAL_CONTROLS',hashlib.sha256(packed.encode()).hexdigest(),packed,flush=True)
    work=[]
    for az,rad in ((154,4),(196,5)):
        D,base=recover_positions(setup,old,plan,x,az,rad,'work-'+str(az)+'.npy')
        h=raw_model(base[142],D)
        E=[np.empty((0,6,len(D.N.v),len(D.N.phi))) for c in range(3)]
        ff=localized_fields(D,E,centers[:oldn]);G=MaterialGrid(D,base,ff,h,angles)
        bank=pack_arcs(setup,old,plan,x,G,c0,1.,'screen-bank.npy')
        pts=candidates_each_grid(bank,angles,W,target=5.8)
        for a,j in pts[:130]:
            v=D.N.v[a]
            for q in (j,len(D.N.phi)-1-j):
                phi=D.N.phi[q]
                if any(((v-r)/.018)**2+((phi-s)/.052)**2<1 for r,s in centers):continue
                if v>.88 or (v<.032 and min(phi,np.pi/2-phi)<.09):continue
                if len(centers)<20:centers.append((float(v),float(phi)))
        print('NEARBY_ACTUAL_CLOCK_MATERIAL',az,rad,len(pts),len(centers),flush=True)
        work.append((D,base,h,pts));del bank,G,ff
    count=len(centers)*6
    init=np.zeros((len(CLOCKS),count))
    for c in range(3):init[:,2*c*len(centers):2*c*len(centers)+old_count]=c0[:,c*old_count:(c+1)*old_count]
    focus=Master(count,0);all_data=[]
    for D,base,h,pts in work:
        empty=[np.empty((0,6,len(D.N.v),len(D.N.phi))) for c in range(3)]
        fields=localized_fields(D,empty,centers)
        real=real_tangents(D,old,plan,x,pts,h)
        dat=PhysicalContactBank(D,base,fields,h,pts,real)
        all_data.append(dat)
        focal_constraints(focus,base,corrections(fields,np.zeros_like(init)),fields,D)
        del fields
    del work,D,base,real,dat
    data=all_data[0]
    for key in ('cols','mid','original'):setattr(data,key,np.concatenate([getattr(z,key) for z in all_data],axis=0))
    del all_data
    co=solve_all(data,angles,W,focus,count,init)
    np.savez_compressed('cap-controls-'+str(m)+'.npz',co=co,initial=init,clocks=CLOCKS,centers=np.array(centers))
    del data
    results={}
    for az,rad in ((154,4),(196,5),(240,6),(178,5)):
        D,ref=recover_positions(setup,old,plan,x,az,rad,'validation-full-position.npy')
        E=[np.empty((0,6,len(D.N.v),len(D.N.phi))) for c in range(3)]
        fields=localized_fields(D,E,centers);G=MaterialGrid(D,ref,fields,raw_model(ref[142],D),angles)
        tests=((0.,0.),(.5,.5),(0.,1.)) if az in (240,178) else ((1.,0.),(.5,.5),(0.,1.))
        for a,b in tests:
            target=a*init+b*co
            bank=pack_arcs(setup,old,plan,x,G,target,1.,'physical-validation.npy')
            v=entire_time_price(bank,angles,W);del bank
            if b and az in (240,178):
                geom=true_retest(D,ref,fields,target,angles,W,'GEOMETRY_OF_WHOLE_TIME_RETEST')
                v.update(maxmove=geom['position_move'],sampled_focal=geom['worst_focal'])
            results[str((az,rad,a,b))]=v
            print('TWO_WHOLE_GRIDS_AND_INDEPENDENT_CLOCKS',az,rad,a,b,json.dumps(v),flush=True)
        del G,ref,D,fields
    Path('weak-cap-'+str(m)+'.json').write_text(json.dumps(results))
if __name__=='__main__':main()
