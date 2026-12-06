"""Continue the measured 638-coordinate return at both newly located surface extrema."""
import argparse
from copy import copy
from hashlib import sha256
import inspect
from io import BytesIO
import json
from pathlib import Path
import traceback
from types import FunctionType
from unittest.mock import patch
from zipfile import ZipFile

import numpy as np

import contact_H040_fixed_sync_return105_two_actual_pressure_windows_4f20805d as prior
import read_H040_fixed_sync_return105_actual_638_coordinate_forces_and_peaks_4f20805d as received

HERE=Path(__file__).resolve()
BASE,check,digest,raw,save=prior.BASE,prior.check,prior.digest,prior.raw,prior.save
MEASURE=prior.measure
CORRECT=prior.correct
ROWS=prior.restore_rows
JOIN=prior.joined_shell


def signed(spec):
    path,sha=spec
    check(digest(BASE/path)==sha,'Different registered source '+path)
    return json.loads((BASE/path).read_bytes())


def archived(a,p,folder):
    proof=signed(p['receipt'])
    rec=signed(p['reader_plan'])
    spec=proof['physical_archive']
    check(spec==rec['archive'] and spec==p['archive'] and proof['physical_dimensions']==[639,645] and
          proof['allowed_dimensions']==[632,638] and proof['source_rule']=='g5t512','Different return-105 parent')
    path=a.grid_dir/'measured_638.zip'
    if not path.is_file() or digest(path)!=spec['archive_sha256']:
        received.transfer.archive_download(spec,path)
    check(path.stat().st_size==spec['archive_bytes'] and digest(path)==spec['archive_sha256'],'Wrong 638 archive')
    with ZipFile(path) as z:
        row=received.receive(rec,z)
        check(row['endpoint']==proof['endpoint'] and row['x']==proof['x_sha256'] and
              row['current']==proof['current_response'] and row['current_face']==proof['current_face'] and
              row['members']==proof['original_physical_members'],'Different archived displacement or peak values')
        for name in ('new_material_work','new_natural_frame'):
            index=name+'/identity.json'
            identity=json.loads(z.read(index))
            check(identity['owner']==row['model_contract']['parent'],'Different retained matrix or virtual work')
            root=folder/name;root.mkdir(parents=True,exist_ok=True)
            (root/'identity.json').write_bytes(z.read(index))
            for ref in identity['arrays'].values():
                relative=Path(ref['path'])
                check(not relative.is_absolute() and '..' not in relative.parts,'Unexpected retained block name')
                body=z.read(name+'/'+relative.as_posix())
                check(sha256(body).hexdigest()==ref['npz_sha256'],'Different retained array')
                dest=root/relative;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(body)
        t=json.loads(z.read('peak_field/terminal.json'))
        ptr=json.loads(z.read('peak_field/progress.json'))
        with np.load(BytesIO(z.read('peak_field/'+t['endpoint'])),allow_pickle=False) as st:
            x,d=st['x'].copy(),st['d'].copy()
        arrays={}
        for key,v in t['gradient_arrays'].items():
            with np.load(BytesIO(z.read('peak_field/'+v['path'])),allow_pickle=False) as st:
                arrays[key]=st['values'].copy()
        t['face']=row['current_face']
    return t,ptr,x,d,arrays


def surface_windows(base,old,face):
    from contact_H040_strain_peak_material_windows_4f20805d import PeakWindows
    coords=face['coordinates']
    outside,inside=coords['exterior_min'],coords['interior_max']
    check(outside['chart']==inside['chart']=='shoulder' and outside['side']==inside['side']==-1 and
          outside['q']==inside['q']==.0027717919587358208 and
          outside['u_rad']==2.84706834231575 and inside['u_rad']==5.988660995905543 and
          abs(outside['strain'])==face['envelope']['exterior_max_abs_strain'] and
          abs(inside['strain'])==face['envelope']['interior_max_abs_strain'],
          'Different physical extrema of the outer and inner surfaces')
    requested=[];broad=[]
    for label,peak in (('exterior',outside),('interior',inside)):
        pad=min(old.patches,key=lambda v:abs(np.angle(np.exp(1j*(peak['u_rad']-v['u0'])))))
        width=pad['radius_mm']
        check(pad['radius_to_equivalent_active_disk']==2.5,'Different original footprint width')
        requested.append(dict(label=label+'_surface',area_mm2=np.pi*(width/2.5)**2,
                     pressure_peak_material=dict(chart='shoulder',side=-1,q=peak['q'],u=peak['u_rad'])))
        broad.append(pad)
    added=PeakWindows.from_pressure(base,requested,(1.25,))
    check(broad[0]['label']!=broad[1]['label'] and added.size==6 and all(
          np.isclose(2*small['radius_mm'],wide['radius_mm'],atol=0,rtol=1e-12)
          for small,wide in zip(added.patches,broad,strict=True)),'Different widths or repeated side')
    positions=added.scalar_jets('shoulder',np.array([outside['q'],inside['q']]),
                                np.array([outside['u_rad'],inside['u_rad']]),-1)[0]
    check(positions.shape==(2,2) and np.linalg.matrix_rank(positions)==2,'Dependent local support at the two peaks')
    return added,dict(exterior=outside,interior=inside,retained_windows=broad,new_windows=added.patches,
                      support_at_two_extrema=positions.tolist())


