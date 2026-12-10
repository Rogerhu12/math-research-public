"""Resume signed paired work after measuring the exact accepted parent twice."""
import argparse
from hashlib import sha256
from io import BytesIO
import json
import os
from pathlib import Path
import re
import sys
from unittest.mock import patch

DISPATCH={'OPENBLAS_CORETYPE':'Zen','OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1','MKL_NUM_THREADS':'1',
          'BLIS_NUM_THREADS':'1','NPY_DISABLE_CPU_FEATURES':'AVX512F,AVX512CD,AVX512_SKX,AVX512_CLX,AVX512_CNL,AVX512_ICL,AVX512_SPR'}
if __name__=='__main__' and any(os.environ.get(k)!=v for k,v in DISPATCH.items()):
    env=os.environ.copy()
    env.update(DISPATCH)
    os.execve(sys.executable,[sys.executable,str(Path(__file__).resolve()),*sys.argv[1:]],env)
import numpy as np
import contact_H080_neighbour_registered_coordinate_inputs_4f20805d as io

import contact_H080_neighbours_continue_the_exact_parent_after_measured_force_replay_4f20805d as previous

HERE = Path(__file__).resolve()
PARENT = ["scripts/contact_H080_neighbours_continue_the_exact_parent_after_measured_force_replay_4f20805d.py","8bdf61e0efebb4d301b05e190cbe98db30e3eb4bb84879fc970ca7817dd8ef51"]
ORIGINAL = previous.ORIGINAL
POLICY = 'q151-H080-registered-accepted-parent-replay-v2'
EXTRA = 'registered_accepted_parent'
SEED = 'search/registered_second_parent_inputs'
REPLAYS = 'search/registered_second_parent_replays'
INDEX = 2
SPECS = {265: ["parameters/H080_free265_registered_second_parent_after_the_live_replay_stop_4f20805d.json","134fb5e3728ce4777e95a811bc483dd787e271c23d64de12e8da57e0b25da066"],
         275: ["parameters/H080_free275_registered_second_parent_after_the_live_replay_stop_4f20805d.json","036af4d8bf2da56bead947228a8189038dc53b3a27b3b46ea2ecae848ae0de1d"]}
raw, plain, arrays = previous.raw, previous.plain, previous.arrays
norminf, norm2 = previous.norminf, previous.norm2
signature = previous.signature
energy_comparison = previous.energy_comparison
verify_work = previous.verify_work


def vector_comparison(saved, live, measured, scale_inf, scale_l2):
    io.require(measured is None, 'Unexpected empirical allowance on the second parent')
    # The original vector comparison uses max(4*empirical, 8*eps*scale).
    # This parent has no independent empirical allowance.
    item = previous.vector_comparison(saved, live, {'maximum_absolute': 0., 'l2_absolute': 0.},
                                      scale_inf, scale_l2)
    item.update(measured_same_point_maximum=None, measured_same_point_l2=None,
                reference='Original 8-eps summand-scale allowance only')
    return item


