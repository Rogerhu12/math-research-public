"""Repair true between-sample curvature near the lower hard circle, retain complete bare-source provenance and measured short-ball pairs."""
from contextlib import ExitStack
from pathlib import Path
from fractions import Fraction
from unittest.mock import patch
import json,sys,time
import numpy as np
from scipy.optimize import brentq
import r939_move_one_actual_bounded_spindle_for_the_whole_time_interval_and_screen_both_hard_rims_before_selecting_the_cap_lift as motion
import r940_recover_the_whole_spindle_after_measured_two_ended_short_chord_and_curvature_fields_with_successive_true_cap_clearances as restored
import r940_resolve_the_actual_two_dimensional_material_stencils_of_the_remaining_spindle_ball_pairs_and_apply_either_a_one_end_tilt_or_a_midpoint_flat_quadratic as checked
core,local,area,law,proposal=checked.core,checked.local,checked.area,checked.law,checked.proposal
earlier,whole=checked.earlier,checked.whole


def trace(M,t,coords,W,N,K,out,j):
    order=np.argsort(-abs(K).max(axis=1));chosen=[]
    for i in order:
        if all(np.linalg.norm(W[0,i]-W[0,k])>.006 for k in chosen):chosen.append(i)
        if len(chosen)>=26:break
    ids=np.unique(np.r_[chosen,np.linspace(0,len(coords)-1,19,dtype=int)]);uv=coords[ids]
    chain=[];obj=M
    while hasattr(obj,'parent'):
        chain.append(obj);obj=obj.parent
    history=[];axes=[]
    def record(name,f,x,u):
        w=core.pack(f);k,n=local.geometry(w,f['N'])
        history.append((name,w,k,n));axes.append(np.column_stack((x,u)))
    old=motion.stack_read
    def stack(world,x,u,chunk):
        f=old(world,x,u,chunk)
        if len(x)==len(uv):record('original material source',f,x,u)
        return f
    with ExitStack() as hooks:
        hooks.enter_context(patch.object(motion,'stack_read',stack))
        for obj in chain:
            if getattr(obj,'motion',None) and not hasattr(obj,'stage'):continue
            name=type(obj).__module__+'.'+type(obj).__name__;read=obj.eval
            def wrapped(t0,x,u,second=True,proc=read,key=name):
                f=proc(t0,x,u,True)
                if len(x)==len(uv):record(key,f,x,u)
                if not second:f={k:y for k,y in f.items() if k!='acc'}
                return f
            hooks.enter_context(patch.object(obj,'eval',wrapped))
        F=M.eval(t,uv[:,0],uv[:,1],True)
    err=float(abs(core.pack(F)-W[:,ids]).max())
    if err>4e-8:raise ArithmeticError(("Physical source replay failed",j,err))
    np.savez_compressed(out/f'physical-origins-of-the-new-transverse-contact-patches-{j}.npz',
            full_indices=ids,coordinate=uv,names=[a[0] for a in history],W=[a[1] for a in history],K=[a[2] for a in history],N=[a[3] for a in history],coordinates=axes)
    k=int(np.where(ids==order[0])[0][0])
    return dict(points=len(ids),error=err,material=uv[k].tolist(),position=W[0,ids[k]].tolist(),path=[[a[0],a[2][k].tolist()] for a in history])


def shrinking_fields(W,N,hard,record,r):
    K,normal,V=proposal.principal(W,N);P=W[0];n=len(P);training=np.flatnonzero(np.arange(n)%7!=4)
    ker=[];spec=[];pool=[];cover=proposal.Cover(hard);tested=[]
    train_peak=float(abs(K[training]).max())
    for i in training[np.argsort(-abs(K[training]).max(axis=1))]:
        k=int(np.argmax(abs(K[i])));ki=float(K[i,k])
        if abs(ki)<max(1/r-.025,train_peak-.64):break
        if any(np.linalg.norm(P[i]-x)<.004 for x in pool):continue
        v=V[i,k]/np.linalg.norm(V[i,k]);nz=abs(v[2]);dz=P[i,2]-.05205
        description=[]
        for b0,R0,ratio,lam,tau in ((.06,.09,.23,0.,0.),(.040,.046,.40,.42,.33),(.025,.055,.27,0.,0.),(.08,.035,.20,.55,.35)):
            extent=nz*b0+np.sqrt(max(0.,1-nz*nz))*R0
            scale=min(1.,.95*dz/extent)
            if scale<=0:continue
            for scale2 in (scale,.63*scale,.36*scale,.20*scale):
                b=b0*scale2;R=R0*scale2;a=ratio*b
                if min(a,R)<.0008:break
                f=law.flat.CoreStrip(P[i],normal[i],v,a,b,R,lam,tau) if lam else law.flat.strip.Strip(P[i],normal[i],v,a,b,R)
                clearance=cover.lower(f.C,f.r+.004)-f.r
                if f.C[2]-f.height_extent>.052 and clearance>.001:
                    ker.append(f);spec.append(dict(kind='actual_directional_clearance',index=int(i),k=k,curvature=ki,inner=a,outer=b,radius=R,bottom=float(f.C[2]-f.height_extent),cap=float(clearance)))
                    description.append([a,b,R]);break
        pool.append(P[i])
        tested.append(dict(index=int(i),point=P[i].tolist(),curvature=ki,avail_height=dz,columns=len(description)))
        if len(pool)>=42:break
    more,records=law.candidates((W,N),hard,record,r,3)
    for f,x in zip(more,records):
        if x['kind'] in ('midpoint','source_tilt'):ker.append(f);spec.append(x)
    return ker,spec,tested


