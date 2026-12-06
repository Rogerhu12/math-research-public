"""Try true local similarities on the reweighted physical sources while retaining both ordered endpoints."""
from pathlib import Path
import json,sys,time
from scipy.optimize import brentq
import numpy as np
import r940_apply_a_positive_ellipsoidal_local_similarity_to_both_ends_of_a_measured_spindle_ball_and_its_true_focal_patch as local
import r940_select_three_pivot_coordinates_by_tight_finite_curvature_pencils_and_ordered_normal_ball_cuts_for_a_local_similarity as polish
import r940_restore_each_independent_positive_source_mixture_and_its_separate_height_correction_in_the_complete_spindle_movie as model
mix=model.mixture
spread,fit,core,area,earlier=mix.spread,mix.fit,mix.core,mix.area,mix.earlier
experiment,checked,full=mix.experiment,mix.checked,mix.full


def hard_after(H,b):
    P,N=H[:2];P=P.copy()
    a,k,h=full.base.old.initial.axial.profile(P[:,2],.25,.67)
    if b and max(abs(a).max(),abs(k).max())>1e-13:raise ValueError("An axial transition reaches a hard point")
    P[:,2]+=b*h
    return P,N


def ends(states,H,cc):
    ordered=[(sg,w,'short') for v in cc['near'] for sg,w in zip((-1,1),v['signed']) if w]
    ordered += [(v['sign'],v['witness'],'far') for v in cc['far'] if v['witness']]
    res=[]
    for sg,v,kind in ordered:
        points=[];normals=[];signs=[]
        for key,nkey in (('source','N'),('target','target_N')):
            k,p,flip=v[key];mult=np.array([1.,1.,-1. if flip else 1.])
            P,N=(H[0][p],H[1][p]) if k<0 else (states[k]['W'][0,p],states[k]['N'][p])
            points.append(P);normals.append(N*np.sign((N*mult)@v[nkey]));signs.append(mult)
        res.append((sg,kind,np.array(points),np.array(normals),np.array(signs),v['source'][0],v['target'][0]))
    return res


def chord_values(fs,pairs,r):
    far=np.full(2,-1.);near=0.
    for sg,kind,P,N,mask,ki,kj in pairs:
        P,N=P.copy(),N.copy()
        for f in fs:P,N=f.move(P,N)
        P*=mask;N*=mask;d=P[1]-P[0];q=d@d
        if q<1.e-15:continue
        v=sg*(N[0]@d);w=0 if sg<0 else 1
        if kind=='short':near=max(near,2*v/q)
        else:far[w]=max(far[w],(2*r*v-q)/(r+np.linalg.norm(d-sg*r*N[0])))
    return near,far