def settings(p):
    degree = p['degree']
    io.require(degree in SPECS and p[EXTRA] == SPECS[degree] and io.module(PARENT) is previous,
               'Different degree, physical replay source or signed second parent')
    spec = io.doc(p[EXTRA])
    base = io.doc(spec['failed_request'])
    io.require(spec['schema'] == POLICY and spec['degree'] == degree and spec['index'] == INDEX and
               base['entry'] == PARENT and base['degree'] == degree, 'Different accepted-parent input')
    excluded = {'entry', 'continued', 'fixed_sources', EXTRA}
    io.require({k:v for k,v in p.items() if k not in excluded} ==
               {k:v for k,v in base.items() if k not in excluded}, 'Different physical computation contract')
    n = len(base['fixed_sources'])
    additional = [p[EXTRA], spec['failed_request'], spec['failed_manifest'], spec['failed_stop'],
                  spec['accepted_readback'], spec['material_readback']]
    io.require(p['fixed_sources'][:n] == base['fixed_sources'] and len(p['fixed_sources']) == n+len(additional)
               and {(r['path'],r['sha256']) for r in p['fixed_sources'][n:]} == {tuple(r) for r in additional},
               'Different registered accepted-parent sources')
    previous.settings(base)
    manifest = io.doc(spec['failed_manifest'])
    stop = io.doc(spec['failed_stop'])
    failed = spec['failed_archive']
    io.require((int(manifest['run_id']), manifest['source_sha'], manifest['case'], manifest['solver_step'],
                manifest['script_sha256']) == (failed['run_id'], failed['source_commit'], manifest['job']['name'],
                                                'failure', PARENT[1]) and
               failed['archive_name'] == 'q151-extension-%s-%s-%s' %
                 (manifest['run_id'], manifest['attempt'], manifest['case']) and
               manifest['job']['args'][:4] == ['--plan', '{task}/'+spec['failed_request'][0],
                                              '--plan-sha256', spec['failed_request'][1]] and
               stop['error'] == 'Different live physical state' and
               manifest['outputs']['H080_neighbour_coordinates_stop.json']['sha256'] == spec['failed_stop'][1],
               'Different actual recovery stop or producer')
    prior = io.doc(spec['accepted_readback'])
    old = base['continued']
    cur = prior['current']
    io.require(old['readback'] == spec['accepted_readback'] and prior['archive_read_complete'] is True and
               (prior['physical'], prior['physical_job'], prior['original_archive']) ==
               (old['plan'], old['job'], old['archive']) and
               cur['accepted_new_steps'] == INDEX and cur['source'] == spec['state'] and
               prior['same_point_recovery']['qualified_replays'] >= 1, 'Different accepted physical state')
    page_ref = spec['material_readback']
    rows = [r for r in prior['material'] if r[0] == page_ref[0].rsplit('/', 1)[-1] and r[2] == page_ref[1]]
    io.require(len(rows) == 1, 'Material work is not registered by the accepted readback')
    rows = [r for r in io.doc(page_ref)['records'] if r['member'] == spec['work']]
    io.require(len(rows) == 1, 'Different saved paired material')
    pending = rows[0]
    owner = pending['owner']
    io.require(spec['direction'][0] == 'search/directions/2.npz' and
               spec['work'][0] == 'search/step_0002/group_000/work.npz' and
               (pending['done'], pending['total']) == (spec['done'], 4436) and 0 < pending['done'] < 4436 and
               owner['index'] == INDEX and owner['parent'] == cur['source'][2] and
               owner['operator'] == cur['actual']['operator_identity'] and owner['alphas'] == [1., .5] and
               len(owner['points']) == 2, 'Different unfinished paired evaluation')
    for key in ('state','direction','work'):
        name, size, digest = spec[key]
        member = manifest['outputs'][name]
        io.require((member['bytes'],member['sha256']) == (size,digest), 'Different retained '+key)
    values = manifest['outputs'][spec['state'][0]]['npy_raw_payload_sha256']
    binding = dict(x=values['x.npy'], d=values['d.npy'], shell_gradient=values['gs.npy'],
                   saved_contact=values['gc.npy'], saved_physical=values['physical.npy'],
                   saved_travel=values['travel.npy'], saved_contact_travel=values['gd.npy'])
    io.require((binding['x'],binding['d'],binding['shell_gradient']) == (cur['x'],cur['d'],cur['shell_gradient'])
               and (binding['saved_contact'],binding['saved_physical'],binding['saved_travel']) ==
               tuple(cur['actual'][k] for k in ('contact_gradient','physical_total','travel_total')),
               'Different saved force identity across the two actual archives')
    evidence = dict(source_binding=dict(expected_saved_raw=binding), differences=dict(contact=None,physical=None))
    return base, prior, evidence, pending


