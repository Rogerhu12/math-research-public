"""Actual angular enrichment of the complete fixed-metric Cartesian problem.

All generated fields and factors stay on this numerical runner. Only source,
bounded physical observations and SHA identities enter the repository.
"""
import argparse
import importlib.util
import json
import os
from pathlib import Path
import shutil
import threading


def module(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    result=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


D=module('3f95_root_complete_direct_run')


class Run(D.Run):
    def publish(self,title,summary):
        with self.lock:
            self.sequence+=1
            relative=('notes/2026-12-01-3f95-angular-enrichment-run-'+self.run_id+'-'
                      +str(self.sequence).zfill(3)+'.md')
            text='# '+title+'\n\nActual run '+self.run_id+', frozen source '+os.environ['GITHUB_SHA']+'.\n\n'
            text+=('Finite residual spectra and full linear KKT tolerance do not certify '
                   'continuous nonlinear isometry, a normal tube or positive-curvature compatibility.\n\n')
            text+='\x60\x60\x60json\n'+json.dumps(summary,indent=2,ensure_ascii=False)+'\n\x60\x60\x60\n'
            if len(text.encode())>45000:
                raise RuntimeError('observation exceeds bounded text budget')
            path=self.pub/D.B.TOPIC/relative
            path.parent.mkdir(parents=True,exist_ok=True)
            path.write_text(text)
            self.commit([D.B.TOPIC+'/'+relative],title)

    def main(self):
        self.clone(self.pub,'https://github.com/Rogerhu12/math-research-public.git')
        self.clone(self.priv,'https://github.com/Rogerhu12/math-research.git')
        self.refresh()
        threading.Thread(target=self.watch,daemon=True).start()
        S,F,py=self.source,self.directory/'fields',self.python
        F.mkdir(exist_ok=True)
        command=lambda name,*args:[py,'-u',str(S/name),*map(str,args)]
        original=self.original_sources()
        self.execute('literal-position-prefix',command('3f95_strong_waist_r410_position_prefix.py',
                     '--source',original,'--work',F/'prefix'))
        parent,reference=F/'prefix/frame2/field.npz',F/'prefix/richdesign/field.npz'
        self.execute('literal-native128',command('3f95_strong_waist_r410_modal_gauss_newton.py',
                     parent,reference,F/'native128','--spans',128,'--degree',67,
                     '--angles-sector',73,'--direct','--damping',1e-8,
                     '--powers',2,12,32,'--steps',6))
        parent=F/'native128/field.npz'
        self.execute('compatible64',command('3f95_strong_waist_rich_revolution_positions.py',
                     parent,reference,F/'rot64','--spans',64,'--degree',37,
                     '--angles',67,'--steps',8))
        self.execute('compatible128',command('3f95_strong_waist_rich_revolution_positions.py',
                     parent,reference,F/'rot128','--warm',F/'rot64/field.npz',
                     '--spans',128,'--degree',55,'--angles',113,'--steps',4))
        self.execute('compatible-material',command('3f95_strong_waist_rich_material_tangent_contacts.py',
                     parent,reference,F/'rot128/field.npz',F/'material128',
                     '--sites',80,'--angles',131,'--steps',8))
        overlay=F/'material128/field.npz'
        common=['--parent',parent,'--reference',reference,'--overlay',overlay]
        self.publish('Actual fixed complete operands before angular enrichment',
                     dict(parent=self.field(parent),reference=self.field(reference),
                          overlay=self.field(overlay),inherits_registered_53d=False))
        diagnostic='3f95_root_complete_residual_spectrum.py'
        def spectrum(label,field=None):
            output=F/(label+'.json')
            inputs=[] if field is None else ['--fields',field]
            self.execute(label,command(diagnostic,*common,*inputs,
                         '--radial',48,'--angles',1024,2048,'--phases',13,'--out',output))
            self.publish('Actual finite complete residual spectrum '+label,
                         dict(reports=json.loads(output.read_text()),
                              report_sha256=D.B.digest(output)))
        spectrum('parent-spectrum')
        previous=None
        levels=((24,35,3,32,769,11,3),(48,37,4,38,863,13,3))
        for spans,modes,degree,radial,angles,phases,steps in levels:
            self.refresh()
            output=F/('complete-r'+str(spans)+'-a'+str(modes))
            basis=['--spans',spans,'--modes',modes,'--time-degree',degree]
            warm=[] if previous is None else ['--warm',previous]
            self.execute(output.name,command('3f95_root_compatible_direct_spacetime.py',
                         *common,*basis,*warm,'--material-floor',.1851,
                         '--material-headroom',.00003,'--out',output,'--radial',radial,
                         '--angles',angles,'--phases',phases,'--steps',steps))
            previous=output/'field.npz'
            self.publish('Actual angular-enriched complete field',self.field(previous))
            cache=output/'local-linear-cache'
            if cache.exists():
                shutil.rmtree(cache)
            observer=F/(output.name+'-independent')
            self.execute(observer.name,command('3f95_root_compatible_complete_observer.py',
                         *common,'--fields',*sorted(output.glob('field-[0-9]*.npz')),
                         '--radial',radial+12,'--angles',1024,
                         '--phases',phases+6,'--out',observer))
            if (observer/'local-linear-cache').exists():
                shutil.rmtree(observer/'local-linear-cache')
            spectrum(output.name+'-spectrum',previous)
        self.publish('Actual angular enrichment finished',
                     dict(field=self.field(previous),fixed_operands=True,
                          exact_solution_convergence_certified=False,
                          whole_continuous_proof=False))
        self.stop.set()


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--source',type=Path,required=True)
    p.add_argument('--out',type=Path,required=True)
    args=p.parse_args()
    run=Run(args.source,args.out)
    try:
        run.main()
    finally:
        run.stop.set()
