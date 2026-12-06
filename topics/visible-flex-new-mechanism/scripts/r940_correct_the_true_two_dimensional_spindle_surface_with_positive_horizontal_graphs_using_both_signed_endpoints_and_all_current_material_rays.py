"""Change a true two-dimensional physical neighborhood while retaining both ordered ends, all Gram layouts and the actual area root."""
from pathlib import Path
import json
import sys
import time
import numpy as np
from scipy.optimize import linprog
import r940_apply_a_true_two_dimensional_spindle_graph_with_a_fixed_horizontal_normal_and_a_flat_normal_depth_window as graph
import r940_expand_the_measured_incident_spindle_patch_about_an_independent_fixed_contact_endpoint_and_keep_all_previous_material_and_ball_tests as prev
import r940_restore_the_full_source_strength_and_positive_contact_similarities_on_the_complete_spindle_movie as movie
full,fit,core,area,earlier,experiment = prev.full,prev.fit,prev.core,prev.area,prev.earlier,prev.experiment


def rays(W,N,reference=None):
    T = np.swapaxes(W[1:3],0,1)
    G = T@T.transpose(0,2,1)
    if reference is None:
        a,m,c = (-np.sum(N*q,axis=1) for q in W[3:6])
        mat = np.stack((a,m,m,c),axis=1).reshape(-1,2,2)
        base = G
    else:
        mat,base = G,reference
    R = np.linalg.inv(np.linalg.cholesky(base))
    val,U = np.linalg.eigh(R@mat@R.transpose(0,2,1))
    vec = (T.transpose(0,2,1)@R.transpose(0,2,1)@U).transpose(0,2,1)
    vec /= np.linalg.norm(vec,axis=2)[:,:,None]
    return val,vec


def prepare(cfg,src,j,M):
    t=M.ts[j]
    H=M.hard(t)
    D,meshes,refs,pl,sp=[],[],[],[],[]
    for k in range(cfg['anchors'][str(j)]['count']):
        v=area.read(src,f'actual-similarity-source-world-{j}-{k}.npz')
        m=area.read(src,f'actual-similarity-source-mesh-{j}-{k}.npz')
        v['rules']=area.weights(v['x'],v['u'])
        v['dm']=np.sqrt(np.linalg.det(v['reference_G']))
        v['den']=v['rules']@v['dm']+core.HARD
        r=area.read(src,cfg['reference'][k%2])
        ref=dict(upper=r['P1'],lower=r['CR'],pl=area.pl(r['X'],r['F']))
        refs.append(ref);pl.append(area.pl(m['X'],m['F'])/ref['pl']-1.)
        part,side=earlier.mesh_half(m)
        meshes.append((part['W'],part['N'],side,m['F']))
        sp.append(max(m['ratios']))
        D.append(v)
    patch=area.read(src,f'actual-similarity-source-patch-{j}.npz')
    ch=json.loads((src/f'actual-similarity-ordered-contacts-{j}.json').read_text())
    return t,H,D,meshes,refs,np.array(pl),np.array(sp),patch,ch


def top(scores,n):
    return np.argsort(-scores,kind='stable')[:n]


def active(f,X):
    v=(X-f.center)@f.tangent
    d=(X-f.center)@f.e
    (z0,z1),(v0,v1)=f.domains
    return (X[:,2]>z0)&(X[:,2]<z1)&(v>v0)&(v<v1)&(abs(d)<f.depth)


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
        if j==0:ids=ids[ids%7!=4]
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
        row=graph.ordered_rows(f,P[:1],P[1:],N[:1],mask[:1],mask[1:],np.array([sign]),radius)[0]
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