def verify_direction(data,prior,pending):
    m=json.loads(data['metadata'].item())
    cur=prior['current']
    expected=dict(state=cur['source'][2],operator=cur['actual']['operator_identity'],
                  physical=cur['actual']['physical_total'],fingers=cur['actual']['travel_total'],index=INDEX)
    io.require(set(m['owner'])==set(expected)|{'gradient'} and
               {k:m['owner'][k] for k in expected}==expected and
               re.fullmatch('[0-9a-f]{64}',m['owner']['gradient']) is not None and
               data['delta'].shape==(3023,) and data['displacement'].shape==(3027,) and
               raw(data['delta'])==m['delta']==pending['owner']['direction'] and
               raw(data['displacement'])==m['physical_displacement'] and m['slope_Nmm']<0,
               'Different archived original direction or its saved owner')
    return m


class ParentReplay(previous.ParentReplay):
    def __init__(self, a, p, original, original_restore):
        self.a,self.p,self.original,self.original_restore = a,p,original,original_restore
        self.original_search,self.original_direction = original.search,original.direction_at
        self.base,self.prior,self.evidence,self.pending = settings(p)
        self.spec = io.doc(p[EXTRA])
        self.state = self.prior['current']['source'][2]
        self.active = None
        self.here = a.out/REPLAYS/(os.environ['GITHUB_RUN_ID']+'_'+os.environ['GITHUB_RUN_ATTEMPT'])

    def restore(self, p, a, transport):
        old = p['continued']
        io.require(old is not None, 'Bind a verified physical readback before restoration')
        q = io.doc(old['plan'])
        if q['entry'] == PARENT:
            io.require(old['plan'] == self.spec['failed_request'] and old['archive'] == self.spec['failed_archive']
                       and q == self.base, 'Different initial second-parent recovery archive')
            actual = io.doc(old['readback'])
            io.require(actual['current'] == self.prior['current'] and actual['stop'] == io.doc(self.spec['failed_stop']),
                       'Different field or stop in the most recent complete readback')
            self.original_restore(dict(self.base,continued=old), a, transport)
        else:
            io.require(q['entry'] == p['entry'] and q[EXTRA] == p[EXTRA],
                       'Different subsequent physical replay registration')
            self.original_restore(p, a, transport)
        previous.ParentReplay(a, self.base, self.original, self.original_restore).protect_original_input()
        self.protect_original_input()

    def protect_original_input(self):
        root=self.a.out
        seed=root/SEED
        register=seed/'registration.json'
        expected=dict(policy=self.p[EXTRA],original_archive=self.prior['original_archive'],
                      original_state=self.prior['current']['source'],original_work=self.pending)
        old_work=root/io.safe(self.pending['member'][0])
        old_direction=root/io.safe(self.spec['direction'][0])
        if not register.exists():
            io.require(signature(root,old_work)==self.pending['member'],'Different first restored original partial work')
            verify_work(arrays(old_work),self.pending)
            io.require(signature(root,old_direction)==self.spec['direction'],'Different original second direction bytes')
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
        io.require(record['direction'][1:]==self.spec['direction'][1:] and
                   record['work'][1:]==self.pending['member'][1:] and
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
                   m['observed']==cur['actual'] and ptr['index']==INDEX and ctrl.stiffness==1.,
                   'Different registered same-point replay field or coordinates')
        expected=self.evidence['source_binding']['expected_saved_raw']
        mapping={'x':'x','d':'d','shell_gradient':'gs','saved_contact':'gc',
                 'saved_physical':'physical','saved_travel':'travel','saved_contact_travel':'gd'}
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
        report=dict(schema=POLICY,historical_empirical_force_allowance=None,entry=[HERE.relative_to(io.BASE).as_posix(),io.digest(HERE)],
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
        name=folder/'directions/2.npz'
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
                dict(type=type(error).__name__,error=str(error),trace=previous.traceback.format_exc()[-4500:]))
        raise
