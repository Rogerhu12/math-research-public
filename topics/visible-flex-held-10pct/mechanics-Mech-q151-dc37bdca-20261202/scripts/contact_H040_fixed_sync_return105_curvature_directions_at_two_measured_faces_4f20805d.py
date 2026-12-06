"""Resolve the two measured return-105 surface strains with independent curvature directions."""
import argparse
from copy import copy
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import traceback
from types import FunctionType
from unittest.mock import patch
from zipfile import ZipFile

import numpy as np
import contact_H040_fixed_sync_return105_half_radius_at_both_measured_surface_extrema_4f20805d as retained

HERE=Path(__file__).resolve()
BASE,check,raw,save,digest=retained.BASE,retained.check,retained.raw,retained.save,retained.digest
prior=retained.prior
TRUE_TRANSLATE=retained.translated
TRUE_REFINE=retained.refine


def archived(a,p,folder):
    formal=retained.signed(p['receipt'])
    spec=formal['physical_archive']
    check(spec==p['archive'] and formal['physical_dimensions']==[645,651] and
          formal['allowed_dimensions']==[638,644] and formal['source_rule']=='g5t512',
          'Different 644-coordinate displacement source')
    path=a.grid_dir/'accepted_644.zip'
    if not path.is_file() or digest(path)!=spec['archive_sha256']:
        retained.received.transfer.archive_download(spec,path)
    check(path.stat().st_size==spec['archive_bytes'] and digest(path)==spec['archive_sha256'],'Different measured archive')
    with ZipFile(path) as z:
        def member(name):
            data=z.read(name)
            ref=p['members'][name]
            check(len(data)==ref['bytes'] and sha256(data).hexdigest()==ref['sha256'],'Different '+name)
            return data
        r=json.loads(member('actual_105_two_surface_extrema_comparison.json'))
        t=json.loads(member('peak_field/terminal.json'))
        ptr=json.loads(member('peak_field/progress.json'))
        check(t['stage']=='real source field' and r['stage']=='adjacent displacement space measured' and
              t['final']==ptr['observed']==r['current']==formal['current_response'] and
              r['current_face']==formal['current_face'] and r['parent']==ptr['model_contract']['parent'] and
              t['endpoint_sha256']==formal['endpoint'] and t['operator']==formal['operator'],
              'Different accepted return-105 field or surface peaks')
        for section in ('new_material_work','new_natural_frame'):
            name=section+'/identity.json'
            identity=json.loads(member(name))
            check(identity['owner']==r['parent'],'Different 644-coordinate retained virtual work or frame')
            root=folder/section
            root.mkdir(parents=True,exist_ok=True)
            (root/'identity.json').write_bytes(member(name))
            for entry in identity['arrays'].values():
                name=entry['path']
                check(not Path(name).is_absolute() and '..' not in Path(name).parts,'Unexpected retained array path')
                data=member(section+'/'+name)
                check(sha256(data).hexdigest()==entry['npz_sha256'],'Different retained array')
                dest=root/name
                dest.parent.mkdir(parents=True,exist_ok=True)
                dest.write_bytes(data)
        stname='peak_field/'+t['endpoint']
        check(p['members'][stname]['sha256']==t['endpoint_sha256'],'Different endpoint')
        with np.load(BytesIO(member(stname)),allow_pickle=False) as f:
            x,d=f['x'].copy(),f['d'].copy()
        check(x.shape==(651,) and d.shape==(2,) and not d.any() and
              (raw(x),raw(d))==(formal['x_sha256'],formal['d_sha256']),'Different held coefficients')
        forces={}
        for key,ref in t['gradient_arrays'].items():
            name='peak_field/'+ref['path']
            check(p['members'][name]['sha256']==ref['npz_sha256'],'Different accepted force member')
            with np.load(BytesIO(member(name)),allow_pickle=False) as f:
                g=f['values'].copy()
            check(list(g.shape)==ref['shape'] and raw(g)==ref['raw_sha256'],'Different force vector')
            forces[key]=g
    t['face']=r['current_face']
    return t,ptr,x,d,forces


