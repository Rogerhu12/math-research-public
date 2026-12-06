"""Apply a physical graph about a true principal ray, including additional marked focal and short-chord constraints."""
import json,sys,time
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
from scipy.optimize import linprog
import r940_tilt_a_physical_spindle_graph_by_the_measured_metric_ray_and_retain_the_exact_differential_of_both_reflected_chord_ends as graph
import r940_correct_the_true_two_dimensional_spindle_surface_with_positive_horizontal_graphs_using_both_signed_endpoints_and_all_current_material_rays as old
import r940_restore_eight_measured_two_dimensional_physical_graphs_and_their_separate_height_corrections_on_the_entire_spindle_movie as movie
prev,full,fit,core,area,earlier,experiment = old.prev,old.full,old.fit,old.core,old.area,old.earlier,old.experiment
top=old.top


def active(F,X):
    return F.active(np.atleast_2d(X))


def propose(f,patch,D,edges,oldnear,oldfar,aux,mode,radius,pin,amplitude):
    kpack,mpack=aux
    A,B=[],[]
    eq=[]
    n=f.size
    scale=amplitude
    kold=float(abs(patch['K']).max())
    gold=np.array([float(abs(p[0]-1.).max()) for p in mpack])
    def add(M,b,ep=0.):
        M=np.atleast_2d(M)
        A.append(np.column_stack((scale*M,np.broadcast_to(ep,(len(M),)))))
        B.append(np.broadcast_to(b,(len(M),)))
    for j,(W,N,kv,vec) in enumerate(kpack):
        avail=active(f,W[0])
        ids=np.flatnonzero(avail)
        if not len(ids):continue
        # Keep every seventh transverse index independent of the linear proposal.
        # All base points may drive this model; new displaced parameters remain reserved.
        if not len(ids):continue
        score=abs(kv[ids]).max(axis=1)
        ids=ids[np.unique(np.r_[top(score,150),np.linspace(0,len(ids)-1,min(95,len(ids)),dtype=int)])]
        lim=(kold if j==0 else max(1./radius,float(abs(kv).max()))+.00008)
        ep=-1. if mode=='curvature' and j==0 else 0.
        for a in (0,1):
            row=graph.curvature_rows(f,W[0,ids],N[ids],vec[ids,a],kv[ids,a])
            add( row,lim-kv[ids,a],ep);add(-row,lim+kv[ids,a],ep)
    for j,(kv,vec) in enumerate(mpack):
        V=D[j];ids=np.flatnonzero(active(f,V['W'][0]))
        if not len(ids):continue
        score=abs(kv[ids]-1.).max(axis=1)
        ids=ids[np.unique(np.r_[top(score,100),np.linspace(0,len(ids)-1,min(32,len(ids)),dtype=int)])]
        ep=-1. if mode=='metric' and j>=len(D)-2 else 0.
        lim=gold[j]+(.00004 if j<len(D)-2 else 0.)
        for a in (0,1):
            row=graph.ray_rows(f,V['W'][0,ids],vec[ids,a],kv[ids,a])
            add(row,1.+lim-kv[ids,a],ep);add(-row,kv[ids,a]-1.+lim,ep)
    for sign,kind,P,N,mask,_,_ in edges:
        if not active(f,P).any():continue
        delta=P[1]*mask[1]-P[0]*mask[0];dist2=delta@delta
        if dist2<1e-14:continue
        orig=2*sign*radius*((N[0]*mask[0])@delta)-dist2
        row=graph.both_reflected_ends(f,P[:1],P[1:],N[:1],mask[:1],mask[1:],np.array([sign]),radius)[0]
        if kind=='short':
            head=dist2*(max(1.,radius*oldnear)-1.+radius*.000006)
        else:
            penetration=max(0.,oldfar[int(sign>0)])+8e-10
            head=2*radius*penetration-penetration**2
            if pin and orig > -.000002:
                a,b,_=f.read_basis(P)
                tang=b[0]-np.einsum('mi,i->m',b[0],N[0])[:,None]*N[0]
                for v in (a[0],a[1],*tang.T):
                    nm=abs(v).max()
                    if nm>2e-12:eq.append(np.r_[v/nm,0.])
        add(row/dist2,(head-orig)/dist2)
    if not A:return None,None
    ans=linprog(np.r_[np.zeros(n),1.],A_ub=np.vstack(A),b_ub=np.concatenate(B),
                A_eq=np.array(eq) if eq else None,b_eq=np.zeros(len(eq)) if eq else None,
                bounds=[(-1.,1.)]*n+[(-.030,.04)],method='highs')
    if not ans.success:return None,dict(status=int(ans.status))
    return ans.x[:n]*scale,dict(status=0,predicted_shift=float(ans.x[-1]),rows=sum(map(len,A)),pins=len(eq))