def translated(fn,edits,**bindings):
    text=inspect.getsource(fn)
    for before,after,count in edits:
        check(text.count(before)==count,'Different retained operator: '+before)
        text=text.replace(before,after)
    env=dict(fn.__globals__,**bindings)
    exec(compile(text,str(HERE)+'::'+fn.__name__,'exec'),env)
    return env[fn.__name__]


def refine(a,p,state,ctrl,high,contract,guard,bare_contact):
    from contact_H040_strain_peak_material_windows_4f20805d import JoinedWindows
    from contact_footprint_shell_embedding_4f20805d import augmented_contact
    t,ptr,x,d,arrays=state
    base,old=high.stream.old,high.stream.foot
    check(base.size==639 and old.size==6 and old.patches==contract['parent']['material_windows'] and
          contract==ptr['model_contract'] and bare_contact.shell.size==base.size,'Different pressure-window predecessor')
    local,positions=surface_windows(base,old,t['face'])
    joined=JoinedWindows(old,local)
    row_function=translated(ROWS,[
        ('np.arange(627);added=np.arange(627,639)','np.arange(639);added=np.arange(639,645)',1),
        ('(2,645)','(2,651)',1),('(2,639)','(2,645)',1),('x.shape==(639,)','x.shape==(645,)',1),
        ('[:,:639]','[:,:645]',5),('[:,639:]','[:,645:]',2),
        ('prior_627_columns','retained_639_columns',1),('added_phase_columns','first_six_window_columns',1)])
    join=FunctionType(JOIN.__code__,dict(JOIN.__globals__,restore_rows=row_function),JOIN.__name__)
    def expand(shell,foot):
        sh=join(a,shell,foot,x,t)
        return sh,augmented_contact(bare_contact,sh,joined)
    correct=translated(CORRECT,[('N==645 and n==638','N==651 and n==644',1)])
    measure=translated(MEASURE,[
        ('(639,12,8,.4,27)','(645,12,8,.4,33)',1),
        ('W0.shape==(639,632) and A0.shape==(7,639)','W0.shape==(645,638) and A0.shape==(7,645)',1),
        ("[p['original_frame'][k] for k in ('A_sync','W_sync','H0')]","[contract[k] for k in ('A','W','H0')]",1),
        ('added,sites=peak_windows(bulk,t)','added,sites=additional',1),
        ('shell=joined_shell(a,bulk,added,x,t);cp=augmented_contact(ctrl.cp,shell,added)','shell,cp=expand(bulk,added)',1),
        ('np.zeros((6,632))','np.zeros((6,638))',1),
        ('W.shape==(645,638) and H.shape==(645,645) and np.array_equal(W[:639,:632],W0)',
         'W.shape==(651,644) and H.shape==(651,651) and np.array_equal(W[:645,:638],W0)',1),
        ('np.array_equal(H[:639,:639],H0)','np.array_equal(H[:645,:645],H0)',1),
        ('gc[:639]','gc[:645]',1),('gc[639:]','gc[645:]',1),
        ('StreamedShell.__init__(self,bulk,sp,','StreamedShell.__init__(self,stream_bulk,sp,',1),
        ('self.foot=added;self.size=645','self.foot=full_windows;self.size=651',1),
        ('allowed_dimensions=[632,638],physical_dimensions=[639,645]',
         'allowed_dimensions=[638,644],physical_dimensions=[645,651]',1),
        ('start[1][:632]','start[1][:638]',1),('start[1][632:]','start[1][638:]',1),
        ('actual_105_pressure_displacement_comparison.json','actual_105_two_surface_extrema_comparison.json',1),
        ('complete return-105 natural matrix with six waist coefficients',
         'complete 638-direction return-105 frame and its six previous pressure coefficients',1)],
         HERE=HERE,stream_bulk=base,full_windows=joined,additional=(local,positions),expand=expand,correct=correct)
    return measure(a,p,state,ctrl,contract,high.stream.sp,guard)


