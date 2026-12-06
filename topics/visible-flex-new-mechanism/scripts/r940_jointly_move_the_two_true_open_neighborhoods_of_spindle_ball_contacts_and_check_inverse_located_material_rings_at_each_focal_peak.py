"""Use independently moving rigid or homothetic open neighbourhoods at real ordered contact endpoints."""
from pathlib import Path
import json,sys,time
import numpy as np
from scipy.optimize import linprog
import r940_fit_the_two_moving_ends_of_an_actual_distant_spindle_ball_and_the_depth_strains_of_its_measured_material_rays as last
import r940_apply_compact_rigid_rotations_translations_and_homotheties_on_the_two_actual_end_neighborhoods_of_an_ordered_spindle_contact as motion
import r940_recover_the_actual_bare_material_parameters_of_spindle_ball_ends_and_focal_peaks_and_sample_their_physical_tangent_disks as rings
import r940_restore_every_accepted_compact_oriented_depth_strain_on_the_complete_spindle_with_its_actual_polar_cell_guard as movie
tilt,old,full,area,core,earlier,experiment,prev,top=last.tilt,last.old,last.full,last.area,last.core,last.earlier,last.experiment,last.prev,last.top

def read_start(cfg,src,j,M):
    t=M.ts[j];H=M.hard(t);D=[];mesh=[];refs=[];PL=[];SP=[]
    for k in range(cfg['anchors'][str(j)]['count']):
        d=area.read(src,f'actual-depth-strain-world-{j}-{k}.npz')
        d['rules']=area.weights(d['x'],d['u']);d['dm']=np.sqrt(np.linalg.det(d['reference_G']))
        d['den']=d['rules']@d['dm']+core.HARD;D.append(d)
        a=area.read(src,f'actual-depth-strain-mesh-{j}-{k}.npz')
        r=area.read(src,cfg['reference'][k%2])
        ref=dict(upper=r['P1'],lower=r['CR'],pl=area.pl(r['X'],r['F']));refs.append(ref)
        PL.append(area.pl(a['X'],a['F'])/ref['pl']-1.)
        SP.append(max(a['ratios']));p,side=earlier.mesh_half(a);mesh.append((p['W'],p['N'],side,a['F']))
    patch=area.read(src,f'actual-depth-strain-patch-{j}.npz')
    ch=json.loads((src/f'actual-depth-strain-contacts-{j}.json').read_text())
    return t,H,D,mesh,refs,np.asarray(PL),np.asarray(SP),patch,ch




def union(a,b):
    return dict(W=np.concatenate((a['W'],b['W']),axis=1),N=np.vstack((a['N'],b['N'])),K=np.vstack((a['K'],b['K'])),coordinate=np.vstack((a['coordinate'],b['coordinate'])))


