"""Continue the two exact registered H080 parent fields after measured same-point force replay."""
import argparse
from hashlib import sha256
from io import BytesIO
import inspect
import json
import math
import os
from pathlib import Path
import re
import sys
import traceback
from unittest.mock import patch

DISPATCH={'OPENBLAS_CORETYPE':'Zen','OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1','MKL_NUM_THREADS':'1',
          'BLIS_NUM_THREADS':'1','NPY_DISABLE_CPU_FEATURES':'AVX512F,AVX512CD,AVX512_SKX,AVX512_CLX,AVX512_CNL,AVX512_ICL,AVX512_SPR'}
if __name__=='__main__' and any(os.environ.get(k)!=v for k,v in DISPATCH.items()):
    env=os.environ.copy()
    env.update(DISPATCH)
    os.execve(sys.executable,[sys.executable,str(Path(__file__).resolve()),*sys.argv[1:]],env)
import numpy as np
import contact_H080_neighbour_registered_coordinate_inputs_4f20805d as io

HERE=Path(__file__).resolve()
ORIGINAL=['scripts/contact_H080_soft_neighbour_equilibrium_in_explicit_physical_coordinates_4f20805d.py',
          '94635f17e070d51e985b8bba8cfce8f8b8d6e3703af5b930b636c326c6f64cd9']
ORIGINAL_IO=['scripts/contact_H080_neighbour_registered_coordinate_inputs_4f20805d.py',
             '275514a65ad04711b3a9e025c6cc21c9124acab07fe74a9571d9b1330c1d4db2']
EVIDENCE_READER=['scripts/read_H080_neighbour_forces_saved_before_the_replay_JSON_stop_4f20805d.py',
                'c8c6082b7145ec6ee3e0b3d22191fa77117ee38def5cb0d724f346153a4aa039']
POLICY='q151-exact-registered-H080-parent-replay-v1'
EXTRA='same_point_recovery'
SEED='search/registered_parent_replay_input'
REPLAYS='search/registered_parent_replays'
EXPECTED={
    265:dict(state='7b3e92beb2e325829a0d26187a732e3b2715e2a4bc263ac34465fff4100ab9c3',done=1962,
             readback='a2c50eecaa51357f7d013316df0abf5a1052895f5e2fe2fdaeebf81863699230',
             replay='23900ec8701288cf4b29b4a1ce3c1917b3105529bd592cc3da6dfbf5c62f3147'),
    275:dict(state='562b68a7b8753b48f06d03fb1f90c256c046fe45061b858dcbc42890c7fbb6b3',done=1567,
             readback='c3f4f7cdaa60f6482926dee1f4e1e9b07fda6fff4ff6d832c4fa07b270a17a81',
             replay='0d9d8b1eee543f313d4e0c110f4ee9a03619a4c41084867a29aca8666ff72b02')}
RESTORE_BLOCK="""            energy,g,observed,physical,fingers,_,_=measure(ctrl,high,oracle,x,d)
            io.require(observed['physical_total']==m['observed']['physical_total'] and
                       observed['travel_total']==m['observed']['travel_total'] and
                       energy/1000==m['observed']['total_potential_J'],'Different live physical state')"""
REPLACEMENT="""            energy,g,observed,physical,fingers,_,_=registered_measure(
                ctrl,high,oracle,x,d,folder,ptr,m)"""


def raw(a):
    return sha256(np.ascontiguousarray(a).tobytes()).hexdigest()


def plain(value):
    if isinstance(value,np.generic):
        return value.item()
    if isinstance(value,dict):
        return {str(k):plain(v) for k,v in value.items()}
    if isinstance(value,(tuple,list)):
        return [plain(v) for v in value]
    return value


def signature(root,path):
    return [path.relative_to(root).as_posix(),path.stat().st_size,io.digest(path)]


def arrays(path):
    with np.load(path,allow_pickle=False) as f:
        return {k:f[k].copy() for k in f.files}


def norm2(a):
    return math.sqrt(math.fsum(float(v)*float(v) for v in np.ravel(a)))


def norminf(a):
    return float(np.max(np.abs(a))) if np.size(a) else 0.