def material_curvature(shell,x,old,face):
    from contact_readback_4f20805d import Sample
    from contact_material_footprint_ritz_4f20805d import Footprints
    from q151_ritz import forms
    from contact_H040_strain_peak_material_windows_4f20805d import PeakWindows

    class PrincipalWindows(PeakWindows):
        def scalar_jets(self,chart,q,u,side):
            original=Footprints.scalar_jets(self,chart,q,u,side)
            result=[]
            for i,p in enumerate(self.patches):
                aa,ab,bb=p['principal_quadratic_coefficients']
                xx,xy,yy=np.moveaxis(original[...,6*i+3:6*i+6],-1,0)
                result.append(aa*xx+ab*xy+bb*yy)
            return np.stack(result,axis=-1)

    rows=face['coordinates']
    peaks=[rows['exterior_min'],rows['interior_max']]
    check([v['strain'] for v in peaks]==[-.010235033629966323,.010211521471398305] and
          [(v['chart'],v['side']) for v in peaks]==[('shoulder',-1)]*2 and
          face['grid']==[48,512] and len(old.patches)==4,'Different signed extrema or retained windows')
    patches=[]
    witnesses=[]
    for i,p in enumerate(peaks):
        q,u=p['q'],p['u_rad']
        ref=old.patches[2+i]
        request=dict(label=('exterior' if i==0 else 'interior')+'_principal_curvature',
                     area_mm2=np.pi*ref['radius_mm']**2,
                     pressure_peak_material=dict(chart='shoulder',side=-1,q=q,u=u))
        window=Footprints.from_pressure(shell,[request],(1.,)).patches[0]
        check(np.isclose(window['radius_mm'],ref['radius_mm'],rtol=2e-15,atol=0),'Different measured width')
        s=Sample(shell,'shoulder',-1,np.array([q]),np.array([u]))
        a,b,_,_=forms(s.field.jets(x))
        e=np.asarray(s.components([(v-w)/2 for v,w in zip(a,s.a)]))
        k=np.asarray(s.components([v-w for v,w in zip(b,s.b)]))
        e00,e01,e11=(e+(-1 if i==0 else 1)*s.offset*k).reshape(3)
        ev,vec=np.linalg.eigh([[e00,e01],[e01,e11]])
        check(np.isclose(ev[i],p['strain'],atol=2e-11,rtol=2e-8),'Different signed face principal strain')
        v=vec[:,i]
        dq,du=float(s.t11.item()*v[0]),float(s.t21.item()*v[0]+s.t22.item()*v[1])
        aq,au,bb=window['g_sigma_sigma'],window['g_u_u'],window['g_sigma_u']
        sq=np.sqrt(aq)
        n=np.array([-sq*dq+(bb/sq)*du,np.sqrt(au-bb*bb/aq)*du])
        check(abs(float(n@n)-1)<1e-8,'Different reference material direction')
        nx,ny=n/np.linalg.norm(n)
        window['principal_quadratic_coefficients']=[float(nx*nx),float(2*nx*ny),float(ny*ny)]
        patches.append(window)
        witnesses.append(dict(face=p,eigenvalues=ev.tolist(),material_direction=n.tolist()))
    local=PrincipalWindows(patches)
    q=np.array([r['q'] for r in peaks])
    u=np.array([r['u_rad'] for r in peaks])
    jets=local.scalar_jets('shoulder',q,u,-1)
    check(jets.shape==(6,2,2) and np.linalg.matrix_rank(jets[3:].reshape(-1,2))==2 and
          np.max(abs(jets[:3]))<1.e-10,'Different value, gradient or curvature at either measured face extremum')
    return local,dict(signed_sites=witnesses,retained_surface_windows=old.patches[2:],
                      new_curvature_windows=local.patches,paired_material_jets=jets.tolist())


def same_field_sources(folder,ctrl,x,d,reference,build):
    from contact_H040_strain_peak_material_windows_4f20805d import compare
    dest=folder/'source_comparisons'
    dest.mkdir(parents=True,exist_ok=True)
    for order,nt,cap in ((3,512,16),(5,256,32)):
        rule=build(order,nt,cap,0.)
        try:
            tag=rule.name
            key=dict(operator=ctrl.operator_identity,x=raw(x),d=raw(d),rule=tag)
            name=dest/(key['operator']+'_'+tag+'_'+key['x']+'.npz')
            if name.is_file():
                with np.load(name,allow_pickle=False) as saved:
                    rec=json.loads(saved['metadata'].item())
                    gs=saved['gradient'].copy()
                check(rec['key']==key and raw(gs)==rec['gradient'],'Different saved same-field evaluation')
                rule.bind_signed(x,rec['shell_Nmm'],gs,rec['details'])
            _,gg,res=ctrl.read(rule,x,d)
            u,gs,details=rule(x)
            if not name.is_file():
                rec=dict(key=key,gradient=raw(gs),shell_Nmm=u,details=details)
                tmp=name.with_suffix('.tmp')
                with tmp.open('wb') as f:np.savez_compressed(f,metadata=json.dumps(rec,sort_keys=True),gradient=gs)
                tmp.replace(name)
            change={k:compare(reference[k],res[k],near_zero=k.endswith('_Nm')) for k in
                ('membrane_J','bending_J','shell_J','total_potential_J','contact_J','upper_drive_torque_Nm',
                 'lower_drive_torque_Nm','drive_torque_Nm','amplitude_ratio')}
            change['finger_N']=[compare(a,b) for a,b in zip(reference['finger_N'],res['finger_N'],strict=True)]
            change['quadrature_strain_extrema']={k:compare(reference['quadrature_strain_extrema'][k],val)
                for k,val in res['quadrature_strain_extrema'].items()}
            save(name.with_suffix('.json'),dict(key=key,actual=res,gradient=raw(gs),projected_force=raw(gg),
                                                stationary=bool(ctrl.allowed(res)),comparison=change))
        finally:rule.stream.close()


