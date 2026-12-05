"""Restore 47521648917 as actual images, retaining its two labels exactly once.

Map order: physical Orbit(var.center) after M after the archived Labels after
any newly requested root spline map. The initial image and its metric remain
the actual 47520653003 variant A frame zero.
"""
import hashlib
import json
from pathlib import Path
import numpy as np
import r939_register_nine_saved_actual_rolling_surfaces_by_full_positive_two_coordinate_spline_layers_without_changing_their_images as material
import r939_control_the_whole_area_and_both_ball_contacts_of_the_recut_wide_family_by_positive_section_mixtures_and_actual_registered_metric_derivatives as repair

cap=material.cap
registered=repair.registered

class Surface(material.Surface):
    def __init__(self,src,wide,index,out,counters,archive):
        self.var=repair.SectionMixture(src)
        for key in ('knots','keep','ax','ay','phase'):
            old=np.asarray(getattr(self.var,key));saved=np.asarray(archive[key])
            if old.shape!=saved.shape or np.max(abs(old-saved))>2e-13:
                raise ArithmeticError('Archived shape basis does not belong to the true restored body: '+key)
        self.var.coeff=np.asarray(archive['coef']).copy()
        if self.var.coeff.shape!=(self.var.size,):raise ValueError('Physical coefficient dimension changed')
        if self.var.coeff.min()<-1e-13 or self.var.global_weights().max()>.960000000001:
            raise ArithmeticError('The saved actual positive physical mixture differs')
        self.lab=registered.Labels();self.lab.co=np.asarray(archive['labels']).copy()
        if self.lab.co.shape!=(2,len(self.lab.cols),5):raise ValueError('Archived two-label definition differs')
        if self.lab.jac_bound(self.lab.co).max()>=.82:raise ArithmeticError('Archived label map failed its original global bound')
        super().__init__(src,wide,index,out,counters,reader=self.var.center)
    def raw(self,x,u):
        Q,A,_=self.lab.mapping(x,u)
        w,b,_=self.M.labels(Q[0],A[0])
        wa=registered.mat.pull(w,Q,A);ba=registered.mat.pull(b,Q,A)
        W,inv,Z,phi=self.orbit.evaluate(w[0],b[0],return_nodes=True)
        return registered.ray.compose(W,wa,ba),Z,phi

def restore(cfg,folder,out,counters,emit=None):
    folder=Path(folder);out=Path(out)
    def read(k,p):return cap.op.prior.before.read(folder/k,cfg[k][p])
    native=read('native','samples')
    nets=[read('joint_return','net'+str(i)) for i in range(5)]
    amp=[read('moment_return','amp'+str(i))['amp'] for i in range(5)]
    F=cap.op.physical.transport.Family(native,cfg['shifted']['ring'],nets,amp,
        cfg['moving_center_spectra'],.48,cfg['outer_transport'])
    wide=F.wide;s=cfg['recut_disks']['variants'][0]
    left=cap.old.ports.Donor(wide,False,s['r'])
    F.schedule=dict(cfg['outer_transport'],initial_H=s['H0'],terminal_H=s['H1'])
    doc=json.loads((folder/'repaired'/'summary.json').read_bytes())
    by_time={float(row['t']):row for row in doc['frames']}
    if len(by_time)!=8 or any(row.get('status')!='complete' for row in by_time.values()):
        raise ArithmeticError('Eight complete actual repaired frames are required')
    surfaces=[];grids=[];Wsaved=[];definitions=[]
    for i,t in enumerate(cfg['recut_disks']['times']):
        raw,_,_=F.field(t)
        with np.load(folder/'recut'/f'recut-mirrors-0-{i}.npz') as ar:
            src=cap.recut.Body(cap.recut.actual_disk(raw.body,s['q']),cfg['round_centers'],t,s,left,cached=ar)
        if i==0:
            S=material.Surface(src,wide,i,out,counters)
            files=[folder/'recut'/f'recut-registered-0-0-{k}.npz' for k in range(2)]
            definition=dict(frame=i,time=t,source='unchanged 47520653003 actual initial body')
        else:
            row=by_time[float(t)];file=folder/'repaired'/row['coefficients']['name']
            raw_bytes=file.read_bytes()
            if len(raw_bytes)!=row['coefficients']['bytes'] or hashlib.sha256(raw_bytes).hexdigest()!=row['coefficients']['sha256']:
                raise ArithmeticError('The actual repaired body coefficients differ')
            with np.load(file) as ar:S=Surface(src,wide,i,out,counters,ar)
            files=[folder/'repaired'/row['material'][k]['file']['name'] for k in range(2)]
            definition=dict(frame=i,time=t,coefficient_file=row['coefficients'],
                exact_order='Orbit(new actual center) after original M after the saved two-coordinate L',
                saved_label_derivative_bound=S.lab.jac_bound(S.lab.co).tolist())
        pieces=[]
        for g,file in enumerate(files):
            with np.load(file) as ar:
                x=ar['x'].ravel();u=ar['u'].ravel();W=ar['W'].reshape(6,-1,3)
                G=ar['G'].reshape(-1,2,2)
                if np.max(abs(material.gram(W)-G))>2e-12:raise ArithmeticError('Retained true Gram does not match the saved tangent')
                if i==0:grids.append((x,u))
                elif not(np.array_equal(grids[g][0],x) and np.array_equal(grids[g][1],u)):
                    raise ArithmeticError('Paid source layouts changed')
                S.seed(x,u,W);pieces.append(W)
        X=np.concatenate([g[0] for g in grids]);U=np.concatenate([g[1] for g in grids])
        W=np.concatenate(pieces,axis=1);S.seed(X,U,W)
        surfaces.append(S);Wsaved.append(W);definitions.append(definition)
        if emit is not None:emit('restored_repaired',definition)
    return surfaces,grids,Wsaved,definitions
