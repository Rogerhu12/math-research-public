"""Measure complete curvature-controlled meridians, then move five real graphs against one material tensor."""
import json
import sys
import time
from pathlib import Path

import numpy as np
import r939_join_five_moving_polar_rims_by_actual_bounded_planar_turns_at_each_physical_bearing as curve
import r939_resume_the_five_saved_bearing_worlds_and_validate_the_general_metric_direction_on_frozen_and_separated_principal_rays as family

G=family.G
moving=family.moving
parent=family.parent
narrow=family.narrow
PER=family.PER


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());src=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    opt=cfg['operator'];fit=cfg['joint_step'];clock=parent.inlet.Clock(opt)
    b,h0,q,H=opt['cap'];S=b/h0;alpha=h0*q
    paid=json.loads((src/'registered-initial-worlds.json').read_text());L=float(paid['length'])
    base={**opt,'cap':[S*fit['starting_h'],fit['starting_h'],alpha/fit['starting_h'],H],'bridge_length':L}
    ref=narrow.JointClock(clock,base,fit);F=[];C=[];sources=[];clouds=[];start=time.perf_counter_ns()
    book=dict(length=L,trials=[],chosen=[],stages=[],reads=[])
    def emit(label,row):
        print('BOUNDED_TURN_WORLD',label,json.dumps(parent.inlet.plain(row),allow_nan=False),flush=True)
    def save():
        book['inner_ns']=time.perf_counter_ns()-start
        p=out/'summary.tmp';p.write_text(json.dumps(parent.inlet.plain(book),allow_nan=False)+'\n');p.replace(out/'summary.json')
    def file(name,**data):
        p=out/name;np.savez_compressed(p,**data);return parent.inlet.file_info(p)
    def grid(key,index=0):return moving.grid(*fit[key],index,fit['extra_stations'])
    train=grid('work_grid');guard=grid('guard_grid',1);bend=grid('shape_grid',1)
    sample=moving.grid(*fit['turn_choice_grid'],2,fit['held_extra'])
    for i,rec in enumerate(cfg['hard_inputs']):
        with np.load(src/rec['name']) as z:
            beta=float(z['beta']);tau=beta/.33;h=fit['starting_h']+tau*(fit['terminal_h']-fit['starting_h'])
            shoulder=narrow.analytic.Shoulder(z['u'],z['s'],z['source'],z['means'])
            rim=shoulder.traces(opt['end']);cloud=(z['hardX'].copy(),z['hardN'].copy())
        with np.load(src/cfg['turn_parent_controls'][i]['name']) as z:
            old=z['parameters'].copy()
        options={**base,'cap':[S*h,h,alpha/h,H]}
        params={**fit,'physical_lower_distance':paid['phases'][i]['lower_distance']}
        original=family.bearing.RegisteredSections(rim,L,S,h,H,alpha,params)
        best=None;attempts=[];book['trials'].append(attempts)
        for name in fit['turn_methods']:
            settings={**params,'turn_method':name}
            try:
                leg=curve.TurnGraph(original,tau,settings)
                f=family.bearing.LayeredSurface(leg,clock,options,tau,settings);f.ref=ref
                c=np.zeros(f.size);hd=moving.hard_sample(f,cloud,options,PER*np.arange(163)/163,alpha)
                si=np.arange(0,len(hd[0]),max(1,len(hd[0])//fit['work_hard_points']))
                wh=(hd[0][si],hd[1][si])
                for amount in fit['turn_parent_label_fractions']:
                    first=f.sections[2].stop;c[first:]=amount*old[first:]
                    field=family.forms(f,c,*sample,False)
                    geo,_=parent.entire(field['W'],*sample,clock,options,cloud)
                    eig=np.linalg.eigvalsh(field['I'])
                    row=dict(time=tau,method=name,label_fraction=amount,turn=leg.info,
                        k=geo['k'],k_site=geo['curvature_site'],balls=geo['ordered_ball_depth'],
                        D=geo['diameter_on_antipodal_sample'],max_abs_y=geo['max_abs_y'],
                        height_jac=float(field['gj'].min()),material_jac=float(field['J'].min()),
                        minimum_eigen=float(eig.min()),max_log=float(abs(np.log(eig)).max()))
                    score=.28*row['k']+3*max(row['balls'])+.33*row['max_log']
                    if row['height_jac']<=.006 or row['material_jac']<=.02:score+=1000
                    row['score']=float(score);attempts.append(row);emit('candidate',row);save()
                    if best is None or score<best[0]:best=(score,f,c.copy(),row,wh)
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as error:
                row=dict(time=tau,method=name,error=str(error))
                attempts.append(row);emit('candidate',row);save()
        if best is None:raise ArithmeticError('Neither geometric section constructor produced a field at time '+str(tau))
        _,f,c,row,wh=best
        if row['height_jac']<=0:raise ArithmeticError('Every new candidate reverses the registered spatial chart at '+str(tau))
        F.append(f);C.append(c);clouds.append(cloud);sources.append(wh)
        native=PER*(np.arange(427)+.48)/427
        ends=[]
        for side in (0,1):
            xu=np.full_like(native,float(side));W,_=f.leg.field(xu,native)
            ds=G.Jet(np.zeros_like(native),L if side==0 else -L,0.);U=G.Jet(native,0.,1.)
            exact=original.local(side,ds,native)
            ends.append(np.max(abs(W-exact),axis=(1,2)).tolist())
        row['hard_six_error']=ends
        row['physical_meridian']=file('closed-physical-turn-controls-'+str(i)+'.npz',
            controls=f.leg.controls,radial_knots=f.leg.surface.t[0],angular_knots=f.leg.surface.t[1],
            radial_spline=f.leg.surface.c,phase=tau,material_seed=c)
        book['chosen'].append(row);emit('selected',row);save()
    def read(label,grids):
        for j,gr in enumerate(grids):
            x,u=moving.grid(*gr,j,fit['held_extra'])
            fs=[family.forms(f,c,x,u,False) for f,c in zip(F,C)]
            M,gate=family.shared(fs,x,fit);li=np.linalg.inv(np.linalg.cholesky(M));sc=ref.scale(x)
            ref_file=file('coupled-turn-metric-'+label+'-'+str(j)+'.npz',x=x,u=u,
                reference=sc[:,:,None]*M*sc[:,None,:],hard_weight=1.-gate)
            for i,(f,field) in enumerate(zip(F,fs)):
                mu=np.linalg.eigvalsh(li@field['I']@li.transpose(0,2,1));geo,(raw,k,n)=parent.entire(field['W'],x,u,clock,f.options,clouds[i])
                row=dict(stage=label,layout=j,time=f.tau,eigen=[float(mu.min()),float(mu.max())],gram=float(abs(mu-1).max()),
                  k=geo['k'],curvature_site=geo['curvature_site'],balls=geo['ordered_ball_depth'],D=geo['diameter_on_antipodal_sample'],
                  height_jac=float(field['gj'].min()),material_jac=float(field['J'].min()),max_abs_y=geo['max_abs_y'],reference=ref_file)
                if label=='frozen':
                    row['field']=file(f'bounded-turn-held-{i}-{j}.npz',x=x,u=u,six=field['W'],N=n,curvature=k,
                        joint_eigen=mu,height_jac=field['gj'],label_jac=field['J'])
                book['reads'].append(row);emit('held',row);save()
    read('new_geometry',[fit['turn_choice_grid']])
    for stage in range(fit['rebase_rounds']):
        blocks=[];book['stages'].append(blocks)
        for i in fit['update_order']:
            row=dict(time=F[i].tau,history=[]);blocks.append(row)
            def checkpoint(hist,c,fd):
                row['history']=hist;row['fd']=fd
                layers=np.asarray(F[i].layers)
                file('current-bounded-turn-'+str(i)+'.npz',controls=c,layers=layers);save()
            c,history,fd=family.block(F,C,sources,i,train,guard,bend,checkpoint,stage);C[i]=c
            emit('update',dict(stage=stage,time=F[i].tau,tried=len(history),taken=sum(h['accepted'] for h in history),fd=fd))
        for i,f in enumerate(F):C[i]=f.freeze_shape_layer(C[i])
    for i,(f,c) in enumerate(zip(F,C)):
        book['chosen'][i]['definition']=file(f'complete-bounded-turn-polar-world-{i}.npz',
            controls=c,layers=np.stack(f.layers),time=f.tau,cap=f.options['cap'],source=cfg['hard_inputs'][i]['sha256'],
            n=f.leg.controls.shape,reference_weights=fit['tensor_weights'],length=L,
            exact_collar=fit['turn_exact_collar'],phase_widths=fit['turn_phase_widths'],density_widths=fit['turn_density_widths'])
    read('frozen',fit['held_layouts']);save();emit('complete',dict(inner_ns=book['inner_ns'],definitions=[v['definition'] for v in book['chosen']]))


if __name__=='__main__':main()