def vector_comparison(saved,live,measured,scale_inf,scale_l2):
    difference=live-saved
    eps=np.finfo(float).eps
    limit_inf=max(4.*float(measured['maximum_absolute']),8.*eps*scale_inf)
    limit_l2=max(4.*float(measured['l2_absolute']),8.*eps*scale_l2)
    maximum,length=norminf(difference),norm2(difference)
    return dict(saved_raw=raw(saved),live_raw=raw(live),maximum_absolute=maximum,l2_absolute=length,
                whole_vector_scale_inf=float(scale_inf),whole_vector_scale_l2=float(scale_l2),
                maximum_absolute_allowance=limit_inf,l2_allowance=limit_l2,
                measured_same_point_maximum=float(measured['maximum_absolute']),
                measured_same_point_l2=float(measured['l2_absolute']),
                compatible=bool(maximum<=limit_inf and length<=limit_l2),
                interpretation='Numerical same-point comparison, not an equilibrium tolerance or interval proof')


def energy_comparison(observed,live,repeated):
    saved=float(observed['total_potential_J'])*1000.
    e,e2=float(live[0]),float(repeated[0])
    scale=sum(abs(float(ob[k])*1000.) for ob in (observed,live[2])
              for k in ('shell_J','contact_J','finger_J'))
    allowance=8.*np.finfo(float).eps*max(np.finfo(float).tiny,scale)
    return dict(saved_total_potential_J=float(observed['total_potential_J']),
                saved_J_converted_to_Nmm=saved,live_Nmm=e,repeated_Nmm=e2,
                live_J=float(live[2]['total_potential_J']),repeated_J=float(repeated[2]['total_potential_J']),
                ordinary_difference_Nmm=e-saved,relative_to_saved_total=abs(e-saved)/max(abs(saved),np.finfo(float).tiny),
                absolute_term_scale_Nmm=scale,allowance_Nmm=allowance,
                repeated_exact=bool(e==e2 and live[2]['total_potential_J']==repeated[2]['total_potential_J']),
                compatible=bool(np.isfinite([saved,e,e2]).all() and abs(e-saved)<=allowance),
                prior_diagnostic_energy=None,paired_work_Nmm=None,
                source='Two actual original measure/LoadedControl.read calls with the already bound shell')


