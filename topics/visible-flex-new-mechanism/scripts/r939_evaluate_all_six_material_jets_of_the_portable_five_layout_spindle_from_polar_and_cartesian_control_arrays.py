"""Portable evaluation of the 475077 material spindle. A single data root suffices."""
import hashlib
import json
from pathlib import Path
import shutil
import sys

import numpy as np
from scipy.spatial.transform import Rotation
import r939_move_the_registered_spindle_with_a_time_varying_amplitude_that_fixes_the_entire_initial_surface_and_separate_both_complete_metric_bands as design


CONTROL_FILES = (
    'input/movie-0.npz','repaired/normal-fields.npz','repaired/used-labels.npz',
    'retained/used-1.npz','new/family-0-controls.npz','part/used-0.npz','part/used-1.npz',
    'group/accepted-controls.npz','chosen/selected-common-field.npz','latest/accepted-pulse.npz',
)


def arrays(path):
    with np.load(path) as f:return {k:f[k] for k in f.files}


class Spindle:
    """Paired s,u material points, t in [0,1], ordered jets X,s,u,ss,su,uu."""
    def __init__(self,root,config=None,version=47509175263):
        root=Path(root)
        self.config=config if config is not None else json.loads((root/'plans.json').read_text())
        design.prev.mod.native.fit.f.wide.setup(.048)
        data={p:arrays(root/p) for p in CONTROL_FILES[1:]}
        self.base=design.cap.base.Movie.load(root/CONTROL_FILES[0])
        self.pole=self.base.pole
        self.S=self.base.S
        self.inner=self.base.inner
        self.outer=self.base.outer
        self.normal=data[CONTROL_FILES[1]]
        self.native_labels=data[CONTROL_FILES[2]]['coefficients']
        self.regular=data[CONTROL_FILES[3]]['coefficients']
        self.cap=data[CONTROL_FILES[4]]
        self.layers=[data[CONTROL_FILES[5]],data[CONTROL_FILES[6]]]
        self.normal_coordinates=data[CONTROL_FILES[7]]['coefficients']
        f=data[CONTROL_FILES[8]]
        self.shared=float(f['amplitude_numerator'])/float(f['denominator'])*f['parent_controls']
        self.shared_clock=f['clock']
        self.pulse=data[CONTROL_FILES[9]]
        if version not in (47507722403,47509175263):raise ValueError('unknown retained geometry')
        self.coupled=None if version==47507722403 else arrays(root/'coupled/accepted-coupled-fields.npz')
        self.coupled_plan=None if self.coupled is None else json.loads((root/'coupled-plan.json').read_text())['plan']

    def _native(self,t,s,u):
        return design.prev.label.evaluate(self.base,s,u,t,self.normal['rows'],self.normal['coefficients'],
                                          self.native_labels,self.config['label_plan'])

    def _partitioned(self,t,s,u):
        c=self.config;X=self.base;lib=design.d.old
        J=design.five.full_jet_fields(self._native,X,c['older_five_plan'],self.regular,t,s,u)
        J=design.cap.deformation(X,J,s,u,t,self.cap['anchors'],self.cap['coefficients'],None)
        for part in self.layers:
            J=lib.partition.field(X,J,s,t,part['sites'],part['coefficients'])
        return J

    def read(self,t,s,u):
        """Broadcast s,u together. The returned axes are (six, *s.shape, three)."""
        t=float(t)
        s,u=np.broadcast_arrays(np.asarray(s,dtype=float),np.asarray(u,dtype=float))
        shape=s.shape;s=s.ravel();u=u.ravel()
        if not 0<=t<=1 or not np.isfinite(s).all() or np.any(np.abs(s)>self.pole) or not np.isfinite(u).all():
            raise ValueError('outside the material sphere')
        J=design.five.full_jet_fields(self._partitioned,self.base,self.config['normal_plan'],
                                      self.normal_coordinates,t,s,u)
        for plan,control,matrix in [
            (self.config['source_common_plan'],self.shared,design.d.rigid(t,self.shared_clock)),
            (self.config['plan'],self.pulse['coefficients'],design.matrix(t,self.pulse['clock']))]:
            b=design.five.outer_basis(self.base,s,u,plan)
            J+=np.stack([v@control for v in b.fields])@matrix.T
        if self.coupled is not None:
            import r939_change_the_anchor_and_the_terminal_spindle_by_two_independent_integrable_fields_and_bound_their_exact_finite_metric_residual as two
            basis=design.five.outer_basis(self.base,s,u,self.coupled_plan)
            co=np.column_stack((self.coupled['first'],self.coupled['second']))
            J+=np.stack([v@co for v in basis.fields])@two.frame(t).T
        return J.reshape(6,*shape,3)

    def poles(self,t):
        t=float(t)
        if not 0<=t<=1:raise ValueError('time')
        pts,normals=self.base.pole_data(t);normals=normals.copy()
        w=np.array([(1-t)**2,2*t*(1-t),t*t])
        x=self.cap['coefficients']
        for i in (0,1):
            normals[i]=Rotation.from_rotvec(w@x[12*i:12*i+12].reshape(3,4)[:,:3]).apply(normals[i])
        return pts,normals

    def metric(self,t,s,u):
        J=self.read(t,s,u)
        P=np.stack((J[1],J[2]),axis=-1)
        return P.swapaxes(-1,-2)@P