def read_start(cfg,src,j,M):
    t=M.ts[j];H=M.hard(t);D=[];mesh=[];refs=[];PL=[];SP=[]
    for k in range(cfg['anchors'][str(j)]['count']):
        d=area.read(src,f'actual-physical-graph-world-{j}-{k}.npz')
        d['rules']=area.weights(d['x'],d['u']);d['dm']=np.sqrt(np.linalg.det(d['reference_G']))
        d['den']=d['rules']@d['dm']+core.HARD;D.append(d)
        a=area.read(src,f'actual-physical-graph-mesh-{j}-{k}.npz')
        r=area.read(src,cfg['reference'][k%2])
        ref=dict(upper=r['P1'],lower=r['CR'],pl=area.pl(r['X'],r['F']));refs.append(ref)
        PL.append(area.pl(a['X'],a['F'])/ref['pl']-1.)
        SP.append(max(a['ratios']));p,side=earlier.mesh_half(a);mesh.append((p['W'],p['N'],side,a['F']))
    patch=area.read(src,f'actual-physical-graph-patch-{j}.npz')
    ch=json.loads((src/f'actual-physical-graph-contacts-{j}.json').read_text())
    return t,H,D,mesh,refs,np.asarray(PL),np.asarray(SP),patch,ch


def physical_spectra(d):
    return old.rays(d['W'],d['N'])


