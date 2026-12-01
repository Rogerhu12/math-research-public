"""Actual six-chart D2 parent, followed by increasing complete time solves."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import threading
from importlib.util import spec_from_file_location,module_from_spec


def module(name):
    p=Path(__file__).with_name(name+'.py')
    spec=spec_from_file_location(name,p)
    value=module_from_spec(spec)
    spec.loader.exec_module(value)
    return value


P=module('3f95_root_projective_direct_run')
B=P.B


class Run(P.Run):
    def publish(self,title,summary):
        with self.lock:
            self.sequence+=1
            name=('notes/2026-12-01-3f95-d2-complete-run-'+self.run_id+'-'+
                  str(self.sequence).zfill(3)+'.md')
            text='# '+title+'\n\nActual run '+self.run_id+', frozen source '+os.environ['GITHUB_SHA']+'.\n\n'
            text+=('Finite observations and linear solves do not certify the continuous '
                   'complete metric, material bound, or normal tube.\n\n')
            text+=chr(96)*3+'json\n'+json.dumps(summary,indent=2,ensure_ascii=False)+'\n'+chr(96)*3+'\n'
            if len(text.encode())>45000:
                raise RuntimeError('bounded observation exceeds its text budget')
            path=self.pub/B.TOPIC/name
            path.parent.mkdir(parents=True,exist_ok=True)
            path.write_text(text)
            self.commit([B.TOPIC+'/'+name],title)

    def main(self):
        self.clone(self.pub,'https://github.com/Rogerhu12/math-research-public.git')
        self.clone(self.priv,'https://github.com/Rogerhu12/math-research.git')
        self.refresh()
        threading.Thread(target=self.watch,daemon=True).start()
        source,fields=self.source,self.directory/'fields'
        fields.mkdir(exist_ok=True)
        os.chdir(fields)
        command=lambda name,*args:[self.python,'-u',str(source/name),*map(str,args)]
        producer=source/'3f95_root_material_margin_d2_prefix.cjs'
        observer=source/'3f95_r262_d2_planar_band_observe.cjs'
        code=('const p=require(process.argv[1]),o=require(process.argv[2]);'
              'process.stdout.write(o.coefficientDigest(p.build()));')
        env={k:v for k,v in os.environ.items() if k not in ('MR_TOKEN','PUBLIC_WRITE_TOKEN')}
        process=subprocess.run(['node','-e',code,str(producer),str(observer)],
            capture_output=True,text=True,env=env,check=True)
        actual_prefix=process.stdout.strip()
        if len(actual_prefix)!=64 or any(v not in '0123456789abcdef' for v in actual_prefix):
            raise ValueError('actual prefix hash was not produced')
        self.publish('Actual D2 prefix selected',dict(prefix=actual_prefix,
            original_registered_prefix='9ac327348a5202ed7e4d8b4f9da5cd5fdc16b34e10a05f955d6578b3f2ce2b3e',
            independent_physical_input=True,inherits_other_prefix_proof=False))
        self.execute('actual91-position-producer',['node',
            str(source/'3f95_short_waist_d2_fixed_prefix_positions.cjs'),
            '--new-prefix',actual_prefix,'--save'])
        parent=fields/'waist-prefix-91.f64le'
        manifest=fields/'waist-prefix-91.manifest.json'
        native=json.loads(manifest.read_text())
        if native['prefix_sha256']!=actual_prefix or native['coefficient_sha256']!=B.digest(parent):
            raise ValueError('literal parent producer manifest mismatch')
        self.publish('Actual D2 91-control physical parent',native)
        reference=fields/'original-R395-reference.json'
        factory=source/'3f95_root_d2_prefix_complete_family.py'
        self.execute('actual-original-metric',command(factory.name,'--reference-out',reference))
        self.execute('native-six-jets-and-seams',['node',
            str(source/'3f95_short_waist_d2_prefix_six_check.cjs'),str(parent),
            '--manifest',str(manifest)])
        self.execute('actual-complete-family-six-jets',command(factory.name,
            '--fixture',parent,reference,manifest))
        inputs=[parent,reference,manifest]
        guards=['--component-coorientation','--normal-pose'] if self.component_geometry else ['--coorientation']
        common=['--parent',parent,'--reference',reference,'--family-factory',factory,
                '--family-inputs',*inputs,'--material-witness','opposite-chord',
                *guards,'--material-floor',.1926,'--material-headroom',.00003,
                '--diameter-search',3.85,'--curvature-search',2.5968]
        if self.restore_feasibility:
            for key,value in (('diameter-search',3.835),('curvature-search',2.6075),
                              ('material-floor',.19185)):
                common[common.index('--'+key)+1]=value
            common.append('--feasibility-restoration')
        solve='3f95_root_registered_family_spacetime.py'
        fixture=fields/'physical-fixture'
        self.execute('actual-full-physical-contact-fixture',command(solve,*common,
            '--physical-fixture','--out',fixture))
        self.clean_cache(fixture)
        if self.fixture_only:
            self.publish('Actual D2 full geometry fixture completed',dict(
                parent=B.digest(parent),reference=B.digest(reference),manifest=B.digest(manifest),
                complete_parent=True,component_coorientation=True,moving_normal_pairs=True,
                whole_continuous_proof=False))
            self.stop.set()
            return
        previous=None
        levels=((24,13,3,32,173,11,6),
                (48,17,4,38,211,13,6),
                (96,21,5,44,257,15,4))
        for spans,modes,degree,radial,angles,phases,steps in levels:
            self.refresh()
            output=fields/('complete'+str(spans))
            basis=['--spans',spans,'--modes',modes,'--time-degree',degree]
            warm=[] if previous is None else ['--warm',previous]
            self.execute('complete-D2-'+str(spans),command(solve,*common,*basis,*warm,
                '--out',output,'--radial',radial,'--angles',angles,
                '--phases',phases,'--steps',steps))
            previous=output/'field.npz'
            self.publish('Actual full D2 field '+str(spans),dict(field=self.field(previous),
                actual_prefix=actual_prefix,actual_controls=B.digest(parent),
                reference=B.digest(reference),fixed_time_map='a=3h/2',
                whole_continuous_proof=False))
            self.clean_cache(output)
            for field in sorted(output.glob('field-[0-9]*.npz')):
                observe=fields/('observe'+str(spans)+'-'+field.stem)
                self.execute(observe.name,command(solve,*common,*basis,'--out',observe,
                    '--radial',radial+5,'--angles',angles+16,'--phases',phases+3,
                    '--observe',field))
                self.clean_cache(observe)
        self.publish('Actual D2 complete continuation finished',dict(
            field=self.field(previous),fixed_metric=True,all_six_charts_free=True,
            fixed_physical_parent=True,all_time_angular_Cartesian_couplings=True,
            exact_nonlinear_convergence_certified=False,whole_continuous_proof=False))
        self.stop.set()


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--source',required=True,type=Path)
    p.add_argument('--out',required=True,type=Path)
    p.add_argument('--geometry-fixture',action='store_true')
    p.add_argument('--component-geometry',action='store_true')
    p.add_argument('--restore-feasibility',action='store_true')
    o=p.parse_args()
    run=Run(o.source,o.out)
    run.fixture_only=o.geometry_fixture
    run.component_geometry=o.geometry_fixture or o.component_geometry or o.restore_feasibility
    run.restore_feasibility=o.restore_feasibility
    try:
        run.main()
    finally:
        run.stop.set()
