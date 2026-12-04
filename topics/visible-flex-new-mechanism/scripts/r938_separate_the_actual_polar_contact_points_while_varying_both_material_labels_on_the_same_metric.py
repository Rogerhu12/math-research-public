"""Recover the entire frozen surface, and move its true obstructing positions."""
import hashlib
import json
import sys
import time
from pathlib import Path
import numpy as np

import r938_update_the_full_lowered_polar_world_and_both_material_labels_on_a_frozen_nonconstant_metric_with_local_principal_bends as previous
import r938_move_the_witness_points_and_tilt_the_two_contact_tangent_planes_of_the_frozen_polar_surface as contact

fixed=previous.fixed
restore=previous.restore
forms=previous.forms


def checked(folder,desc):
    p=folder/desc["name"]
    with p.open("rb") as f:
        if p.stat().st_size!=desc["bytes"] or hashlib.file_digest(f,"sha256").hexdigest()!=desc["sha256"]:
            raise ValueError("incorrect input "+desc["name"])
    return p


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());op=cfg['operator']
    src,out=Path(sys.argv[2]),Path(sys.argv[3]);started=time.perf_counter_ns()
    report=dict(steps=[],held=[],source=op['last_surface']['sha256'])
    def emit(key,data):print('POLAR_WITNESS_SPACE',key,json.dumps(data,allow_nan=False),flush=True)
    def save():
        report['inner_ns']=time.perf_counter_ns()-started
        tmp=out/'progress.json';tmp.write_text(json.dumps(report,allow_nan=False)+'\n')
        tmp.replace(out/'summary.json')
    def archive(name,**payload):
        p=out/name;np.savez_compressed(p,**payload)
        with p.open('rb') as f:sha=hashlib.file_digest(f,"sha256").hexdigest()
        return dict(name=name,bytes=p.stat().st_size,sha256=sha)
    w0,_,cloud,collar,prior,left,d,older_error=previous.reconstruct(src,op)
    record=json.loads(checked(src,op['normal_certificate']).read_text())
    if record['input_run']!=47429317943:raise ValueError("different finite position source")
    witness_error=0.
    for group in record['results']:
        t=next(v for v in group['tests'] if v['excluded'] and v['microns']==2000)
        emit('permanent_integer_witness',t)
    with np.load(checked(src,op['last_surface'])) as f:
        if str(f['clock_sha256'])!=op['clock']['sha256']:raise ValueError('metric changed')
        w0.add(f['patches']);y0=f['coefficients'];old_patch=f['patches']
        ids=np.linspace(0,len(f['working_x'])-1,103,dtype=int)
        s,u=f['working_x'][ids],f['working_u'][ids]
        Z,_,q,a=w0.actual_material(s,u,y0)
        recovery=[float(np.max(abs(x-y))) for x,y in (
            (w0.physical(s,u,y0),f['working_six'][:,ids]),(Z,f['material_six'][:,ids]),
            (q,f['material_x_jet'][:,ids]),(a,f['material_u_jet'][:,ids]))]
    for group in record['results']:
        allpts=[z for t in group['tests'] if t['excluded'] and t['microns']==2000
                for z in [t['center'],*t['neighbors']]]
        points=np.asarray([[float.fromhex(a) for a in z['xyz_hex']] for z in allpts])
        s,u=np.asarray([z['working'] for z in allpts]).T
        witness_error=max(witness_error,float(np.max(np.linalg.norm(w0.physical(s,u,y0)[0]-points,axis=1))))
    if max(*recovery,witness_error)>2e-7:raise ValueError(('spatial recovery',recovery,witness_error))
    moves,pairs,description=contact.make_modes(w0,y0,record,op['actual_ordered_pairs'],op['new_widths'])
    w,y=contact.World.extend(w0,y0,moves)
    metric=w.selected;bands=fixed.Bands(metric,op['distance_depth']);forms.sites=restore.joint.hot_sites
    guarder=restore.whole.Chart(w)
    def grid(spec):
        n,m,sh,zoom=spec
        peaks=np.asarray(op['radial_peaks']);ap=np.asarray(op['angular_peaks'])
        old=np.asarray(op['comparison']['saved_positions'])
        # All certificate coordinates have their own direct active rows; avoid a full
        # Cartesian product of those labels when preparing the ordinary spatial grid.
        x=np.unique(np.r_[np.linspace(0,1,n),metric.rk,collar.history[::16],w.knots,prior.left,prior.right,
                          peaks,np.clip(peaks[:,None]+zoom*np.array([-.0034,.0028]),0,1).ravel(),old[:,[0,2]].ravel()])
        up=restore.joint.orbit_angles(np.r_[0,np.pi/2,ap,ap-.0091*zoom,ap+.0085*zoom,old[:,[1,3]].ravel()])
        u=np.unique(np.r_[2*np.pi*(np.arange(m)+sh)/m,up])
        ua=np.unique(np.r_[u,2*np.pi*(np.arange(m)+sh+.139)/m])
        G=fixed.Grid(w,.36,cloud,(x,u),(x,ua),comparison=op['comparison'],gauss_weight=op['gauss_weight'],bands=bands)
        G.depth_scale=op['depth_scale']
        return G
    work,guard=grid(op['work']),grid(op['guard'])
    one,cache=work.read(y);two,_=guard.read(y)
    fields=('gram','curvature','gauss_difference','ordered_balls','max_norm','horizontal','chord_gaps',
            'height_azimuth_determinant','maximal_diagonal_error_floor','polar_wrong_sign')
    def short(z):return {a:z[a] for a in fields}
    report.update(recovery=recovery,previous_recovery=older_error,witness_position_error=witness_error,
                  moves=moves,model_pairs=pairs.tolist(),reasons=description,initial=[short(one),short(two)])
    emit('initial',dict(moves=len(moves),pairs=len(pairs),recovery=recovery,witness_error=witness_error,
                        work=short(one),guard=short(two)));save()
    active,J=contact.witness_rows(w,y,pairs)
    rand=np.random.default_rng(345);delta=np.zeros_like(y);delta[w.before_contacts:w.ns]=rand.normal(size=len(moves))*.04
    eps=1e-6
    diff=(contact.witness_rows(w,y+eps*delta,pairs)[0]-contact.witness_rows(w,y-eps*delta,pairs)[0])/(2*eps)
    fd=float(np.max(abs(diff-J@delta)))
    if fd>1e-5:raise ValueError(('two moving contact derivatives',fd))
    report['contact_derivative_error']=fd
    history=[y.copy()];initial_two=two
    def score(z):
        return (1.0*z['ordered_balls'][0][0]+.55*z['ordered_balls'][1][0]+.016*z['gram']
                +.002*z['curvature']+.06*max(z['chord_gaps']))
    def allow(candidate,previous_state):
        return (candidate['ordered_balls'][0][0]<previous_state['ordered_balls'][0][0]-1e-5 and
                candidate['curvature']<=1.08*initial_two['curvature'] and
                candidate['gram']<=initial_two['gram']+.025 and candidate['max_norm']<=1.8)
    for i,weights in enumerate(op['contact_weights']):
        rows=work.rows(y,cache)
        measured,derivative=contact.witness_rows(w,y,pairs)
        rows.append((measured/op['depth_scale'],derivative/op['depth_scale'],2))
        dx,linear=contact.direction(w,rows,weights,op['new_step'][i],op['label_limits'],op['l1'])
        maxima=np.maximum(*(np.max(np.linalg.norm(w.values(g.s,g.ph,dx),axis=-1),axis=1) for g in [work,guard]))
        trust=np.asarray(op['trust'])*op['moving_trust'][i]
        dx*=min(1.,float(np.min(trust/np.maximum(maxima,1e-13))))
        dx*=min(1.,op['label_step_bound']/max(1e-12,guarder.read(dx)['lipschitz_upper']))
        rec=dict(i=i,origin=hashlib.sha256(y.tobytes()).hexdigest(),direction=hashlib.sha256(dx.tobytes()).hexdigest(),
                 linear=linear,trials=[])
        if any(r['origin']==rec['origin'] and r['direction']==rec['direction'] for r in report['steps']):break
        win=None
        for amplitude in op['amplitudes']:
            p=y+amplitude*dx;chart=guarder.read(p)
            if min(chart['radial_derivative_lower'],chart['angular_derivative_lower'],chart['determinant_lower'])<.30:
                rec['trials'].append(dict(amplitude=amplitude,chart=chart));continue
            tr,_=work.read(p);hd,_=guard.read(p)
            rec['trials'].append(dict(amplitude=amplitude,work=short(tr),guard=short(hd)))
            if not allow(tr,one) or not allow(hd,two) or score(tr)>=score(one) or score(hd)>=score(two):continue
            if win is None or score(hd)<win[0]:win=score(hd),amplitude,p,hd
        if win:
            _,rec['accepted'],y,two=win
            one,cache=work.read(y);history.append(y.copy())
        rec['retained']=short(two);report['steps'].append(rec);emit('step',rec);save()
        if len(report['steps'])>=2 and all('accepted' not in r for r in report['steps'][-2:]):break
    ui,held_left=left;b,qa,h,_,L=d['parameters'][:5]
    scale=np.asarray([1,L,1,L*L,L,1])[:,None,None];io=2*np.pi*(np.arange(401)+.413)/401
    report['hard_two_jets']=[np.linalg.norm(w.actual_material(np.zeros_like(ui),ui,y)[0]-scale*held_left,axis=-1).max(axis=1).tolist(),
        np.linalg.norm(w.actual_material(np.ones_like(io),io,y)[0]-scale*restore.joint.geom.cap_six(b/h,h,op['height'],h*qa,io),axis=-1).max(axis=1).tolist()]
    ys=history[0]
    read_deltas=[]
    for i,spec in enumerate(op['held']):
        g=grid(spec);rep,c=g.read(y);W=c[0];Z,jac,q,a=w.actual_material(g.s,g.ph,y)
        change=w.values(g.s,g.ph,y-ys)
        rep['position_change']=float(np.max(np.linalg.norm(change[0],axis=-1)))
        rep['all_six_changes']=np.max(np.linalg.norm(change,axis=-1),axis=1).tolist()
        rep['actual_contacts']=[v for v,_ in restore.contact.deep_pairs(g,c,1)]
        rep['inverse_two_jet_error']=np.max(abs(forms.pull(Z,q,a)-W),axis=(1,2)).tolist()
        rep['chart']=guarder.read(y)
        rep['object']=archive('complete-contact-corrected-polar-surface-and-both-material-coordinates-'+str(i)+'.npz',
            input_surface_sha256=op['last_surface']['sha256'],clock_sha256=op['clock']['sha256'],
            coefficients=y,history=np.array(history),principal_modes=old_patch,physical_modes_json=json.dumps(moves),
            source_positions=pairs,working_x=g.s,working_u=g.ph,working_six=W,material_x_jet=q,material_u_jet=a,
            material_six=Z,normals=c[1],target_P=metric.fields(q[0])[2],target_lapse=metric.fields(q[0])[3])
        report['held'].append(rep);save();emit('independent',rep)
    report['status']='complete';save();emit('derivatives',dict(contact=fd,hard=report['hard_two_jets']))

if __name__=='__main__':main()
