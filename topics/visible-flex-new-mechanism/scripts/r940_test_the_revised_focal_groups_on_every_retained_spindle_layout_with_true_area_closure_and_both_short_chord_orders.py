"""Test source-group curvature changes on all retained physical layouts and close their measured area."""
from pathlib import Path
from fractions import Fraction
from math import isqrt
import json,sys,time
import numpy as np
from scipy.optimize import brentq
import r940_refit_the_inherited_compact_focal_groups_at_their_true_source_on_two_full_material_neighborhoods_of_the_spindle as local
import r940_recover_the_original_source_jets_of_a_spindle_focal_patch_by_inverting_its_retained_spatial_differentials as pull
import r940_move_a_positive_physical_spindle_speed_on_the_measured_area_level_using_all_signed_curvature_and_ordered_chord_differentials as measured
import r940_retain_the_exact_normal_ball_endpoint_motion_of_a_compact_directional_curvature_field_with_two_flat_inner_slabs as strip
import r940_form_strong_signed_curvature_and_both_short_chord_rows_for_two_width_directional_spindle_fields as asymmetric
import r940_restore_three_arc_aware_height_splines_on_the_complete_spindle_and_transfer_the_common_static_area_to_the_two_new_speeds as current
physical=local.physical
core=physical.initial.axial.parent
area=core.area


