"""Repair a measured signed distant contact and independent short-chord and Gram witnesses."""
import json,sys,time
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.spatial import cKDTree
import r940_repair_both_outer_material_focal_witnesses_and_the_measured_metric_rays_of_the_spindle_with_tilted_graphs_and_new_short_chord_cuts as tilt
import r940_release_the_depth_derivative_of_a_marked_spindle_metric_ray_and_bound_its_complete_oriented_support_against_the_true_polar_disk as strain
import r940_restore_every_ordered_tilted_physical_graph_on_the_whole_moving_spindle_and_check_independent_bare_material_points as movie

old,full,area,core,earlier,experiment,prev,top=tilt.old,tilt.full,tilt.area,tilt.core,tilt.earlier,tilt.experiment,tilt.prev,tilt.top
active=tilt.active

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
        
        if not len(ids):continue
        score=abs(kv[ids]).max(axis=1)
        ids=ids[np.unique(np.r_[top(score,150),np.linspace(0,len(ids)-1,min(95,len(ids)),dtype=int)])]
        lim=(kold if j==0 else max(1./radius,float(abs(kv).max()))+.00008)
        ep=-1. if mode=='curvature' and j==0 else 0.
        for a in (0,1):
            row=tilt.graph.curvature_rows(f,W[0,ids],N[ids],vec[ids,a],kv[ids,a])
            add( row,lim-kv[ids,a],ep);add(-row,lim+kv[ids,a],ep)
    for j,(kv,vec) in enumerate(mpack):
        V=D[j];ids=np.flatnonzero(active(f,V['W'][0]))
        if not len(ids):continue
        score=abs(kv[ids]-1.).max(axis=1)
        ids=ids[np.unique(np.r_[top(score,100),np.linspace(0,len(ids)-1,min(32,len(ids)),dtype=int)])]
        ep=-1. if mode=='metric' and j>=len(D)-2 else 0.
        lim=gold[j]+(.00004 if j<len(D)-2 else 0.)
        for a in (0,1):
            row=tilt.graph.ray_rows(f,V['W'][0,ids],vec[ids,a],kv[ids,a])
            add(row,1.+lim-kv[ids,a],ep);add(-row,kv[ids,a]-1.+lim,ep)
    for sign,kind,P,N,mask,_,_ in edges:
        incident=active(f,P).any()
        if not incident and mode not in ("far","short"):continue
        delta=P[1]*mask[1]-P[0]*mask[0];dist2=delta@delta
        if dist2<1e-14:continue
        orig=2*sign*radius*((N[0]*mask[0])@delta)-dist2
        row=tilt.graph.both_reflected_ends(f,P[:1],P[1:],N[:1],mask[:1],mask[1:],np.array([sign]),radius)[0]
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
        if mode=='far' and kind=='far' and oldfar[int(sign>0)]>0:
            limit=max(0.,float(max(oldfar)))
            add(row/(2*radius),(2*radius*limit-limit**2-orig)/(2*radius),-1.)
        elif mode=='short' and kind=='short':
            add(row/(dist2*radius),(head-orig)/(dist2*radius),-1.)
        else:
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
        d=area.read(src,f'actual-tilted-graph-world-{j}-{k}.npz')
        d['rules']=area.weights(d['x'],d['u']);d['dm']=np.sqrt(np.linalg.det(d['reference_G']))
        d['den']=d['rules']@d['dm']+core.HARD;D.append(d)
        a=area.read(src,f'actual-tilted-graph-mesh-{j}-{k}.npz')
        r=area.read(src,cfg['reference'][k%2])
        ref=dict(upper=r['P1'],lower=r['CR'],pl=area.pl(r['X'],r['F']));refs.append(ref)
        PL.append(area.pl(a['X'],a['F'])/ref['pl']-1.)
        SP.append(max(a['ratios']));p,side=earlier.mesh_half(a);mesh.append((p['W'],p['N'],side,a['F']))
    patch=area.read(src,f'actual-tilted-graph-patch-{j}.npz')
    ch=json.loads((src/f'actual-tilted-graph-contacts-{j}.json').read_text())
    return t,H,D,mesh,refs,np.asarray(PL),np.asarray(SP),patch,ch