def add_bare_samples(M,t,patch,out,j):
    uv=patch['coordinate'];norm=uv.copy();norm[:,1]/=2*np.pi
    _,first=np.unique(norm,axis=0,return_index=True);first=np.sort(first)
    tree=cKDTree(norm[first]);seeds=np.unique(np.r_[top(abs(patch['K']).max(axis=1),120),np.linspace(0,len(uv)-1,87,dtype=int)])
    _,ix=tree.query(norm[seeds],k=min(7,len(first)))
    points=[]
    for n,neighbors in zip(seeds,ix):
        for q in first[neighbors[1:]]:
            if abs(uv[q,1]-uv[n,1])>np.pi:continue
            points.append(.3819660112501051*uv[n]+.6180339887498949*uv[q])
    U=np.unique(np.asarray(points),axis=0)
    W=[];N=[];K=[]
    for group in np.array_split(np.arange(len(U)),max(1,(len(U)+149)//150)):
        f=M.eval(t,U[group,0],U[group,1],True)
        W.append(full.base.core.pack(f));N.append(f['N']);K.append(f['K'])
    d=dict(coordinate=U,W=np.concatenate(W,axis=1),N=np.vstack(N),K=np.vstack(K))
    np.savez_compressed(out/f'new-interior-bare-spindle-validation-{j}.npz',**d)
    return d


def outward(D):
    P=[];Ns=[]
    for d in D:
        W,N=d['W'],d['N'];lo=d['x']<=min(d['x'])+1e-10
        sig=np.sum(W[0,lo,:2]*N[lo,:2],axis=1)
        if sig.min()*sig.max()<=0:raise ArithmeticError("Missing true waist orientation")
        P.append(W[0]);Ns.append(np.sign(sig[0])*N)
    return cKDTree(np.vstack(P)),np.vstack(Ns)


def sparse_ids(patch,novel):
    # Preserve high curvature and a spatially distributed sample of the dense patch,
    # then include every new independently evaluated bare material point.
    count=len(patch['N'])
    ix=np.unique(np.r_[top(abs(patch['K']).max(axis=1),130),np.linspace(0,count-1,min(count,1050),dtype=int)])
    return ix


def augmented(D,H,patch,novel,ids,rad):
    P=np.vstack((patch['W'][0,ids],novel['W'][0]))
    N=np.vstack((patch['N'][ids],novel['N']))
    tree,known=outward(D);gap,k=tree.query(P)
    dot=np.einsum('ni,ni->n',N,known[k])
    if np.min(abs(dot))<.85:raise ArithmeticError("Nearby true atlas normals do not orient the added patch")
    PN=N*np.sign(dot)[:,None]
    hard=dict(X=np.vstack((H[0],P)),N=np.vstack((H[1],PN)))
    ch=earlier.measured.all_pairs.ordered_chords(D,hard,rad)
    return ch,(hard['X'],hard['N'])


def add_witness(pairs,ch,D,H):
    records=prev.ends(D,H,ch)
    known={(sg,kind,*P.ravel(),*mask.ravel()) for sg,kind,P,N,mask,_,_ in pairs}
    added=0
    for row in records:
        sg,kind,P,N,mask,_,_=row
        key=(sg,kind,*P.ravel(),*mask.ravel())
        if key not in known:pairs.append(row);known.add(key);added+=1
    return added


def ray_candidates(kpack,mpack,D,mode,cover):
    choices=[]
    if mode=='curvature':
        W,N,vals,dirs=kpack[0]
        for index in top(abs(vals).max(axis=1),min(300,len(N))):
            if all(np.linalg.norm(W[0,index]-p[0])>.024 for p in choices):
                ia=int(np.argmax(abs(vals[index])))
                choices.append((W[0,index],N[index],dirs[index,ia]))
            if len(choices)>=3:break
    else:
        for src in (-2,-1):
            vals,dirs=mpack[src];W,N=D[src]['W'],D[src]['N']
            for k in top(abs(vals-1.).max(axis=1),min(180,len(N))):
                if W[0,k,2]>.0522 and all(np.linalg.norm(W[0,k]-p[0])>.04 for p in choices):
                    ia=int(np.argmax(abs(vals[k]-1.)))
                    choices.append((W[0,k],N[k],dirs[k,ia]));break
    for C,N,V in choices:
        # (N +/- V)/sqrt(2) gives maximum |e.V| times the projected ray length.
        axes=(N,(N+.7*V)/np.sqrt(1.49)) if mode=='curvature' else ((V+N)/np.sqrt(2.),(V-N)/np.sqrt(2.))
        for axis in axes:
            for w in ((.018,.042,.085,.15) if mode=='curvature' else (.024,.072,.16,.26)):
                F=graph.TiltedGraph(C,axis,V,w,.85*w,.65*w)
                span=np.array([F.depth,w,F.height])
                radius=float(np.linalg.norm(span))
                if C[2]-abs(F.rotation[:,2])@span<=.052:continue
                if cover.lower(C,radius+.004)<=radius+.001:continue
                yield F,w


def merged(patch,D):
    ww=[patch['W']];nn=[patch['N']]
    for d in D:
        score=abs(d['K']).max(axis=1)
        ids=np.unique(np.r_[top(score,75),np.linspace(0,len(score)-1,36,dtype=int)])
        ww.append(d['W'][:,ids]);nn.append(d['N'][ids])
    W=np.concatenate(ww,axis=1);N=np.vstack(nn);K,_=old.rays(W,N)
    return dict(W=W,N=N,K=K)


def moved(d,F,co,b=0.):
    W=full.height(F.apply(d['W'],co),b)
    K,N=fit.geometry(W,d['N'])
    return dict(d,W=W,N=N,K=K)


def run(cfg,src,out,j,M,emit):
    r=cfg['radius'];t,H,D,mesh,refs,PL,SP,patch,ch=read_start(cfg,src,j,M)
    extra=add_bare_samples(M,t,patch,out,j);ids=sparse_ids(patch,extra)
    area_ch,Haug=augmented(D,H,patch,extra,ids,r)
    emit('independent_bare_points_and_extended_chords',index=j,new_points=len(extra['N']),fresh_peak=float(abs(extra['K']).max()),near=experiment.ball(area_ch)[0],far=experiment.ball(area_ch)[1].tolist())
    steps=0
    for stage,mode in enumerate(('curvature','metric','curvature','metric','curvature','metric')):
        K0,G0,A0=old.diag(D);kf=merged(patch,D)
        bas=float(abs(kf['K']).max());held=float(abs(extra['K']).max())
        bnear,bfar=experiment.ball(ch);enear,efar=experiment.ball(area_ch)
        contacts=prev.ends(D,H,ch)
        add_witness(contacts,area_ch,D,Haug)
        kp=[(d['W'],d['N'],*physical_spectra(d)) for d in [kf,*D]]
        mp=[old.rays(d['W'],d['N'],d['reference_G']) for d in D]
        cover=full.base.Cover(H[:2])
        accepted=False
        for round_id in range(2):
            proposals=[]
            added=0;models=0
            for F,w in ray_candidates(kp,mp,D,mode,cover):
                co,data=propose(F,kf,D,contacts,max(enear,bnear),np.maximum(efar,bfar),(kp,mp),mode,r,False,.11*w*w)
                models+=1
                if co is None or max(abs(co))<1.e-15:continue
                for alpha in (1.,.55,.24,.095,.035):
                    c=alpha*co
                    if F.lipschitz_along_outward(c)>=.55:continue
                    val=moved(kf,F,c);pk=float(abs(val['K']).max())
                    if pk>bas+.00012:continue
                    dd=[dict(d,W=F.apply(d['W'],c)) for d in D]
                    b=experiment.average_root(dd)
                    if b is None:continue
                    gg=np.array([abs(core.physical(full.height(d['W'],b),d['N'],d['reference_G'])[3]).max() for d in dd])
                    if np.any(gg>G0+.00012):continue
                    score=bas-pk if mode=='curvature' else max(G0[-2:])-max(gg[-2:])
                    if score>.000018:proposals.append((-score,F,c,b,data))
            emit('ray_models',index=j,stage=stage,round=round_id,mode=mode,models=models,proposals=len(proposals),base_metric=G0[-2:].tolist(),base_union_focal=bas,cut_rows=len(contacts))
            for _,F,c,b,meta in sorted(proposals,key=lambda a:a[0])[:9]:
                pp=F.apply(patch['W'],c);dd=[dict(d,W=F.apply(d['W'],c)) for d in D]
                mm=[(F.apply(w,c),n,sign,fac) for w,n,sign,fac in mesh]
                V,HH,L,(pw,pn,pk)=prev.checked.physical(j,t,dd,H,mm,b,[],np.zeros(0),pp,patch['N'])
                more=moved(extra,F,c,b)
                K,G,A=old.diag(V);peak=max(float(abs(pk).max()),float(K.max()))
                extra_peak=float(abs(more['K']).max())
                if peak>bas+.00014 or extra_peak>max(held,1/r)+.00025 or np.any(G>G0+.00012):continue
                if mode=='curvature' and peak>=bas-.000014:continue
                if mode=='metric' and max(G[-2:])>=max(G0[-2:])-.000014:continue
                if np.any(K>np.maximum(K0,1/r)+.00018) or np.any(abs(A[-2:])>abs(A0[-2:])+.00002):continue
                pl=np.array([area.pl(X,Ft)/ref['pl']-1 for (X,_,Ft),ref in zip(L,refs)])
                if np.any(abs(pl[-2:])>abs(PL[-2:])+.00002):continue
                cc=earlier.measured.all_pairs.ordered_chords(V,dict(X=HH[0],N=HH[1]),r)
                near,far=experiment.ball(cc)
                if near>max(1/r,bnear)+.000014 or np.any(far>np.maximum(bfar,0.)+1.5e-9):
                    # Reconstruct the same pair at the unmodified BASE material points
                    # using its retained source/target indices, then append its derivative.
                    added+=add_witness(contacts,cc,D,H)
                    emit('new_layout_chord_cut',index=j,stage=stage,near=near,far=far.tolist(),peak=peak);continue
                pd=dict(patch,W=pw,N=pn,K=pk)
                ec,EH=augmented(V,HH,pd,more,ids,r)
                nr,fr=experiment.ball(ec)
                if nr>max(1/r,enear)+.000014 or np.any(fr>np.maximum(efar,0.)+1.5e-9):
                    added+=add_witness(contacts,ec,D,Haug)
                    emit('independent_patch_chord_cut',index=j,stage=stage,near=nr,far=fr.tolist(),peak=peak);continue
                spec=core.old.middle.systems(L,refs,cfg['loads']);sp=np.array([max(q['ratios']) for q in spec])
                if np.any(sp>SP+.00012):continue
                for k,(d,d0,a) in enumerate(zip(V,D,spec)):
                    for key in ('rules','dm','den'):d[key]=d0[key]
                    np.savez_compressed(out/f'actual-tilted-graph-world-{j}-{k}.npz',**d)
                    np.savez_compressed(out/f'actual-tilted-graph-mesh-{j}-{k}.npz',**a)
                np.savez_compressed(out/f'accepted-tilted-graph-{j}-{steps}.npz',index=j,time=t,center=F.center,
                    axis=F.e,slope=F.rotation[2],width=F.width,height=F.height,depth=F.depth,dimensions=np.array(F.shape)+6,coefficient=c,extra_height=b)
                np.savez_compressed(out/f'actual-tilted-graph-patch-{j}.npz',**pd)
                np.savez_compressed(out/f'actual-tilted-graph-independent-{j}.npz',**more)
                (out/f'actual-tilted-graph-contacts-{j}.json').write_text(json.dumps(cc))
                (out/f'actual-tilted-graph-enlarged-contacts-{j}.json').write_text(json.dumps(ec))
                emit('accepted',index=j,stage=stage,step=steps,mode=mode,union_focal=peak,patch=float(abs(pk).max()),fresh_peak=extra_peak,
                    near=near,far=far.tolist(),extended_near=nr,extended_far=fr.tolist(),metric=G.tolist(),layout_curvatures=K.tolist(),area=A[-2:].tolist(),
                    PL=pl[-2:].tolist(),spectra=sp.tolist(),speed=1-F.lipschitz_along_outward(c),linear=meta)
                steps+=1;accepted=True;D,H,Haug,patch,extra,ch,area_ch,PL,SP=V,HH,EH,pd,more,cc,ec,pl,sp
                mesh=[(full.height(w,b),n,sg,ft) for w,n,sg,ft in mm]
                break
            if accepted or added==0:break
        if not accepted and stage>=1:break


def main(cfg,src,out):
    pc=json.loads((Path(__file__).resolve().parents[1]/cfg['physical_config']).read_text());M=movie.Movie(pc,src)
    records=[];tic=time.perf_counter()
    def emit(kind,**kw):
        d=dict(event=kind,seconds=time.perf_counter()-tic,**kw);records.append(d)
        (out/'summary.json').write_text(json.dumps(records,allow_nan=False));print('REGISTERED_TILTED_SPINDLE_RAYS',json.dumps(d),flush=True)
    for j in (3,8):run(cfg,src,out,j,M,emit)

if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