def settings(p):
    io.require(p['degree'] in EXPECTED and p[EXTRA]['schema']==POLICY and io.module(ORIGINAL_IO) is io,
               'Different registered-parent replay request')
    s=p[EXTRA]
    base=io.doc(s['original_plan'])
    io.require(base['entry']==ORIGINAL and base['degree']==p['degree'] and base['continued'] is not None,
               'Different original continuation request')
    excluded={'entry','continued','fixed_sources',EXTRA}
    io.require({k:v for k,v in p.items() if k not in excluded}==
               {k:v for k,v in base.items() if k not in excluded},'Different physical computation contract')
    n=len(base['fixed_sources'])
    io.require(p['fixed_sources'][:n]==base['fixed_sources'] and len(p['fixed_sources'])==n+5,
               'Different original fixed scientific inputs')
    refs=[s[k] for k in ('original_plan','anchor_readback','anchor_material','replay_readback','delivery_receipt')]
    io.require({(r['path'],r['sha256']) for r in p['fixed_sources'][n:]}=={tuple(r) for r in refs},
               'Different additional replay-evidence sources')
    prior=io.doc(s['anchor_readback'])
    evidence=io.doc(s['replay_readback'])
    receipt=io.doc(s['delivery_receipt'])
    expected=EXPECTED[p['degree']]
    cur=prior['current']
    io.require(s['anchor_readback'][1]==expected['readback'] and s['replay_readback'][1]==expected['replay'] and
               cur['accepted_new_steps']==1 and cur['source'][2]==expected['state'] and
               prior['archive_read_complete'] is True and prior['physical']==base['continued']['plan'] and
               prior['physical_job']==base['continued']['job'] and prior['original_archive']==base['continued']['archive']
               and base['continued']['readback']==s['anchor_readback'],'Different original one-step parent')
    binding=evidence['source_binding']
    io.require(evidence['entry']==EVIDENCE_READER and evidence['degree']==p['degree'] and
               evidence['physical_plan']==s['original_plan'] and evidence['saved_readback']==s['anchor_readback'] and
               binding['saved_raw_bindings_verified'] is True and
               binding['original_state_container_registration']==cur['source'] and
               binding['original_archive']==prior['original_archive'] and
               all(v['bytes_equal'] for v in evidence['repeated_live_evaluation'].values()) and
               evidence['energy_comparison'] is None,'Different measured replay evidence')
    copied=[r for r in receipt['members'] if r['sha256']==s['replay_readback'][1]]
    io.require(len(copied)==1 and copied[0]['member']=='H080_neighbour_saved_same_point_force_array_readback.json'
               and receipt['byte_identical'] is True and
               receipt['registered_original_request']['entry']==EVIDENCE_READER and
               receipt['registered_original_request']['plan']==evidence['request'],
               'Different literal delivery of the original force readback')
    page=io.doc(s['anchor_material'])
    matches=[r for r in page['records'] if r['member'][0]=='search/step_0001/group_000/work.npz']
    io.require(len(matches)==1,'Missing registered original partial work')
    pending=matches[0]
    io.require(pending['done']==expected['done'] and pending['total']==4436 and
               pending['owner']['parent']==cur['source'][2] and pending['owner']['index']==1 and
               pending['owner']['operator']==cur['actual']['operator_identity'] and
               pending['owner']['alphas']==[1.,.5] and len(pending['owner']['points'])==2 and
               set(pending['payload'])=={'G','U','area','hi','lo','valid','work'},
               'Different original partial-work coordinates')
    rows=[r for r in prior['material'] if r[0]==s['anchor_material'][0].rsplit('/',1)[1]]
    io.require(len(rows)==1 and rows[0][2]==s['anchor_material'][1],'Unregistered original material page')
    return base,prior,evidence,pending


def verify_work(data,pending):
    m=json.loads(data['metadata'].item())
    io.require(m['done']==pending['done'] and m['identity']['schedule_length']==pending['total'] and
               m['identity']['group']==pending['owner'] and m['identity']['paired']['group']==pending['owner'] and
               m['payload']==pending['payload'] and all(raw(data[k])==h for k,h in pending['payload'].items()),
               'Different protected original material payload')
    return m


def verify_direction(data,prior,pending):
    m=json.loads(data['metadata'].item())
    cur=prior['current']
    expected=dict(state=cur['source'][2],operator=cur['actual']['operator_identity'],
                  physical=cur['actual']['physical_total'],fingers=cur['actual']['travel_total'],index=1)
    io.require(set(m['owner'])==set(expected)|{'gradient'} and
               {k:m['owner'][k] for k in expected}==expected and
               re.fullmatch('[0-9a-f]{64}',m['owner']['gradient']) is not None and
               data['delta'].shape==(3023,) and data['displacement'].shape==(3027,) and
               raw(data['delta'])==m['delta']==pending['owner']['direction'] and
               raw(data['displacement'])==m['physical_displacement'] and m['slope_Nmm']<0,
               'Different archived original direction or its saved owner')
    return m


