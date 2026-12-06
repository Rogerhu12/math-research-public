"""Choose separate positive source mixtures using the retained incoming two-jets and actual ordered-ball endpoints."""
from pathlib import Path
import json,sys,time

import numpy as np
from scipy.optimize import linprog
import r940_change_the_two_inherited_layers_that_actually_create_the_spindle_shoulder_peaks_by_positive_line_averages_and_test_all_retained_materials_and_balls as experiment

spread,checked=experiment.spread,experiment.checked
full,fit,core,area,earlier=experiment.full,experiment.fit,experiment.core,experiment.area,experiment.earlier


def base_controls(src,j,live):
    with np.load(src/f'accepted-positive-line-averages-{j}.npz') as a:
        cuts=a['sections'];dirs=a['displacement'];mix=float(a['amplitude']);b=float(a['extra_axial'])
    bounds=[dirs[k:l].copy() for k,l in zip(cuts,cuts[1:])]
    if len(bounds)!=len(live) or any(len(d)!=len(row[0]) for row,d in zip(live,bounds)):raise ValueError("Source layout changed")
    return bounds,mix,b


def groups(live,dirs,sites):
    result=[];coords=sites.copy()
    for k,(fs,owner,co) in enumerate(live):
        for g in np.unique(owner):
            ids=np.flatnonzero((owner==g)&(co!=0))
            if not len(ids):continue
            f=fs[ids[0]];R=max(f.r,getattr(f,'rz',f.r))
            if any(ff.C[2]+getattr(ff,'rz',ff.r)+1.18*max(ff.r,getattr(ff,'rz',ff.r))>=.61 or ff.C[2]-getattr(ff,'rz',ff.r)<=.0499999 for ff in (fs[k0] for k0 in np.flatnonzero(owner==g))):continue
            if min(np.linalg.norm(coords-f.C,axis=1))>2.18*R+.003:continue
            result.append((k,int(g)))
        coords=fit.layer(np.stack([coords]+[np.zeros_like(coords)]*5),fs,co)[0]
    return result


def setup(live,basedirs,mix,keys):
    records=[];columns=[]
    for k,(fs,owner,co) in enumerate(live):
        n=len(fs);ids0=np.flatnonzero(np.linalg.norm(basedirs[k],axis=1)>0)
        f0=[spread.LineAverage(fs[i],basedirs[k][i]) for i in ids0]
        raw=np.ones(n);raw[ids0]=1-mix
        weights0=np.r_[raw,np.full(len(ids0),mix)]
        owner0=np.r_[owner,owner[ids0]];coeff=np.r_[co,co[ids0]]
        functions=[*fs,*f0];basis=[];slot_groups=[]
        for s,g in keys:
            if s!=k:continue
            orig=np.flatnonzero(owner==g)
            if not len(orig):continue
            mods=[]
            for setting in ('mute','wide_directional','wide_vertical'):
                extra=[]
                if setting!='mute':
                    for i in orig:
                        f=fs[i];v=f.v.copy() if setting=='wide_directional' else np.array([0.,0.,1.])
                        v=v/np.linalg.norm(v) if np.linalg.norm(v)>.001 else np.array([0.,0.,1.])
                        if v[2]<0:v=-v
                        shift=1.12*max(f.r,getattr(f,'rz',f.r))*v
                        q=spread.LineAverage(f,shift);extra.append(len(functions));functions.append(q)
                        coeff=np.r_[coeff,co[i]];owner0=np.r_[owner0,g];weights0=np.r_[weights0,0.]
                idx=len(columns);columns.append((k,g,setting));mods.append((idx,extra))
            slot_groups.append((g,mods))
        for g,mods in slot_groups:
            for idx,extra in mods:
                c=np.where(owner0==g,-weights0,0.);c[extra]+=1.
                basis.append((idx,c))
        records.append((functions,owner0,coeff,weights0,basis))
    return records,columns


def live_at(plan,z):
    live=[]
    for fields,owner,raw,base,mods in plan:
        weights=base.copy()
        for i,delta in mods:
            if z[i]:weights+=z[i]*delta
        if weights.min()<-1e-12:raise ValueError("Negative source mixture")
        live.append((fields,owner,raw*weights))
    return live


def selected(d,K,count):
    high=np.argsort(-abs(K).max(axis=1));chosen=[];P=d['W'][0]
    for i in high:
        if all(np.linalg.norm(P[i]-P[j])>.0018 for j in chosen):chosen.append(i)
        if len(chosen)>=count:break
    if len(chosen)<count:chosen.extend(high[:count])
    return np.unique(chosen)