def run(a):
    check(digest(a.plan)==a.plan_sha256,'Different signed surface-refinement plan')
    p=json.loads(a.plan.read_bytes())
    check(all(digest(BASE/path)==sha for path,sha in p['operators'].items()),'Different original operator')
    args=copy(a)
    args.out=a.grid_dir/'retained_638';args.grid_dir=a.grid_dir/'retained_frame'
    for folder in (a.out,a.grid_dir,args.out,args.grid_dir):folder.mkdir(parents=True,exist_ok=True)
    args.plan=BASE/p['physical_plan'][0];args.plan_sha256=p['physical_plan'][1]
    args.resume=None;args.resume_sha256=None;args.kernel_cache_mib=0.
    state=archived(a,p,args.out)
    capture={}
    def retained_pressure_windows(sh,terminal):
        # The accepted work and frame use these exact measured window parameters.
        # Reconstruct their functions from the signed definition, rather than recalculating its metric.
        from contact_H040_strain_peak_material_windows_4f20805d import PeakWindows
        parent=state[1]['model_contract']['parent']
        pressure=[finger['peak_material'] for finger in terminal['hand']['fingers']]
        patches=json.loads(json.dumps(parent['material_windows']))
        check(sh.size==639 and parent['endpoint']==terminal['endpoint_sha256'] and
              parent['operator']==terminal['operator'] and parent['plan']==args.plan_sha256 and
              parent['source']=='g5t512' and len(patches)==2 and
              [v['source_peak'] for v in patches]==pressure and
              [v['label'] for v in patches]==['plus_pad','minus_pad'] and
              [v['radius_to_equivalent_active_disk'] for v in patches]==[2.5,2.5] and
              [v['active_nodes'] for v in terminal['hand']['fingers']]==[124,124] and
              all(v['chart']=='shoulder' and v['side']==-1 for v in pressure),
              'Different signed pressure-window parent')
        added=PeakWindows(patches)
        samples=added.scalar_jets('shoulder',np.array([v['q'] for v in pressure]),
                                 np.array([v['u'] for v in pressure]),-1)[0]
        check(added.size==6 and samples.shape==(2,2) and np.linalg.matrix_rank(samples)==2 and
              added.patches==parent['material_windows'],'Different retained pressure-window functions')
        save(a.out/'retained_pressure_window_definition.json',
             dict(parent=parent,method='Exact window parameters from the signed accepted 638-coordinate archive',
                  old_work_and_frame_recomputed=False))
        return added,dict(pressure_anchors=pressure,values=samples.tolist(),old_fingers=terminal['hand']['fingers'])
    def remember(child,config,old,ctrl,co,sp,guard):
        capture['bare']=ctrl.cp
        import contact_H080_sync_return310_M24_pressure36_4f20805d as blocks
        original=blocks.saved
        def saved(folder,identity,compute):
            if folder in (args.out/'new_material_work',args.out/'new_natural_frame'):
                index=folder/'identity.json'
                if index.is_file():
                    expected=json.loads(index.read_bytes())['owner']
                    if expected!=identity:
                        save(a.out/'retained_pressure_identity_mismatch.json',
                             dict(folder=folder.name,expected=expected,observed=identity))
                def missing():raise ValueError('The previously measured source block is absent')
                return original(folder,identity,missing)
            return original(folder,identity,compute)
        with patch.object(blocks,'saved',saved):
            return MEASURE(child,config,old,ctrl,co,sp,guard)
    class Measured(Exception):pass
    def from_parent(folder,ctrl,rule,start,seed,origin,co,guard,build,face):
        check(origin==state[0]['origin'],'Different return-105 stationary control')
        capture['result']=refine(a,p,state,ctrl,rule,co,guard,capture['bare'])
        raise Measured()
    try:
        with patch.object(prior,'peak_windows',retained_pressure_windows),patch.object(prior,'measure',remember),patch.object(prior,'correct',from_parent):
            prior.run(args)
    except Measured:
        pass
    return 0 if capture['result']['stage']=='adjacent displacement space measured' else 2


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','out','grid-dir','cache'):parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True);parser.add_argument('--resume',type=Path);parser.add_argument('--resume-sha256')
    parser.add_argument('--kernel-cache-mib',type=float,default=12000.)
    parser.add_argument('--tile-rings',type=int,default=4)
    parser.add_argument('--minutes',type=float,default=268.)
    a=parser.parse_args()
    try:raise SystemExit(run(a))
    except Exception as exc:
        a.out.mkdir(parents=True,exist_ok=True)
        save(a.out/'failure_return105_surface_fields.json',dict(type=type(exc).__name__,error=str(exc),
             trace=traceback.format_exc()[-6000:]))
        raise
