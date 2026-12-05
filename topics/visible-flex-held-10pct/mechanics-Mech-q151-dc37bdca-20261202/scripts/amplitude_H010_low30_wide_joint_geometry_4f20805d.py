"""Recover the 3711-coordinate physical parent and append its 24 resolved material directions."""
from copy import copy
from pathlib import Path
from types import SimpleNamespace, MethodType
import json
import numpy as np

import amplitude_H150_actual_half_material_source_axes_4f20805d as sources
import amplitude_measured_outer_L3_to_wide_4f20805d as wide
from amplitude_joint_material_half_space_4f20805d import JoinedShell, angular
from amplitude_L4_peak_band_basis_4f20805d import build as add_wide
from amplitude_broad_L3_basis_4f20805d import build as add_l3
from amplitude_private_mapped_samples_4f20805d import MappedSampleCache

screen, joint, natural, require, radial = sources.screen, sources.joint, sources.natural, sources.require, sources.radial
metric, signature = joint.metric, screen.signature
N, SMALL, OLD_BULK, B = 3711, 2985, 2970, 3696


def subset(basis, start, end, extras):
    short = copy(basis)
    short.B = [v[:, :, start:end] for v in basis.B]
    short.shape = (basis.shape[0], end-start, 3)
    short.size = int(np.prod(short.shape))
    short.extra = extras
    return short


class WideMaterial(JoinedShell):
    def uncached_sample(self,chart,q,u,side):
        old=copy(self.legacy.sample(chart,q,u,side))
        can=self.canonical.sample(chart,q,u,side)
        self.check_fields(old,can)
        old.basis=copy(old.basis)
        old.basis.extra=[*old.basis.extra,*can.basis.extra[15:39]]
        old.size=self.size
        return old

    def check_fields(self,old,can):
        reference=copy(old)
        reference.basis=subset(old.basis,0,90,old.basis.extra[:15])
        difference=np.max(abs(old.grid.y0-can.grid.y0),axis=(1,2,3))/np.maximum(1.,np.max(abs(old.grid.y0),axis=(1,2,3)))
        require(max(difference)<1e-9,'Natural surfaces differ on the measured material ring')
        error=screen.common.checked_replay(reference,can,self.canonical_indices,self.canonical_transform,
                self.args,'3711 retained source and canonical material controls')
        self.max_source_reconstruction=np.maximum(self.max_source_reconstruction,error)


def read_wide(a,p,tmp):
    r,att,case,_,_=p['parent'].split('/')
    folder=a.base/'results'/'runs'/r/('extension-'+att+'-'+case)
    mf=screen.read_file(folder,'run.json',p['manifest_sha256'])
    require((str(mf['run_id']),str(mf['attempt']),mf['case'],mf['solver_step'])==(r,att,case,'success')
            and mf['source_sha']==p['source_commit'] and mf['script_sha256']==radial.sha(Path(wide.__file__))
            and p['wide_plan'][1] in mf['job']['args'],'Different retained wide-shoulder source')
    entries=mf['outputs']
    def doc(n):
        return screen.read_file(folder/'output',n,entries[n]['sha256'])
    source,metric_doc,summary=(doc(n) for n in ('source.json','physical_metric.json','summary.json'))
    label='H150_h010-well30'
    rec=summary['final'][label];point=doc(rec['result']);field=point['actual_field']
    require(summary['contract']==source['contract'] and rec['source_stationarity'] and
            rec['sha256']==p['point_sha256']==entries[rec['result']]['sha256'] and rec['field']==field and
            field['x_sha256']==p['x_sha256'] and point['case']==label and
            point['h_mm']==.1 and point['control']==dict(degree=30,target_mm=None) and
            all(point['complete_and_retained_stationarity'].values()),'Different retained C-free field')
    prefix='reference_matrices/'+metric_doc['reference']+'/'
    progress='points/'+label+'/progress.json'
    names={n for n in entries if n.startswith(prefix)}
    names.update((progress,field['member']))
    for sub in point['source_accumulators'].values():
        names.update((sub+'/cursor.json',sub+'/source_block_556.npz'))
    folder_disk,proof=screen.archived.archive.fetch_members(a,p['parent'],sorted(names),tmp)
    require(proof['receipt_sha256']==p['manifest_sha256'],'Different shape or matrix owner')
    state=json.loads((folder_disk/progress).read_bytes())
    require(state['field']==field and state['G3_valid'] and state['contract']==point['contract'] and
            entries[field['member']]['npy_raw_payload_sha256']['x.npy']==field['x_sha256'],'Different actual state')
    who=state['sample_witness']['file']
    require(state['sample_witness']['sha256']==entries[who]['sha256'],'Different shape witness')
    disk,_=screen.archived.archive.fetch_members(a,p['parent'],[who],tmp)
    x=joint.nested.checked_x(folder_disk/field['member'],field['x_sha256'],state['contract'])
    H,audit=wide.paths.sweeps.take_metric(folder_disk,metric_doc['reference'],N)
    require(audit==metric_doc['extended'] and audit['component_sha256']==p['wide_matrix_component_sha256'],
            'Different archived 3711-coordinate unit matrices')
    old={}
    for k,sub in point['source_accumulators'].items():
        old[k]=wide.angles.read_raw(folder_disk,Path(sub),Path(sub).name,N)[0]
    return source,point,state,disk,x,H,old


