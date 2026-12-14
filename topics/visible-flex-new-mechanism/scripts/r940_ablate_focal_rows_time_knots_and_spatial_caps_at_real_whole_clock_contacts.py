"""Separate true time, spatial, box and focal contributions to the local metric epigraph."""
from r940_change_each_world_coordinate_by_its_integrated_squared_slope_on_the_actual_whole_macro_motion import *
from scipy.sparse import hstack,vstack

def changed_points(D,old,plan,x,points,fields,coeff):
    aa,pp=np.asarray(points).T
    samples=[];moves=corrections(fields,coeff)
    for i,t,Y,unused in corrected(D,basis(D,old,False),plan,x,6):
        xyz=Y[0]+interpolate(2*(i+t),CLOCKS,[v[0] for v in moves])
        samples.append([xyz[:,aa,q].T for q in (pp,len(D.N.phi)-1-pp)])
    samples=np.asarray(samples);assert samples.shape==(427,2,len(points),3)
    t=np.arange(4)/3
    mat=np.array([[comb(3,j)*s**j*(1-s)**(3-j) for j in range(4)] for s in t])
    block=samples[np.arange(142)[:,None]*3+np.arange(4)[None,:]]
    return np.einsum('jl,alspc->pasjc',np.linalg.inv(mat),block,optimize=True).reshape(len(points),284,4,3)


def jet_row(data,phys,pos,j,atoms):
    fine=np.zeros((143,data.size));ambient=np.zeros((143,12))
    for sign,arc,t,theta in atoms:
        a,side=divmod(arc,2)
        bez=np.array([comb(3,k)*t**k*(1-t)**(3-k) for k in range(4)])
        cs=np.cos(theta);sn=np.sin(theta)
        U=bez@(cs*phys[j,arc,:,0]+sn*phys[j,arc,:,1])
        X=bez@pos[j,arc]
        f=np.empty((3,4));f[:,0]=2*U*U
        f[:,1:]=(U*U)[:,None]*(X*X)[None,:]/2+(X*U)[:,None]*(X*U)[None,:]
        for k,w in ((a,1.-t),(a+1,t)):
            if w==0.:continue
            arr=data.mid if k==142 else data.cols
            delta=cs*arr[j,side,0]+sn*arr[j,side,1]
            fine[k]+=2*w*sign*(U@delta)
            # Fix the middle for these extra ambient columns.
            if k<142:ambient[k]+=w*sign*f.ravel()
    assert np.max(abs(data.weights.T@fine-data.slope(phys,j,atoms).reshape(len(CLOCKS),data.size)))<1.e-7
    return fine,ambient


