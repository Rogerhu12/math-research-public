"""Resolve the measured membrane extremum of the 0.8 mm fixed/free grip at 50 degrees."""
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

import contact_H080_fixed_free50_six_windows_with_original_K36_equator_rows_4f20805d as retained
import contact_footprint_shell_embedding_4f20805d as embedding

owner=retained.previous
BASE,check,digest,raw,save=owner.BASE,owner.check,owner.digest,owner.raw,owner.save
HERE=Path(__file__).resolve()
EMBED=embedding.augmented_shell


def field(a,p,folder):
    archive=p['archive']
    name,h=p['accepted']
    check(digest(BASE/name)==h,'Different accepted six-direction source')
    proof=json.loads((BASE/name).read_bytes())
    path=a.grid_dir/'accepted_1863.zip'
    if not path.is_file() or digest(path)!=archive['archive_sha256']:
        owner.download.archive_download(archive,path)
    check(digest(path)==archive['archive_sha256'] and path.stat().st_size==archive['archive_bytes'] and
          archive==proof['physical_archive'] and proof['fixture']==[.8,'fixed','free'] and
          proof['allowed_dimensions']==[1857,1863] and proof['source_rule']=='g5t512','Different actual K36 grip archive')
    with ZipFile(path) as z:
        check(len(set(z.namelist()))==len(z.namelist()),'Duplicate original archive member')
        def read(member):
            rec=p['members'][member]
            body=z.read(member)
            check(len(body)==rec['bytes'] and sha256(body).hexdigest()==rec['sha256'],'Different '+member)
            return body
        for member in p['members']:
            if member.split('/',1)[0] in ('new_material_work','new_natural_frame'):
                dest=folder/member;dest.parent.mkdir(parents=True,exist_ok=True)
                dest.write_bytes(read(member))
        t=json.loads(read('peak_field/terminal.json'))
        ptr=json.loads(read('peak_field/progress.json'))
        rep=json.loads(read('actual_50_membrane_displacement_comparison.json'))
        ep=proof['current_endpoint']
        check(t['stage']=='real source field' and t['full_allowed']==1863 and
              t['origin']['index']==10 and t['origin']['direction']=='increasing' and t['origin']['theta_deg']==50 and
              t['origin']==ptr['origin'] and ptr['rule']=='g5t512' and t['operator']==ep['operator'] and
              t['final']==rep['current']==ptr['observed']==proof['source_values'] and
              t['endpoint']==ptr['file'] and t['endpoint_sha256']==ptr['state_sha256']==ep['sha256'] and
              ep['member']=='peak_field/'+t['endpoint'] and ep['sha256']==p['members'][ep['member']]['sha256'] and
              rep['stage']=='adjacent displacement space measured','Different accepted stationary displacement field')
        with np.load(BytesIO(read(ep['member'])),allow_pickle=False) as st:
            x,d=st['x'].copy(),st['d'].copy()
            m=json.loads(st['metadata'].item())
        check(m['observed']==t['final'] and m['rule']==ptr['rule'] and m['model_contract']==ptr['model_contract'] and
              (raw(x),raw(d))==(ep['x'],ep['d']) and x.shape==(1869,) and np.array_equal(d,np.zeros(2)),
              'Different stored K36 coordinates, pose or fixed finger gap')
        arrays={}
        for k,rec in t['gradient_arrays'].items():
            nm='peak_field/'+rec['path']
            with np.load(BytesIO(read(nm)),allow_pickle=False) as st:
                vals=st['values'].copy()
            check(p['members'][nm]['sha256']==rec['npz_sha256'] and raw(vals)==rec['raw_sha256'] and
                  list(vals.shape)==rec['shape'] and rec==proof['source_arrays'][k],'Different original reaction '+k)
            arrays[k]=vals
        t['face']=rep['current_face']
        check(t['face']['grid']==[48,512] and t['face']['envelope']==proof['face_envelope'] and
              t['face']['coordinates']==proof['current_locations'],'Different original material maxima')
        return t,ptr,x,d,arrays


def narrow(bulk,broad,face):
    from contact_H040_strain_peak_material_windows_4f20805d import PeakWindows
    peak=face['coordinates']['middle_min']
    check((peak['chart'],peak['side'],peak['q'],peak['u_rad'])==('shoulder',-1,.0047696571707992776,.7936362083694267)
          and abs(peak['strain'])==face['envelope']['middle_max_abs_strain'],'Different current absolute membrane peak')
    nearest=min(broad.patches,key=lambda v:abs(np.angle(np.exp(1j*(peak['u_rad']-v['u0'])))))
    width=nearest['radius_mm'];ratio=nearest['radius_to_equivalent_active_disk']
    data=dict(label='membrane_half_radius',area_mm2=np.pi*(width/ratio)**2,
              pressure_peak_material=dict(chart=peak['chart'],side=peak['side'],q=peak['q'],u=peak['u_rad']))
    added=PeakWindows.from_pressure(bulk,[data],(ratio/2.,))
    value=added.scalar_jets('shoulder',np.array([peak['q']]),np.array([peak['u_rad']]),peak['side'])[0]
    check(added.size==3 and np.isclose(added.patches[0]['radius_mm'],width/2.,rtol=1e-12,atol=0) and
          value.size==1 and float(value.ravel()[0])>0,'Different new material width or peak support')
    return added,dict(membrane=peak,wide=nearest,new_window=added.patches[0])


