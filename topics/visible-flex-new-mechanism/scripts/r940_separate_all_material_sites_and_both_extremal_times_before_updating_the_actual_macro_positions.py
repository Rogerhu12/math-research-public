"""Find the largest finite-direction common-metric cost over all sampled material and clocks."""
from itertools import combinations
from scipy.sparse import csr_matrix, eye, hstack, vstack
from r940_separate_true_tangent_and_focal_contacts_on_two_full_macro_position_grids import *


def stress_matrix(count):
    angles=np.pi*np.arange(count)/count
    points=np.column_stack((np.cos(2*angles),np.sin(2*angles)))
    poses=[];loads=[]
    for i in range(count):poses.append([i,i+count]);loads.append([.5,.5])
    for a,b,c,d in combinations(range(count),4):
        qa=points[c]-points[a];qb=points[d]-points[b]
        u,v=np.linalg.solve(np.column_stack((qa,-qb)),points[b]-points[a])
        assert 0<u<1 and 0<v<1
        weights=.5*np.array([1-u,u,1-v,v])
        for shift in (0,count):
            poses.append([a+shift,c+shift,b+count-shift,d+count-shift]);loads.append(weights)
    rows=[i for i,V in enumerate(poses) for _ in V]
    mat=csr_matrix((np.concatenate(loads),(rows,np.concatenate(poses))),shape=(len(poses),2*count))
    A=np.column_stack((np.ones(count),points))
    assert np.max(np.abs(mat@np.vstack((A,-A))))<1.e-12
    return angles,mat



def verify_supports(angles,weights):
    A=np.column_stack((np.ones(len(angles)),np.cos(2*angles),np.sin(2*angles)))
    directions=np.vstack((A,-A))
    # Independently solve the primal on reproducible full-tensor examples.
    rng=np.random.default_rng(942016)
    for npos in (2,4,13,41):
        values=A@rng.normal(size=(3,npos))
        rhs=np.r_[values.max(1),-values.min(1)]
        primal=linprog([0.,0.,0.,1.],A_ub=-np.column_stack((directions,np.ones(len(rhs)))),
                       b_ub=-rhs,bounds=[(None,None)]*3+[(0.,None)],method='highs')
        assert primal.success and abs(primal.fun-np.max(weights@rhs))<2.e-10
    print('CHECKED_FIXED_DIRECTION_DUAL',len(angles),weights.shape[0],flush=True)


class MaterialGrid:
    def __init__(self,D,base,fields,h,angles):
        self.D,self.base,self.fields,self.h=D,base,fields,h
        self.e,self.f,self.g=h[:3]
        self.b=self.f/self.e;self.w=self.g-self.b*self.f
        self.nhalf=self.e.shape[1]//2+1
        self.angles=angles
        self.u=np.cos(2*angles);self.v=np.sin(2*angles)
        self.A=np.column_stack((np.ones(len(angles)),self.u,self.v))
        self.plus=np.linalg.pinv(self.A)
        self.counts=[len(M) for M in fields]

    def scan(self,co,W):
        base=self.base
        n=len(self.angles);shape=(n,self.e.shape[0],self.nhalf)
        hi=np.full(shape,-np.inf);lo=np.full(shape,np.inf)
        hi_at=np.zeros(shape,np.int16);lo_at=hi_at.copy()
        moves=corrections(self.fields,co) if np.any(co) else None
        half=(slice(None),slice(None,self.nhalf))
        e,b,w=self.e[half],self.b[half],self.w[half]
        for j in range(143):
            U,V=base[j,1],base[j,2]
            ee=dot(U,U);ef=dot(U,V);gg=dot(V,V)
            if moves is not None:
                a,c=interpolate(j,CLOCKS,[m[1:3] for m in moves])
                ee+=2*dot(U,a);ef+=dot(U,c)+dot(V,a);gg+=2*dot(V,c)
            for side in (0,1):
                # Gram of the exchanged position on the second half of the movie.
                f0,f1,f2=(ee,ef,gg) if not side else (ee[:,::-1],-ef[:,::-1],gg[:,::-1])
                x=f0[half]/e-1;z=(f2[half]-2*b*f1[half]+b*b*f0[half])/w-1
                y=(f1[half]-b*f0[half])/np.sqrt(e*w)
                vals=1.e6*((.5*(x+z))[None]+self.u[:,None,None]*(.5*(x-z))[None]+self.v[:,None,None]*y[None])
                np.copyto(hi_at,2*j+side,where=vals>hi);np.maximum(hi,vals,out=hi)
                np.copyto(lo_at,2*j+side,where=vals<lo);np.minimum(lo,vals,out=lo)
        dims=shape[1:];H=hi.reshape(n,-1);L=lo.reshape(n,-1)
        mid=.5*(H+L)
        # A fitted tensor gives a feasible center, hence a true upper bound on the finite LP.
        fit=self.A@(self.plus@mid)
        upper=np.maximum((H-fit).max(0),(fit-L).max(0))
        low=.5*(H-L).max(0)
        ids=np.flatnonzero(upper>=low.max()-.65)
        best=np.full(H.shape[1],-np.inf);winner=np.zeros(H.shape[1],np.int32)
        for start in range(0,len(ids),96):
            sub=ids[start:start+96]
            prices=W@np.vstack((H[:,sub],-L[:,sub]))
            win=np.argmax(prices,axis=0);winner[sub]=win
            best[sub]=prices[win,np.arange(len(sub))]
        assert best.max()+1.e-9>=low.max()
        peak=best.max();best=best.reshape(dims)
        contacts=[]
        for k in range(36):
            a,p=np.unravel_index(best.argmax(),dims)
            if best[a,p]<peak-1.4:break
            i=np.ravel_multi_index((a,p),dims);rep=winner[i]
            stress=[]
            for jj,wt in zip(W.indices[W.indptr[rep]:W.indptr[rep+1]],W.data[W.indptr[rep]:W.indptr[rep+1]]):
                h=jj%n;sign=1 if jj<n else -1;owner=hi_at if sign==1 else lo_at
                stress.append((sign*wt,int(owner[h,a,p]),self.angles[h]))
            contacts.append((a,p,best[a,p],stress))
            best[max(0,a-1):a+2,max(0,p-1):p+2]=-np.inf
        return float(peak),contacts

    def derivative(self,site):
        a,p,cost,stress=site;off=np.cumsum([0]+self.counts)
        row=np.zeros((len(CLOCKS),off[-1]))
        E=self.e[a,p];B=self.b[a,p];W=self.w[a,p]
        for signed,j,angle in stress:
            t,side=divmod(j,2);s=1-2*side
            q=p if not side else self.e.shape[1]-1-p
            oq=self.e.shape[1]-1-q
            v=np.sin(angle)/np.sqrt(W);u=np.cos(angle)/np.sqrt(E)-B*v;v*=s
            T=self.base[t,1,:,a,q]*u+self.base[t,2,:,a,q]*v
            for k,wt in clock_terms(t):
                for c,F in enumerate(self.fields):
                    d=T[c]*(u*F[:,1,a,q]+v*F[:,2,a,q])
                    if k==len(CLOCKS)-1:
                        d=.5*(d+T[(1,0,2)[c]]*(u*F[:,1,a,oq]-v*F[:,2,a,oq]))
                    row[k,off[c]:off[c+1]]+=2*signed*wt*d
        return row.ravel()