def next_space(a,p,state,ctrl,high,contract,guard,bare_contact):
    from contact_H040_strain_peak_material_windows_4f20805d import JoinedWindows
    from contact_footprint_shell_embedding_4f20805d import augmented_contact
    t,ptr,x,d,arrays=state
    base,old=high.stream.old,high.stream.foot
    check(base.size==639 and old.size==12 and old.added.patches==contract['parent']['material_windows'] and
          contract==ptr['model_contract'] and bare_contact.shell.size==base.size,'Different pressure-window predecessor')
    local,positions=material_curvature(ctrl.shell,x,old,t['face'])
    joined=JoinedWindows(old,local)
    row_function=TRUE_TRANSLATE(retained.ROWS,[
        ('np.arange(627);added=np.arange(627,639)','np.arange(645);added=np.arange(645,651)',1),
        ('(2,645)','(2,657)',1),('(2,639)','(2,651)',1),('x.shape==(639,)','x.shape==(651,)',1),
        ('[:,:639]','[:,:651]',5),('[:,639:]','[:,651:]',2),
        ('prior_627_columns','retained_645_columns',1),('added_phase_columns','six_surface_window_columns',1)])
    join=FunctionType(retained.JOIN.__code__,dict(retained.JOIN.__globals__,restore_rows=row_function),retained.JOIN.__name__)
    def expand(shell,foot):
        sh=join(a,shell,foot,x,t)
        return sh,augmented_contact(bare_contact,sh,joined)
    correct=TRUE_TRANSLATE(retained.CORRECT,[('N==645 and n==638','N==657 and n==650',1)])
    def solve(folder,control,rule,start,seed,origin,contract,guard,build,face):
        terminal=correct(folder,control,rule,start,seed,origin,contract,guard,build,face)
        if terminal['stage']=='real source field':
            with np.load(folder/terminal['endpoint'],allow_pickle=False) as st:
                xx,dd=st['x'].copy(),st['d'].copy()
            check(raw(xx)==terminal['final']['x_sha256'] and raw(dd)==terminal['final']['d_sha256'],
                  'Different new field for source comparisons')
            same_field_sources(folder,control,xx,dd,terminal['final'],build)
        return terminal
    measure=TRUE_TRANSLATE(retained.MEASURE,[
        ('(639,12,8,.4,27)','(651,12,8,.4,39)',1),
        ('W0.shape==(639,632) and A0.shape==(7,639)','W0.shape==(651,644) and A0.shape==(7,651)',1),
        ("[p['original_frame'][k] for k in ('A_sync','W_sync','H0')]","[contract[k] for k in ('A','W','H0')]",1),
        ('added,sites=peak_windows(bulk,t)','added,sites=additional',1),
        ('shell=joined_shell(a,bulk,added,x,t);cp=augmented_contact(ctrl.cp,shell,added)','shell,cp=expand(bulk,added)',1),
        ('np.zeros((6,632))','np.zeros((6,644))',1),
        ('W.shape==(645,638) and H.shape==(645,645) and np.array_equal(W[:639,:632],W0)',
         'W.shape==(657,650) and H.shape==(657,657) and np.array_equal(W[:651,:644],W0)',1),
        ('np.array_equal(H[:639,:639],H0)','np.array_equal(H[:651,:651],H0)',1),
        ('gc[:639]','gc[:651]',1),('gc[639:]','gc[651:]',1),
        ('StreamedShell.__init__(self,bulk,sp,','StreamedShell.__init__(self,stream_bulk,sp,',1),
        ('self.foot=added;self.size=645','self.foot=full_windows;self.size=657',1),
        ('allowed_dimensions=[632,638],physical_dimensions=[639,645]',
         'allowed_dimensions=[644,650],physical_dimensions=[651,657]',1),
        ('start[1][:632]','start[1][:644]',1),('start[1][632:]','start[1][644:]',1),
        ('actual_105_pressure_displacement_comparison.json','actual_105_principal_curvature_comparison.json',1),
        ('complete return-105 natural matrix with six waist coefficients',
         'complete 644-direction frame and its twelve prior displacement coefficients',1)],
         HERE=HERE,stream_bulk=base,full_windows=joined,additional=(local,positions),expand=expand,correct=solve)
    return measure(a,p,state,ctrl,contract,high.stream.sp,guard)


