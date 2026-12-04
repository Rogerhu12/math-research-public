"""Change one complete saved spatial annulus and its two material functions on a single frozen rotational metric."""
import hashlib
import json
import sys
import time
from pathlib import Path
import numpy as np
from flint import ctx
import r938_correct_the_actual_principal_normal_curvatures_on_the_new_polar_metric_at_selected_free_material_stations as normal
import r938_rebuild_the_full_registered_shoulder_annulus_at_a_lower_true_cap_and_reduce_its_actual_gauss_and_metric_errors as restore

fixed=normal.fixed
forms=fixed.direct.forms


def reconstruct(src,op):
    def file(key):
        rec=op[key];p=src/rec['name']
        if p.stat().st_size!=rec['bytes'] or hashlib.sha256(p.read_bytes()).hexdigest()!=rec['sha256']:
            raise ValueError(key+' incomplete or stale')
        return np.load(p)
    with file('parent_world') as z:
        d={k:z[k] for k in ('parameters','hard_left','hard_right','heading_knots','heading_controls','radius_knots','weights')}
        modes={k:z[k].tolist() for k in ('shape_knots','label_knots','angle_widths','modes')}
        widths,aw,scale,count=z['widths'],float(z['axis_width']),float(z['scale']),int(z['axis_samples'])
        co=z['parent_control'];extension=float(z['extension']);hyp=float(z['hyperbolic_q']);ret=float(z['return_at'])
        join=z['join'];gamma=float(z['gamma']);spectrum=int(z['spectrum'])
        if str(z['collar_sha256'])!=op['collar']['sha256']:raise ValueError('The saved left physical donor changed')
    c=restore.diagonal.Collar.__new__(restore.diagonal.Collar)
    with file('collar') as z:
        c.history=z['x'];c.u=z['u'];c.rho=z['rho'];c.rhot=z['rhot'];c.source=z['initial_six'];c.raw=z['radial_position_velocity_acceleration']
        c.L=float(z['L']);c.n=len(c.u);c.prepare()
    with np.load(src/op['restart']) as z:
        uu=z['u'];A=z['native_six_physical_jets'];ui=z['registered_u'];held_left=z['registered_six_physical_jets']
    b,q,h,H,L=d['parameters'][:5];j=restore.joint
    uc=np.linspace(0,2*np.pi,op['cap_angles'],endpoint=False);hardcap=j.geom.cap_six(b/h,h,H,h*q,uc)
    old=j.shell.Model(d);base_model=restore.enlarged.Radius(old,extension,hyp,ret)
    lower_world=j.FixedWorld(old,j.geom.Edge(uu,A),j.geom.Edge(uc,hardcap),widths,aw,scale,count)
    prior=restore.enlarged.Whole(c,base_model,j.JointWorld(lower_world,old,modes),co,join[1],gamma,spectrum)
    class Carry:
        def __init__(self,parent,coeff):
            self.parent=parent;self.coeff=coeff
        def evaluate(self,x,u):return self.parent.physical(x,u,self.coeff)
    def recover_affine(key,base):
        with file(key) as f:
            w=restore.vary.Field(base,base_model,f['knots'],[f['frequencies_'+s] for s in ('x','y','z')])
            return Carry(w,f['coefficients'])
    affine=recover_affine('affine_parent',prior)
    with file('circumference_parent') as f:
        window=f['correction_window'];amp=float(f['active_amplitude']);partition=int(f['chord_partition'])
    previous=recover_affine('circumference_parent',restore.arcs.Registered(affine,base_model,window,partition,amp))
    with file('clock') as f:
        if str(f['parent_radius_sha256'])!=op['parent_world']['sha256'] or op['spatial_label_parent']['sha256'] not in f['physical_sources']:
            raise ValueError('The frozen reference belongs to another registered surface')
        metric=fixed.Clock(base_model,f)
        if np.max(abs(metric.fields(f['x'])[5]-f['gauss_curvature']))>5e-10:raise ValueError('Reference did not reproduce')
    with file('spatial_label_parent') as f:
        hn=float(f['pole_height']);edge=f['translation_window'];y=f['coefficients']
        if hn!=op['height'] or float(f['source_height'])!=H:raise ValueError('Polar donor height mismatch')
        body=normal.World(restore.lower.Lowered(previous,hn-H,edge),base_model,f['shape_knots'],f['shape_centers'],
            float(f['shape_width']),f['label_knots'],f['label_modes'],clock=metric)
        ids=np.linspace(0,len(f['working_x'])-1,143,dtype=int)
        x,u=f['working_x'][ids],f['working_u'][ids]
        W,_,q0,a0=body.actual_material(x,u,y)
        error=[float(np.max(abs(v-k))) for v,k in ((W,f['material_six'][:,ids]),(body.physical(x,u,y),f['working_six'][:,ids]),
                                       (q0,f['material_x_jet'][:,ids]),(a0,f['material_u_jet'][:,ids]))]
    if max(error)>2e-7:raise ValueError(('Incomplete physical recovery',error))
    dn=dict(d);dn['parameters']=d['parameters'].copy();dn['parameters'][3]=hn
    hw=j.assemble_cloud(src,op,dn)
    xr,ur=np.meshgrid(np.linspace(0,body.xh,19),2*np.pi*(np.arange(191)+.373)/191,indexing='ij')
    Z=c.evaluate(xr.ravel(),ur.ravel());Nr=np.cross(Z[2],Z[1]);Nr/=np.linalg.norm(Nr,axis=1)[:,None]
    cloud=(np.vstack((hw[0],Z[0])),np.vstack((hw[1],Nr)))
    return body,y,cloud,c,prior,(ui,held_left),d,error


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());op=cfg['operator'];src=Path(sys.argv[2]);out=Path(sys.argv[3])
    ctx.prec=128;t0=time.perf_counter_ns();doc=dict(steps=[],held=[])
    def emit(k,x):print('FROZEN_CLOCK_AND_PHYSICAL_BENDS',k,json.dumps(x,allow_nan=False),flush=True)
    def save():
        doc['inner_ns']=time.perf_counter_ns()-t0
        f=out/'pending.json';f.write_text(json.dumps(doc,allow_nan=False)+'\n');f.replace(out/'summary.json')
    def archive(name,**payload):
        p=out/name;np.savez_compressed(p,**payload)
        return dict(name=name,bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest())
    w,y,cloud,c,parent,left,d,recovery=reconstruct(src,op)
    b,q,h,H,L=d['parameters'][:5];r=.36;metric=w.selected
    bands=fixed.Bands(metric,op['distance_depth']);forms.sites=restore.joint.hot_sites
    def grid(spec):
        n,m,sh,zoom=spec
        peaks=np.array(op['radial_peaks']);ap=np.array(op['angular_peaks'])
        saved=np.asarray(op['comparison']['saved_positions'])
        axis=np.unique(np.r_[np.linspace(0,1,n),metric.rk,c.history[::16],w.knots,parent.left,parent.right,
            peaks,np.clip(peaks[:,None]+zoom*np.array([-.0034,.0028]),0,1).ravel(),saved[:,[0,2]].ravel()])
        up=restore.joint.orbit_angles(np.r_[0,np.pi/2,ap,ap-.0091*zoom,ap+.0085*zoom,saved[:,[1,3]].ravel()])
        ang=np.unique(np.r_[2*np.pi*(np.arange(m)+sh)/m,up])
        ad=np.unique(np.r_[ang,2*np.pi*(np.arange(m)+sh+.139)/m])
        g=fixed.Grid(w,r,cloud,(axis,ang),(axis,ad),comparison=op['comparison'],gauss_weight=op['gauss_weight'],bands=bands)
        g.depth_scale=op['depth_scale'];return g
    def merit(rep,weight):
        return restore.lower.score(rep,np.asarray(weight),r,op['depth_scale'],op['comparison']['unit'],op['gauss_weight'])
    def short(rep):
        return {k:rep[k] for k in ('gram','gram_rms','min_eigen','max_eigen','curvature','ordered_balls','horizontal',
             'height_azimuth_determinant','max_norm','gauss_difference','gauss_site','polar_wrong_sign','chord_gaps',
             'maximal_diagonal_error_floor','gram_site','shape_site')}
    work=grid(op['work'])
    if 'direction_seed' in op:
        pin=op['direction_seed'];data=(src/pin['name']).read_bytes()
        if len(data)!=pin['bytes'] or hashlib.sha256(data).hexdigest()!=pin['sha256']:raise ValueError('The selected principal directions changed')
        before=json.loads(data)
        if before.get('steps') or len(before['patches'])!=2*op['patch_sites']:raise ValueError('Unrecognized pre-update state')
        patches=np.asarray(before['patches']);doc['selected_directions_from']=pin['sha256']
    else:
        work.initial_coefficients=y.copy();rep,cache=work.read(y)
        patches=normal.polar_sites(work,cache,op['patch_sites'],op['patch_widths'])
    w.add(patches);y=np.r_[y[:w.base_count],np.zeros(len(patches)),y[w.base_count:]]
    guarder=restore.whole.Chart(w);guard=grid(op['guard']);one,cache=work.read(y);two,_=guard.read(y)
    doc['recovery']=recovery;doc['patches']=patches.tolist();doc['initial']=[short(one),short(two)]
    emit('initial',dict(recovery=recovery,patches=len(patches),measure=doc['initial']));save()
    sx=np.linspace(.1815,.91723,57);su=(np.arange(len(sx))*.761+.392)%(2*np.pi);eps=2e-7
    k,g=metric.gauss(sx);fd=(metric.fields(sx+eps)[5]-metric.fields(sx-eps)[5])/(2*eps)
    rng=np.random.default_rng(615);v=rng.normal(size=w.size)/np.sqrt(w.size);v[w.ns:]*=.11
    Z,_,C=w.material(sx,su,y,True);dl=w.material(sx,su,y-eps*v)[0][1:3];dh=w.material(sx,su,y+eps*v)[0][1:3]
    doc['derivative_check']=[float(max(abs(g-fd))),float(np.max(abs(C@v-(dh-dl)/(2*eps))))]
    if max(doc['derivative_check'])>4e-5:raise ValueError(('Failed independent variation check',doc['derivative_check']))
    history=[y.copy()]
    for i,(weights,step) in enumerate(zip(op['weights'],op['step_trust'])):
        weight=np.asarray(weights);trust=step*np.array(op['trust'])
        rows=work.rows(y,cache);dx,linear=normal.solve(w,rows,weight,trust,op['label_limits'],op['l1'])
        jet=np.maximum(*(np.linalg.norm(w.values(g.s,g.ph,dx),axis=-1).max(axis=1) for g in (work,guard)))
        dx*=min(1.,float(np.min(trust/np.maximum(jet,1e-13))))
        dx*=min(1.,op['label_step_bound']/max(1e-14,guarder.read(dx)['lipschitz_upper']))
        rec=dict(index=i,origin=hashlib.sha256(y.tobytes()).hexdigest(),direction=hashlib.sha256(dx.tobytes()).hexdigest(),linear=linear,
                 normal_coefficients=dx[w.base_count:w.ns].tolist(),trials=[])
        if any((z['origin'],z['direction'])==(rec['origin'],rec['direction']) for z in doc['steps']):break
        best=None;start0=merit(one,weight);start1=merit(two,weight)
        for amp in op['amplitudes']:
            p=y+amp*dx;chart=guarder.read(p)
            if min(chart['determinant_lower'],chart['radial_derivative_lower'],chart['angular_derivative_lower'])<.3:
                rec['trials'].append(dict(amp=amp,chart=chart));continue
            tr,_=work.read(p);hd,_=guard.read(p);score=merit(hd,weight)
            rec['trials'].append(dict(amp=amp,work=short(tr),guard=short(hd)))
            if merit(tr,weight)>=start0-2e-7 or score>=start1-2e-7:continue
            if hd['curvature']>max(1/r,two['curvature']*1.03) or hd['max_norm']>max(1.8,two['max_norm']+1e-5):continue
            if best is None or score<best[0]:best=score,amp,p,hd
        if best:
            _,rec['accepted'],y,two=best
            history.append(y.copy());one,cache=work.read(y)
        rec['current']=short(two);doc['steps'].append(rec);save()
        emit('step',dict(index=i,took=rec.get('accepted'),position=rec['origin'],direction=rec['direction'],measure=rec['current']))
        if len(doc['steps'])>=3 and all('accepted' not in z for z in doc['steps'][-3:]):break
    ui,held_left=left;scale=np.array([1,L,1,L*L,L,1])[:,None,None];io=2*np.pi*(np.arange(401)+.413)/401
    doc['hard_two_jets']=[np.linalg.norm(w.actual_material(np.zeros_like(ui),ui,y)[0]-scale*held_left,axis=-1).max(axis=1).tolist(),
        np.linalg.norm(w.actual_material(np.ones_like(io),io,y)[0]-scale*restore.joint.geom.cap_six(b/h,h,op['height'],h*q,io),axis=-1).max(axis=1).tolist()]
    for i,spec in enumerate(op['held']):
        G=grid(spec);rep,cache=G.read(y);Z,jac,q0,a0=w.actual_material(G.s,G.ph,y);W=cache[0]
        rep['inverse_two_jet_error']=np.max(abs(forms.pull(Z,q0,a0)-W),axis=(1,2)).tolist()
        rep['chart']=guarder.read(y);rep['actual_contacts']=[v for v,_ in restore.contact.deep_pairs(G,cache,1)]
        rep['object']=archive('complete-frozen-clock-polar-surface-and-material-coordinates-'+str(i)+'.npz',
            physical_parent_sha256=op['spatial_label_parent']['sha256'],clock_sha256=op['clock']['sha256'],
            coefficients=y,history=np.array(history),patches=patches,shape_knots=w.knots,shape_centers=w.centers,
            shape_width=w.width,label_knots=op['material_knots'],label_modes=op['label_modes'],pole_height=op['height'],
            working_x=G.s,working_u=G.ph,working_six=W,material_x_jet=q0,material_u_jet=a0,material_six=Z,normals=cache[1],
            target_P=metric.fields(q0[0])[2],target_lapse=metric.fields(q0[0])[3])
        doc['held'].append(rep);save();emit('independent',rep)
    doc['status']='complete';save();emit('derivatives',dict(check=doc['derivative_check'],hard=doc['hard_two_jets']))

if __name__=='__main__':main()