def fields(D,kf,kvals,kvec,mv,edges,mode,cover,r,wide):
    fs=[];amp=[];known=set();zhead=np.array([0.,0.,1.])
    def add(C,kind,axis,rotation,widths,scale):
        key=(kind,*np.round(np.r_[C,axis,rotation.ravel(),widths],8))
        if key in known or min(widths)<.002 or min(widths)/max(widths)<.028:return
        known.add(key)
        f=motion.Plateau(C,kind,axis,rotation,widths,.46)
        if C[2]-abs(f.rotation[:,2])@f.widths<=.05200002 or motion.guard.clearance(f,cover)<=.001:return
        fs.append(f);amp.append(scale)
    I=motion.frame(zhead)
    inv=last.chord_inventory(edges,r)
    kind='short' if mode=='short' else 'far'
    scored=sorted([(i,v) for i,v in enumerate(inv) if v['kind']==kind],key=lambda q:-(q[1]['penetration'] if kind=='far' else q[1]['inverse']))
    for i,rec in scored[:3 if mode in ('far','short') else 1]:
        sg,_,P,N,mask,*_=edges[i]
        d=P[1]*mask[1]-P[0]*mask[0];direction=motion.unit(d-sg*r*N[0]*mask[0])
        for side in (0,1):
            C=P[side];room=C[2]-.05200003
            v=direction*mask[side]
            a=np.cross(N[side],d*mask[side])
            if np.linalg.norm(a)<1.e-10:continue
            a=motion.unit(a);basis=motion.frame(a)
            for factor in ((.58,1.05) if wide else (.34,.82)):
                R=np.clip(factor*np.linalg.norm(d),.019,.147)
                # A spheroid about a is invariant under every angle of this local rigid rotation.
                widths=np.array([1.15*R,R,R])
                widths*=min(1.,.975*room/max(abs(basis[:,2])@widths,1e-20))
                add(C,'rotation',a,basis,widths,.023)
                widths=np.array([min(.975*room,.63*R),R,R])
                add(C,'translation',v,I,widths,min(.0028,.13*min(widths)))
    loc=[]
    for i in top(abs(kvals).max(axis=1),min(600,len(kvals))):
        C=kf['W'][0,i]
        if any(np.linalg.norm(C-q)<.025 for q in loc):continue
        loc.append(C);N=kf['N'][i];v=kvec[i,np.argmax(abs(kvals[i]))]
        for R in ((.012,.03,.067,.14) if wide else (.007,.023,.047,.102)):
            for ratio in (.42,.18):
                basis=motion.frame(N,v)
                widths=R*np.array([ratio,1.,.80])
                add(C,'scale',N,basis,widths,.014)
        if len(loc)>=3:break
    # The two current full labels sample the same positive material map. Older labels
    # remain geometric witnesses. Their superseded Gram targets impose no additional constraint.
    if mode=='metric':
        chosen=[]
        for j in (-2,-1):
            vals,vec=mv[j]
            for i in top(abs(vals-1).max(axis=1),min(250,len(vals))):
                C=D[j]['W'][0,i]
                if any(np.linalg.norm(C-q)<.038 for q in chosen):continue
                chosen.append(C);N=D[j]['N'][i];v=vec[i,np.argmax(abs(vals[i]-1))]
                for R in (.024,.068,.135,.25):
                    b=motion.frame(N,v);widths=R*np.array([.26,1.,.85])
                    add(C,'scale',N,b,widths,.035)
                break
    return fs,np.array(amp)


def model(fs,am,kf,Kf,world,mv,D,edges,mode,r,near,far):
    A=[];rhs=[];nf=len(fs)
    if not nf:return None
    def block(M,b,t=0.):
        M=np.asarray(M);b=np.broadcast_to(b,(len(M),))
        A.append(np.column_stack((M*am,np.broadcast_to(t,len(M)))));rhs.append(b)
    def probes(P,N,val,vec,lim,goal,metric):
        active=np.zeros(len(P),bool)
        for f in fs:active|=f.active(P)
        ids=np.flatnonzero(active)
        score=abs(val-1).max(axis=1) if metric else abs(val).max(axis=1)
        subset=np.unique(np.r_[top(score,min(180,len(score))),ids[top(score[ids],min(350,len(ids)))] if len(ids) else [],ids[np.linspace(0,len(ids)-1,min(100,len(ids)),dtype=int)] if len(ids) else []]).astype(int)
        for i in (0,1):
            M=np.column_stack([motion.pencil(f,P[subset],N[subset],vec[subset,i],val[subset,i],metric) for f in fs])
            base=val[subset,i]-(1. if metric else 0.)
            block(M,lim-base,-1. if goal else 0.);block(-M,lim+base,-1. if goal else 0.)
    bas=float(abs(Kf[0]).max())
    probes(kf['W'][0],kf['N'],*Kf,bas+.00002,mode=='curvature',False)
    for d,pair in zip(D,world):
        probes(d['W'][0],d['N'],*pair,max(1/r,float(abs(pair[0]).max()))+.00013,False,False)
    for j in (-2,-1):
        d=D[j];v=mv[j][:][0]
        probes(d['W'][0],d['N'],*mv[j],float(abs(v-1).max())+.00003,mode=='metric',True)
    C=np.column_stack([motion.contact_rows(f,edges,r) for f in fs])
    for i,(sg,k,P,N,flip,*_) in enumerate(edges):
        d=P[1]*flip[1]-P[0]*flip[0];dd=d@d
        if dd<1e-17:continue
        p=2*r*sg*((N[0]*flip[0])@d)-dd
        if k=='far':
            own=max(0.,far[int(sg>0)]);h=2*r*own-own**2
            block(C[i:i+1]/(2*r),(h-p)/(2*r)+1e-9,-1. if mode=='far' and own>0 else 0.)
        else:
            block(C[i:i+1]/(r*dd),(max(near,1/r)*r-1-p/dd)/r+.000006,-1. if mode=='short' else 0.)
    b=linprog(np.r_[np.zeros(nf),1.],A_ub=np.vstack(A),b_ub=np.concatenate(rhs),bounds=[(-1.,1.)]*nf+[(-.04,.06)],method='highs')
    if not b.success:return None
    # A second LP chooses the least absolute coefficient sum at nearly the same epigraph.
    # This avoids arbitrary large unused components in the minimum-peak face.
    from scipy.sparse import csr_matrix,bmat,eye,vstack,hstack
    ma=csr_matrix(np.vstack(A));r0=np.concatenate(rhs)
    first=hstack([ma,csr_matrix((ma.shape[0],nf))])
    B=eye(nf,format='csr');zero=csr_matrix((nf,1))
    second=vstack((first,hstack((B,zero,-B)),hstack((-B,zero,-B))),format='csr')
    tol=max(1e-9,abs(b.x[-1])*4e-4)
    rs=linprog(np.r_[np.zeros(nf+1),np.ones(nf)],A_ub=second,b_ub=np.r_[r0,np.zeros(2*nf)],
               bounds=[(-1.,1.)]*nf+[(b.x[-1]-tol,b.x[-1]+tol)]+[(0.,1.)]*nf,method='highs')
    x=rs.x[:nf] if rs.success else b.x[:nf]
    return x*am,dict(controls=nf,active=int(np.count_nonzero(abs(x)>.000001)),linear=float(b.x[-1]),rows=len(r0),minimum_absolute_sum=bool(rs.success))