def run(a):
    check(digest(a.plan)==a.plan_sha256,'Different curvature-direction plan')
    p=json.loads(a.plan.read_bytes())
    check(all(digest(BASE/name)==sha for name,sha in p['operators'].items()),'Different material source operator')
    args=copy(a)
    args.out=a.grid_dir/'retained_644'
    args.grid_dir=a.grid_dir/'retained_frame_644'
    for path in (a.out,a.grid_dir,args.out,args.grid_dir):path.mkdir(parents=True,exist_ok=True)
    args.plan=BASE/p['parent_plan'][0];args.plan_sha256=p['parent_plan'][1]
    args.kernel_cache_mib=0.;args.resume=None;args.resume_sha256=None
    state=archived(a,p,args.out)
    observed={}
    def exact_surface(base,foot,face):
        from contact_H040_strain_peak_material_windows_4f20805d import PeakWindows
        owner=state[1]['model_contract']['parent']
        pts=owner['material_windows']
        check(len(pts)==2 and len(foot.patches)==2 and base.size==639 and
              [v['label'] for v in pts]==['exterior_surface','interior_surface'] and
              all(v['radius_to_equivalent_active_disk']==1.25 for v in pts),'Different retained surface windows')
        for item,key in zip(pts,('exterior_min','interior_max'),strict=True):
            q=face['coordinates'][key]
            check(item['source_peak']==dict(chart=q['chart'],side=q['side'],q=q['q'],u=q['u_rad']),
                  'Different retained surface-peak coordinates')
        return PeakWindows(pts),dict(original_644_material_windows=pts,source='signed operator')
    class Captured(Exception):pass
    def build_current(child,old_plan,old_state,ctrl,high,contract,guard,bare):
        import contact_H080_sync_return310_M24_pressure36_4f20805d as blocks
        import contact_H040_soft_free270_three_measured_peaks_next_displacement_space_4f20805d as restart
        FunctionType(restart.restore.__code__,dict(restart.restore.__globals__,HERE=HERE))(a,p)
        original=blocks.saved
        def saved(folder,owner,compute):
            if folder in (args.out/'new_material_work',args.out/'new_natural_frame'):
                check(owner==state[1]['model_contract']['parent'],'Different 644-coordinate natural or virtual-work owner')
                def absent():raise ValueError('Missing previously completed 644-coordinate source')
                return original(folder,owner,absent)
            return original(folder,owner,compute)
        def measured(folder,control,rule,start,seed,origin,co,unused_guard,build,face):
            t,ptr,x,d,arrays=state
            check(origin==t['origin'] and co==ptr['model_contract'] and control.operator_identity==t['operator']
                  and [raw(v) for v in (control.A,control.W,control.shell._reference)]==
                  [co[k] for k in ('A','W','H0')],'Different parent control or material matrix')
            rule.bind_signed(x,1000*t['final']['shell_J'],arrays['shell_gradient'],
                             {k:t['final'][k] for k in prior.PARTS})
            current=control.read(rule,x,d)
            check(control.allowed(current[2]) and np.allclose(current[1],arrays['projected_total'],rtol=2e-7,atol=2e-8),
                  'Different 644-coordinate force')
            same_field_sources(a.out/'peak_field',control,x,d,t['final'],build)
            observed['result']=next_space(a,p,state,control,rule,co,guard,bare)
            raise Captured()
        def select(fn,edits,**bindings):
            return measured if fn is retained.CORRECT else TRUE_TRANSLATE(fn,edits,**bindings)
        with patch.object(blocks,'saved',saved),patch.object(retained,'surface_windows',exact_surface),patch.object(retained,'translated',select):
            return TRUE_REFINE(child,old_plan,old_state,ctrl,high,contract,guard,bare)
    try:
        with patch.object(retained,'refine',build_current):retained.run(args)
    except Captured:
        pass
    return 0 if observed['result']['stage']=='adjacent displacement space measured' else 2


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
        save(a.out/'failure_return105_curvature_fields.json',dict(type=type(exc).__name__,error=str(exc),
             trace=traceback.format_exc()[-6000:]))
        raise
