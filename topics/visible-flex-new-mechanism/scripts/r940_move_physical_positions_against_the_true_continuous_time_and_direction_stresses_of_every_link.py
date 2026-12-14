"""Move actual physical positions at contact times inside a cubic link and reprice the full clock."""
from r940_continuous_time_and_tangent_ray_retest_of_the_whole_macro_position_fields import *
from r940_separate_true_tangent_and_focal_contacts_on_two_full_macro_position_grids import ContactData


def active_points(bank,angles,W):
    raw=bank.reshape(-1,3,*bank.shape[-2:])
    unused,unused,A,unused,upper=cover(raw,angles,W)
    flat=bank.reshape(284,7,3,-1)
    values=[];best=0.
    for j in np.argsort(-upper):
        if upper[j]<best-1.:break
        lo,hi,atoms=at_point(flat[:,:,:,j],angles,A,tol=.006,active=True)
        best=max(best,lo)
        values.append((lo,int(j)))
    values.sort(reverse=True)
    points=[];pool=set()
    for radius,count in [(2,60),(1,60),(0,100)]:
        start=len(points);excluded=set()
        for lo,j in values:
            if lo<best-1.:break
            a,p=np.unravel_index(j,bank.shape[-2:])
            key=int(a),int(p)
            if key in pool or key in excluded:continue
            points.append(key);pool.add(key)
            for da in range(-radius,radius+1):
                for dp in range(-radius,radius+1):excluded.add((a+da,p+dp))
            if len(points)-start>=count:break
    print('TRUE_CLOCK_CANDIDATES',len(values),len(points),'original_eta',best,'first',points[:6],flush=True)
    return points


def real_tangents(D,old,plan,x,points,h):
    a,p=np.asarray(points).T
    E,F,H=[q[a,p] for q in h[:3]]
    b=F/E;w=np.sqrt(H-b*F);root=np.sqrt(E)
    samples=[]
    for i,t,Y,unused in corrected(D,basis(D,old,False),plan,x,6):
        byside=[]
        for sign,q in ((1,p),(-1,len(D.N.phi)-1-p)):
            U=Y[1][:,a,q].T;V=Y[2][:,a,q].T
            byside.append(np.stack((U/root[:,None],(sign*V-b[:,None]*U)/w[:,None]),axis=1))
        samples.append(byside)
    samples=np.asarray(samples)
    assert samples.shape[:3]==(427,2,len(points))
    t=np.arange(4)/3
    mat=np.array([[comb(3,j)*s**j*(1-s)**(3-j) for j in range(4)] for s in t])
    block=samples[np.arange(142)[:,None]*3+np.arange(4)[None,:]]
    return np.einsum('jl,alsprc->pasjrc',np.linalg.inv(mat),block,optimize=True).reshape(len(points),284,4,2,3)


def polynomial_grams(T):
    matrices=[]
    for k in range(7):
        M=np.zeros(T.shape[:2]+(2,2))
        for j in range(max(0,k-3),min(3,k)+1):
            l=k-j
            M+=comb(3,j)*comb(3,l)/comb(6,k)*np.einsum('...rc,...sc->...rs',T[:,:,j],T[:,:,l])
        u=M[:,:,0,0];v=M[:,:,1,1];w=M[:,:,0,1]
        matrices.append(1.e6*np.stack(((u+v)/2-1.,(u-v)/2,w),axis=-1))
    return np.stack(matrices,axis=2)


class PhysicalContactBank:
    def __init__(self,D,base,fields,h,points,tangents):
        counts=[len(f) for f in fields]
        grid=ContactData(base,corrections(fields,np.zeros((len(CLOCKS),sum(counts)))),fields,h,points)
        self.cols=grid.columns
        self.mid=grid.middle
        self.original=tangents
        self.size=sum(counts)
        self.weights=time_weights()[::2]
        assert self.weights.shape==(143,len(CLOCKS))

    def state(self,co):
        physical=self.weights@co
        shift=np.einsum('psrqk,tk->ptsrq',self.cols,physical,optimize=True)
        last=np.einsum('psrqk,k->psrq',self.mid-self.cols,co[-1],optimize=True)
        shift+=last[:,None]*self.weights[None,:,-1,None,None,None]
        t=(np.arange(4)/3.)[None,None,None,:,None,None]
        elevated=((1-t)*shift[:,:-1,:,:, :][:,:,:,None]+t*shift[:,1:,:,:,:][:,:,:,None])
        true=self.original+1.e-6*elevated.reshape(self.original.shape)
        return true,polynomial_grams(true)

    def slope(self,true,site,atoms):
        row=np.zeros((len(CLOCKS),self.size))
        for signed,arc,t,angle in atoms:
            j,side=divmod(arc,2)
            c=np.cos(angle);s=np.sin(angle)
            bez=np.array([comb(3,k)*t**k*(1-t)**(3-k) for k in range(4)])
            tangent=bez@(c*true[site,arc,:,0]+s*true[site,arc,:,1])
            for clock,weight in clock_terms(j+t):
                cols=self.mid if clock==len(CLOCKS)-1 else self.cols
                V=cols[site,side]
                row[clock]+=2*signed*weight*(tangent@(c*V[0]+s*V[1]))
        return row.ravel()


