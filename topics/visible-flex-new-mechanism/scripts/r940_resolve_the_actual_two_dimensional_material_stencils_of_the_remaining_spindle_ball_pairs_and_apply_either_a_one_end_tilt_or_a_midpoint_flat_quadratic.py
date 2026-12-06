"""Change true near-chords of two already reduced spindles, retaining all curvature checks around both endpoints."""
import json,sys,time
from pathlib import Path
from unittest.mock import patch
from fractions import Fraction
import numpy as np
from scipy.optimize import brentq
import r940_restore_the_complete_spindle_after_revising_inherited_spatial_groups_and_adding_two_width_directional_curvature_fields as whole
import r940_test_the_revised_focal_groups_on_every_retained_spindle_layout_with_true_area_closure_and_both_short_chord_orders as earlier
import r940_change_a_short_normal_chord_with_a_source_tilt_or_a_midpoint_flat_quadratic_and_check_its_finite_two_endpoint_law as law
import r940_form_strong_signed_curvature_and_both_short_chord_rows_for_two_width_directional_spindle_fields as proposal
local,core,area=earlier.local,earlier.core,earlier.area
rays=law.stable
flip=rays.FLIP


def locate(movie,t,P,q):
    q=np.array(q,float)
    for step in range(18):
        f=movie.eval(t,q[:,0],q[:,1]%(2*np.pi),True);r=P-f['X'];err=float(np.linalg.norm(r,axis=1).max())
        if err<4e-12:return q,f,step,err
        T=f['T'];d=np.linalg.solve(T@T.transpose(0,2,1),T@r[...,None])[...,0]
        q+=d/np.maximum(1,np.maximum(abs(d[:,0])/.08,abs(d[:,1])/.6))[:,None];q[:,0]=np.clip(q[:,0],0.,1.)
    raise ArithmeticError(("The original material coordinates of this real free pair were not recovered",err))


def patches(M,t,D,record,r):
    ranked=[]
    for group in record['near']:
        for sg,w in zip((-1,1),group['signed']):
            if w and w['reciprocal_radius']>1/r-.01:ranked.append((w['reciprocal_radius'],sg,w))
    ranked.sort(key=lambda a:-a[0]);selected=[];nodes=[];info=[]
    for value,sg,w in ranked:
        ls,lt=w['source'],w['target']
        row=dict(value=value,sign=sg,source=ls,target=lt,length=w['chord'],P=w['P'],Q=w['Q'])
        if min(ls[0],lt[0])<0 or ls[2]!=lt[2] or w['chord']<.0014:
            row['kind']='hard_or_submillimeter';info.append(row);continue
        P=np.array([w['P'],w['Q']])*(flip if ls[2] else np.ones(3))
        if any(np.linalg.norm(P[0]-X)<.011 for X in selected):
            row['kind']='same_neighborhood';info.append(row);continue
        q=np.array([[D[k]['x'][i],D[k]['u'][i]] for k,i,lower in (ls,lt)])
        q,f,it,err=locate(M,t,P,q);d=q[1]-q[0];d[1]=(d[1]+np.pi)%(2*np.pi)-np.pi
        T=f['T'][0];g=T@T.T
        speed=np.sqrt(d@g@d);tang=d/speed
        wperp=np.array([-1.,1.])*(g@d)[::-1];cross=wperp/np.sqrt(wperp@g@wperp)
        mid=q[0]+d/2
        for k,(longitudinal,transverse,n,m) in enumerate(((1.12,1.05,33,27),(.61,.62,41,35),(.85,1.40,30,24))):
            a=(2*(np.arange(n)+.27+.13*k)/n-1)*longitudinal*speed
            b=(2*(np.arange(m)+.77-.16*k)/m-1)*transverse*speed
            x=mid+a[:,None,None]*tang+b[None,:,None]*cross;nodes.extend(x.reshape(-1,2))
        nodes.extend(q);selected.append(P[0]);row.update(kind='real_two-dimensional_patch',source_coordinates=q.tolist(),inverse_iterations=it,inverse_error=err)
        info.append(row)
    A=np.array(nodes)
    if len(A):
        A=A[(A[:,0]>=0)&(A[:,0]<=1.)];A[:,1]%=2*np.pi
    return A,info