def prepare(a,p,tmp):
    hp=screen.read_file(a.base,*p['half_plan'])
    base=screen.read_file(a.base,*hp['screen_plan'])
    require(all(radial.sha(a.base/k)==v for k,v in base['operators'].items()),'Changed canonical/legacy sources')
    files,prev,result=sources.source(a,hp,tmp)
    proto,rules,(om,ob),(cm,cb),_,metadata=screen.geometry(a,base,tmp)
    sources.geometry_replay(a,proto,ob,metadata,prev['geometry'])
    with np.load(files/'prefix'/'G3.npz',allow_pickle=False) as z:
        require(int(z['done'])==328 and result['G3_blocks']['rule']==rules[0].meta and
                result['G3_blocks']['archive_sha256']==radial.sha(files/'prefix'/'G3.npz'),'Incomplete material border')
        rect={name:z[name].copy() for name in ('forward','reverse','actions')}
    sm,am=screen.assembled(om,cm,rect,0,proto.canonical_indices)
    sb,ab=screen.assembled(ob,cb,rect,1,proto.canonical_indices)
    Hsmall=.1*sm+.1**3*sb
    Hcan=.1*cm+.1**3*cb
    del om,ob,cm,cb,sm,sb
    src,pt,state,disk,x,mat,old=read_wide(a,p,tmp)
    l3def=screen.read_file(a.base,*p['l3_plan'])
    wideplan=screen.read_file(a.base,*p['wide_plan'])
    l3,_=add_l3(proto.legacy,np.asarray(l3def['target_source_q']))
    large,geometry=add_wide(l3,wideplan['target_positive_band_knots'],wideplan['maximum_knot_offset'])
    retained=large.parent_indices[l3.parent_indices]
    added=np.arange(large.basis.size).reshape(large.basis.shape)[:,90:,:].ravel()
    require((l3.size,large.size)==(3447,3711) and src['space']['physical_parent_index_sha256']==radial.digest(large.parent_indices)
            and [v['actual_q'] for v in src['space']['bands']]==[v['actual_q'] for v in geometry['bands']]
            and src['material_rings']==large.grid.q[large.rings].tolist() and src['radial_rules']==[r.meta for r in rules]
            and len(added)==726 and len(retained)==SMALL and np.array_equal(np.sort(np.r_[retained,added]),np.arange(N)),
            'Different meridian fields, physical embedding, or source integration rule')
    model,oldsolver,lower=wide.paths.shared.make_solvers(large,.1,mat['membrane'],mat['bending'])
    del mat,lower
    joint.corrector.verify_witness(SimpleNamespace(out=disk),state,model,pt['control'],x)
    require(metric.relative(model._reference[np.ix_(retained,retained)],Hsmall[:SMALL,:SMALL])<=2e-8,
            'Registered spaces have different quadratic forms on their physically common fields')
    material=screen.path.geom.material
    can=material(proto.canonical,.1)
    can.parent.legacy_parent=material(can.parent.legacy_parent,.1)
    can.whitener=MethodType(JoinedShell.whitener,can)
    natural.install(can,Hcan,proto.canonical.whitener(proto.canonical.gauge))
    opts=SimpleNamespace(stationarity=radial.GATE,maxiter=0)
    csolver=radial.PathSolver(can,opts)
    shell=copy(model);shell.__class__=WideMaterial
    shell.args=a;shell.legacy=model;shell.canonical=can
    shell.canonical_indices=proto.canonical_indices;shell.canonical_transform=proto.canonical_transform
    shell.max_source_reconstruction=np.zeros((39,6))
    shell.check_fields(model,can)
    shell.parent_indices=np.arange(N)
    shell.size=N+24;shell.basis=copy(model.basis)
    shell.basis.extra=[*model.basis.extra,*can.basis.extra[15:39]]
    shell.s=copy(model.s);shell.s.basis=shell.basis;shell.s.size=shell.size+2
    shell.s.xrest=np.zeros(shell.s.size);shell.s._last=shell._reference=shell.whitening=shell.sample_cache=None
    shell.gauge=shell.pose_rows(shell.registration_weights,shell.grid.yr[0])
    shell.observables=angular.material_rows(shell)
    for k in ('gauge','observables'):
        expected=np.column_stack((getattr(model,k),getattr(can,k)[:,OLD_BULK+15:]))
        require(np.max(abs(getattr(shell,k)-expected))<1e-8,'Changed inherited controls or gauge')
    H=np.zeros((shell.size,shell.size));H[:N,:N]=model._reference
    slots=np.r_[retained,np.arange(N,shell.size)]
    H[np.ix_(slots,np.arange(N,shell.size))]=Hsmall[:,SMALL:]
    H[np.ix_(np.arange(N,shell.size),slots)]=Hsmall[SMALL:]
    return shell,oldsolver,csolver,rules,pt,x,H,added,retained,old,dict(
        wide_field_six_jet_relative=state['resume_six_jet_relative'],wide_unit_matrices=p['wide_matrix_component_sha256'],
        original_reused_mixed_rows=len(retained),new_mixed_rows=len(added),retained_membrane=am,retained_bending=ab,
        wide_reference_sha256=radial.digest(model._reference))