def package(cfg,out):
    bundle=out/'spindle';bundle.mkdir()
    for name in (*CONTROL_FILES,'coupled/accepted-coupled-fields.npz'):
        dest=bundle/name;dest.parent.mkdir(exist_ok=True,parents=True);shutil.copy2(name,dest)
    root=Path(__file__).resolve().parent.parent
    plan=json.loads((root/cfg['original_plan']).read_text());(bundle/'plans.json').write_text(json.dumps(plan,indent=2)+'\n')
    shutil.copy2(root/cfg['coupled_plan'],bundle/'coupled-plan.json')
    for name in [cfg['source_script'],*cfg['dependency_blobs']]:
        dest=bundle/name;dest.parent.mkdir(exist_ok=True,parents=True);shutil.copy2(root/name,dest)
    model=Spindle(bundle,version=47507722403)
    report=dict(source_run=47507722403,time=[0,1],signed_meridian=[-model.pole,model.pole],
                scale=model.S,inner=model.inner,outer=model.outer,
                hard_boundary_s=[-model.pole+model.S*model.inner,model.pole-model.S*model.inner],
                jet_order=['X','X_s','X_u','X_ss','X_su','X_uu'],comparison=[],polar=[])
    for i in range(5):
        z=arrays(f'latest/final-six-{i}.npz');ids=np.unique(np.linspace(0,len(z['s'])-1,39).astype(int))
        for j in np.unique([0,len(z['times'])//4,len(z['times'])//2,3*len(z['times'])//4,len(z['times'])-1]):
            t=z['times'][j];J=model.read(t,z['s'][ids],z['u'][ids])
            err=abs(J-z['world'][j][:,ids]).max(axis=(1,2)).tolist()
            po,no=model.poles(t)
            record=[i,float(t),err,float(abs(po-z['poles'][j]).max()),float(abs(no-z['pole_normals'][j]).max())]
            if max(*err,record[-1],record[-2])>2e-8:raise ArithmeticError(record)
            report['comparison'].append(record)
    model=Spindle(bundle,version=47509175263)
    for i in range(6):
        z=arrays(f'coupled/final-six-{i}.npz');ids=np.unique(np.linspace(0,len(z['s'])-1,31).astype(int))
        for j in (0,len(z['times'])//3,len(z['times'])//2,len(z['times'])-1):
            t=z['times'][j];J=model.read(t,z['s'][ids],z['u'][ids]);err=abs(J-z['world'][j][:,ids]).max(axis=(1,2)).tolist()
            p,n=model.poles(t);record=[i+5,float(t),err,float(abs(p-z['poles'][j]).max()),float(abs(n-z['pole_normals'][j]).max())]
            if max(*err,record[-1],record[-2])>2e-8:raise ArithmeticError(record)
            report['comparison'].append(record)
    report['versions']=[47507722403,47509175263]
    for side in (-1,1):
        si=0 if side==-1 else 1
        for t in (0.,.137,.5,.739,1.):
            theta=np.array([0.,.16,.35,.60])[:,None];u=np.arange(12)[None,:]*2*np.pi/12
            J=model.read(t,side*(model.pole-model.S*theta),u)
            P=np.stack((J[1],J[2]),axis=-1);G=P.swapaxes(-1,-2)@P
            target=np.zeros_like(G);target[...,0,0]=1;target[...,1,1]=(model.S*np.sin(theta))**2
            e=float(abs(G-target).max());p,n=model.poles(t);pe=float(abs(J[0,0]-p[si]).max())
            if max(e,pe)>2e-8 or not np.isfinite(J).all():raise ArithmeticError(('polar',side,t,e,pe))
            report['polar'].append([side,t,e,pe])
    files={}
    for p in sorted(bundle.rglob('*')):
        if p.is_file():
            data=p.read_bytes();files[str(p.relative_to(bundle))]=dict(bytes=len(data),sha256=hashlib.sha256(data).hexdigest())
    report['manifest']=files
    (bundle/'manifest.json').write_text(json.dumps(report,indent=2)+'\n')
    (out/'summary.json').write_text(json.dumps(report,indent=2)+'\n')
    print('PORTABLE_SPINDLE',json.dumps({k:v for k,v in report.items() if k not in ['manifest','comparison']}),flush=True)
    print('PORTABLE_RECONSTRUCTION_MAX',max(max(*r[2],r[3],r[4]) for r in report['comparison']),flush=True)


if __name__=='__main__':package(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