def solve_contacts(data,angles,W,focus,count):
    size=len(CLOCKS)*count
    focal=coo_matrix((focus.val,(focus.row,focus.col)),shape=(len(focus.rhs),size+1)).tocsr()
    cuts=[];rhs=list(focus.rhs);seen=set()
    best=np.inf;bestco=np.zeros(size);co=bestco.copy();stall=0
    unit=eye(size,format='csr');col=csr_matrix((size,1));trust=3.
    A=np.stack((np.ones(len(angles)),np.cos(2*angles),np.sin(2*angles)),axis=1)
    for it in range(19):
        phys,grams=data.state(co.reshape(len(CLOCKS),count))
        items=[]
        for j,polys in enumerate(grams):
            lo,hi,atoms=at_point(polys,angles,A,.003,True)
            items.append((lo,j,hi,atoms))
        peak=max(q[2] for q in items)
        if peak+1.e-7<best:best=peak;bestco=co.copy();stall=0
        else:stall+=1
        for lo,j,hi,atoms in sorted(items,reverse=True):
            if lo<peak-1.:break
            key=(j,tuple((arc,round(t,6),round(theta,5),round(wt,5)) for wt,arc,t,theta in atoms))
            if key in seen:continue
            seen.add(key);grad=data.slope(phys,j,atoms)
            cuts.append(np.r_[grad,-1.]);rhs.append(grad@co-lo)
        print('WHOLE_TIME_BUNDLE',it,peak,best,len(cuts),'model_norm',np.linalg.norm(co),flush=True)
        if it==18:break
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
    az,rad=154,4
    D,base=recover_positions(setup,old,plan,x,az,rad,'training-full-position.npy')
    h=raw_model(base[142],D)
    angles,W=stress_matrix(16);test_true_price(angles,W)
    zeros=[np.zeros((1,*base.shape[1:2],*base.shape[3:])) for c in range(3)]
    assert zeros[0].shape==(1,6,len(D.N.v),len(D.N.phi))
    grid=MaterialGrid(D,base,zeros,h,angles)
    bank=pack_arcs(setup,old,plan,x,grid,np.zeros((len(CLOCKS),3)),0.,'raw-clock.npy')
    points=active_points(bank,angles,W)
    seeds=json.loads(Path('native-macro-update.json').read_text())['centers']
    centers=list(map(tuple,seeds))
    for a,p in points:
        v=D.N.v[a]
        for q in (p,len(D.N.phi)-1-p):
            phi=D.N.phi[q]
            if any(((v-r)/.019)**2+((phi-s)/.058)**2<1 for r,s in centers):continue
            if v>.88 or (v<.032 and min(phi,np.pi/2-phi)<.09):continue
            centers.append((float(v),float(phi)))
        if len(centers)>=16:break
    empty=[z[:0] for z in zeros]
    fields=localized_fields(D,empty,centers)
    count=sum(len(f) for f in fields)
    real=real_tangents(D,old,plan,x,points,h)
    data=PhysicalContactBank(D,base,fields,h,points,real)
    compare=polynomial_grams(real)
    for idx,(a,p) in enumerate(points):
        assert np.max(np.abs(compare[idx]-bank[:,:,:,a,p]))<.001
    del bank,grid,zeros,empty
    foc=Master(count,0)
    focal_constraints(foc,base,corrections(fields,np.zeros((len(CLOCKS),count))),fields,D)
    co=solve_contacts(data,angles,W,foc,count)
    print('TRUE_CLOCK_PHYSICAL_CONTROL',len(centers),len(points),np.linalg.norm(co),flush=True)
    np.savez_compressed('cap-controls-'+str(m)+'.npz',co=co,centers=np.array(centers),clocks=CLOCKS)
    del data,fields,base,D,compare
    report={}
    for az,rad in ((154,4),(196,5),(182,4)):
        D,ref=recover_positions(setup,old,plan,x,az,rad,'validation-full-position.npy')
        empty=[np.empty((0,6,len(D.N.v),len(D.N.phi))) for c in range(3)]
        fields=localized_fields(D,empty,centers)
        G=MaterialGrid(D,ref,fields,raw_model(ref[142],D),angles)
        for scale in (0.,.5,1.):
            bank=pack_arcs(setup,old,plan,x,G,co,scale,'physical-validation.npy')
            summ=entire_time_price(bank,angles,W)
            if scale:
                geom=true_retest(D,ref,fields,scale*co,angles,W,'MATERIAL_GEOMETRY_'+str(az))
                summ.update(maxmove=geom['position_move'],sampled_focal=geom['worst_focal'])
            report[str((az,rad,scale))]=summ
            print('ENTIRE_PHYSICAL_RETEST',az,rad,scale,json.dumps(summ),flush=True)
            del bank
        del G,ref,D,fields
    Path('weak-cap-'+str(m)+'.json').write_text(json.dumps(report))
if __name__=='__main__':main()