def chord_inventory(edges,r):
    result=[]
    for sg,kind,P,N,mask,ki,kj in edges:
        d=P[1]*mask[1]-P[0]*mask[0]
        sig=sg*(d@(N[0]*mask[0]));dd=d@d
        pen=(2*r*sig-dd)/(r+np.linalg.norm(d-sg*r*N[0]*mask[0]))
        result.append(dict(kind=kind,sign=sg,source=P[0].tolist(),target=P[1].tolist(),source_N=N[0].tolist(),
                           target_N=N[1].tolist(),source_layout=ki,target_layout=kj,reflection=mask[:,2].tolist(),
                           length=np.sqrt(dd),penetration=pen,critical_radius=dd/(2*sig) if sig>1e-14 else None,
                           inverse=2*sig/dd if dd>1e-18 else None))
    return result


def box_fields(kp,mp,D,edges,mode,cover,r):
    seeds=[]
    if mode in ('far','short'):
        kind=mode
        inv=chord_inventory(edges,r)
        records=sorted(zip(inv,edges),key=lambda v:-(v[0]['penetration'] if kind=='far' else (v[0]['inverse'] or 0.)))
        used=0
        for rec,edge in records:
            if rec['kind']!=kind:continue
            if kind=='far' and rec['penetration']<=0:continue
            if used>=3:break
            used+=1
            sg,_,P,N,mask,_,_=edge
            dw=(P[1]*mask[1]-P[0]*mask[0])
            # Align the in-plane slope with the true projected reflected chord.
            for i in (0,1):
                local=dw*mask[i]
                v=local-(local@N[i])*N[i]
                if np.linalg.norm(v)<1e-6:
                    v=np.cross(N[i],np.eye(3)[np.argmin(abs(N[i]))])
                v/=np.linalg.norm(v)
                seeds.append((P[i],N[i],v,False))
                seeds.append((P[i],v,N[i],True))
    elif mode=='metric':
        for layout in (-1,-2):
            val,vec=mp[layout];W,N=D[layout]['W'],D[layout]['N']
            selected=[]
            for i in top(abs(val-1).max(axis=1),min(220,len(N))):
                C=W[0,i]
                if C[2]<=.052 or any(np.linalg.norm(C-d)<.045 for d in selected):continue
                a=np.argmax(abs(val[i]-1));V=vec[i,a]
                seeds.append((C,V,N[i],True));selected.append(C)
                if len(selected)>=3:break
    else:
        W,N,val,vec=kp[0];selected=[]
        for i in top(abs(val).max(axis=1),min(400,len(N))):
            C=W[0,i]
            if any(np.linalg.norm(C-d)<.018 for d in selected):continue
            selected.append(C);a=np.argmax(abs(val[i]))
            seeds.append((C,N[i],vec[i,a],False));seeds.append((C,vec[i,a],N[i],True))
            if len(selected)>=4:break
    seen=set()
    for C,e,v,odd in seeds:
        for w in ((.032,.072,.14,.24) if mode=='metric' else (.02,.047,.092,.15)):
            key=tuple(np.round(np.r_[C,e,v,w,odd],11))
            if key in seen:continue
            seen.add(key)
            # The normal depth can be much thinner than the tangential extent;
            # an extended projected axis is safe whenever every true cap cell separates.
            F=strain.Strain(C,e,v,.65*w,(.24 if odd else .91)*w,(1.15 if odd else .36)*w,10,11,odd=odd)
            spans=np.array([F.depth,F.width,F.height])
            if C[2]-abs(F.rotation[:,2])@spans<=.05200001:continue
            if strain.clearance(F,cover)<=.001:continue
            yield F,w


def collect(patch,extra,D):
    combined=dict(W=np.concatenate([patch['W'],extra['W']],axis=1),N=np.vstack([patch['N'],extra['N']]))
    return tilt.merged(combined,D)