def upper_sqrt(x):
    scale=1<<96
    numerator=x.numerator*scale*scale
    k=isqrt(numerator//x.denominator)
    return Fraction(k+int(k*k*x.denominator<numerator),scale)


def axial(W,c):
    b,k,d=physical.initial.axial.profile(W[0,:,2],.25,.67)
    out=W.copy();out[0,:,2]+=c*d;out[1:3,:,2]*=1+c*b
    for i,(a,e) in enumerate(((1,1),(1,2),(2,2)),3):
        out[i,:,2]=(1+c*b)*W[i,:,2]+c*k*W[a,:,2]*W[e,:,2]
    return out


def source_sets(data,stages,M,t,after):
    W,N=pull.restore(data['W'],data['N'],stages,M,t,after)
    V=W
    for fs,owners,c in stages:V=local.layer(V,fs,c)
    if after:V=local.height(V,M,t)
    error=float(np.max(abs(V-data['W'])))
    if error>3e-8:raise ArithmeticError(("Retained physical inverse round trip",error))
    return W,N,error


def mesh_half(m):
    side=np.ones_like(m['X']);side[m['X'][:,2]<0,2]=-1.
    return dict(W=pull.graph_vectors(m['X']*side,m['N']*side),N=m['N']*side),side


def run(cfg,src,out,j,emit):
    pc=json.loads((Path(__file__).resolve().parents[1]/cfg['parent_path']).read_text());M=current.Movie(pc,src)
    t=M.ts[j];target=M.parent.parent if j==3 else M.parent
    layers=target.weights(t);case=cfg['anchors'][str(j)]
    with np.load(src/f'refit-source-groups-local-two-jets-{j}.npz') as rec:
        factors=rec['factors'];locations=rec['columns'];Wpatch=rec['W_source'];Npatch=rec['N_source']
        priorK=rec['K_before'];rawPatch=rec['W_before'];patchcoord=rec['coordinate']
    masks=[[] for _ in layers]
    for k,(s,g) in enumerate(locations):masks[s].append((k,layers[s][1]==g))
    pold,_=local.replay(Wpatch,layers,masks,np.ones_like(factors),M,t)
    if np.max(abs(pold-rawPatch))>3e-9:raise ArithmeticError("The two-dimensional source patch changed")
    old_cloud=M.hard(t)[:2]
    if max(old_cloud[0][:192*29,2])>=.25 or min(old_cloud[0][192*29:,2])<=.67:
        raise ArithmeticError("The complete stored cap grid crosses the area-profile guard")
    D=[];MS=[];before=[];mesh_src=[];mesh_sign=[];ref=[];roundtrip=[]
    for k,(wf,mf) in enumerate(zip(case['world'],case['mesh'])):
        d=area.read(src,wf);m=area.read(src,mf);rr=area.read(src,case['references'][k%2])
        d['pl_reference']=area.pl(rr['X'],rr['F'])
        d['rules']=area.weights(d['x'],d['u'])
        d['ref_density']=np.sqrt(np.linalg.det(d['reference_G']));d['den']=d['rules']@d['ref_density']+core.HARD
        ref.append(dict(upper=rr['P1'],lower=rr['CR']))
        ww,nn,err=source_sets(d,layers,M,t,case['after_root']);roundtrip.append(err);before.append((ww,nn))
        g,sg=mesh_half(m);wm,nm,err=source_sets(g,layers,M,t,case['after_root']);roundtrip.append(err)
        mesh_src.append((wm,nm));mesh_sign.append(sg);D.append(d);MS.append(m)
    def generate(source,z):
        w,n=source
        Y,_=local.replay(w,layers,masks,z,M,t)
        return Y,n
    def state(data,w,n,c):
        y=axial(w,c);p=core.physical(y,n,data['reference_G'])
        return y,p
    def solved_root(raw,rawmesh):
        pieces=[]
        for idx in (-2,-1):
            w,n=raw[idx];d=D[idx]
            T=w[1:3];cross=np.cross(T[0],T[1]);ds=np.linalg.norm(cross,axis=1)
            nz=cross[:,2]/ds;xi=(1-nz)*(1+nz);b=physical.initial.axial.profile(w[0,:,2],.25,.67)[0]
            pieces.append((d,ds,xi,b))
        def value(c):
            vals=[]
            for d,ds,xi,b in pieces:
                q=c*b*(2+c*b)*xi
                delta=ds-d['ref_density']+ds*q/(1+np.sqrt(1+q))
                vals.append((d['rules'][0]@delta)/d['den'][0])
            return float(np.mean(vals))
        if value(-.02)*value(.02)>0:return None
        return float(brentq(value,-.02,.02,xtol=1e-14,rtol=2e-14))
    def raw_at(z):
        return [generate(v,z) for v in before],[generate(v,z) for v in mesh_src]
    def measure(z,c,raw,rawmesh,chords=False,patch_input=None,cloud_input=None):
        states=[state(d,w,n,c) for d,(w,n) in zip(D,raw)]
        meshes=[]
        for m,(w,n),sg in zip(MS,rawmesh,mesh_sign):
            y=axial(w,c);_,Q=local.geometry(y,n)
            meshes.append((y[0]*sg,Q*sg,m['F']))
        areas=np.array([np.r_[d['rules']@(p[4]-d['ref_density'])/d['den'],area.pl(m[0],m[2])/d['pl_reference']-1] for d,m,(w,p) in zip(D,meshes,states)])
        worlds=[dict(W=w,N=p[0]['N'],x=d['x']) for d,(w,p) in zip(D,states)]
        rawp,patch_n=generate((Wpatch,Npatch),z) if patch_input is None else patch_input
        wp=axial(rawp,c);kp,_=local.geometry(wp,patch_n)
        source_cloud=old_cloud if cloud_input is None else cloud_input
        hard=source_cloud[0].copy();hard[:,2]+=c*physical.initial.axial.profile(hard[:,2],.25,.67)[2]
        H=(hard,source_cloud[1])
        entry=dict(curvature=np.array([abs(p[0]['K']).max() for w,p in states]),gram=np.array([abs(p[3]).max() for w,p in states]),
                   area=areas,arc_peak=float(abs(kp).max()),patch=wp,patchK=kp,contact=None,spectrum=None,meshes=None,
                   xyz=meshes,worlds=worlds,states=states,hard=H)
        return promote(entry) if chords else entry
    def promote(b):
        b['contact']=measured.all_pairs.ordered_chords(b['worlds'],dict(X=b['hard'][0],N=b['hard'][1]),cfg['r'])
        b['meshes']=core.old.middle.systems(b['xyz'],ref,cfg['loads'])
        b['spectrum']=np.array([max(m['ratios']) for m in b['meshes']])
        return b
    def peaks(ch):
        close=[v['reciprocal_radius'] for g in ch['near'] for v in g['signed'] if v is not None]
        far=[g['max_or_negative_search_cutoff'] for g in ch['far']]
        return float(max([0.]+close)),np.array(far)
    def summary(b):
        return {k:value.tolist() if isinstance(value,np.ndarray) else value for k,value in b.items() if k in ('curvature','gram','area','arc_peak','spectrum')}
    # The base profiles and old reference remain fixed. Subject to every hard collar, an additional
    # positive, compact post-height may move the upper disk rigidly by at most .02*.42*16/35.
    one=np.ones_like(factors);raw,rawmesh=raw_at(one);base=measure(one,0.,raw,rawmesh,True);cb,fb=peaks(base['contact'])
    emit('verified_base',index=j,maximum_inverse_error=max(roundtrip),short=cb,far=fb.tolist(),**summary(base))
    (out/f'source-group-base-ordered-chords-{j}.json').write_text(json.dumps(base['contact']))
    released=one;chosen=base;release_root=0.
    release_trials=(1.,.75,.5,.33,.2,.1) if max(abs(factors-1),default=0)>=1e-10 else ()
    for alpha in release_trials:
        z=one+alpha*(factors-one)
        raw,rawmesh=raw_at(z);c=solved_root(raw,rawmesh)
        if c is None:continue
        new=measure(z,c,raw,rawmesh,False)
        ok=(new['arc_peak']<base['arc_peak']-1e-5 and
            np.all(new['curvature']<=np.maximum(1/cfg['r'],base['curvature'])+.001) and
            np.all(new['gram']<=base['gram']+.0007) and
            np.max(abs(new['area'][-2:,0]))<=np.max(abs(base['area'][-2:,0]))+.000035 and
            np.max(abs(new['area'][-2:,1]))<=np.max(abs(base['area'][-2:,1]))+.000035 and
            np.max(abs(new['area'][-2:,2]))<=np.max(abs(base['area'][-2:,2]))+.000035)
        emit('true_shape',index=j,scale=alpha,extra_root=c,passes=bool(ok),**summary(new))
        if not ok:continue
        # Full old and new material layouts are retained. The roots may reuse a material index
        # but the short-pair search always uses its new physical positions and source normals.
        checked=promote(new);cc,ff=peaks(checked['contact'])
        ok=(cc<=max(1/cfg['r'],cb)+.00003 and np.all(ff<=np.maximum(0.,fb)+2e-9) and
            np.all(checked['spectrum']<=base['spectrum']+.00015))
        emit('two_orders',index=j,scale=alpha,short=cc,far=ff.tolist(),passes=bool(ok),spectrum=checked['spectrum'].tolist())
        if not ok:continue
        np.savez_compressed(out/f'replaced-inherited-groups-{j}.npz',index=j,time=t,stage_group=locations,scale=z,extra_axial=c)
        np.savez_compressed(out/f'verified-refitted-neighborhood-{j}.npz',coordinate=patchcoord,W=checked['patch'],K=checked['patchK'])
        for k,(d,(w,p),m) in enumerate(zip(D,checked['states'],checked['meshes'])):
            np.savez_compressed(out/f'inherited-group-final-world-{j}-{k}.npz',W=w,x=d['x'],u=d['u'],reference_G=d['reference_G'],
                                **{key:p[0][key] for key in ('K','N','G','II')})
            np.savez_compressed(out/f'inherited-group-final-mesh-{j}-{k}.npz',**m)
        (out/f'inherited-group-final-ordered-chords-{j}.json').write_text(json.dumps(checked['contact']))
        emit('accepted',index=j,scale=alpha,root=c,short=cc,far=ff.tolist(),**summary(checked))
        released,chosen,release_root=z,checked,c;break

    base=chosen;z=released;cb,fb=peaks(base['contact'])
    anchor_cloud=base['hard']
    pw,pn=generate((Wpatch,Npatch),z);pw=axial(pw,release_root)
    _,pn=local.geometry(pw,pn)
    directions,sites,proposal,model=asymmetric.direction([(w,p[0]['N']) for w,p in base['states']],(pw,pn),anchor_cloud,base['contact'],cfg['r'])
    emit('two_width_model',index=j,sites=sites,**model)
    if proposal is None or max(abs(proposal),default=0)<1e-7:return
    oldmesh=[]
    for m,sg in zip(base['meshes'],mesh_sign):
        vm,ns=mesh_half(m);oldmesh.append((vm['W'],vm['N']))
    for alpha in (1.,.6,.34,.16,.068):
        c=alpha*proposal
        bound=sum((abs(Fraction(float(v)))*upper_sqrt(f.bounds()['gradient_squared'])*upper_sqrt(sum(Fraction(float(a))**2 for a in f.e)) for v,f in zip(c,directions)),Fraction(0))
        if bound>=1:continue
        raw=[(local.layer(w,directions,c),p[0]['N']) for w,p in base['states']]
        rawmesh=[(local.layer(w,directions,c),n) for w,n in oldmesh]
        pq=(local.layer(pw,directions,c),pn)
        root=solved_root(raw,rawmesh)
        if root is None:continue
        new=measure(z,root,raw,rawmesh,False,patch_input=pq,cloud_input=anchor_cloud)
        ok=(new['arc_peak']<base['arc_peak']-1e-5 and
            np.all(new['curvature']<=np.maximum(1/cfg['r'],base['curvature'])+.001) and
            np.all(new['gram']<=base['gram']+.0007) and
            np.max(abs(new['area'][-2:,0]))<=np.max(abs(base['area'][-2:,0]))+.000035 and
            np.max(abs(new['area'][-2:,1]))<=np.max(abs(base['area'][-2:,1]))+.000035)
        emit('true_two_width_shape',index=j,scale=alpha,extra_root=root,global_gradient_bound=str(bound),passes=bool(ok),**summary(new))
        if not ok:continue
        checked=promote(new);cc,ff=peaks(checked['contact'])
        ok=(cc<=max(1/cfg['r'],cb)+.00003 and np.all(ff<=np.maximum(0.,fb)+2e-9) and np.all(checked['spectrum']<=base['spectrum']+.00015))
        emit('two_width_ordered',index=j,scale=alpha,short=cc,far=ff.tolist(),passes=bool(ok),spectrum=checked['spectrum'].tolist())
        if not ok:continue
        np.savez_compressed(out/f'accepted-source-directional-strips-{j}.npz',time=t,coeff=c,index=j,
                            center=[f.C for f in directions],direction=[f.e for f in directions],axis=[f.v for f in directions],
                            inner=[f.a for f in directions],outer=[f.b for f in directions],radius=[f.radius for f in directions],
                            core=[getattr(f,'lam',0.) for f in directions],transverse=[getattr(f,'tau',0.) for f in directions],
                            extra_height=root,global_gradient_bound=str(bound))
        for k,(d,(w,p),m) in enumerate(zip(D,checked['states'],checked['meshes'])):
            np.savez_compressed(out/f'directional-strip-final-world-{j}-{k}.npz',W=w,x=d['x'],u=d['u'],reference_G=d['reference_G'],
                                **{key:p[0][key] for key in ('K','N','G','II')})
            np.savez_compressed(out/f'directional-strip-final-mesh-{j}-{k}.npz',**m)
        np.savez_compressed(out/f'actual-strip-neighborhood-{j}.npz',coordinate=patchcoord,W=checked['patch'],K=checked['patchK'])
        (out/f'directional-strip-final-ordered-chords-{j}.json').write_text(json.dumps(checked['contact']))
        emit('accepted_two_width_surface',index=j,scale=alpha,root=root,short=cc,far=ff.tolist(),**summary(checked));break


def main(cfg,src,out):
    start=time.perf_counter();reports=[]
    def emit(tag,**entry):
        row=dict(tag=tag,seconds=time.perf_counter()-start,**entry);reports.append(row)
        (out/'summary.json').write_text(json.dumps(reports,allow_nan=False))
        print('REGISTERED_TRUE_SOURCE_GROUP_CHANGE',json.dumps(row,allow_nan=False),flush=True)
    emit('shape_fixture',exact_transverse_subdivisions=strip.strip.check_transverse_bounds(),
         strip_derivative_checks=strip.strip.check_jet(),exact_two_endpoint_jet_checks=strip.check_core())
    for j in cfg['indices']:run(cfg,src,out,j,emit)

if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