def observed_shell(a,sh,added,x,t):
    def finish(old,foot,shell,columns,rebuilt):
        signed=old.observables;grid=old.grid;rings=np.asarray(old.rings)
        coords=retained.ring_columns(grid,rings,foot)
        radial=np.stack((np.cos(grid.u),np.sin(grid.u),np.zeros_like(grid.u)),axis=-1)
        rows=[]
        for trig in (np.cos,np.sin):
            weight=radial*(2*trig(2*grid.u)/(len(grid.u)*len(rings)))[:,None]
            rows.append(np.einsum('uc,rucj->j',weight,coords,optimize=False))
        rows=np.asarray(rows)
        actual=np.column_stack((signed,rows))
        check(rebuilt.shape==(2,1872) and signed.shape==(2,1869) and rows.shape==(2,3) and
              np.allclose(coords,columns[0,rings],rtol=2e-12,atol=2e-13) and
              np.allclose(rows,rebuilt[:,1869:],rtol=2e-12,atol=2e-13) and
              np.allclose(rebuilt[:,:1869],signed,rtol=2e-10,atol=2e-11) and np.array_equal(actual[:,:1869],signed),
              'Different retained equator rows or three independent ring observables')
        expected=[t['final']['projected_C_mm'],t['final']['projected_S_mm']]
        check(np.allclose(shell.natural_observables+actual@np.r_[x,np.zeros(3)],expected,rtol=2e-7,atol=2e-8),
              'Different signed C and S at the embedded parent')
        save(a.out/'retained_1869_ring_observables.json',dict(x=raw(x),retained_rows=raw(signed),
             difference_by_row=np.max(abs(rebuilt[:,:1869]-signed),axis=1).tolist(),
             native_new_rows=rebuilt[:,1869:].tolist(),direct_new_rows=rows.tolist(),joined=raw(actual)))
        return actual
    text=inspect.getsource(EMBED)
    begin='    shell.observables = np.asarray(obs)'
    stop='    shell.gauge = shell.pose_rows'
    check(text.count(begin)==text.count(stop)==1,'Changed shell coordinate embedding')
    body=text[:text.index(begin)]+'    shell.observables = finish(original,foot,shell,columns,np.asarray(obs))\n'+text[text.index(stop):]
    env=dict(EMBED.__globals__,finish=finish)
    exec(compile(body,str(HERE)+'::retained_equator','exec'),env)
    return env['augmented_shell'](sh,added)


MEASURE=owner.measure