def run(cfg,src,out,j,M,emit):
    op=cfg['anchors'][str(j)];t,law,live,outer=spread.stages(M,j)
    H=M.hard(t)[:2];basedirs,mix,b0=base_controls(src,j,live)
    outer=[*outer,([],[],b0)]
    X=H[0].copy();X[:,2]+=b0*full.base.old.initial.axial.profile(X[:,2],.25,.67)[2];H=(X,H[1])
    patch=area.read(src,f'line-averaged-dense-patch-{j}.npz')
    pn=area.read(src,f'recovered-incoming-true-two-jets-on-the-transverse-neighborhood-{j}.npz')
    D=[];mesh=[];sources=[];ms=[];refs=[];sp0=[];pl=[];ar0=[]
    for k in range(op['count']):
        d=area.read(src,f'line-averaged-complete-world-{j}-{k}.npz');m=area.read(src,f'line-averaged-complete-mesh-{j}-{k}.npz')
        q=area.read(src,f'incoming-supported-world-and-mesh-{j}-{k}.npz');rr=area.read(src,cfg['reference'][k%2])
        if not (np.array_equal(d['x'],q['x']) and np.array_equal(d['u'],q['u'])):raise ArithmeticError("The incoming material points changed")
        d['rules']=area.weights(d['x'],d['u']);d['dm']=np.sqrt(np.linalg.det(d['reference_G']));d['den']=d['rules']@d['dm']+core.HARD
        d['gmax']=float(abs(core.physical(d['W'],d['N'],d['reference_G'])[3]).max());ar0.append(d['area'])
        rh=dict(upper=rr['P1'],lower=rr['CR'],pl=area.pl(rr['X'],rr['F']));refs.append(rh)
        p,side=earlier.mesh_half(m);mesh.append((p['W'],p['N'],side,m['F']));ms.append((q['mesh_W'],q['mesh_N']))
        D.append(d);sources.append((q['W'],q['N']));sp0.append(max(m['ratios']));pl.append(area.pl(m['X'],m['F'])/rh['pl']-1)
    ar0=np.array(ar0);pl=np.array(pl);K0=np.array([abs(d['K']).max() for d in D]);g0=np.array([d['gmax'] for d in D])
    ch=json.loads((src/f'line-averaged-complete-ordered-chords-{j}.json').read_text());r=cfg['radius'];near,far=experiment.ball(ch)
    pairs=[(sg,w,'short') for row in ch['near'] for sg,w in zip((-1,1),row['signed']) if w is not None]+[(v['sign'],v['witness'],'far') for v in ch['far'] if v['witness']]
    order=np.argsort(-abs(patch['K']).max(axis=1));held=np.arange(len(order))%7==4
    pins=selected(patch,patch['K'],88);pins=pins[~held[pins]]
    pp=np.unique(np.r_[pins,order[:340:2],np.flatnonzero(~held)[::37]]);pp=pp[~held[pp]]
    uv=patch['coordinate'];source_xyz=[pn['W'][0,pins]];block=[pn['W'][:,pp]];normal=[pn['N'][pp]];look={};groups0=[(0,len(pp))]
    refs0=[]
    for i,(d,(w,n)) in enumerate(zip(D,sources)):
        ix=selected(d,d['K'],48)
        contact=[v[1] for _,ww,_ in pairs for v in (ww['source'],ww['target']) if v[0]==i]
        ix=np.unique(np.r_[ix,np.asarray(contact,int),np.linspace(0,len(n)-1,13,dtype=int)])
        n0=groups0[-1][1];groups0.append((n0,n0+len(ix)))
        for k,p1 in enumerate(ix):look[i,int(p1)]=n0+k
        block.append(w[:,ix]);normal.append(n[ix]);refs0.append(d['reference_G'][ix]);source_xyz.append(w[0,ix])
    SW=np.concatenate(block,axis=1);SN=np.vstack(normal)
    keys=groups(live,basedirs,np.vstack(source_xyz));plan,cols=setup(live,basedirs,mix,keys)
    if not cols:raise ArithmeticError("No limiting source group was represented")
    def observations(z):
        ww=spread.replay(SW,law,t,live_at(plan,z),outer);kk,n=fit.geometry(ww,SN)
        gram=[]
        for (a,b),ref in zip(groups0[1:],refs0):
            T=ww[1:3,a:b].transpose(1,0,2);L=np.linalg.inv(np.linalg.cholesky(ref))
            gram.extend(np.linalg.eigvalsh(L@(T@T.transpose(0,2,1))@L.transpose(0,2,1))-1)
        contacts=[]
        def endpoint(origin,orient,need_n):
            k,ix,flip=origin;mask=np.array([1.,1.,-1. if flip else 1.])
            if k<0:point,norm=H[0][ix]*mask,H[1][ix]*mask
            else:
                jx=look[k,ix];point,norm=ww[0,jx]*mask,n[jx]*mask
            if need_n:norm=norm*np.sign(norm@orient)
            return point,norm
        for sg,rec,kind in pairs:
            a,v=endpoint(rec['source'],rec['N'],True);b,_=endpoint(rec['target'],rec['target_N'],False);diff=b-a;ds=diff@diff;nu=sg*diff@v
            contacts.append(2*nu/ds if kind=='short' else (2*r*nu-ds)/(r+np.linalg.norm(diff-sg*r*v)))
        return np.r_[kk.ravel(),np.asarray(gram).ravel(),contacts],kk.size,2*sum(b-a for a,b in groups0[1:])
    z0=np.zeros(len(cols));val,nK,nG=observations(z0);jac=[]
    for i in range(len(cols)):
        z=z0.copy();z[i]=.0075
        jac.append((observations(z)[0]-val)/.0075)
    J=np.stack(jac,axis=1);Mrows=[];rhs=[]
    def rows(Jvar,rhs0,epi):
        Mrows.append(np.column_stack((Jvar,np.broadcast_to(epi,len(Jvar)))));rhs.extend(rhs0)
    local_n=2*len(pp);rows(J[:local_n],-val[:local_n],-1);rows(-J[:local_n],val[:local_n],-1)
    pos=local_n
    for (a,b),kg in zip(groups0[1:],K0):
        q=slice(pos,pos+2*(b-a));u=max(kg,1/r)+.00011
        rows(J[q],u-val[q],0);rows(-J[q],u+val[q],0);pos=q.stop
    pos=nK
    for (a,b),gg in zip(groups0[1:],g0):
        q=slice(pos,pos+2*(b-a));u=gg+.00025;rows(J[q],u-val[q],0);rows(-J[q],u+val[q],0);pos=q.stop
    for i,(sg,rec,kind) in enumerate(pairs):
        k=nK+nG+i
        if kind=='short':
            rows(J[k:k+1],np.array([max(1/r,near)+.000003-val[k]]),0)
            if rec['reciprocal_radius']>1/r-.035:rows(J[k:k+1],np.array([-val[k]]),-1)
        else:rows(J[k:k+1],np.array([max(0.,far[0 if sg<0 else 1])-1e-9-val[k]]),0)
    for k,g in keys:
        col=[i for i,(ii,gg,_) in enumerate(cols) if k==ii and g==gg]
        row=np.zeros((1,len(cols)));row[0,col]=1;rows(row,np.array([.90]),0)
    A=np.vstack(Mrows);B=np.asarray(rhs);cost=np.r_[np.full(len(cols),2e-8),1.]
    la=linprog(cost,A_ub=A,b_ub=B,bounds=[(0.,.9)]*len(cols)+[(0.,None)],method='highs')
    np.savez_compressed(out/f'retained-linear-curvature-and-endpoint-source-mixture-{j}.npz',values=val,derivatives=J,A=A,b=B,columns=np.array([str(x) for x in cols]),result=la.x if la.success else [])
    emit('coupled_model',index=j,groups=len(keys),columns=len(cols),rows=len(B),sites=len(SN),old=float(abs(patch['K']).max()),predicted=float(la.x[-1]) if la.success else None,status=la.message)
    if not la.success:return
    for alpha in (1.,.72,.43,.23,.11,.051,.022):
        z=alpha*np.maximum(la.x[:-1],0.)
        if any(sum((spread.Q(float(z[i])) for i,(s,gg,_) in enumerate(cols) if (s,gg)==key),spread.Q())>1 for key in keys):raise ArithmeticError("An accepted source convex weight exceeded one")
        new=live_at(plan,z);pw=spread.replay(pn['W'],law,t,new,outer)
        kk=abs(fit.geometry(pw,pn['N'])[0]).max(axis=1)
        if kk.max()>abs(patch['K']).max()-.00012 or kk[held].max()>abs(patch['K'][held]).max()+.00005:continue
        temp=[dict(d,W=spread.replay(w,law,t,new,outer)) for d,(w,n) in zip(D,sources)]
        b=experiment.average_root(temp)
        if b is None:continue
        rm=[(spread.replay(w,law,t,new,outer),n,p[2],p[3]) for (w,n),p in zip(ms,mesh)]
        states,H2,mm,(pnew,nnew,knew)=checked.physical(j,t,temp,H,rm,b,[],np.zeros(0),pw,pn['N'])
        kg=np.array([abs(s['K']).max() for s in states]);gv=np.array([s['gmax'] for s in states]);ar=np.array([s['area'] for s in states])
        pv=np.array([area.pl(P,F)/rf['pl']-1 for (P,_,F),rf in zip(mm,refs)])
        ok=(np.all(kg<=np.maximum(1/r,K0)+.00035) and np.all(gv<=g0+.0006) and np.all(abs(ar[-2:])<=abs(ar0[-2:])+.00004) and np.all(abs(pv[-2:])<=abs(pl[-2:])+.00004))
        emit('finite_trial',index=j,amplitude=alpha,patch=float(abs(knew).max()),held=float(abs(knew[held]).max()),curvature=kg.tolist(),gram=gv.tolist(),initial_checks=bool(ok))
        if not ok:continue
        cc=earlier.measured.all_pairs.ordered_chords(states,dict(X=H2[0],N=H2[1]),r);nr,fr=experiment.ball(cc)
        if nr>max(1/r,near)+.00002 or np.any(fr>np.maximum(0.,far)+2.e-9):
            emit('contact',index=j,near=nr,far=fr.tolist(),accepted=False);continue
        sy=core.old.middle.systems(mm,refs,cfg['loads']);sv=np.array([max(ob['ratios']) for ob in sy])
        if np.any(sv>np.array(sp0)+.00015):continue
        # Use a single enclosing sphere at each original center for the union of all
        # active translated supports. Each nonnegative mixture sums to at most one.
        raw={id(fs):c for index,fs,owners,c,g in (law.parent.parent if j==3 else law.parent).stages if index==j};bound=[]
        for i,((fs,_,_),newstage) in enumerate(zip(live,new)):
            funcs,owners,coeffs=newstage;R=np.zeros(len(fs))
            for k0,f0 in enumerate(fs):
                for ff,cc0 in zip(funcs,coeffs):
                    if cc0 and hasattr(ff,'original') and ff.original is f0:R[k0]=max(R[k0],np.linalg.norm(ff.displacement)+2e-12)
            D0=[spread.Q(float(max(f.r,getattr(f,'rz',f.r))))+spread.Q(float(x)) for f,x in zip(fs,R)]
            C=[[spread.Q(float(v)) for v in f.C] for f in fs];L=[abs(spread.Q(float(c0)))*spread.fields.lip(f) for f,c0 in zip(fs,raw[id(fs)])]
            bound.append(max((sum((L[l] for l in range(len(fs)) if sum((a-b)**2 for a,b in zip(C[k],C[l]))<=(D0[k]+D0[l])**2),spread.Q(0)) for k in range(len(fs)) if L[k]),default=spread.Q(0)))
        if max(bound,default=0)>=1:
            emit('whole_space_overlap',index=j,bound=float(max(bound)),accepted=False);continue
        for k,(s,ob) in enumerate(zip(states,sy)):
            np.savez_compressed(out/f'coupled-source-mixture-world-{j}-{k}.npz',**s)
            np.savez_compressed(out/f'coupled-source-mixture-mesh-{j}-{k}.npz',**ob)
        np.savez_compressed(out/f'accepted-independent-source-mixtures-{j}.npz',index=j,time=t,keys=np.asarray(keys),columns=np.array([str(x) for x in cols]),mix=z,additional_height=b,global_bounds=[str(v) for v in bound])
        np.savez_compressed(out/f'coupled-source-mixture-patch-{j}.npz',coordinate=uv,W=pnew,N=nnew,K=knew)
        (out/f'coupled-source-mixture-ordered-chords-{j}.json').write_text(json.dumps(cc))
        emit('accepted',index=j,amplitude=alpha,patch=float(abs(knew).max()),held=float(abs(knew[held]).max()),axial=b,short=nr,far=fr.tolist(),spectrum=sv.tolist(),max_derivative_bound=float(max(bound)));return


def main(cfg,src,out):
    pc=json.loads((Path(__file__).resolve().parents[1]/cfg['physical_config']).read_text());M=full.Movie(pc,src);start=time.perf_counter();log=[]
    def emit(event,**kw):
        report=dict(event=event,seconds=time.perf_counter()-start,**kw);log.append(report);(out/'summary.json').write_text(json.dumps(log,allow_nan=False));print('REGISTERED_INDEPENDENT_SOURCE_MIXTURE',json.dumps(report),flush=True)
    for j in (3,8):run(cfg,src,out,j,M,emit)

if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