def proposal_score(mode,base,metric,near,far,after,g,nr,fr):
    if mode=='far':return max(far)-max(fr)
    if mode=='short':return near-nr
    if mode=='metric':return max(metric[-2:])-max(g[-2:])
    return base-after


def run(cfg,src,out,j,M,emit):
    r=cfg['radius'];t,H,D,mesh,refs,PL,SP,patch,ch=read_start(cfg,src,j,M)
    independent=area.read(src,f'actual-depth-strain-independent-{j}.npz')
    ids=tilt.sparse_ids(patch,independent)
    ec,Haug=tilt.augmented(D,H,patch,independent,ids,r)
    edges=prev.ends(D,Haug,ec);inventory=last.chord_inventory(edges,r)
    farend=max((v for v in inventory if v['kind']=='far'),key=lambda v:v['penetration'])
    targets=[(name,np.array(farend[name])) for name in ('source','target')]
    for k in (-2,-1):
        d=D[k];w=d['W'];kv=abs(d['K']).max(axis=1);mu,_=old.rays(w,d['N'],d['reference_G'])
        targets.extend([(f'curvature layout {k}',w[0,np.argmax(kv)]),(f'material layout {k}',w[0,np.argmax(abs(mu-1).max(axis=1))])])
    wp,records=rings.registered_rings(M,t,targets,patch,independent)
    np.savez_compressed(out/f'additional-physical-true-rings-{j}.npz',**wp)
    extra=union(independent,wp)
    ec,Haug=tilt.augmented(D,H,patch,extra,ids,r)
    emit('actual_bare_endpoint_rings',index=j,recovered=records,new_points=len(wp['N']),new_focal=float(abs(wp['K']).max()),near=experiment.ball(ec)[0],signed=experiment.ball(ec)[1].tolist())
    accepted=0
    for stage,mode in enumerate(('far','curvature','far','short','metric','curvature','metric')):
        K0,G0,A0=old.diag(D);kf=last.collect(patch,extra,D);Kf=tilt.physical_spectra(kf);bas=float(abs(Kf[0]).max())
        near0,far0=experiment.ball(ch);near1,far1=experiment.ball(ec);near=max(near0,near1);far=np.maximum(far0,far1)
        if mode=='far' and far.max()<=0:continue
        if mode=='short' and near<=1/r:continue
        world=[tilt.physical_spectra(d) for d in D];mv=[old.rays(d['W'],d['N'],d['reference_G']) for d in D]
        edges=prev.ends(D,H,ch);tilt.add_witness(edges,ec,D,Haug)
        cover=full.base.Cover(H[:2]);did=False
        for rnd in range(2):
            props=[];newrows=0
            for wide in (False,True):
                fs,am=fields(D,kf,*Kf,mv,edges,mode,cover,r,wide)
                row=model(fs,am,kf,Kf,world,mv,D,edges,mode,r,near,far)
                if row is None:continue
                co,meta=row
                pick=np.flatnonzero(abs(co)>2e-12)
                if not len(pick):continue
                fs=[fs[i] for i in pick];co=co[pick]
                for alpha in (1.,.70,.43,.24,.11,.05):
                    c=co*alpha
                    if min(f.bound(v) for f,v in zip(fs,c))<=.60:continue
                    fv,sv=motion.signed_after(edges,fs,c,r)
                    ix=np.array([e[1]=='far' for e in edges]);sg=np.array([e[0] for e in edges])
                    fr=np.array([max(fv[ix&(sg==s)],default=-1.) for s in (-1,1)])
                    nr=max(sv[~ix],default=0.)
                    if np.any(fr>np.maximum(0,far)+4e-6) or nr>max(1/r,near)+.001:continue
                    W=motion.chain(kf['W'],fs,c);K,_=tilt.fit.geometry(W,kf['N']);peak=float(abs(K).max())
                    if peak>bas+.0003:continue
                    dd=[dict(d,W=motion.chain(d['W'],fs,c)) for d in D];b=experiment.average_root(dd)
                    if b is None:continue
                    g=np.array([abs(core.physical(full.height(d['W'],b),d['N'],d['reference_G'])[3]).max() for d in dd])
                    if np.any(g[-2:]>G0[-2:]+.00016):continue
                    score=proposal_score(mode,bas,G0,near,far,peak,g,nr,fr)
                    if score>(1.e-7 if mode=='far' else .000015):props.append((-score,fs,c,b,meta))
            emit('joint_model',index=j,stage=stage,mode=mode,round=rnd,candidates=len(props),baseline_peak=bas,current_G=G0[-2:].tolist(),near=near,far=far.tolist())
            for _,fs,c,b,meta in sorted(props,key=lambda q:q[0]):
                pp=motion.chain(patch['W'],fs,c);dd=[dict(d,W=motion.chain(d['W'],fs,c)) for d in D]
                mm=[(motion.chain(w,fs,c),n,side,fc) for w,n,side,fc in mesh]
                V,HH,L,(pw,pn,pk)=prev.checked.physical(j,t,dd,H,mm,b,[],np.zeros(0),pp,patch['N'])
                xx=full.height(motion.chain(extra['W'],fs,c),b);kk,nn=tilt.fit.geometry(xx,extra['N'])
                more=dict(extra,W=xx,N=nn,K=kk);pd=dict(patch,W=pw,N=pn,K=pk)
                K,G,A=old.diag(V);peak=max(float(abs(kk).max()),float(abs(pk).max()),float(K.max()))
                if peak>bas+.00026 or np.any(K>np.maximum(K0,1/r)+.00023) or np.any(G[-2:]>G0[-2:]+.00015):continue
                if np.any(abs(A[-2:])>abs(A0[-2:])+.000022):continue
                pl=np.array([area.pl(X,ft)/ref['pl']-1 for (X,_,ft),ref in zip(L,refs)])
                if np.any(abs(pl[-2:])>abs(PL[-2:])+.000022):continue
                cc=earlier.measured.all_pairs.ordered_chords(V,dict(X=HH[0],N=HH[1]),r);nc,fc=experiment.ball(cc)
                e2,h2=tilt.augmented(V,HH,pd,more,ids,r);n2,f2=experiment.ball(e2)
                if nc>max(near0,1/r)+.00002 or np.any(fc>np.maximum(far0,0.)+2e-9) or n2>max(near1,1/r)+.00002 or np.any(f2>np.maximum(far1,0.)+2e-9):
                    newrows+=tilt.add_witness(edges,cc,D,H)+tilt.add_witness(edges,e2,D,Haug);continue
                score=proposal_score(mode,bas,G0,near,far,peak,G,max(n2,nc),np.maximum(f2,fc))
                if score<=(1.e-7 if mode=='far' else .000015):
                    newrows+=tilt.add_witness(edges,cc,D,H)+tilt.add_witness(edges,e2,D,Haug);continue
                spct=core.old.middle.systems(L,refs,cfg['loads']);sp=np.array([max(a['ratios']) for a in spct])
                if np.any(sp>SP+.00013):continue
                for k,(d,d0,a) in enumerate(zip(V,D,spct)):
                    for key in ('rules','dm','den'):d[key]=d0[key]
                    np.savez_compressed(out/f'actual-contact-plateau-world-{j}-{k}.npz',**d)
                    np.savez_compressed(out/f'actual-contact-plateau-mesh-{j}-{k}.npz',**a)
                np.savez_compressed(out/f'accepted-joint-contact-plateaus-{j}-{accepted}.npz',index=j,time=t,center=[f.center for f in fs],
                    kind=[f.kind for f in fs],axis=[f.axis for f in fs],rotation=[f.rotation for f in fs],widths=[f.widths for f in fs],
                    flat=[f.flat for f in fs],coefficient=c,extra_height=b)
                np.savez_compressed(out/f'actual-contact-plateau-patch-{j}.npz',**pd)
                np.savez_compressed(out/f'actual-contact-plateau-independent-{j}.npz',**more)
                (out/f'actual-contact-plateau-contacts-{j}.json').write_text(json.dumps(cc))
                (out/f'actual-contact-plateau-enlarged-contacts-{j}.json').write_text(json.dumps(e2))
                emit('accepted',index=j,stage=stage,step=accepted,mode=mode,union_focal=peak,patch=float(abs(pk).max()),independent=float(abs(kk).max()),
                     near=nc,far=fc.tolist(),expanded_near=n2,expanded_far=f2.tolist(),metric=G.tolist(),layout_curvatures=K.tolist(),
                     area=A[-2:].tolist(),PL=pl[-2:].tolist(),spectra=sp.tolist(),line_speed=min(f.bound(a) for f,a in zip(fs,c)),
                     kinds=[f.kind for f in fs],linear=meta)
                accepted+=1;did=True;D,H,Haug,patch,extra,ch,ec,PL,SP=V,HH,h2,pd,more,cc,e2,pl,sp
                mesh=[(full.height(w,b),n,side,ft) for w,n,side,ft in mm];break
            if did or newrows==0:break