def options(W,K,hold,pairs,cloud,area_cloud):
    seed=[];used=[]
    for ix in np.argsort(-abs(K).max(axis=1)):
        if hold[ix]:continue
        x=W[0,ix]
        if all(np.linalg.norm(x-p)>.009 for p in used):
            seed.append((x,x));used.append(x)
        if len(used)>=7:break
    if used:
        p=np.mean(used,axis=0);seed.append((p,p))
    for sg,kind,P,N,mask,k,j in pairs:
        if kind!='far':continue
        mid=P.mean(axis=0);same=mask[0,2]==mask[1,2]
        A=mid.copy()
        if not same:A[2]=0.
        seed.extend([(mid,A),(P[1],P[0]),(P[0],P[1])])
    done=set()
    for C,A in seed:
        key=tuple(C.tolist()+A.tolist())
        if key in done:continue
        done.add(key)
        for R in (.026,.050,.087,.142,.23):
            dz=min(float(C[2]-.0521),float(.644-C[2]),R)
            if dz<=.001 or R<=.001:continue
            widths=np.array([R,R,dz]);X,N=cloud;s=np.sum(((X-C)/widths)**2,axis=1)
            ax,an,am=area_cloud
            ase=np.sum(((ax-C)/widths)**2,axis=1);use=np.flatnonzero(ase<1)
            for fraction in (.57,.78):
                pivots=[A];neutral=None
                rim=np.flatnonzero((s>fraction**2)&(s<1))
                if np.array_equal(A,C) and len(rim)>5:
                    ii=rim[np.unique(np.linspace(0,len(rim)-1,min(len(rim),420),dtype=int))]
                    F=N[ii]*widths;v=np.sum((X[ii]-C)*N[ii],axis=1)
                    lam=max(.002*np.linalg.norm(F),2.e-8)
                    b=np.linalg.lstsq(np.vstack((F,lam*np.eye(3))),np.r_[v,np.zeros(3)],rcond=None)[0]
                    b=b/max(1.,np.linalg.norm(b)/.7)
                    pivots.append(C+b*widths)
                if np.array_equal(A,C) and len(use):
                    zero=local.Similarity(C,C,widths,fraction,.00001)
                    h,g,_=zero.window(ax[use]);norm=an[use];mass=am[use]
                    tangential=g-np.sum(g*norm,axis=1)[:,None]*norm
                    offset=np.sum(mass*(2*h+np.sum((ax[use]-C)*tangential,axis=1)))
                    row=widths*np.sum(mass[:,None]*tangential,axis=0)
                    if np.dot(row,row)>1.e-24:
                        a0=(pivots[-1]-C)/widths
                        a0=a0+(offset-row@a0)*row/(row@row)
                        a0/=max(1.,np.linalg.norm(a0)/1.3)
                        direction=row/np.linalg.norm(row);perp=a0-(a0@direction)*direction
                        span=np.sqrt(max(0.,1.3**2-perp@perp))
                        if span>1.e-9:neutral=(perp,direction,span)
                for coeff in (.00017,.00062,.0025,.006,.013,.024,.043,.067):
                    trials=pivots.copy()
                    if neutral is not None:
                        perp,direction,span=neutral;k=1+coeff*h
                        def residual(q):
                            pivot=C+(perp+q*direction)*widths;diff=ax[use]-pivot
                            dg=np.sum(diff*g,axis=1);dn=np.sum(diff*norm,axis=1)
                            delta=coeff*( (h*(k+1)+k*dg)[:,None]*norm-(k*dn)[:,None]*g )
                            numerator=2*np.sum(norm*delta,axis=1)+np.sum(delta*delta,axis=1)
                            return float(np.sum(mass*numerator/(1+np.linalg.norm(norm+delta,axis=1))))
                        if residual(-span)*residual(span)<=0:
                            q=brentq(residual,-span,span,xtol=2.e-14)
                            trials.append(C+(perp+q*direction)*widths)
                    for fixed in trials:
                        try:f=local.Similarity(fixed,C,widths,fraction,coeff)
                        except ValueError:continue
                        if f.lower<local.Q(52,1000) or f.upper>=local.Q(645,1000):continue
                        yield f


def load_data(cfg,src,j,M):
    op=cfg['anchors'][str(j)];t,law,old,outer=spread.stages(M,j);dirs,alpha,b0=mix.base_controls(src,j,old)
    H=hard_after(M.hard(t),b0)
    cap,rad=law.measure.old.field.lower_cap_clearance(H,1.49,.723,192,29)
    if cap[:,2].min()-rad<.67:raise ValueError("A contact ellipsoid may reach the upper hard cap")
    with np.load(src/f'accepted-independent-source-mixtures-{j}.npz') as a:
        keys=[tuple(map(int,k)) for k in a['keys']];z=a['mix'].copy();saved_b=float(a['additional_height'])
    plan,cols=mix.setup(old,dirs,alpha,keys)
    returned=json.loads((src/f'coupled-source-mixture-ordered-chords-{j}.json').read_text());baseline=mix.experiment.ball(returned)
    s=[];meshes=[];refs=[];sp0=[];pl0=[];Wbefore=[];Mbefore=[]
    for k in range(op['count']):
        v=area.read(src,f'coupled-source-mixture-world-{j}-{k}.npz');m=area.read(src,f'coupled-source-mixture-mesh-{j}-{k}.npz')
        v['rules']=area.weights(v['x'],v['u']);v['dm']=np.sqrt(np.linalg.det(v['reference_G']));v['den']=v['rules']@v['dm']+core.HARD
        v['gmax']=float(abs(core.physical(v['W'],v['N'],v['reference_G'])[3]).max())
        r=area.read(src,cfg['reference'][k%2]);refs.append(dict(upper=r['P1'],lower=r['CR'],pl=area.pl(r['X'],r['F'])))
        pl0.append(area.pl(m['X'],m['F'])/refs[-1]['pl']-1)
        p,side=earlier.mesh_half(m);meshes.append((p['W'],p['N'],side,m['F']));sp0.append(max(m['ratios']))
        if j==3:
            w=area.read(src,f'incoming-supported-world-and-mesh-{j}-{k}.npz');Wbefore.append(w['W']);Mbefore.append(w['mesh_W'])
        s.append(v)
    dp=area.read(src,f'coupled-source-mixture-patch-{j}.npz');r=cfg['radius']
    state=dict(K0=np.array([abs(v['K']).max() for v in s]),G0=np.array([v['gmax'] for v in s]),area0=np.array([v['area'] for v in s]),
               PL0=np.array(pl0),
               spec=np.array(sp0),near=baseline[0],far=baseline[1],peak=float(abs(dp['K']).max()))
    for lift in ([1/.23,.72/.23,1.] if j==3 else [1.]):
        if lift==1.:
            yield t,s,meshes,refs,state,H if saved_b==0 else hard_after(H,saved_b),dp,returned,lift,saved_b
            continue
        zz=lift*z
        if any(sum((local.Q(float(v)) for v,(s0,g,_) in zip(zz,cols) if (s0,g)==k),local.Q())>1 for k in keys):continue
        live=mix.live_at(plan,zz);posts=[*outer,([],[],b0)]
        temp=[dict(v,W=spread.replay(w,law,t,live,posts)) for v,w in zip(s,Wbefore)]
        b=experiment.average_root(temp);mesh=[(spread.replay(w,law,t,live,posts),v[1],v[2],v[3]) for w,v in zip(Mbefore,meshes)]
        with np.load(src/f'recovered-incoming-true-two-jets-on-the-transverse-neighborhood-{j}.npz') as a:
            pw=spread.replay(a['W'],law,t,live,posts);pn=a['N']
        if b is None:continue
        vr,H2,unused,(pnw,nw,kw)=checked.physical(j,t,temp,H,mesh,b,[],np.zeros(0),pw,pn)
        # Physical() converts a half-mesh to a closed linear mesh. The next call needs the original material half jets.
        mesh2=[(full.height(w,b),n,side,F) for w,n,side,F in mesh]
        for v,d in zip(vr,s):
            for name in ('rules','dm','den'):v[name]=d[name]
        cnew=earlier.measured.all_pairs.ordered_chords(vr,dict(X=H2[0],N=H2[1]),r)
        yield t,vr,mesh2,refs,state,H2,dict(dp,W=pnw,N=nw,K=kw),cnew,lift,b