class ParentReplay:
    def __init__(self,a,p,original,original_restore):
        self.a,self.p,self.original,self.original_restore=a,p,original,original_restore
        self.original_search=original.search
        self.original_direction=original.direction_at
        self.base,self.prior,self.evidence,self.pending=settings(p)
        self.state=self.prior['current']['source'][2]
        self.active=None
        self.here=a.out/REPLAYS/(os.environ['GITHUB_RUN_ID']+'_'+os.environ['GITHUB_RUN_ATTEMPT'])

    def restore(self,p,a,transport):
        old=p['continued']
        io.require(old is not None,'Missing real continued coordinate archive')
        q=io.doc(old['plan'])
        if q['entry']==ORIGINAL:
            io.require(old==self.base['continued'],'Different original first replay parent')
            self.original_restore(self.base,a,transport)
        else:
            io.require(q['entry']==p['entry'] and q.get(EXTRA)==p[EXTRA],'Different later replay producer')
            self.original_restore(p,a,transport)
        self.protect_original_input()

    def protect_original_input(self):
        root=self.a.out
        seed=root/SEED
        register=seed/'registration.json'
        expected=dict(policy=self.p[EXTRA],original_archive=self.prior['original_archive'],
                      original_state=self.prior['current']['source'],original_work=self.pending)
        old_work=root/io.safe(self.pending['member'][0])
        old_direction=root/'search/directions/1.npz'
        if not register.exists():
            io.require(signature(root,old_work)==self.pending['member'],'Different first restored original partial work')
            verify_work(arrays(old_work),self.pending)
            verify_direction(arrays(old_direction),self.prior,self.pending)
            for source,name in ((old_work,'original_work.npz'),(old_direction,'original_direction.npz')):
                io.write(seed/name,source.read_bytes())
            expected['direction']=signature(root,seed/'original_direction.npz')
            expected['work']=signature(root,seed/'original_work.npz')
            io.save(register,expected)
        record=json.loads(register.read_bytes())
        io.require({k:record[k] for k in ('policy','original_archive','original_state','original_work')}==
                   {k:expected[k] for k in ('policy','original_archive','original_state','original_work')},
                   'Different protected replay input provenance')
        for key,name in (('direction','original_direction.npz'),('work','original_work.npz')):
            io.require(signature(root,seed/name)==record[key],'Different protected '+key)
        io.require(record['work'][1:]==self.pending['member'][1:] and
                   (seed/'original_direction.npz').read_bytes()==old_direction.read_bytes(),
                   'Changed retained original direction')
        verify_work(arrays(seed/'original_work.npz'),self.pending)
        verify_direction(arrays(seed/'original_direction.npz'),self.prior,self.pending)
        state=root/io.safe(self.prior['current']['source'][0])
        io.require(signature(root,state)==self.prior['current']['source'],'Changed original accepted parent bytes')
        now=arrays(old_work)
        nm=json.loads(now['metadata'].item())
        io.require(nm['identity']['group']==self.pending['owner'] and
                   self.pending['done']<=nm['done']<=self.pending['total'] and
                   all(raw(now[k])==h for k,h in nm['payload'].items()),
                   'Different continued original material group')
        self.seed=record


    def measure(self,ctrl,high,oracle,x,d,folder,ptr,m):
        if ptr['sha256']!=self.state:
            actual=self.original.measure(ctrl,high,oracle,x,d)
            io.require(actual[2]['physical_total']==m['observed']['physical_total'] and
                       actual[2]['travel_total']==m['observed']['travel_total'] and
                       actual[0]/1000==m['observed']['total_potential_J'],'Different live physical state')
            return actual
        source=self.a.out/io.safe(self.prior['current']['source'][0])
        saved=arrays(source)
        cur=self.prior['current']
        frame=json.loads((self.a.out/'coordinates/frame.json').read_bytes())
        keys=('A','H0','Q','operator','physical_rows','allowed_columns')
        io.require(all(frame[k]==self.prior['coordinates'][k] for k in keys) and
                   raw(ctrl.W)==frame['Q'] and ctrl.operator_identity==frame['operator'] and
                   [raw(x),raw(d),raw(saved['gs'])]==[cur['x'],cur['d'],cur['shell_gradient']] and
                   m['observed']==cur['actual'] and ptr['index']==1 and ctrl.stiffness==1.,
                   'Different registered same-point replay field or coordinates')
        expected=self.evidence['source_binding']['expected_saved_raw']
        mapping={'x':'x','d':'d','shell_gradient':'gs','saved_contact':'gc',
                 'saved_physical':'physical','saved_travel':'travel'}
        io.require(all(raw(saved[key])==expected[name] for name,key in mapping.items()) and
                   raw(saved['gs']+saved['gc'])==raw(saved['physical']) and
                   raw(saved['gd']+ctrl.stiffness*d)==raw(saved['travel']),
                   'Different original same-point force arrays')
        before=high.traversals
        live=self.original.measure(ctrl,high,oracle,x,d)
        repeated=self.original.measure(ctrl,high,oracle,x,d)
        after=high.traversals
        difference=live[3]-saved['physical']
        travel_difference=live[4]-saved['travel']
        projected=np.r_[ctrl.W.T@difference,travel_difference]
        data={k:saved[k] for k in ('x','d','gs','gc','gd','physical','travel')}
        data['projected_difference']=projected
        for label,actual in (('live',live),('repeated',repeated)):
            for key,value in actual[6].items():
                data[label+'_'+key]=value
            data[label+'_projected']=actual[1]
            data[label+'_shell_gradient']=actual[5][2]
        member=self.here/'forces.npz'
        buffer=BytesIO()
        np.savez_compressed(buffer,**data)
        io.write(member,buffer.getvalue())
        contact_scale_inf=max(norminf(saved['gc']),norminf(live[6]['contact']))
        contact_scale_l2=max(norm2(saved['gc']),norm2(live[6]['contact']))
        compare={
            'contact':vector_comparison(saved['gc'],live[6]['contact'],self.evidence['differences']['contact'],
                                        contact_scale_inf,contact_scale_l2),
            'physical':vector_comparison(saved['physical'],live[3],self.evidence['differences']['physical'],
                                         norminf(saved['gs'])+contact_scale_inf,norm2(saved['gs'])+contact_scale_l2)}
        repeat={key:raw(live[6][key])==raw(repeated[6][key]) for key in live[6]}
        repeat['projected']=raw(live[1])==raw(repeated[1])
        energies=energy_comparison(m['observed'],live,repeated)
        projected_allowance=4*np.finfo(float).eps*ctrl.W.shape[0]*(np.abs(ctrl.W).T@np.abs(difference))
        delta_bound=oracle.evaluate(difference,travel_difference)
        checks=dict(material_traversals_unchanged=after==before,
                    saved_shell_unchanged=raw(live[5][2])==raw(saved['gs'])==raw(repeated[5][2]),
                    travel_total_exact=raw(live[4])==raw(saved['travel']),
                    contact_travel_exact=raw(live[6]['contact_travel'])==raw(saved['gd']),
                    replay_repeated_exact=all(repeat.values()),
                    contact_compatible=compare['contact']['compatible'],physical_compatible=compare['physical']['compatible'],
                    energy_compatible=energies['compatible'],energy_repeat_exact=energies['repeated_exact'],
                    original_pose=bool(live[2]['proper_pose'] and live[2]['constraint_residual']<1e-7),
                    same_operator=live[2]['operator_identity']==frame['operator'])
        report=dict(schema=POLICY,entry=[HERE.relative_to(io.BASE).as_posix(),io.digest(HERE)],
                    producer=json.loads((self.a.out/io.ORIGIN).read_bytes()),policy=self.p[EXTRA],
                    anchor_state=cur['source'],coordinates={k:frame[k] for k in keys},
                    saved_observation=m['observed'],live_observation=live[2],repeated_observation=repeated[2],
                    forces=signature(self.a.out,member),force_payload={k:raw(v) for k,v in data.items()},
                    comparison=compare,energy=energies,repeated=repeat,checks=checks,
                    material_traversals=after-before,
                    projected_force_difference=dict(sha256=raw(projected),infinity_norm=norminf(projected),
                        l2=norm2(projected),dot_allowance_inf=norminf(projected_allowance)),
                    original_scale_difference=delta_bound,qualified=bool(all(checks.values())),
                    saved_arrays_replaced=False,new_scientific_gate=False,
                    original_trial_acceptance_unchanged=True)
        io.save(self.here/'readback.json',plain(report))
        io.require(report['qualified'],'Registered same-point replay did not satisfy the measured recovery comparison')
        self.active=(live,report)
        return live

    def direction(self,ctrl,g,physical,fingers,folder,ptr,m,guard):
        if ptr['sha256']!=self.state:
            return self.original_direction(ctrl,g,physical,fingers,folder,ptr,m,guard)
        io.require(self.active is not None,'Original direction used without same-point replay')
        source=self.a.out/SEED/'original_direction.npz'
        data=arrays(source)
        rec=verify_direction(data,self.prior,self.pending)
        delta,disp=data['delta'],data['displacement']
        name=folder/'directions/1.npz'
        io.require(name.read_bytes()==source.read_bytes(),'Changed pending direction bytes')
        current_points=[ctrl.trial(self.active[0][5][0],self.active[0][5][1],t*delta)
                        for t in self.pending['owner']['alphas']]
        points=[[raw(xx),raw(dd)] for xx,dd in current_points]
        dcheck=ctrl.W@delta[:-2]
        allowance=4*np.finfo(float).eps*ctrl.W.shape[1]*(np.abs(ctrl.W)@np.abs(delta[:-2]))+np.finfo(float).tiny
        saved=arrays(self.a.out/io.safe(self.prior['current']['source'][0]))
        archived_slope=float(saved['physical']@disp+saved['travel']@delta[-2:])
        live_slope=float(physical@disp+fingers@delta[-2:])
        roundoff=4*np.finfo(float).eps*len(disp)*(np.abs(saved['physical'])@np.abs(disp)+
                                                            np.abs(saved['travel'])@np.abs(delta[-2:]))
        shift=float((physical-saved['physical'])@disp+(fingers-saved['travel'])@delta[-2:])
        checks=dict(points_exact=points==self.pending['owner']['points'],
                    original_displacement=bool(np.all(np.abs(dcheck-disp)<=allowance)),
                    original_slope=bool(abs(archived_slope-rec['slope_Nmm'])<=roundoff+np.finfo(float).tiny),
                    live_descent=bool(np.isfinite(live_slope) and live_slope<0))
        report=dict(schema=POLICY,anchor_state=self.prior['current']['source'],direction=signature(self.a.out,name),
                    original_owner=rec['owner'],live_owner=dict(state=ptr['sha256'],operator=ctrl.operator_identity,
                        gradient=raw(g),physical=raw(physical),fingers=raw(fingers),index=ptr['index']),
                    points=points,original_slope_Nmm=rec['slope_Nmm'],saved_dot_Nmm=archived_slope,
                    live_dot_Nmm=live_slope,delta_dot_Nmm=shift,saved_dot_allowance_Nmm=float(roundoff),
                    original_direction_and_Armijo_slope_retained=True,checks=checks,
                    original_pending=self.pending,protected_input=self.seed,qualified=bool(all(checks.values())))
        io.save(self.here/'direction.json',plain(report))
        io.require(report['qualified'],'Different original pending direction or current replay descent')
        return delta,rec

    def search(self,a,p,case,initial,ctrl,oracle,make,guard):
        source=inspect.getsource(self.original_search)
        io.require(source.count(RESTORE_BLOCK)==1,'Different original restoration boundary')
        scope=dict(self.original_search.__globals__,registered_measure=self.measure,direction_at=self.direction)
        exec(compile(source.replace(RESTORE_BLOCK,REPLACEMENT),str(HERE)+'::original_paired_search','exec'),scope)
        return scope['search'](a,p,case,initial,ctrl,oracle,make,guard)


def run(a):
    request=[a.plan.resolve().relative_to(io.BASE).as_posix(),a.plan_sha256]
    p=io.doc(request)
    io.FIXED={row['path']:row for row in p['fixed_sources']}
    io.CACHE=a.grid_dir/'fixed_source'
    io.require(p['entry']==[HERE.relative_to(io.BASE).as_posix(),io.digest(HERE)] and a.minutes==270,
               'Different replay continuation producer')
    original=io.module(ORIGINAL)
    io.require(original.DISPATCH==DISPATCH,'Different original numerical dispatch')
    recovery=ParentReplay(a,p,original,io.restore)
    with patch.object(io,'restore',recovery.restore),patch.object(original,'search',recovery.search),patch.object(original,'HERE',HERE):
        return original.run(a)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('plan','cache','grid-dir','out'):
        parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    parser.add_argument('--minutes',type=float,default=270.)
    a=parser.parse_args()
    try:
        sys.exit(run(a))
    except Exception as error:
        io.save(a.out/'H080_neighbour_coordinates_stop.json',
                dict(type=type(error).__name__,error=str(error),trace=traceback.format_exc()[-4500:]))
        raise