def refine(a,p,source,ctrl,high,contract,guard,base_contact):
    from contact_H040_strain_peak_material_windows_4f20805d import JoinedWindows
    from contact_H080_fixed_free50_phase_K36_equilibrium_4f20805d import stationary_field
    t,ptr,x,d,arrays=source
    old=high.stream.old
    broad=high.stream.foot
    check(old.size==1863 and len(old.basis.extra)==27 and broad.size==6 and
          broad.patches==ptr['model_contract']['parent']['material_windows'] and
          base_contact.shell.size==old.size,'Different retained Fourier source or contact bands')
    added,sites=narrow(old,broad,t['face'])
    joined=JoinedWindows(broad,added)
    def expand(sh,_,new):
        check(sh is ctrl.shell and new is added,'Different shell or membrane columns')
        shell=observed_shell(a,sh,added,x,t)
        return shell,embedding.augmented_contact(base_contact,shell,joined)

    # Retain the original 512-point field correction and its deformed Hessian/Armijo checks.
    stop="    if terminal['stage']!='accepted source, independent rules and peaks':"
    dim='N==1863 and n==1857 and nf==0'
    solver=inspect.getsource(stationary_field)
    check(solver.count(stop)==1 and solver.count(dim)==1,'Changed original K36 field-correction interface')
    solver=solver.split(stop)[0].replace(dim,'N==1872 and n==1866 and nf==0')+'    return terminal\n'
    env=dict(stationary_field.__globals__)
    exec(compile(solver,str(HERE)+'::K36_next_source','exec'),env)
    correction=env['stationary_field']

    # Reuse the complete six-window source work, constraints, field readback and adjacent-quantity comparisons.
    # The retained shell has six more columns; this refinement has just three Cartesian coefficients.
    body=inspect.getsource(MEASURE)
    edits=[
        ('(1863,36,8,.8,27)','(1869,36,8,.8,33)'),
        ('W0.shape==(1863,1857) and A0.shape==(6,1863)','W0.shape==(1869,1863) and A0.shape==(6,1869)'),
        ('added,sites=peak_windows(bulk,t)','added,sites=extra_window'),
        ('shell=augmented_shell(bulk,added);cp=augmented_contact(ctrl.cp,shell,added)',
         'shell,cp=expand(bulk,ctrl.cp,added)'),
        ('np.arange(6)','np.arange(3)'),
        ('np.zeros((6,1857))','np.zeros((3,1863))'),
        ('np.zeros((6,6))','np.zeros((6,3))'),
        ('W.shape==(1869,1863) and H.shape==(1869,1869) and np.array_equal(W[:1863,:1857],W0)',
         'W.shape==(1872,1866) and H.shape==(1872,1872) and np.array_equal(W[:1869,:1863],W0)'),
        ('np.array_equal(H[:1863,:1863],H0)','np.array_equal(H[:1869,:1869],H0)'),
        ('z=np.r_[x,np.zeros(6)]','z=np.r_[x,np.zeros(3)]'),
        ('close(gc[:1863],arrays','close(gc[:1869],arrays'),
        ('close(gc[1863:],localg)','close(gc[1869:],localg)'),
        ('StreamedShell.__init__(self,bulk,sp,','StreamedShell.__init__(self,stream_bulk,sp,'),
        ('self.foot=added;self.size=1869','self.foot=stream_windows;self.size=1872'),
        ('allowed_dimensions=[1857,1863],physical_dimensions=[1863,1869]',
         'allowed_dimensions=[1863,1866],physical_dimensions=[1869,1872]'),
        ('close(start[1][:1857],pre[1])','close(start[1][:1863],pre[1])'),
        ('start[1][1857:].tolist()','start[1][1863:].tolist()'),
        ("native=dict(native,scope='Retained complete K36 natural matrix with six waist coefficients.')",
         "native=dict(native,scope='Retained K36 and both accepted membrane windows; added one half-radius support.')"),
        ("dest=a.out/'actual_50_membrane_displacement_comparison.json'",
         "dest=a.out/'out50_narrow_membrane_comparison.json'")]
    for before,after in edits:
        check(body.count(before)==1,'Different next-space interface: '+before)
        body=body.replace(before,after)
    scope=dict(MEASURE.__globals__,HERE=HERE,extra_window=(added,sites),expand=expand,
               stream_bulk=old,stream_windows=joined,correct=correction)
    exec(compile(body,str(HERE)+'::three_peak_coefficients','exec'),scope)
    return scope['measure'](a,p,source,ctrl,contract,high.stream.sp,guard)


def run(a):
    import contact_H040_M16_pressure_footprint_correct_4f20805d as blocks
    check(digest(a.plan)==a.plan_sha256,'Different signed narrow-window plan')
    p=json.loads(a.plan.read_bytes())
    check(all(digest(BASE/name)==sha for name,sha in p['operators'].items()),'Different K36 source implementation')
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    args=copy(a)
    args.out=a.grid_dir/'retained_1863'
    args.grid_dir=a.grid_dir/'retained_frame'
    args.out.mkdir(parents=True,exist_ok=True);args.grid_dir.mkdir(parents=True,exist_ok=True)
    (plan,h),(equator,e)=p['old_plan'],p['old_equator']
    args.plan,args.plan_sha256,args.equator,args.equator_sha256=BASE/plan,h,BASE/equator,e
    args.resume=None;args.resume_sha256=None;args.kernel_cache_mib=0.
    current=field(a,p,args.out)
    capture={}
    def restored(child,oldp,source,ctrl,co,sp,guard):
        capture['base_contact']=ctrl.cp
        return MEASURE(child,oldp,source,ctrl,co,sp,guard)
    class Measured(Exception):pass
    def use_accepted(folder,ctrl,rule,start,seed,origin,co,guard,build,oldface):
        check(origin==current[0]['origin'],'Different outgoing control')
        capture['result']=refine(a,p,current,ctrl,rule,co,guard,capture['base_contact'])
        raise Measured()
    saved=blocks.saved
    def restored_block(folder,identity,compute):
        if folder in (args.out/'new_material_work',args.out/'new_natural_frame'):
            def absent():raise ValueError('Original six-direction matrix or virtual work is missing')
            return saved(folder,identity,absent)
        return saved(folder,identity,compute)
    try:
        with patch.object(owner,'measure',restored),patch.object(owner,'correct',use_accepted),patch.object(blocks,'saved',restored_block):
            retained.run(args)
    except Measured:
        pass
    result=capture['result']
    return 0 if result['stage']=='adjacent displacement space measured' else 2


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for field_name in ('cache','grid-dir','out','plan'):parser.add_argument('--'+field_name,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True);parser.add_argument('--resume',type=Path);parser.add_argument('--resume-sha256')
    parser.add_argument('--minutes',type=float,default=268.);parser.add_argument('--tile-rings',type=int,default=4)
    parser.add_argument('--kernel-cache-mib',type=float,default=12000.)
    args=parser.parse_args()
    try:raise SystemExit(run(args))
    except Exception as exc:
        args.out.mkdir(parents=True,exist_ok=True)
        save(args.out/'failure_measured_middle_50.json',dict(type=type(exc).__name__,error=str(exc),trace=traceback.format_exc()[-5500:]))
        raise