def physical(k,t,D,H,meshes,root,fields,c,Wpatch,Npatch):
    def move(w):return earlier.axial(local.layer(w,fields,c),root)
    states=[]
    for d in D:
        y=move(d['W']);f,_,_,mu,ds=core.physical(y,d['N'],d['reference_G'])
        states.append(dict(W=y,N=f['N'],K=f['K'],G=f['G'],II=f['II'],x=d['x'],u=d['u'],reference_G=d['reference_G'],
                           gmax=float(abs(mu).max()),area=d['rules']@(ds-d['dm'])/d['den']))
    H2=H[0].copy();H2[:,2]+=root*whole.old.initial.axial.profile(H2[:,2],.25,.67)[2]
    mesh=[]
    for w,n,side,faces in meshes:
        y=move(w);_,normal=local.geometry(y,n)
        mesh.append((y[0]*side,normal*side,faces))
    wp=move(Wpatch);kp,np0=local.geometry(wp,Npatch)
    return states,(H2,H[1]),mesh,(wp,np0,kp)


def main(cfg,src,out):
    pc=json.loads((Path(__file__).resolve().parents[1]/cfg['physical_config']).read_text());movie=whole.Movie(pc,src)
    tic=time.perf_counter();rows=[]
    def emit(kind,**data):
        d=dict(event=kind,seconds=time.perf_counter()-tic,**data);rows.append(d)
        (out/'summary.json').write_text(json.dumps(rows,allow_nan=False));print('REGISTERED_MIDPOINT_AND_TILT',json.dumps(d,allow_nan=False),flush=True)
    emit('finite_chord_fixture',errors=law.fixture())
    for js,case in cfg['cases'].items():
        j=int(js);t=movie.ts[j];D=[];mesh=[];refs=[];r=cfg['radius'];H=movie.hard(t)[:2]
        for k,(filename,mf) in enumerate(zip(case['world'],case['mesh'])):
            d=area.read(src,filename);m=area.read(src,mf);zero=area.read(src,cfg['reference'][k%2]);d['rules']=area.weights(d['x'],d['u'])
            d['dm']=np.sqrt(np.linalg.det(d['reference_G']));d['den']=d['rules']@d['dm']+core.HARD;D.append(d)
            obj,side=earlier.mesh_half(m);mesh.append((obj['W'],obj['N'],side,m['F']))
            refs.append(dict(upper=zero['P1'],lower=zero['CR'],pl=area.pl(zero['X'],zero['F'])))
        contact=json.loads((src/case['contact']).read_text());q,info=patches(movie,t,D,contact,r)
        old=area.read(src,case['neighborhood']);Wpatch=old['W']
        # Source normals of positive material axes are independently oriented from the original cap convention.
        stored=area.read(src,case['original_local']);matched=stored['N_source']
        _,Npatch=local.geometry(Wpatch,matched)
        if len(q):
            fields=[movie.eval(t,x[:,0],x[:,1],True) for x in np.array_split(q,int(np.ceil(len(q)/260)))]
            Ws=np.concatenate([core.pack(v) for v in fields],axis=1);NN=np.concatenate([v['N'] for v in fields]);Wpatch=np.concatenate((Wpatch,Ws),axis=1);Npatch=np.concatenate((Npatch,NN))
        coords=np.concatenate((old['coordinate'],q)) if len(q) else old['coordinate']
        kp,_=local.geometry(Wpatch,Npatch)
        np.savez_compressed(out/f'actual-contact-neighborhoods-before-{j}.npz',coordinate=coords,W=Wpatch,N=Npatch,K=kp)
        orient=lambda Y:np.max(abs(Y),axis=1)
        initialK=np.array([float(abs(d['K']).max()) for d in D])
        initialG=np.array([float(abs(core.physical(d['W'],d['N'],d['reference_G'])[3]).max()) for d in D])
        prev_near=max(w['reciprocal_radius'] for b in contact['near'] for w in b['signed'] if w)
        oldfar=np.array([b['max_or_negative_search_cutoff'] for b in contact['far']])
        oldarea=[];oldspec=[];oldpl=[]
        for d,rf,mf in zip(D,refs,case['mesh']):
            m=area.read(src,mf);oldspec.append(max(m['ratios']));oldpl.append(area.pl(m['X'],m['F'])/rf['pl']-1)
            ds=np.sqrt(np.linalg.det(d['G']));oldarea.append(d['rules']@(ds-d['dm'])/d['den'])
        oldspec=np.asarray(oldspec);oldarea=np.asarray(oldarea);oldpl=np.asarray(oldpl)
        emit('actual_endpoints_and_both_transverse_sides',anchor=j,points=len(q),peaks=initialK.tolist(),patch_peak=float(abs(kp).max()),short=prev_near,trace=info)
        cols,sites=law.candidates((Wpatch,Npatch),H,contact,r,10)
        with patch.object(proposal,'fields',lambda *args:(cols,sites)),patch.object(proposal,'patch_scope',lambda:patch.object(rays,'directional_integrals',law.integral)):
            _,_,coef,model=proposal.direction([(d['W'],d['N']) for d in D],(Wpatch,Npatch),H,contact,r)
        emit('physical_model',anchor=j,proposals=sites,**model)
        if coef is None or np.max(abs(coef),initial=0.)<1e-8:continue
        for amp in (1.,.65,.38,.20,.09,.035):
            c=amp*coef
            lips=sum((abs(Fraction(float(y)))*earlier.upper_sqrt(f.bounds()['gradient_squared'])*earlier.upper_sqrt(sum(Fraction(float(a))**2 for a in f.e)) for y,f in zip(c,cols)),Fraction(0))
            if lips>=1:continue
            pieces=[]
            for d in D[-2:]:
                w=local.layer(d['W'],cols,c);cr=np.cross(w[1],w[2]);ds=np.linalg.norm(cr,axis=1);mu=cr[:,2]/ds
                pieces.append((d,ds,1-mu*mu,whole.old.initial.axial.profile(w[0,:,2],.25,.67)[0]))
            def gap(z):
                val=[]
                for d,ds,xi,b in pieces:
                    v=z*b*(2+z*b)*xi;val.append(d['rules'][0]@(ds-d['dm']+ds*v/(1+np.sqrt(1+v)))/d['den'][0])
                return float(np.mean(val))
            if gap(-.02)*gap(.02)>0:continue
            root=float(brentq(gap,-.02,.02,xtol=1e-15))
            states,H2,mesh2,(wp,NN,kk)=physical(j,t,D,H,mesh,root,cols,c,Wpatch,Npatch)
            peaks=np.array([orient(v['K']).max() for v in states]);gram=np.array([v['gmax'] for v in states])
            ar=np.array([v['area'] for v in states]);pl=np.array([area.pl(X,F)/rf['pl']-1 for (X,N,F),rf in zip(mesh2,refs)])
            eligible=(abs(kk).max()<=max(abs(kp).max(),1/r)+.0002 and np.all(peaks<=np.maximum(initialK,1/r)+.00035)
                      and np.all(gram<=initialG+.0006) and np.all(abs(ar[-2:])<=abs(oldarea[-2:])+.00004) and np.all(abs(pl[-2:])<=abs(oldpl[-2:])+.00004))
            emit('true_trial',anchor=j,alpha=amp,root=root,patch=float(abs(kk).max()),curvature=peaks.tolist(),gram=gram.tolist(),eligible=bool(eligible))
            if not eligible:continue
            now=earlier.measured.all_pairs.ordered_chords(states,dict(X=H2[0],N=H2[1]),r)
            peak=max(w['reciprocal_radius'] for b in now['near'] for w in b['signed'] if w)
            far=np.array([b['max_or_negative_search_cutoff'] for b in now['far']])
            if peak>max(1/r,prev_near)+.00002 or np.any(far>np.maximum(0.,oldfar)+2e-9):continue
            if max(peak,float(abs(kk).max()))>=max(prev_near,float(abs(kp).max()))-2e-5 and peak>=prev_near-2e-5:continue
            systems=core.old.middle.systems(mesh2,refs,cfg['loads']);spec=np.array([max(m['ratios']) for m in systems])
            if np.any(spec>oldspec+.00015):continue
            np.savez_compressed(out/f'accepted-signed-contact-fields-{j}.npz',index=j,time=t,coeff=c,extra_height=root,
                    kind=[type(f).__name__ for f in cols],center=[f.C for f in cols],direction=[f.e for f in cols],axis=[f.v for f in cols],
                    inner=[getattr(f,'a',0.) for f in cols],outer=[getattr(f,'b',0.) for f in cols],radius=[getattr(f,'radius',f.r) for f in cols],
                    axial_core=[getattr(f,'lam',0.) for f in cols],transverse_core=[getattr(f,'tau',0.) for f in cols],bound=str(lips))
            for k,(v,m) in enumerate(zip(states,systems)):
                np.savez_compressed(out/f'actual-contact-controlled-world-{j}-{k}.npz',**v)
                np.savez_compressed(out/f'actual-contact-controlled-mesh-{j}-{k}.npz',**m)
            np.savez_compressed(out/f'actual-contact-neighborhoods-after-{j}.npz',coordinate=coords,W=wp,N=NN,K=kk)
            (out/f'actual-contact-controlled-chords-{j}.json').write_text(json.dumps(now,allow_nan=False))
            emit('accepted_physical_fields',anchor=j,alpha=amp,short=peak,far=far.tolist(),spectrum=spec.tolist(),root=root,gradient=str(lips));break

if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