def run(cfg,src,out,j,M,emit):
    r=cfg['radius'];t,H,D,mesh,refs,PL,SP,patch,ch=read_start(cfg,src,j,M)
    extra=area.read(src,f'actual-tilted-graph-independent-{j}.npz')
    ids=tilt.sparse_ids(patch,extra)
    area_ch,Haug=tilt.augmented(D,H,patch,extra,ids,r)
    records=chord_inventory(prev.ends(D,Haug,area_ch),r)
    (out/f'all-original-expanded-chord-endpoints-{j}.json').write_text(json.dumps(records))
    w=max((v for v in records if v['kind']=='far'),key=lambda v:v['penetration'])
    emit('verified_original_signed_contact',index=j,witness=w)
    steps=0;empty=0
    schedule=('far','far','curvature','metric','short','metric','curvature','metric') if j==3 else ('curvature','metric','short','metric','curvature','metric')
    for stage,mode in enumerate(schedule):
        K0,G0,A0=old.diag(D);kf=collect(patch,extra,D)
        bas=float(abs(kf['K']).max())
        bnear,bfar=experiment.ball(ch);enear,efar=experiment.ball(area_ch)
        topfar=float(max(max(bfar),max(efar)));topnear=max(bnear,enear)
        if mode=='far' and topfar<=0:continue
        if mode=='short' and topnear<=1/r:continue
        edges=prev.ends(D,H,ch);tilt.add_witness(edges,area_ch,D,Haug)
        kp=[(d['W'],d['N'],*tilt.physical_spectra(d)) for d in [kf,*D]]
        mp=[old.rays(d['W'],d['N'],d['reference_G']) for d in D]
        cover=full.base.Cover(H[:2]);accepted=False
        for rnd in range(3):
            proposals=[];added=0;models=0
            for F,w in box_fields(kp,mp,D,edges,mode,cover,r):
                amplitude=(min(.09,.35*w) if F.odd else .13*w*w)
                co,meta=propose(F,kf,D,edges,topnear,np.maximum(bfar,efar),(kp,mp),mode,r,False,amplitude)
                models+=1
                if co is None or abs(co).max()<1e-15:continue
                for alpha in (1.,.5,.24,.095,.035):
                    c=co*alpha
                    if F.lipschitz_along_outward(c)>=.55:continue
                    pairs=strain.finite_chords(F,c,edges,r)
                    predicted_far=max((q[0] for q,e in zip(pairs,edges) if e[1]=='far'),default=-1.)
                    predicted_near=max((q[1] for q,e in zip(pairs,edges) if e[1]=='short'),default=0.)
                    if predicted_far>max(topfar,0.)+3e-6 or predicted_near>max(1/r,topnear)+.0015:continue
                    if mode=='far' and predicted_far>=topfar-1.e-7:continue
                    if mode=='short' and predicted_near>=topnear-.00008:continue
                    ww=F.apply(kf['W'],c);KK,_=tilt.fit.geometry(ww,kf['N']);pk=float(abs(KK).max())
                    if pk>bas+.00022:continue
                    dd=[dict(d,W=F.apply(d['W'],c)) for d in D];b=experiment.average_root(dd)
                    if b is None:continue
                    gg=np.array([abs(core.physical(full.height(d['W'],b),d['N'],d['reference_G'])[3]).max() for d in dd])
                    if np.any(gg>G0+.00012):continue
                    score={'far':topfar-predicted_far,'short':topnear-predicted_near,'curvature':bas-pk,'metric':max(G0[-2:])-max(gg[-2:])}[mode]
                    if score>(1.e-7 if mode=='far' else .000012):proposals.append((-score,F,c,b,meta))
            emit('contact_and_strain_models',index=j,stage=stage,mode=mode,round=rnd,models=models,proposals=len(proposals),rows=len(edges),union_peak=bas,far=topfar,near=topnear)
            for _,F,c,b,meta in sorted(proposals,key=lambda p:p[0])[:12]:
                pp=F.apply(patch['W'],c);dd=[dict(d,W=F.apply(d['W'],c)) for d in D]
                mm=[(F.apply(w,c),n,side,fac) for w,n,side,fac in mesh]
                V,HH,L,(pw,pn,pk)=prev.checked.physical(j,t,dd,H,mm,b,[],np.zeros(0),pp,patch['N'])
                more=tilt.moved(extra,F,c,b);pd=dict(patch,W=pw,N=pn,K=pk)
                K,G,A=old.diag(V);peak=max(float(abs(pk).max()),float(K.max()),float(abs(more['K']).max()))
                if peak>bas+.00025 or np.any(G>G0+.00012):continue
                if mode=='curvature' and peak>=bas-.000012:continue
                if mode=='metric' and max(G[-2:])>=max(G0[-2:])-.000012:continue
                if np.any(K>np.maximum(K0,1/r)+.00021) or np.any(abs(A[-2:])>abs(A0[-2:])+.00002):continue
                pl=np.array([area.pl(X,ft)/ref['pl']-1 for (X,_,ft),ref in zip(L,refs)])
                if np.any(abs(pl[-2:])>abs(PL[-2:])+.00002):continue
                cc=earlier.measured.all_pairs.ordered_chords(V,dict(X=HH[0],N=HH[1]),r)
                near,far=experiment.ball(cc)
                if near>max(1/r,bnear)+.000018 or np.any(far>np.maximum(bfar,0.)+2e-9):
                    added+=tilt.add_witness(edges,cc,D,H);continue
                ec,EH=tilt.augmented(V,HH,pd,more,ids,r);nr,fr=experiment.ball(ec)
                if nr>max(1/r,enear)+.000018 or np.any(fr>np.maximum(efar,0.)+2e-9):
                    added+=tilt.add_witness(edges,ec,D,Haug);continue
                if mode=='far' and max(max(fr),max(far))>=topfar-1e-7:
                    added+=tilt.add_witness(edges,ec,D,Haug);continue
                if mode=='short' and max(nr,near)>=topnear-.00008:
                    added+=tilt.add_witness(edges,ec,D,Haug);continue
                spec=core.old.middle.systems(L,refs,cfg['loads']);sp=np.array([max(a['ratios']) for a in spec])
                if np.any(sp>SP+.00012):continue
                for k,(d,d0,a) in enumerate(zip(V,D,spec)):
                    for key in ('rules','dm','den'):d[key]=d0[key]
                    np.savez_compressed(out/f'actual-depth-strain-world-{j}-{k}.npz',**d)
                    np.savez_compressed(out/f'actual-depth-strain-mesh-{j}-{k}.npz',**a)
                np.savez_compressed(out/f'accepted-depth-strain-{j}-{steps}.npz',index=j,time=t,center=F.center,
                    axis=F.e,slope=F.rotation[2],width=F.width,height=F.height,depth=F.depth,odd=F.odd,dimensions=np.array(F.shape)+6,coefficient=c,extra_height=b)
                np.savez_compressed(out/f'actual-depth-strain-patch-{j}.npz',**pd)
                np.savez_compressed(out/f'actual-depth-strain-independent-{j}.npz',**more)
                (out/f'actual-depth-strain-contacts-{j}.json').write_text(json.dumps(cc))
                (out/f'actual-depth-strain-enlarged-contacts-{j}.json').write_text(json.dumps(ec))
                emit('accepted',index=j,stage=stage,step=steps,mode=mode,union_focal=peak,patch=float(abs(pk).max()),independent=float(abs(more['K']).max()),
                     near=near,far=far.tolist(),expanded_near=nr,expanded_far=fr.tolist(),metric=G.tolist(),layout_curvatures=K.tolist(),
                     area=A[-2:].tolist(),PL=pl[-2:].tolist(),spectra=sp.tolist(),speed=1-F.lipschitz_along_outward(c),odd=F.odd,linear=meta)
                steps+=1;accepted=True;D,H,Haug,patch,extra,ch,area_ch,PL,SP=V,HH,EH,pd,more,cc,ec,pl,sp
                mesh=[(full.height(w,b),n,side,ft) for w,n,side,ft in mm]
                break
            if accepted or added==0:break
        empty=0 if accepted else empty+1
        if empty>=4:break


def main(cfg,src,out):
    pc=json.loads((Path(__file__).resolve().parents[1]/cfg['physical_config']).read_text());M=movie.Movie(pc,src)
    rec=[];tic=time.perf_counter()
    def emit(kind,**kw):
        row=dict(event=kind,seconds=time.perf_counter()-tic,**kw);rec.append(row)
        (out/'summary.json').write_text(json.dumps(rec,allow_nan=False));print('REGISTERED_ORIENTED_STRAIN',json.dumps(row),flush=True)
    for j in (3,8):run(cfg,src,out,j,M,emit)

if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