def solve_model(scores,rows,metadata,bound,focus=None):
    n=rows.shape[1];cost=np.r_[np.zeros(n),1.]
    rr=hstack((csr_matrix(rows),-np.ones((len(scores),1))),format='csr')
    rhs=-np.asarray(scores)
    if focus is not None:
        ff,h=focus
        rr=vstack((rr,hstack((ff,csr_matrix((ff.shape[0],1))))),format='csr')
        rhs=np.r_[rhs,h]
    sol=linprog(cost,A_ub=rr,b_ub=rhs,bounds=[(-bound,bound)]*n+[(0.,None)],method='highs')
    assert sol.success,sol.message
    multipliers=-sol.ineqlin.marginals
    w=multipliers[:len(scores)];fm=multipliers[len(scores):]
    idx=np.argsort(-w);top=[dict(site=metadata[k]['site'],fraction=float(w[k]),
                                  interior_mass=metadata[k]['interior_mass'],atoms=metadata[k]['atoms'])
                              for k in idx[:8] if w[k]>1.e-7]
    return dict(price=float(sol.fun),active_focal=int(np.sum(fm>1.e-8)),focal_mass=float(fm.sum()),
                max_focal_shadow=float(np.max(fm,initial=0.)),
                box_pressure=float(np.sum(sol.lower.marginals[:-1]-sol.upper.marginals[:-1])),
                support=top,zero_spatial_jets=int(np.sum(np.max(abs(rows),axis=1)<1.e-9)))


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
    listed=[(154,4,[(305,71),(307,62),(306,35),(306,40),(266,47)]),
            (196,5,[(382,45),(383,51),(382,84),(333,60)]),
            (182,4,[(305,84),(266,56),(306,47)])]
    work=[]
    for az,rad,initial_sites in listed:
        D,base=recover_positions(setup,old,plan,x,az,rad,'ablation-'+str(az)+'.npy')
        h=raw_model(base[142],D)
        pts=sorted({(i+di,j+dj) for i,j in initial_sites for di,dj in ((0,0),(1,0),(-1,0),(0,-1),(0,1))
                    if 0<=i+di<len(D.N.v) and 0<=j+dj<len(D.N.phi)//2+1})
        for i,j in initial_sites:
            for l in (j,len(D.N.phi)-1-j):
                v,p=float(D.N.v[i]),float(D.N.phi[l])
                if not any(((v-u)/.013)**2+((p-q)/.034)**2<1 for u,q in centers):
                    centers.append((v,p))
        work.append((az,D,base,h,pts))
    count=6*len(centers);ids=np.concatenate([np.arange(2*k*len(centers),2*k*len(centers)+2*oldn) for k in range(3)])
    co=np.zeros((len(CLOCKS),count));co[:,ids]=c0
    focus=Master(count,0);scores=[];meta=[];material=[];world=[]
    A=np.stack((np.ones(len(angles)),np.cos(2*angles),np.sin(2*angles)),axis=1)
    for az,D,base,h,pts in work:
        empty=[np.empty((0,6,len(D.N.v),len(D.N.phi))) for _ in range(3)]
        fields=localized_fields(D,empty,centers)
        tangents=real_tangents(D,old,plan,x,pts,h)
        data=PhysicalContactBank(D,base,fields,h,pts,tangents)
        xyz=changed_points(D,old,plan,x,pts,fields,co)
        true,gram=data.state(co)
        focal_constraints(focus,base,corrections(fields,co),fields,D)
        for j,(i,p) in enumerate(pts):
            eta,up,atoms=at_point(gram[j],angles,A,.001,True)
            weights=np.asarray([abs(a[0]) for a in atoms]);weights/=weights.sum()
            dist=sum(w for w,(_,t0,t,_) in zip(weights,atoms) if 1.e-4<t<.9999)
            arow,brow=jet_row(data,true,xyz,j,atoms)
            scores.append(eta);material.append(arow);world.append(brow)
            meta.append(dict(site=(az,i,p),interior_mass=float(dist),
                             atoms=[(int(np.sign(w)),int(a),round(float(t),5),round(float(phi),5),round(float(fr),6))
                                    for (w,a,t,phi),fr in zip(atoms,weights)]))
        del fields,data,true,gram,xyz
    f=coo_matrix((focus.val,(focus.row,focus.col)),shape=(len(focus.rhs),len(CLOCKS)*count+1)).tocsr()[:,:-1]
    f.eliminate_zeros();h=np.asarray(focus.rhs)
    TT=time_weights()[::2];J=np.asarray(material);Z=np.asarray(world)
    base14=np.einsum('tk,ptc->pkc',TT,J);old14=base14[:,:,ids]
    oldf=f[:,(np.arange(len(CLOCKS))[:,None]*count+ids).ravel()]
    broad=np.einsum('tk,ptc->pkc',TT,Z)
    keep=[int(np.argmax(scores))]+[k for k,x in enumerate(scores) if x>=max(scores)-.7]
    print('ACTUAL_SPATIAL_AND_TIME_WINNERS',[(scores[k],meta[k]) for k in dict.fromkeys(keep)][:12],flush=True)
    print('REAL_FOCAL_SUPPORT',f.shape,f.nnz,float(h.min()),float(h[oldf.getnnz(axis=1)>0].min(initial=np.inf)),flush=True)
    to2=lambda u:u.reshape(len(scores),-1)
    cases=[('old14',to2(old14),None),('old14_focal',to2(old14),(oldf,h)),
           ('all143_oldspace',to2(J[:,:,ids]),None),('wide14',to2(base14),None),
           ('wide14_focal',to2(base14),(f,h)),('all143_wide',to2(J),None),
           ('old14_and_cubic_world',np.column_stack((to2(old14),to2(broad))),None)]
    report={}
    for bound in (.125,.5):
        for title,rows,focus_pair in cases:
            result=solve_model(scores,rows,meta,bound,focus_pair)
            report[str((title,bound))]=result
            print('PHYSICAL_CONTACT_ABLATION',title,bound,json.dumps({k:v for k,v in result.items() if k!='support'}),
                  json.dumps(result['support'][:2]),flush=True)
    Path('weak-cap-'+str(m)+'.json').write_text(json.dumps(report))
    np.savez_compressed('cap-controls-'+str(m)+'.npz',scores=scores,centers=np.array(centers))
if __name__=='__main__':main()
