"""Actual low-residual R447 parent and increasing complete co-rotating solves.

Every accepted full-field or restoration step is published immediately.
Generated arrays, matrices, fields and complete certificates stay local.
"""
import argparse
from collections import deque
import json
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
            name=('notes/2026-12-01-3f95-r447-complete-run-'+self.run_id+'-'+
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
                if stage in ('actual-corotating-all-couplings-fixture',
                             'actual-compact-edge-nonempty-physical-fixture'):
                    fixture_receipts[stage]=row
                if stage=='actual-registered-family-zero-complete-fixture':
                    self.last_zero=row['observation']
                if stage=='actual-literal-complete-periodic-normal-direction':
                    last_linear=row
                if stage in ('accepted-complete-registered-family-spacetime-step',
                              'accepted-complete-feasibility-restoration-step'):
                    self.publish('Actual full R447 position step '+str(row['step'])+' in '+label,
                        dict(row,actual_linear_solve=last_linear))
                elif stage in ('actual-literal-complete-periodic-normal-direction',
                               'complete-registered-family-spacetime-start',
                               'actual-complete-feasibility-restoration-start',
                               'assembled-literal-complete-periodic-normal',
                               'factorized-literal-complete-periodic-normal',
                               'actual-corotating-all-couplings-fixture',
                               'actual-compact-edge-nonempty-physical-fixture'):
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
            required={'actual-corotating-all-couplings-fixture',
                      'actual-compact-edge-nonempty-physical-fixture'}
            if set(fixture_receipts)!=required or any(
                'per_phase_reference_material_KKT' not in json.dumps(row)
                for row in fixture_receipts.values()):
                raise ArithmeticError('missing real complete compact/corotating material KKT fixture')
        if report:
            self.publish('Actual scientific stage '+label,dict(returncode=code,
                records=list(selected),tail=list(tail),log_sha256=B.digest(logfile)))
        if self.failure:
            raise RuntimeError(self.failure)
        if code:
            raise RuntimeError('actual scientific command failed: '+label+' status '+str(code))

    def main(self):
        self.clone(self.pub,'https://github.com/Rogerhu12/math-research-public.git')
        self.clone(self.priv,'https://github.com/Rogerhu12/math-research.git')
        self.refresh()
        threading.Thread(target=self.watch,daemon=True).start()
        source,fields=self.source,self.directory/'fields'
        fields.mkdir(exist_ok=True)
        command=lambda name,*args:[self.python,'-u',str(source/name),*map(str,args)]
        # These repeated commands only create the actual operands on this
        # numerical host. New theorem identities are never inferred from them.
        f16,f32,p64,parent=[fields/name for name in
                           ('f16.npz','f32.npz','p64.npz','elliptic64.npz')]
        self.execute('actual-R447-exterior16',command(
            '3f95_short_waist_cooriented_full_xyz.py',
            '--spans',16,'--degree',13,'--steps',8,'--rad',33,'--angles',74,'--out',f16))
        self.publish('Actual first R447 exterior operand',self.field(f16))
        self.execute('actual-R447-exterior32',command(
            '3f95_short_waist_cooriented_full_xyz.py','--warm',f16,
            '--spans',32,'--degree',21,'--steps',9,'--rad',53,'--angles',103,'--out',f32))
        self.publish('Actual second R447 exterior operand',self.field(f32))
        self.execute('actual-R447-priced64',command(
            '3f95_short_waist_cooriented_priced.py','--warm',f32,
            '--spans',64,'--degree',31,'--rad',75,'--angles',111,
            '--sites',9,'--steps',5,'--out',p64))
        self.publish('Actual R447 priced exterior operand',self.field(p64))
        self.execute('actual-R447-elliptic64',command(
            '3f95_short_waist_elliptic_exchange.py',p64,parent,'--steps',2))
        self.publish('Actual fixed exterior for complete R447 solves',self.field(parent))
        reference=fields/'R447-complete-b11c-reference.json'
        factory=source/'3f95_root_r447_complete_family.py'
        self.execute('actual-R447-metric-reference',command(factory.name,
            '--parent',parent,'--reference-out',reference))
        self.execute('actual-R447-native-six-jet-fixture',command(factory.name,
            '--parent',parent,'--fixture-reference',reference))
        self.publish('Actual complete R447 reference and position',dict(
            parent=self.field(parent),reference=json.loads(reference.read_text()),
            reference_archive=B.digest(reference),factory_source=B.digest(factory),
            inputs_fixed_for_all_following_levels=True,
            inherited_registered_exterior_proof=False))
        solve='3f95_r262_corotating_registered.py'
        common=['--parent',parent,'--reference',reference,
                '--family-factory',factory,'--family-inputs',parent,reference,
                '--basis-rotation-rate',1,'--compact-edge',
                '--component-coorientation','--normal-pose',
                '--material-witness','triangle',
                '--material-floor',.1846,'--material-headroom',.00003,
                '--diameter-search',3.6875,'--curvature-search',2.7118]
        fixture=fields/'physical-fixture'
        self.execute('actual-R447-complete-nonzero-fixture',command(solve,*common,
            '--physical-fixture','--out',fixture))
        zero=self.last_zero
        if zero is None:
            raise ArithmeticError('the actual complete zero fixture was not observed')
        self.clean_cache(fixture)
        # An actual initial geometric violation calls for labeled restoration;
        # a feasible initial finite observation uses strict metric descent.
        restoration=(zero['K']>=2.7118 or zero['diameter_sample']>=3.6875
            or zero['support']<=.373 or zero['offset']>=1.8 or zero['rho_min']<=.40
            or zero.get('coorientation_max_debt',0.)>1e-8
            or zero.get('normal_pose_max_debt',0.)>1e-8)
        if restoration:
            common.append('--feasibility-restoration')
        self.publish('Actual initial complete R447 search selection',dict(
            initial_complete_observation=zero,feasibility_restoration=restoration,
            all_original_grid_sites_retained=True,patch_join_sites_added=True,
            original_target_metric='b11c4e1a0ca9513c389399c3e9faf554dd618ed09c8dbaa8ca9eb32c718d78db',
            whole_continuous_proof=False))
        previous=None
        levels=((12,9,2,24,127,9,5),
                (24,13,3,28,157,11,6),
                (48,17,4,34,193,13,6),
                (96,21,5,40,239,15,4))
        for spans,modes,degree,radial,angles,phases,steps in levels:
            self.refresh()
            output=fields/('complete'+str(spans))
            basis=['--spans',spans,'--modes',modes,'--time-degree',degree]
            warm=[] if previous is None else ['--warm',previous]
            self.execute('complete-R447-'+str(spans),command(solve,*common,*basis,*warm,
                '--out',output,'--radial',radial,'--angles',angles,
                '--phases',phases,'--steps',steps))
            previous=output/'field.npz'
            self.publish('Actual complete R447 field '+str(spans),dict(
                field=self.field(previous),reference_archive=B.digest(reference),
                fixed_parent_archive=B.digest(parent),basis_rotation_rate=1,
                all_six_charts_free=True,whole_continuous_proof=False))
            self.clean_cache(output)
            for field in sorted(output.glob('field-[0-9]*.npz')):
                observe=fields/('observe'+str(spans)+'-'+field.stem)
                self.execute(observe.name,command(solve,*common,*basis,'--out',observe,
                    '--radial',radial+5,'--angles',angles+16,'--phases',phases+3,
                    '--observe',field))
                self.clean_cache(observe)
        self.publish('Actual complete R447 continuation finished',dict(
            field=self.field(previous),fixed_metric=True,fixed_parent=True,
            all_spatial_angular_temporal_Cartesian_couplings=True,
            exact_nonlinear_solution_certified=False,whole_continuous_proof=False))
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