def directions(D,patch,kpack,mpack,mode,cover):
    choices=[]
    if mode=='curvature':
        W,N,K,V=kpack[0]
        ids=np.flatnonzero(np.arange(len(N))%7!=4)
        score=abs(K[ids]).max(axis=1)
        for i in ids[top(score,120)]:
            if all(np.linalg.norm(W[0,i]-p)>.030 for p,_,_ in choices):
                choices.append((W[0,i],N[i],float(abs(K[i]).max())))
            if len(choices)>=2:break
    else:
        for i in (-1,-2):
            W,N=D[i]['W'],D[i]['N'];value=abs(mpack[i][0]-1.).max(axis=1)
            for k in top(value,70):
                if .053<W[0,k,2] and all(np.linalg.norm(W[0,k]-c)>.035 for c,_,_ in choices):
                    choices.append((W[0,k],N[k],float(value[k])))
                if len(choices)>=4:break
    for C,N,_ in choices:
        if np.linalg.norm(N[:2])<.1 or C[2]<=.0525:continue
        for width in ((.042,.092,.17) if mode=='curvature' else (.021,.060,.14,.26)):
            zlo=max(.0521,C[2]-.9*width)
            zhi=C[2]+.9*width
            R=float(np.sqrt(width**2+(.8*width)**2+max(zhi-C[2],C[2]-zlo)**2))
            if cover.lower(C,R+.004)<=R+.001:continue
            if zhi-zlo<.004:continue
            yield graph.Graph(C,N,(zlo,zhi),(-width,width),.8*width,12,13),width


def diag(D):
    return (np.array([abs(v['K']).max() for v in D]),
            np.array([abs(core.physical(v['W'],v['N'],v['reference_G'])[3]).max() for v in D]),
            np.array([v['area'] for v in D]))