def solve_bundle(grids,W,count,trust,steps):
    size=len(CLOCKS)*count
    master=Master(count,0)
    for grid in grids:
        zero=corrections(grid.fields,np.zeros((len(CLOCKS),count)))
        focal_constraints(master,grid.base,zero,grid.fields,grid.D)
    focal=coo_matrix((master.val,(master.row,master.col)),shape=(len(master.rhs),size+1)).tocsr()
    costs=list(master.rhs);rows=[];seen=set();co=np.zeros(size);best=np.inf;bestco=co.copy()
    for it in range(steps+1):
        peaks=[]
        for gi,G in enumerate(grids):
            peak,sites=G.scan(co.reshape(len(CLOCKS),count),W);peaks.append(peak)
            for a,p,value,stress in sites:
                key=(gi,a,p,tuple(stress))
                if key in seen:continue
                seen.add(key);d=G.derivative((a,p,value,stress))
                rows.append(np.r_[d,-1.]);costs.append(float(d@co-value))
        price=max(peaks)
        if price<best:best=price;bestco=co.copy()
        print('GLOBAL_FINITE_DIRECTION_ORACLE',it,peaks,'supports',len(rows),'best',best,flush=True)
        if it==steps:break
        A=vstack((focal,csr_matrix(np.asarray(rows))),format='csr')
        bounds=[(-trust,trust)]*size+[(0.,None)]
        c=np.r_[np.zeros(size),1.]
        res=linprog(c,A_ub=A,b_ub=costs,bounds=bounds,method='highs')
        assert res.success,res.message
        # Prefer a small physical change on the nearly optimal face of this master.
        unit=eye(size,format='csr')
        G=vstack((hstack((A,csr_matrix((A.shape[0],size)))),
                  hstack((unit,csr_matrix((size,1)),-unit)),
                  hstack((-unit,csr_matrix((size,1)),-unit))),format='csr')
        limit=min(best+.001,res.fun+.08)
        amin=linprog(np.r_[np.zeros(size+1),np.ones(size)],A_ub=G,b_ub=np.r_[costs,np.zeros(2*size)],
            bounds=bounds[:-1]+[(0.,max(limit,res.fun+1.e-5))]+[(0.,trust)]*size,method='highs')
        trial=amin.x[:size] if amin.success else res.x[:size]
        print('MASTER_AND_STEP',res.fun,np.linalg.norm(trial),flush=True)
        co=trial
        if best-res.fun<.025:break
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
    grids=[];T=None;angles,W=stress_matrix(m)
    verify_supports(angles,W)
    for angular,radial in ((112,3),(196,5)):
        D,base=recover_positions(setup,old,plan,x,angular,radial,'all-sites-'+str(angular)+'.npy')
        fields,T=make_fields(base,T);count=sum(len(F) for F in fields)
        H=raw_model(base[142],D)
        grids.append(MaterialGrid(D,base,fields,H,angles))
    co=solve_bundle(grids,W,count,.8,16)
    np.savez_compressed('cap-controls-'+str(m)+'.npz',co=co,clocks=CLOCKS)
    report={}
    for grid in grids:
        D,base,fields=grid.D,grid.base,grid.fields
        for scale in (0.,.15,.5,1.):
            dots=corrections(fields,scale*co)
            _,s,_=full_test(base,dots,D,'ACTUAL_GRID_'+str(grid.e.shape)+'_'+str(scale))
            report[str(grid.e.shape)+'_'+str(scale)]=s
    del grids,grid,D,base,fields,dots
    D,base=recover_positions(setup,old,plan,x,154,4,'untrained-global.npy')
    fields,_=make_fields(base,T)
    for scale in (0.,.15,.5,1.):
        dots=corrections(fields,scale*co)
        _,s,_=full_test(base,dots,D,'UNTRAINED_'+str(scale))
        report['untrained_'+str(scale)]=s
    Path('weak-cap-'+str(m)+'.json').write_text(json.dumps(report,default=int))
if __name__=='__main__':main()
