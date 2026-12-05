"""Archive a repaired donor transition, the angularly resolved turn envelopes, and a true cross-time length fit."""
import argparse
import hashlib
import json
import time
from pathlib import Path
import numpy as np
from flint import ctx
import r939_measure_and_change_five_complete_quarter_shifted_waists_and_counterrotated_ruled_caps_in_one_material_tensor as earlier
import r939_carry_both_true_rim_defects_to_a_wider_collar_and_close_each_planar_normal_velocity_on_the_new_five_phase_polar_family as turns
import r939_match_the_weighted_meridian_lengths_of_five_physical_frames_and_preserve_the_two_hard_collars_by_positive_material_clocks as reg
prev=earlier.prev


def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());o=cfg['velocity_motion'];ctx.prec=128
    L=o['length'];times=o['times'];r=.2997;args.out.mkdir(exist_ok=True);start=time.perf_counter_ns()
    doc=dict(status='restoring five previously saved true polar frames',families=[],source_run=cfg['quarter_return']['run'])
    def write():
        doc['elapsed_ns']=time.perf_counter_ns()-start
        (args.out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    def read(slot,k):
        p=cfg[slot][k];z=args.input/slot/p['name'];d=z.read_bytes()
        if len(d)!=p['bytes'] or hashlib.sha256(d).hexdigest()!=p['sha256']:raise ValueError('Changed physical input')
        with np.load(z,allow_pickle=False) as f:return dict(f)
    def save(name,**arrays):
        z=args.out/name;np.savez_compressed(z,**arrays);raw=z.read_bytes()
        return dict(name=name,bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())
    write()
    try:
        n=read('native','samples');ring=cfg['shifted']['ring'];table,_=prev.S.donor.ends.gate.base.build.trace_table(n,1.,ring,1/512)
        ends=[];hard=[];original=[];grids=earlier.layouts(L,o)
        if o['lock']+o['retraction_span']/2>=float(n['t'][ring+1]-n['t'][ring]):raise ValueError('Retracted lower query leaves its original physical interval')
        for j,t in enumerate(times):
            b=t*np.pi/2;h=read('quarter_return','terminal'+str(j));z=read('quarter_return','marked'+str(j));hard.append((z['X'],z['N']))
            top=earlier.fields.RuledEnd(t,h,2.);original.append(read('quarter_return','coef'+str(j)))
            def lower(s,u,beta=b):
                a=s.ravel();v=(u.ravel()+beta)%(2*np.pi)
                return np.concatenate([table(1/512+a[i:i+64],v[i:i+64]) for i in range(0,len(a),64)],axis=1).reshape((6,)+s.shape+(3,))
            ends.append((lower,top.upper))
        def measured(bank,tag,rec,save_fields):
            for level,(s,u) in enumerate(grids):
                Y=[];p=[]
                for j,reader in enumerate(bank):
                    W=reader(s.ravel(),u.ravel()).reshape((6,)+s.shape+(3,));Y.append(W)
                    q=earlier.energy.metrics(W,hard[j],r);q['peak_parameter']=[float(y.ravel()[q['peak_site']]) for y in (s,u)]
                    q['hard_jet_errors']=[float(np.max(abs(W[:,0]-ends[j][0](s[0],u[0])))),
                        float(np.max(abs(W[:,-1]-ends[j][1](s[-1],u[-1],L))))]
                    if save_fields:q['field']=save(f'{tag}-complete-{j}-{level}.npz',s=s,u=u,W=W)
                    p.append(q)
                G,E=earlier.reference(Y);forms=np.stack([prev.metric(v) for v in Y])
                core=(s>.12*L)&(s<.88*L)
                ratio=forms[...,0,0].max(axis=0)/forms[...,0,0].min(axis=0)
                vals=abs(E-1);idx=np.unravel_index(np.argmax(vals),E.shape)
                row=dict(peak=float(vals.max()),peak_material=[int(idx[0]),float(s[idx[1],idx[2]]),float(u[idx[1],idx[2]])],
                    extrema=[[float(v.min()),float(v.max())] for v in E],world=p,
                    meridian_squared_speed_ratio=float(ratio.max()),core_squared_speed_ratio=float(ratio[core].max()),
                    core_log_meridian_rms=float(np.sqrt(np.mean(np.log(ratio[core])**2))),
                    cross_time_deficit=float(prev.material_chord_gaps(Y,hard,r).max()))
                if save_fields:row['common']=save(f'{tag}-shared-two-coordinate-tensor-{level}.npz',G=G,s=s,u=u)
                rec.append(row);write()
        bank=[]
        for variant in ('archived_turns_with_transported_collar','bounded_planar_normal_velocity'):
            item=dict(name=variant,layout=[],controls=[]);doc['families'].append(item);bank=[]
            for j,(lo,hi) in enumerate(ends):
                options=dict(o)
                if variant.startswith('archived'):options['hard_angles']=cfg['quarter_motion']['input_angles']
                b=turns.Whole(lo,hi,L,options,original[j] if variant.startswith('archived') else None)
                item['controls'].append(dict(t=times[j],**b.info))
                if not variant.startswith('archived'):
                    item['controls'][-1]['graph']=save(f'bounded-turn-normal-velocity-position-{j}.npz',z_knots=b.coefficients[0],
                                                        angle_knots=b.coefficients[1],C=b.coefficients[2])
                def reader(s,u,t=times[j],world=b):
                    W=earlier.finite_field(world,s,u)
                    return prev.join.radial_image(W,np.zeros(3),1.488+.57*earlier.fields.smooth(t),.0105)[0]
                bank.append(reader);write()
            measured(bank,variant,item['layout'],not variant.startswith('archived'))
        B=reg.PositiveBasis(L,o['clock_panels'],o['clock_lock'])
        phi=2*np.pi*np.arange(o['clock_angles'])/o['clock_angles']
        clocks,target,reports,info=reg.fit(bank,B,phi,o['swirls'],o['length_slack'])
        doc['length_fit']=dict(styles=reports,meridians=info,target_range=[float(target.min()),float(target.max())],layouts=[])
        write()
        if clocks is not None:
            final=[];probe=[]
            for j,(base,cl) in enumerate(zip(bank,clocks)):
                def after(s,u,b=base,c=cl):return c.material(b,s,u)
                final.append(after)
                doc['length_fit']['meridians'][j]['clock']=save(f'solved-positive-clock-and-spatial-amplitude-{j}.npz',
                      s_knots=B.knots,phi=phi,angular_spline_knots=cl.a.t,amplitude_controls=cl.a.c,
                      speed=cl.speed,initial_trim=cl.trim,t=times[j],style=np.asarray(cl.style))
            measured(final,'positive-clock-and-physical-length',doc['length_fit']['layouts'],True)
        doc['status']='complete';write()
    except BaseException as e:
        doc.update(status='partial',issue=repr(e));write();raise

if __name__=='__main__':main()