def run(cfg,src,out,j,M,emit):
    radius=cfg['radius']
    t,H,D,meshes,refs,PL,SP,patch,ch=prepare(cfg,src,j,M)
    steps=0
    for step in range(4):
        mode='curvature' if step%2==0 else 'metric'
        oldk,oldg,oldarea=diag(D)
        oldnear,oldfar=experiment.ball(ch)
        edges=prev.ends(D,H,ch)
        bas=abs(patch['K']).max()
        held=np.arange(len(patch['N']))%7==4
        hh=abs(patch['K'][held]).max()
        kpack=[(d['W'],d['N'],*rays(d['W'],d['N'])) for d in [patch,*D]]
        mpack=[rays(d['W'],d['N'],d['reference_G']) for d in D]
        proposals=[]
        count=0
        cover=full.base.Cover(H[:2])
        for F,width in directions(D,patch,kpack,mpack,mode,cover):
            for pin in (True,False):
                co,data=propose(F,patch,D,edges,oldnear,oldfar,(kpack,mpack),mode,radius,pin,.09*width**2)
                count+=1
                if co is None or abs(co).max()<1e-14:continue
                for alpha in (1.,.5,.2,.075,.025):
                    c=alpha*co
                    if F.lipschitz_along_outward(c)>=.5:continue
                    pw=F.apply(patch['W'],c)
                    pk=abs(fit.geometry(pw,patch['N'])[0]).max(axis=1)
                    if pk.max()>bas+7e-6 or pk[held].max()>hh+.00025:continue
                    dd=[dict(d,W=F.apply(d['W'],c)) for d in D]
                    b=experiment.average_root(dd)
                    if b is None:continue
                    trueg=[];truek=[]
                    for d in dd:
                        z=full.height(d['W'],b)
                        k,n=fit.geometry(z,d['N'])
                        trueg.append(float(abs(core.physical(z,n,d['reference_G'])[3]).max()))
                        truek.append(float(abs(k).max()))
                    g=np.array(trueg)
                    if np.any(g>oldg+.00016) or np.any(truek>np.maximum(1/radius,oldk)+.00012):continue
                    reduction=(bas-pk.max()) if mode=='curvature' else (max(oldg[-2:])-max(g[-2:]))
                    if reduction<.000025:continue
                    proposals.append((-reduction,F,c,b,data))
        emit('two_dimensional_trials',index=j,stage=step,mode=mode,models=count,passing_layout_proposals=len(proposals),old_focal=float(bas),old_current_gram=oldg[-2:].tolist(),current_metric_centers=[D[k]['W'][0,np.argmax(abs(mpack[k][0]-1.).max(axis=1))].tolist() for k in (-2,-1)])
        success=False
        for score,F,c,b,data in sorted(proposals,key=lambda v:v[0])[:12]:
            pw=F.apply(patch['W'],c)
            dd=[dict(d,W=F.apply(d['W'],c)) for d in D]
            mm=[(F.apply(w,c),n,side,tri) for w,n,side,tri in meshes]
            V,H2,L,(newW,newN,newK)=prev.checked.physical(j,t,dd,H,mm,b,[],np.zeros(0),pw,patch['N'])
            new_k,new_g,new_a=diag(V)
            if (np.any(new_k>np.maximum(1/radius,oldk)+.00012) or np.any(new_g>oldg+.00016) or
                np.any(abs(new_a[-2:])>abs(oldarea[-2:])+.000025)):continue
            peak=float(abs(newK).max())
            if peak>bas+.000015 or float(abs(newK[held]).max())>hh+.00026:continue
            pl=np.array([area.pl(X,tri)/ref['pl']-1. for (X,_,tri),ref in zip(L,refs)])
            if np.any(abs(pl[-2:])>abs(PL[-2:])+.000025):continue
            cc=earlier.measured.all_pairs.ordered_chords(V,dict(X=H2[0],N=H2[1]),radius)
            near,far=experiment.ball(cc)
            if near>max(1./radius,oldnear)+.00002 or np.any(far>np.maximum(oldfar,0.)+2.e-9):
                emit('ordered_veto',index=j,stage=step,near=near,far=far.tolist(),peak=peak);continue
            sy=core.old.middle.systems(L,refs,cfg['loads'])
            sp=np.array([max(s['ratios']) for s in sy])
            if np.any(sp>SP+.00012):continue
            if mode=='curvature' and peak>bas-.000012:continue
            if mode=='metric' and max(new_g[-2:])>=max(oldg[-2:])-.000012:continue
            for k,(d,old,sys0) in enumerate(zip(V,D,sy)):
                for key in ('rules','dm','den'):d[key]=old[key]
                np.savez_compressed(out/f'actual-physical-graph-world-{j}-{k}.npz',**d)
                np.savez_compressed(out/f'actual-physical-graph-mesh-{j}-{k}.npz',**sys0)
            np.savez_compressed(out/f'accepted-physical-graph-{j}-{steps}.npz',index=j,time=t,center=F.center,
                normal=F.e,domains=np.array(F.domains),depth=F.depth,dimensions=np.array(F.shape)+6,
                coefficient=c,extra_height=b)
            np.savez_compressed(out/f'actual-physical-graph-patch-{j}.npz',coordinate=patch['coordinate'],W=newW,N=newN,K=newK)
            (out/f'actual-physical-graph-contacts-{j}.json').write_text(json.dumps(cc))
            emit('accepted',index=j,stage=step,mode=mode,controls=len(c),positive_speed=1.-F.lipschitz_along_outward(c),height=b,
                 peak=peak,held=float(abs(newK[held]).max()),gram=new_g.tolist(),curvatures=new_k.tolist(),near=near,far=far.tolist(),area=new_a[-2:].tolist(),pl=pl[-2:].tolist(),spectrum=sp.tolist(),model=data)
            steps+=1;success=True
            meshes=[(full.height(w,b),n,side,tri) for w,n,side,tri in mm]
            D,H,PL,SP,patch,ch=V,H2,pl,sp,dict(patch,W=newW,N=newN,K=newK),cc
            break
        if not success and step>=1:break


def main(cfg,src,out):
    pa=json.loads((Path(__file__).resolve().parents[1]/cfg['physical_config']).read_text())
    M=movie.Movie(pa,src)
    tic=time.perf_counter();records=[]
    def emit(kind,**kw):
        a=dict(event=kind,seconds=time.perf_counter()-tic,**kw);records.append(a)
        (out/'summary.json').write_text(json.dumps(records,allow_nan=False))
        print('REGISTERED_TWO_DIMENSIONAL_PHYSICAL_GRAPH',json.dumps(a),flush=True)
    for j in (3,8):run(cfg,src,out,j,M,emit)


if __name__=='__main__':
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