def run(cfg,src,out,j,M,emit):
    r=cfg['radius']
    for t,D,mesh,refs,old,H,patch,ch,lift,prior_b in load_data(cfg,src,j,M):
        hold=np.arange(len(patch['N']))%7==4;K=patch['K'];pairs=ends(D,H,ch)
        peak=float(abs(K).max());nr0,fr0=chord_values([],pairs,r)
        ids=np.flatnonzero(~hold);ix=mix.selected(dict(W=patch['W'][:,ids]),K[ids],100)
        train=ids[np.unique(np.r_[ix,np.argsort(-abs(K[ids]).max(axis=1))[:200:2],np.arange(0,len(ids),29)])]
        P=patch['W'][:,train];N=patch['N'][train]
        proposals=[];soft=[]
        cloud=(np.vstack([P[0],*[v['W'][0,::6] for v in D]]),np.vstack([N,*[v['N'][::6] for v in D]]))
        refs2=D[-2:]
        area_cloud=(np.vstack([v['W'][0] for v in refs2]),np.vstack([v['N'] for v in refs2]),
                    np.concatenate([v['rules'][0]*np.linalg.norm(np.cross(v['W'][1],v['W'][2]),axis=1)/v['den'][0] for v in refs2]))
        for f in options(patch['W'],K,hold,pairs,cloud,area_cloud):
            n,far=chord_values([f],pairs,r)
            excessive=far-np.maximum(0,old['far'])
            if n>max(1/r,old['near'])+.035 or max(excessive)>4.e-5:continue
            k=float(abs(fit.geometry(f.apply(P),N)[0]).max())
            if k>=old['peak']-.00011:continue
            cost=k+max(0,n-1/r)*.015+max(0,max(excessive))*250
            soft.append((cost,f))
            if n<=max(1/r,old['near'])+.0005 and max(excessive)<=3.e-8:proposals.append((cost,f))
        Pm=[P];Nm=[N];Blim=[np.full(len(N),max(1/r,old['peak']-.042))]
        for d,lim in zip(D,old['K0']):
            ix=np.unique(np.r_[mix.selected(d,d['K'],17),np.linspace(0,len(d['N'])-1,41,dtype=int)])
            Pm.append(d['W'][:,ix]);Nm.append(d['N'][ix]);Blim.append(np.full(len(ix),max(1/r,lim)+.00030))
        Pm=np.concatenate(Pm,axis=1);Nm=np.vstack(Nm);Blim=np.concatenate(Blim)
        tried=set();polished=[]
        for cost,f in sorted(soft,key=lambda q:q[0]):
            key=tuple(f.C)+(f.r[0],f.core)
            if key in tried:continue
            tried.add(key)
            candidate=polish.optimize(Pm,Nm,pairs,f,Blim,r,old['near'])
            if candidate is not None:
                ff,report=candidate;k=float(abs(fit.geometry(ff.apply(P),N)[0]).max())
                n,far=chord_values([ff],pairs,r);report.update(actual_near=n,actual_far=far.tolist(),true_patch_sample=k)
                polished.append(report)
                if n<max(1/r,old['near'])+.0005 and np.all(far<=np.maximum(0,old['far'])+3.e-8):
                    proposals.append((k+max(0,n-1/r)*.015+max(0,far.max())*50,ff))
            if len(tried)>=6:break
        emit('affine_finite_pivot_checks',index=j,relative_source_strength=lift,distinct_transitions=len(tried),returned=polished)
        proposals.sort(key=lambda y:y[0]);views=[];seen=set()
        for score,f in proposals:
            key=tuple(f.A)+tuple(f.C)+(f.r[0],f.core)
            if key in seen:continue
            seen.add(key);views.append((score,f))
            if len(views)>=cfg['max_different_transitions']:break
        emit('plateau_candidates',index=j,relative_source_strength=lift,baseline_patch=peak,baseline_selected_near=nr0,baseline_selected_far=fr0.tolist(),
             proposals=len(proposals),different_transitions=len(views))
        for score,f in views:
            pw=f.apply(patch['W']);kk=abs(fit.geometry(pw,patch['N'])[0]).max(axis=1)
            if kk.max()>=old['peak']-.0001 or kk[hold].max()>=old['peak']+.00002:continue
            temp=[dict(v,W=f.apply(v['W'])) for v in D];b=experiment.average_root(temp)
            if b is None:continue
            mm=[(f.apply(w),n,si,F) for w,n,si,F in mesh]
            V,H2,L,(Wnew,Nnew,Knew)=checked.physical(j,t,temp,H,mm,b,[],np.zeros(0),pw,patch['N'])
            kg=np.array([abs(v['K']).max() for v in V]);gv=np.array([v['gmax'] for v in V]);ar=np.array([v['area'] for v in V])
            pl=np.array([area.pl(X,F)/ref['pl']-1 for (X,_,F),ref in zip(L,refs)])
            if (np.any(kg>np.maximum(1/r,old['K0'])+.00032) or np.any(gv>old['G0']+.00055) or
                np.any(abs(ar[-2:])>abs(old['area0'][-2:])+.00004) or np.any(abs(pl[-2:])>abs(old['PL0'][-2:])+.00004)):continue
            cc=earlier.measured.all_pairs.ordered_chords(V,dict(X=H2[0],N=H2[1]),r);nr,fr=experiment.ball(cc)
            if nr>max(1/r,old['near'])+.00002 or np.any(fr>np.maximum(0,old['far'])+2.e-9):
                emit('contact_reject',index=j,strength=lift,patch=float(abs(Knew).max()),near=nr,far=fr.tolist());continue
            sy=core.old.middle.systems(L,refs,cfg['loads']);sv=np.array([max(v['ratios']) for v in sy])
            if np.any(sv>old['spec']+.00015):continue
            for k,(v,ob) in enumerate(zip(V,sy)):
                np.savez_compressed(out/f'actual-similarity-source-world-{j}-{k}.npz',**v)
                np.savez_compressed(out/f'actual-similarity-source-mesh-{j}-{k}.npz',**ob)
            np.savez_compressed(out/f'actual-similarity-source-patch-{j}.npz',coordinate=patch['coordinate'],W=Wnew,N=Nnew,K=Knew)
            np.savez_compressed(out/f'accepted-compact-contact-similarity-{j}.npz',index=j,time=t,relative_source_strength=lift,inherited_height=prior_b,
                               anchor=f.A,center=f.C,widths=f.r,core=f.core,scale=f.scale,final_height=b,positive_speed=str(f.margin))
            (out/f'actual-similarity-ordered-contacts-{j}.json').write_text(json.dumps(cc))
            emit('accepted',index=j,relative_source_strength=lift,source_height=prior_b,final_height=b,peak=float(abs(Knew).max()),held=float(abs(Knew[hold]).max()),
                 curvature=kg.tolist(),gram=gv.tolist(),near=nr,far=fr.tolist(),spectral=sv.tolist(),positive_speed=float(f.margin),
                 displacement_center=f.C.tolist(),scale=float(f.scale));return


def main(cfg,src,out):
    tic=time.perf_counter();records=[]
    def emit(kind,**kw):
        d=dict(event=kind,seconds=time.perf_counter()-tic,**kw);records.append(d);(out/'summary.json').write_text(json.dumps(records,allow_nan=False));print('REGISTERED_ACTUAL_LOCAL_SIMILARITY',json.dumps(d),flush=True)
    emit('polynomial_and_normal_check',errors=local.fixture(),finite_pivots=polish.fixture())
    pc=json.loads((Path(__file__).resolve().parents[1]/cfg['physical_config']).read_text());M=full.Movie(pc,src)
    for j in (3,8):run(cfg,src,out,j,M,emit)

if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
