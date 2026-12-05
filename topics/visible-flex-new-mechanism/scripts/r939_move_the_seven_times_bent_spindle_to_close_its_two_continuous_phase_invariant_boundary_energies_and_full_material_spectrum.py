"""Move the real spatial spindle to reduce the surviving first-harmonic and constant-trace discrepancies."""
import copy,hashlib,json,sys,time
from pathlib import Path
import numpy as np
import r939_lower_the_actual_curvature_peaks_of_eight_spindle_layouts_with_compact_normal_quadratics_and_two_global_upper_annulus_fields as base
import r939_evaluate_the_full_spindle_family_with_all_saved_cap_height_bends_and_an_independent_nine_time_material_registration as movie
from r939_differentiate_the_phase_independent_ordered_energies_of_two_true_rims_and_choose_spatial_strain_fields_from_their_physical_stress import Ordered

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());folder,out=map(Path,sys.argv[2:4]);op=cfg['ordered_spatial'];start=time.perf_counter();rows=[]
    def emit(kind,**kw):
        row=dict(kind=kind,seconds=time.perf_counter()-start,**kw);rows.append(row);(out/'summary.json').write_text(json.dumps(rows,default=base.prev.base.mat.scalar,allow_nan=False))
        print('REGISTERED_ORDERED_SPATIAL',kind,json.dumps(row,default=base.prev.base.mat.scalar)[:4800],flush=True)
    read=lambda p:base.prev.base.base.read(folder/p)
    prev_from_w=base.prev.base.base.from_w
    M=movie.Movie(cfg,folder);cap=M.cap(1.);H=base.prev.base.hard_frame(*M.hard(1.));cal=[base.area.Axis(i,cap,op) for i in (0,1)]
    effects=lambda a:[(s,np.array([a])) for s in cal]
    prev=base.prev;frames=[];archives=[]
    counts={k:0 for k in ['reduced_conic_matrices_formed','new_reduced_conic_solves','full_original_kkt_checks','new_cuts_added']}
    for k in range(4):
        if cfg.get('retained_ordered_model'):
            for i in (2*k,2*k+1):
                d=read(f'ordered-spindle-material-{i}.npz');archives.append(d);frames.append(prev_from_w(d['W']))
            continue
        for raw,actions in [(f'selected-8-{k}.npz',M.after_joint(1.)),(f'eight-atlas-bent-original-material-{k}.npz',[])]:
            d=read(raw);F=base.compose(prev.base.base.from_w(d['W']),actions);archives.append(d);frames.append(F)
    ix=np.linspace(0,len(archives[0]['x'])-1,25,dtype=int);direct=M.eval(1.,archives[0]['x'][ix],archives[0]['u'][ix],True)
    delta=float(abs(prev.base.base.jets(direct)-prev.base.base.jets(frames[0])[:,ix]).max())
    if delta>3e-7:raise ArithmeticError(('The physical and material reconstruction does not recover the retained outer atlas',delta))
    E=Ordered(folder,'coarse',op);S=E.F;R=E.measure(S,prior=S)
    fine=Ordered(folder,'fine',op);T=fine.F;U=fine.measure(T,prior=T)
    metric=lambda:[prev.base.metrics(d,f)['gram'] for d,f in zip(archives,frames)]
    emit('start',same_point_error=delta,coarse=R[0],fine=U[0],material=metric(),curvature=[abs(f['K']).max() for f in frames])
    accepted=[]
    for step in range(op['steps']):
        geom,F,G0=base.choose(frames,archives,op);theta=op['angle']+step*op['turn']
        broad=base.make(op,cap,theta,step);bf,origin=base.local.select(frames,cap,op);sf=E.fields(S,R,cap,op);fields=broad+bf+sf
        if cfg.get('retained_ordered_model'):
            from r939_recover_the_full_phase_independent_spindle_shape_model_and_exchange_active_lorentz_cones_under_the_actual_area_constraint import solve
            sol,report,pred,area_col=solve(F,G0,H,E,S,R,fields,cal,op,1.,step,out,geom,cfg,folder,counts)
        else:
            sol,report,pred,area_col=base.fit(F,G0,H,E,S,R,fields,cal,op,1.,step,out,geom)
        split=np.split(sol,np.cumsum([f.size for f in fields])[:-1])
        def scaled(a):
            act=list(zip(fields,[a*d for d in split]))
            for i,(f,c) in enumerate(act):
                if i<2:f.steps=max(1,int(np.floor(f.bound(c)[1]/(2*op['midpoint_margin'])))+1)
                if i>=2+len(bf):f.steps=max(1,int(np.floor(f.bound(c)[1]/.80))+1)
            return act
        oldk=np.array([abs(f['K']).max() for f in frames]);oldg=np.asarray(metric());bk=oldk.max();br=base.compact_contacts(geom,H,op,op['ball_work'])
        emit('model',iteration=step,cone=report,new_stretch_fields=len(sf),bend_fields=len(bf),ordered_before=R[0]['all_phase'])
        if report['gate']>2e-8 or report['status']!='Solved':break
        if step==0:
            v=np.r_[sol,area_col,area_col];der=[float(row[-1]@v) for row in E.rows(S,R[1],R[2],fields+cal)[0][-len(E.tests):]]
            obs=[];g0=R[1]['primal'];grad=np.einsum('nki,nkj->nij',E.m.grad,g0[E.m.tri]);grad=np.repeat(grad,E.nq,axis=0)
            for amp in (-1e-5,1e-5):
                Y=base.compose(S,scaled(amp)+effects(amp*area_col));g=Y['G'];A=np.linalg.inv(g)*np.sqrt(np.linalg.det(g))[:,None,None]
                form=np.einsum('n,nim,nij,njk->mk',E.raw['weights'],grad,A,grad,optimize=True)
                obs.append([x[1] for x in E.ordered(form)])
            fd=(np.asarray(obs[1])-obs[0])/2.e-5;err=float(abs(fd-der).max());emit('derivative',predicted=der,observed=fd,error=err)
            if err>4e-5:raise ArithmeticError('The physical first-harmonic and capacity derivatives did not transfer')
        kept=False
        for a in op['amplitudes']:
            act=scaled(a);Y=base.compose(S,act);z,_=base.area.correct(Y,cap,op,E.raw);actions=act+effects(z)
            geo=base.compose(geom,actions);hard=base.compose(H,actions);balls=base.compact_contacts(geo,hard,op,op['ball_work'])
            mark=dict(iteration=step,amplitude=a,max_work_curvature=float(abs(geo['K']).max()),area_scalar=z,balls=balls)
            if mark['max_work_curvature']>bk+op['k_room'] or np.any(balls>np.maximum(br,0)+op['ball_room']):emit('working_geometry',**mark);continue
            ys=[base.compose(f,actions) for f in frames];kk=np.array([abs(f['K']).max() for f in ys]);gs=np.array([prev.base.metrics(d,f)['gram'] for d,f in zip(archives,ys)])
            if kk.max()>bk+op['k_room'] or np.any(kk>oldk+op['individual_k_room']) or np.max(gs[::2]-oldg[::2])>op['strain_room']:
                emit('eight_geometry',curvature=kk,metric=gs,**mark);continue
            y=base.compose(Y,effects(z));r=E.measure(y);rn=np.asarray(r[0]['all_phase']);ro=np.asarray(R[0]['all_phase'])
            if np.any(rn>ro-1e-8) or max(r[0]['ratios'])>max(R[0]['ratios'])+op['ordinary_energy_room']:
                emit('coarse_phase',measures=r[0],**mark);continue
            tf=base.compose(T,actions);u=fine.measure(tf);fn=np.asarray(u[0]['all_phase']);fo=np.asarray(U[0]['all_phase'])
            good=bool(np.all(fn<fo-1e-8) and max(u[0]['ratios'])<=max(U[0]['ratios'])+op['ordinary_energy_room'])
            emit('trial',accepted=good,coarse=r[0],fine=u[0],curvature=kk,metric=gs,displacement=max(np.linalg.norm(ys[i]['X']-frames[i]['X'],axis=1).max() for i in range(8)),**mark)
            if not good:continue
            np.savez_compressed(out/f'accepted-phase-energy-patch-{step}.npz',coeff=a*sol,theta=theta,iteration=step,steps=[f.steps for f in broad],strain_steps=[f.steps for f in sf],area_correction=z,op_json=json.dumps(op),centers=[p.center for p in bf],normals=[p.e for p in bf],tangents=[p.v for p in bf],radii=[p.rad for p in bf],strain_center=[p.center for p in sf],strain_axis=[p.e for p in sf],strain_radius=[p.rad for p in sf])
            accepted.append(a);S,R,T,U,H,frames=y,r,tf,u,hard,ys;kept=True;break
        if not kept:break
    for i,(d,f) in enumerate(zip(archives,frames)):
        np.savez_compressed(out/f'ordered-spindle-material-{i}.npz',x=d['x'],u=d['u'],W=prev.base.base.jets(f),reference_G=d['reference_G'])
        emit('layout',index=i,metric=prev.base.metrics(d,f),ordered=base.compact_contacts(f,H,op,4700,7080+i//2))
    for lvl,f,r in [('coarse',S,R),('fine',T,U)]:
        np.savez_compressed(out/f'ordered-spindle-energy-{lvl}.npz',**r[1],**{key:f[key] for key in ('X','T','N','II','G')});emit('energy',level=lvl,**r[0])
    files=[]
    for path in sorted(out.glob('*.npz')):
        with path.open('rb') as fh:files.append(dict(name=path.name,bytes=path.stat().st_size,sha256=hashlib.file_digest(fh,'sha256').hexdigest()))
    (out/'retained-files.json').write_text(json.dumps(files));emit('complete',positive_steps=accepted,conic_work=counts,definitions=[v for v in files if v['name'].startswith('accepted-')])
if __name__=='__main__':main()