def ball_arrays(record):
    return max(w['reciprocal_radius'] for b in record['near'] for w in b['signed'] if w),np.array([b['max_or_negative_search_cutoff'] for b in record['far']])


def controls(out,j,i,t,cols,c,b,gb):
    path=out/f'accepted-clearance-fitted-physical-fields-{j}-{i}.npz'
    np.savez_compressed(path,index=j,time=t,coeff=c,extra_height=b,kind=[type(f).__name__ for f in cols],
        center=[f.C for f in cols],direction=[f.e for f in cols],axis=[f.v for f in cols],
        inner=[getattr(f,'a',0.) for f in cols],outer=[getattr(f,'b',0.) for f in cols],
        radius=[getattr(f,'radius',f.r) for f in cols],axial_core=[getattr(f,'lam',0.) for f in cols],
        transverse_core=[getattr(f,'tau',0.) for f in cols],bound=str(gb))


def main(cfg,src,out):
    tic=time.perf_counter();pc=json.loads((Path(__file__).resolve().parents[1]/cfg['physical_config']).read_text())
    movie=restored.Movie(pc,src);rows=[]
    def emit(key,**kw):
        rec=dict(event=key,seconds=time.perf_counter()-tic,**kw);rows.append(rec)
        (out/'summary.json').write_text(json.dumps(rows,allow_nan=False));print('REGISTERED_ADAPTIVE_CLEARANCE',json.dumps(rec,allow_nan=False),flush=True)
    for js,case in cfg['cases'].items():
        j=int(js);t=movie.ts[j];H=movie.hard(t)[:2];r=cfg['radius'];D=[];mesh=[];refs=[];spec=[];pl=[]
        for k,(wf,mf) in enumerate(zip(case['world'],case['mesh'])):
            d=area.read(src,wf);m=area.read(src,mf);ref=area.read(src,cfg['reference'][k%2])
            d['rules']=area.weights(d['x'],d['u']);d['dm']=np.sqrt(np.linalg.det(d['reference_G']));d['den']=d['rules']@d['dm']+core.HARD
            d['area']=d['rules']@(np.sqrt(np.linalg.det(d['G']))-d['dm'])/d['den'];d['gmax']=float(abs(core.physical(d['W'],d['N'],d['reference_G'])[3]).max());D.append(d)
            h,side=earlier.mesh_half(m);mesh.append((h['W'],h['N'],side,m['F']))
            refs.append(dict(upper=ref['P1'],lower=ref['CR'],pl=area.pl(ref['X'],ref['F'])));spec.append(max(m['ratios']));pl.append(area.pl(m['X'],m['F'])/refs[-1]['pl']-1)
        spec=np.array(spec);pl=np.array(pl);contact=json.loads((src/case['contact']).read_text())
        a=area.read(src,case['neighborhood']);coords,W,N,K=a['coordinate'],a['W'],a['N'],a['K']
        data=trace(movie,t,coords,W,N,K,out,j);emit('actual_peak_stage_provenance',index=j,**data)
        for it in range(cfg['stages']):
            cols,settings,tested=shrinking_fields(W,N,H,contact,r)
            # Exclude a fixed independent subset from the linear program, then require it in every actual finite test.
            train=np.flatnonzero(np.arange(len(K))%7!=4)
            with patch.object(proposal,'fields',lambda *args:(cols,settings)),patch.object(proposal,'patch_scope',lambda:patch.object(checked.rays,'directional_integrals',law.integral)):
                _,_,co,model=proposal.direction([(d['W'],d['N']) for d in D],(W[:,train],N[train]),H,contact,r)
            near,far=ball_arrays(contact)
            emit('physical_direction',index=j,stage=it,base=float(abs(K).max()),held=float(abs(K[np.arange(len(K))%7==4]).max()),near=near,centers=tested,columns=len(cols),**model)
            if co is None or max(abs(co),default=0.)<1e-9:break
            K0=np.array([abs(d['K']).max() for d in D]);g0=np.array([d['gmax'] for d in D]);ar0=np.array([d['area'] for d in D]);ok=False
            for amp in (1.,.65,.4,.23,.12,.06,.028,.012):
                c=co*amp;gb=sum((abs(Fraction(float(z)))*whole.upper_sqrt(f.bounds()['gradient_squared'])*whole.upper_sqrt(sum(Fraction(float(x))**2 for x in f.e)) for z,f in zip(c,cols)),Fraction())
                if gb>=1:continue
                pieces=[]
                for d in D[-2:]:
                    z=local.layer(d['W'],cols,c);cross=np.cross(z[1],z[2]);ds=np.linalg.norm(cross,axis=1);mz=cross[:,2]/ds
                    pieces.append((d,ds,1-mz*mz,whole.old.initial.axial.profile(z[0,:,2],.25,.67)[0]))
                def gap(q):
                    residual=[]
                    for d,ds,v,b in pieces:
                        u=q*b*(2+q*b)*v;g=ds-d['dm']+ds*u/(1+np.sqrt(1+u))
                        residual.append(d['rules'][0]@g/d['den'][0])
                    return np.mean(residual)
                if gap(-.02)*gap(.02)>0:continue
                bh=float(brentq(gap,-.02,.02,xtol=1e-15))
                states,H2,mm,(YY,NN,KK)=checked.physical(j,t,D,H,mesh,bh,cols,c,W,N)
                kg=np.array([abs(z['K']).max() for z in states]);g=np.array([z['gmax'] for z in states]);ar=np.array([z['area'] for z in states])
                pv=np.array([area.pl(X,F)/rf['pl']-1 for (X,_,F),rf in zip(mm,refs)])
                eligible=(np.all(kg<=np.maximum(K0,1/r)+.00035) and np.all(g<=g0+.0006) and np.all(abs(ar[-2:])<=abs(ar0[-2:])+.00004) and np.all(abs(pv[-2:])<=abs(pl[-2:])+.00004)
                     and abs(KK).max()<=max(1/r,abs(K).max())-.00012 and abs(KK[np.arange(len(K))%7==4]).max()<=max(1/r,abs(K[np.arange(len(K))%7==4]).max())+.00005)
                if not eligible:
                    emit('trial',index=j,stage=it,amp=amp,k=float(abs(KK).max()),held=float(abs(KK[np.arange(len(K))%7==4]).max()),whole=kg.tolist(),accepted=False);continue
                updated=earlier.measured.all_pairs.ordered_chords(states,dict(X=H2[0],N=H2[1]),r);nr,fr=ball_arrays(updated)
                if nr>max(near,1/r)+.00002 or np.any(fr>np.maximum(0,far)+2e-9):
                    emit('trial_ball',index=j,stage=it,amp=amp,actual=nr,far=fr.tolist());continue
                systems=core.old.middle.systems(mm,refs,cfg['loads']);sv=np.array([max(x['ratios']) for x in systems])
                if np.any(sv>spec+.00015):continue
                controls(out,j,it,t,cols,c,bh,gb)
                nextmesh=[]
                for k,(d,v,m) in enumerate(zip(D,states,systems)):
                    np.savez_compressed(out/f'clearance-updated-complete-world-{j}-{k}.npz',**v)
                    d.update(v);np.savez_compressed(out/f'clearance-updated-complete-mesh-{j}-{k}.npz',**m)
                    bg,side=earlier.mesh_half(m);nextmesh.append((bg['W'],bg['N'],side,m['F']))
                H,mesh,contact,spec,pl,W,N,K=H2,nextmesh,updated,sv,pv,YY,NN,KK
                (out/f'clearance-updated-ordered-chords-{j}.json').write_text(json.dumps(contact,allow_nan=False))
                np.savez_compressed(out/f'clearance-updated-dense-physical-patches-{j}.npz',coordinate=coords,W=W,N=N,K=K)
                emit('accepted_actual_curvature_change',index=j,stage=it,amp=amp,k=float(abs(K).max()),held=float(abs(K[np.arange(len(K))%7==4]).max()),whole=kg.tolist(),g=g.tolist(),short=nr,far=fr.tolist(),height=bh)
                ok=True;break
            if not ok:break

if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