def check_differentials():
    C=np.array([.27,.41,.38]);axis=motion.unit([.63,-.27,.72]);rot=motion.frame(axis)
    dims=np.array([.11,.083,.083]);N=np.tile(motion.unit([.42,.14,.91]),(4,1))
    p=C+np.array([[.11,.12,.04],[.24,.61,.11],[-.41,.23,-.53],[.67,-.13,.19]])@(dims[:,None]*rot)
    R=motion.frame(N[0]);W=np.zeros((6,len(p),3));W[0]=p;W[1]=R[1];W[2]=R[2]
    W[3]=-1.2*N+.17*R[1];W[4]=.09*N;W[5]=-.35*N+.1*R[2]
    sg=int(np.sign(np.cross(W[1,0],W[2,0])@N[0]))
    base=(W[1:3].transpose(1,0,2)@W[1:3].transpose(1,2,0))
    ref=base.copy();ref[:,0,0]=.8;ref[:,1,1]=1.3
    k,v=old.rays(W,N);m,w=old.rays(W,N,ref)
    mask=np.array([[1.,1.,-1.],[1.,1.,-1.]])
    edges=[(1,'far',p[:2],N[:2],mask,0,0),(-1,'far',p[2:],N[2:],mask[::-1],0,0)]
    errors=[]
    for kind in ('rotation','translation','scale'):
        F=motion.Plateau(C,kind,axis,rot,dims,.42)
        uk=np.column_stack([motion.pencil(F,p,N,v[:,j],k[:,j]) for j in range(2)])
        um=np.column_stack([motion.pencil(F,p,N,w[:,j],m[:,j],True) for j in range(2)])
        uc=motion.contact_rows(F,edges,.35)
        rows=[]
        for sign in (-1.,1.):
            co=sign*2.e-7;y=F.apply(W,co)
            n=np.cross(y[1],y[2]);n*=sg/np.linalg.norm(n,axis=1)[:,None]
            kk,_=old.rays(y,n);mm,_=old.rays(y,n,ref)
            f,_=motion.signed_after(edges,[F],[co],.35);rows.append((kk,mm,f*(.70-f)))
        errors.append(max(float(np.max(abs((b-a)/4e-7-refv)/(1+abs(refv)))) for a,b,refv in zip(rows[0],rows[1],(uk,um,uc))))
    if max(errors)>1.e-6:raise ArithmeticError(('The actual curvature, metric or two-end contact derivative failed',errors))
    return errors


def main(cfg,src,out):
    pc=json.loads((Path(__file__).resolve().parents[1]/cfg['physical_config']).read_text())
    M=movie.Movie(pc,src);rows=[];tic=time.perf_counter()
    def emit(event,**kw):
        d=dict(event=event,seconds=time.perf_counter()-tic,**kw);rows.append(d)
        (out/'summary.json').write_text(json.dumps(rows,allow_nan=False));print('REGISTERED_TWO_END_PLATEAUS',json.dumps(d),flush=True)
    emit('two_jet_and_signed_endpoint_differential_check',relative=check_differentials())
    for j in (3,8):run(cfg,src,out,j,M,emit)

if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
