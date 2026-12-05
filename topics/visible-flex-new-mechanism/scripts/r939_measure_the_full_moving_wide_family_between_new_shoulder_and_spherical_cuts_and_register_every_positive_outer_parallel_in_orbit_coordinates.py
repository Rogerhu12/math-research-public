"""Measure newly cut spatial donors throughout the motion and save actual outer surfaces."""
import argparse
import hashlib
import json
import time
from pathlib import Path
import numpy as np
import r939_attach_a_shorter_true_spherical_disk_to_a_longer_native_rolling_shoulder_by_integrating_each_bounded_mirror_slope_before_forming_positive_complete_sections as recut
import r939_recover_the_three_saved_physical_center_fits_and_exchange_their_actual_off_grid_focal_witnesses_for_a_positive_world_height_clock as trace
import r939_change_both_true_metric_columns_and_real_rolling_spheres_on_three_previously_height_folded_material_frames_with_independent_validation as joint
import r939_recover_the_stored_moving_center_surfaces_change_their_noncollinear_cross_sections_and_register_every_positive_outer_orbit_without_a_height_order_assumption as before
op=recut.op;old=recut.old;PER=2*np.pi

def material(S,wide,layout):
    left,right,lo,hi=joint.model.donors(S,wide)
    M=joint.model.mat.Material(left,right,.18,lock=.001,stop=.0017,ramp=.0017)
    xx,uu=joint.layout(*layout);x=xx.ravel();u=uu.ravel()
    w,b,info=M.labels(x,u)
    orbit=joint.model.ray.Orbit(S.center,S.r,.18,lo,hi,36,63)
    src,inv,Z,phi=orbit.evaluate(w[0],b[0],return_nodes=True)
    W=joint.model.ray.compose(src,w,b).reshape((6,)+xx.shape+(3,))
    G=op.prior.base.earlier.gram(W)
    hard=[np.max(abs(W[:,i]-f(xx[i],uu[i])),axis=(1,2)).tolist() for i,f in ((0,left),(-1,right))]
    return W,G,xx,uu,dict(chart=dict(info,**{k:v for k,v in inv.items() if k not in info}),hard=hard,
                           area=float(op.prior.area(W,xx)))

def main():
    cli=argparse.ArgumentParser()
    for name in ('config','input','out'):cli.add_argument('--'+name,type=Path,required=True)
    args=cli.parse_args();cfg=json.loads(args.config.read_bytes());spec=cfg['recut_disks'];out=args.out;out.mkdir(exist_ok=True)
    doc=dict(status='begin',families=[]);start=time.perf_counter_ns()
    def write():
        doc['elapsed_ns']=time.perf_counter_ns()-start;(out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    def save(name,**data):
        p=out/name;np.savez_compressed(p,**data);raw=p.read_bytes()
        return dict(name=name,bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())
    def read(k,p):return op.prior.before.read(args.input/k,cfg[k][p])
    try:
        n=read('native','samples');nets=[read('joint_return','net'+str(i)) for i in range(5)]
        amp=[read('moment_return','amp'+str(i))['amp'] for i in range(5)]
        F=op.physical.transport.Family(n,cfg['shifted']['ring'],nets,amp,cfg['moving_center_spectra'],.48,cfg['outer_transport'])
        wide=F.wide
        for k,s in enumerate(spec['variants']):
            r=s['r'];T=dict(settings=s,frames=[]);doc['families'].append(T);write()
            left=old.ports.Donor(wide,False,r);reference={}
            F.schedule=dict(cfg['outer_transport'],initial_H=s['H0'],terminal_H=s['H1'])
            for j,t in enumerate(spec['times']):
                v=dict(t=t);T['frames'].append(v);write()
                try:
                    raw,_,_=F.field(t);real=recut.actual_disk(raw.body,s['q'])
                    S=recut.Body(real,cfg['round_centers'],t,s,left);m=S.axes_curve
                    v.update(cuts=[S.zl,S.zr],mirror_room=m.room.tolist(),root=m.theta.tolist(),
                        closure_correction=m.closure.tolist(),peak_native_q_rate=float(np.max(s['degree']*np.diff(m.co,axis=0)/m.length)),
                        mirror=save(f'recut-mirrors-{k}-{j}.npz',q=m.co,t=m.theta,moment=m.prefix,correction=m.closure,z=np.array([S.zl,S.zr])))
                    geom,data=before.paid.measures(S,n,wide,t,r,39,61,.273)
                    v['world']=geom;v['field']=save(f'recut-outer-{k}-{j}.npz',**data);write()
                    law=trace.physical.Height(S,r)
                    x=np.r_[[0.,.00003,.00015,.0004,.0007,.0013,.002,.003,.005,.008,.014,.023,.04,
                              .95,.97,.984,.992,.997,.9986,.9995,.9999,1.],(np.arange(51)+.539)/51]
                    ang=np.mod(np.r_[PER*(np.arange(73)+.367)/73,(np.arange(4)[:,None]*np.pi/2+np.array([-.024,-.004,0.,.004,.024])).ravel()],PER)
                    work=trace.mesh(law,x,ang);loc=trace.local_search(law,work,17,5)
                    v['fine']=law.report(work,law.c);v['extrema']=law.report(loc,law.c)
                    v['extreme_sites']=save(f'recut-extrema-{k}-{j}.npz',z=loc[0],u=loc[1],h=loc[2],curvature=law.evaluate(loc)[2]);write()
                    if t in (0.,.5,1.):
                        g,held=before.paid.measures(S,n,wide,t,r,56,83,.641)
                        v['held']=g;v['held_world']=save(f'recut-held-{k}-{j}.npz',**held);write()
                    if min(geom['smallest_offset_factor'],v['extrema']['factor'],v['fine']['factor'])<=.015:continue
                    v['material']=[]
                    for g,layout in enumerate(spec['layouts']):
                        try:
                            W,G,xx,uu,result=material(S,wide,layout)
                            result['file']=save(f'recut-registered-{k}-{j}-{g}.npz',W=W,G=G,x=xx,u=uu)
                            if t==0.:reference[g]=G,result['area']
                            if g in reference:result.update(relative=op.prior.base.earlier.relative(reference[g][0],W),area_ratio=result['area']/reference[g][1])
                            v['material'].append(result)
                        except (ArithmeticError,ValueError,np.linalg.LinAlgError) as ex:v['material'].append(dict(issue=repr(ex)))
                        write()
                except (ArithmeticError,ValueError,np.linalg.LinAlgError) as ex:v['issue']=repr(ex);write()
            T['status']='complete';write()
        doc['status']='complete';write()
    except BaseException as e:doc.update(status='partial',issue=repr(e));write();raise

if __name__=='__main__':main()
