"""Change the actual weak initial curvature where needed, then freeze one metric.

The discovery objective changes with the free initial surface. It is never
reported as refinement of a fixed target. Once a candidate is frozen, all
subsequent levels retain its literal initial first form and physical parent.
"""
import argparse
from collections import deque
import json
import math
import os
from pathlib import Path
import subprocess
import threading
import time
from importlib.util import spec_from_file_location,module_from_spec


def module(name):
    path=Path(__file__).with_name(name+'.py')
    spec=spec_from_file_location(name,path)
    value=module_from_spec(spec)
    spec.loader.exec_module(value)
    return value


P=module('3f95_root_projective_direct_run')
B=P.B


class Run(P.Run):
    def publish(self,title,summary):
        with self.lock:
            self.sequence+=1
            name=('notes/2026-12-01-3f95-r447-initial-release-run-'+self.run_id+'-'+
                  str(self.sequence).zfill(3)+'.md')
            text='# '+title+'\n\nActual run '+self.run_id+', workflow '+os.environ['GITHUB_SHA']+'.\n\n'
            text+=('This record describes actual finite positions, observations or linear solves. '
                   'It does not certify a continuous complete nonlinear solution or normal tube.\n\n')
            text+=chr(96)*3+'json\n'+json.dumps(summary,indent=2,ensure_ascii=False)+'\n'+chr(96)*3+'\n'
            if len(text.encode())>45000:
                raise RuntimeError('bounded scientific record exceeds text budget')
            path=self.pub/B.TOPIC/name
            path.parent.mkdir(parents=True,exist_ok=True)
            path.write_text(text)
            self.commit([B.TOPIC+'/'+name],title)

    def execute(self,label,argv,report=True):
        if self.failure:
            raise RuntimeError(self.failure)
        B.emit('begin-actual-scientific-command',name=label,arguments=argv)
        logfile=self.directory/(label+'.log')
        selected,tail,last_linear=deque(maxlen=5),deque(maxlen=5),None
        self.last_zero=None
        fixture_receipts={}
        release_fixture_paid=False
        env={k:v for k,v in os.environ.items()
             if k not in ('MR_TOKEN','PUBLIC_WRITE_TOKEN','GH_TOKEN','GITHUB_TOKEN')}
        child=subprocess.Popen(argv,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,
                               text=True,bufsize=1,start_new_session=True,env=env)
        self.child=child
        last_assembly=0.
        with logfile.open('w') as log:
            for line in child.stdout:
                print(line,end='',flush=True)
                log.write(line);log.flush()
                tail.append(line.strip()[:1800])
                try:
                    row=json.loads(line)
                except (ValueError,json.JSONDecodeError):
                    continue
                if not isinstance(row,dict):
                    continue
                stage=str(row.get('stage',''))
                if row.get('initial_form_positive') is True and row.get('all_six_charts') is True:
                    self.publish('Actual full-material comparison of the frozen initial form',row)
                if stage=='actual-selected-R447-complete-candidate-global-observations':
                    self.last_candidate_global=row
                    self.publish('Actual candidate continuous metric and identified marker bounds',row)
                if stage in ('actual-corotating-all-couplings-fixture',
                             'actual-compact-edge-nonempty-physical-fixture',
                             'actual-free-initial-complete-metric-fixture',
                             'actual-separate-frozen-candidate-round-trip',
                             'actual-discovery-own-initial-branch-fixture'):
                    fixture_receipts[stage]=row
                if stage=='actual-discovery-initial-curvature-release' and '--physical-fixture' in argv:
                    errors=row.get('initial_phase_contact_differentials',[])
                    if row.get('selected_material_points',0)>0 and errors:
                        if not all(math.isfinite(x) and x<=2e-6 for x in errors):
                            raise ArithmeticError('actual initial curvature release differential failed')
                        release_fixture_paid=True
                        self.publish('Actual nonzero initial curvature release contacts',row)
                if stage=='actual-registered-family-zero-complete-fixture':
                    self.last_zero=row['observation']
                if stage=='actual-literal-complete-periodic-normal-direction':
                    last_linear=row
                if stage in ('accepted-complete-registered-family-spacetime-step',
                              'accepted-complete-feasibility-restoration-step'):
                    self.publish('Actual complete physical step '+str(row['step'])+' in '+label,
                        dict(row,actual_linear_solve=last_linear))
                elif stage in ('actual-literal-complete-periodic-normal-direction',
                               'complete-registered-family-spacetime-start',
                               'actual-complete-feasibility-restoration-start',
                               'assembled-literal-complete-periodic-normal',
                               'factorized-literal-complete-periodic-normal',
                               'actual-corotating-all-couplings-fixture',
                               'actual-compact-edge-nonempty-physical-fixture',
                               'actual-free-initial-complete-metric-fixture',
                             'actual-separate-frozen-candidate-round-trip',
                             'actual-discovery-own-initial-branch-fixture'):
                    self.publish('Actual complete computation '+stage+' in '+label,row)
                elif stage=='actual-complete-periodic-normal-assembly' and time.monotonic()-last_assembly>180:
                    self.publish('Actual full matrix assembly in '+label,row)
                    last_assembly=time.monotonic()
                if (stage.endswith('-terminal') or stage.startswith('independent-complete-')
                    or stage.startswith('actual-R447-') or stage.startswith('R447-')
                    or stage in ('actual-registered-family-full-physical-fixture',
                                 'actual-registered-family-zero-complete-fixture',
                                 'literal-registered-complete-family-source',
                                 'actual-periodic-refinement','actual-rolled-periodic-refinement')):
                    selected.append(row)
        code=child.wait()
        self.child=None
        if code==0 and '--physical-fixture' in argv:
            if '--release-initial-curvature' in argv and not release_fixture_paid:
                raise ArithmeticError('no nonempty actual initial curvature release was checked')
            discovering='--discover-common-metric' in argv
            required=({'actual-free-initial-complete-metric-fixture',
                       'actual-separate-frozen-candidate-round-trip'} if discovering else
                      {'actual-corotating-all-couplings-fixture',
                       'actual-compact-edge-nonempty-physical-fixture'})
            if discovering and '--discover-own-coorientation' in argv:
                required.add('actual-discovery-own-initial-branch-fixture')
            if set(fixture_receipts)!=required:
                raise ArithmeticError('missing actual complete physical fixture receipts')
            for row in fixture_receipts.values():
                if discovering and row.get('stage')=='actual-free-initial-complete-metric-fixture':
                    for key in ('production_pricing','separate_frozen_fixture',
                                'KKT_direction_difference','full_difference_H_vs_direct_physical_rows'):
                        if key not in row:
                            raise ArithmeticError('incomplete paired-discovery fixture')
                elif discovering and row.get('stage')=='actual-discovery-own-initial-branch-fixture':
                    if (row.get('independent_eigenvalue_checks')!=54 or
                            row.get('nonzero_initial_gaussian_change',0.)<=1e-9 or
                            not row.get('initial_mask_recomputed_from_all_actual_time_controls')):
                        raise ArithmeticError('own initial curvature mask did not use the actual field')
                elif discovering:
                    if not row.get('literal_warm_archive_checked') or row.get('phase_zero_fixed_tangent_signal',0.)<=1e-8:
                        raise ArithmeticError('frozen candidate fixed first form or archive round-trip failed')
                elif 'per_phase_reference_material_KKT' not in json.dumps(row):
                    raise ArithmeticError('missing complete compact/corotating material KKT fixture')
        if report:
            self.publish('Actual scientific stage '+label,dict(returncode=code,
                records=list(selected),tail=list(tail),log_sha256=B.digest(logfile)))
        if self.failure:
            raise RuntimeError(self.failure)
        if code:
            raise RuntimeError('actual scientific command failed: '+label+' status '+str(code))


    def discovery_levels(self):
        return ((12,9,2,18,97,7,8),)

    def fixed_levels(self):
        return ((12,9,2,26,149,11,6),(24,13,3,28,157,12,6),
                (48,17,4,32,181,13,6),(96,21,5,38,223,15,4))

    def main(self):
        self.clone(self.pub,'https://github.com/Rogerhu12/math-research-public.git')
        self.clone(self.priv,'https://github.com/Rogerhu12/math-research.git')
        self.refresh()
        threading.Thread(target=self.watch,daemon=True).start()
        source,fields=self.source,self.directory/'fields'
        fields.mkdir(exist_ok=True)
        command=lambda name,*args:[self.python,'-u',str(source/name),*map(str,args)]
        # This fresh sixteen-span exterior supplies an actual lower-curvature
        # physical starting position. It does not inherit an older archive's proof.
        parent=fields/'actual-exterior16.npz'
        self.execute('actual-R447-discovery-exterior16',command(
            '3f95_short_waist_cooriented_full_xyz.py',
            '--spans',16,'--degree',13,'--steps',8,'--rad',33,'--angles',74,'--out',parent))
        reference=fields/'actual-R447-b11c-units.json'
        factory=source/'3f95_root_r447_complete_family.py'
        self.execute('actual-R447-discovery-units',command(factory.name,
            '--parent',parent,'--reference-out',reference))
        self.execute('actual-R447-discovery-native-six',command(factory.name,
            '--parent',parent,'--fixture-reference',reference))
        self.publish('Actual physical input for common metric discovery',dict(
            parent=self.field(parent),reference=json.loads(reference.read_text()),
            reference_archive=B.digest(reference),factory_source=B.digest(factory),
            old_reference_used_only_for_units=True,all_six_charts_free=True,
            discovery_is_fixed_target_refinement=False,inherited_geometry_proof=False))
        solve='3f95_r262_corotating_registered.py'
        physical=['--basis-rotation-rate',1,'--compact-edge','--normal-pose',
                  '--material-witness','triangle',
                  '--material-floor',.18355,'--material-headroom',.00003,
                  '--diameter-search',3.67,'--curvature-search',2.7247]
        common=['--parent',parent,'--reference',reference,
                '--family-factory',factory,'--family-inputs',parent,reference,
                *physical,'--discover-common-metric','--discover-own-coorientation','--release-initial-curvature',
                '--feasibility-restoration']
        fixture=fields/'discovery-fixture'
        self.execute('actual-paired-complete-R447-fixture',command(solve,*common,
            '--physical-fixture','--out',fixture))
        self.clean_cache(fixture)
        previous=None
        # A weak positive initial curvature may physically pass through zero.
        # Every accepted position is rechecked with its actual own curvature.
        discovery_levels=self.discovery_levels()
        for spans,modes,degree,radial,angles,phases,steps in discovery_levels:
            self.refresh()
            output=fields/('discover'+str(spans))
            basis=['--spans',spans,'--modes',modes,'--time-degree',degree]
            warm=[] if previous is None else ['--warm',previous]
            self.execute(output.name,command(solve,*common,*basis,*warm,'--out',output,
                '--radial',radial,'--angles',angles,'--phases',phases,'--steps',steps))
            previous=output/'field.npz'
            self.publish('Actual complete discovery candidate '+str(spans),dict(
                field=self.field(previous),whitening_reference=B.digest(reference),
                parent=B.digest(parent),fixed_target_refinement=False,
                full_initial_surface_free=True,whole_continuous_proof=False))
            self.clean_cache(output)
            observer=fields/('observe-discover'+str(spans))
            self.execute(observer.name,command(solve,*common,*basis,'--out',observer,
                '--radial',radial+5,'--angles',angles+16,'--phases',phases+3,
                '--observe',previous))
            self.clean_cache(observer)
            self.execute('whole-selected-candidate'+str(spans),command(
                '3f95_root_r447_candidate_global_observer.py','--factory',factory,
                '--exterior',parent,'--reference',reference,'--candidate',previous,
                '--out',fields/('continuous-candidate'+str(spans))))
        # This is the one transition from finding an input to a fixed problem.
        # The immutable discovery archive determines both the complete moving
        # physical parent and the exact dyadic initial surface defining g*.
        frozen_source=source/'3f95_r262_frozen_discovery_family.py'
        frozen=module('3f95_r262_frozen_discovery_family').load_family(
            factory,previous,reference,parent,parent,reference)
        # Search budgets are observation metadata, not part of the physical
        # candidate or the induced metric. The factory rebuilds a bare Space.
        for key,value in (('material_floor',.18355),('material_headroom',.00003),
                          ('diameter_search',3.67),('curvature_search',2.7247),
                          ('offset_search',1.8)):
            setattr(frozen.space,key,value)
        frozen_material=frozen.space.material(frozen.controls)
        bound=self.last_candidate_global
        if (bound['candidate_archive']!=B.digest(previous)
                or bound['frozen_metric']!=frozen.original.metric_id
                or bound['field']!=frozen.original.definition['full_c_sha256']):
            raise ArithmeticError('continuous comparison belongs to another frozen input')
        self.publish('Freeze actual common-metric discovery candidate',dict(
            actual_discovery_archive=self.field(previous),new_metric=frozen.original.metric_id,
            definition=frozen.original.definition,physical=frozen.physical,
            actual_frozen_material=frozen_material,
            identity=frozen.identity,
            old_fixed_metric_claim=False,
            subsequent_target_is_immutable=True,subsequent_residual_is_Ih_minus_fixed_g=True,
            subsequent_jacobian_is_Jh_only=True,whole_continuous_proof=False))
        fixed=['--parent',previous,'--reference',previous,
               '--family-factory',frozen_source,
               '--family-inputs',factory,previous,reference,parent,parent,reference,*physical,
               '--component-coorientation']
        fixture=fields/'frozen-fixture'
        self.execute('actual-frozen-complete-R447-fixture',command(solve,*fixed,
            '--physical-fixture','--out',fixture))
        zero=self.last_zero
        if zero is None:
            raise ArithmeticError('new fixed complete initial field was not observed')
        self.clean_cache(fixture)
        restoration=(zero['K']>=2.7247 or zero['diameter_sample']>=3.67
            or zero['support']<=.373 or zero['offset']>=1.8 or zero['rho_min']<=.40
            or zero.get('normal_pose_max_debt',0.)>1e-8
            or zero.get('coorientation_max_debt',0.)>1e-10
            or not math.isfinite(frozen_material['material_lower'])
            or frozen_material['material_lower']<=.18358)
        if restoration:
            fixed.append('--feasibility-restoration')
        self.publish('Actual frozen input geometry selects subsequent fixed solver',dict(
            observation=zero,feasibility_restoration=restoration,
            fixed_metric=frozen.original.metric_id,physical=frozen.physical,
            normal_pair_and_material_conditions_are_actual=True,whole_continuous_proof=False))
        previous_fixed=None
        fixed_levels=self.fixed_levels()
        for spans,modes,degree,radial,angles,phases,steps in fixed_levels:
            self.refresh()
            output=fields/('fixed'+str(spans))
            basis=['--spans',spans,'--modes',modes,'--time-degree',degree]
            warm=[] if previous_fixed is None else ['--warm',previous_fixed]
            self.execute(output.name,command(solve,*fixed,*basis,*warm,'--out',output,
                '--radial',radial,'--angles',angles,'--phases',phases,'--steps',steps))
            previous_fixed=output/'field.npz'
            self.publish('Actual immutable-metric complete field '+str(spans),dict(
                field=self.field(previous_fixed),metric=frozen.original.metric_id,
                actual_frozen_parent=B.digest(previous),fixed_metric=True,
                all_six_charts_and_all_time_coefficients_free=True,whole_continuous_proof=False))
            self.clean_cache(output)
            observer=fields/('observe-fixed'+str(spans))
            self.execute(observer.name,command(solve,*fixed,*basis,'--out',observer,
                '--radial',radial+5,'--angles',angles+16,'--phases',phases+3,
                '--observe',previous_fixed))
            self.clean_cache(observer)
        self.publish('Actual discovery and frozen-metric continuation finished',dict(
            field=self.field(previous_fixed),fixed_metric=frozen.original.metric_id,
            nonlinear_machine_precision_convergence_certified=False,
            whole_continuous_proof=False))
        self.stop.set()


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--source',required=True,type=Path)
    parser.add_argument('--out',required=True,type=Path)
    options=parser.parse_args()
    run=Run(options.source,options.out)
    try:
        run.main()
    finally:
        run.stop.set()
