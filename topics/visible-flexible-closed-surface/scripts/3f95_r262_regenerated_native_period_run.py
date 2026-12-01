"""Rebuild a literal six-chart input and solve its paired metric and marked periods."""
import argparse,collections,json,os,subprocess,sys,threading
from pathlib import Path
from importlib.util import module_from_spec,spec_from_file_location
import numpy as np

def load(name):
    path=Path(__file__).with_name(name+'.py')
    spec=spec_from_file_location(name,path)
    obj=module_from_spec(spec)
    spec.loader.exec_module(obj)
    return obj

P=load('3f95_root_projective_direct_run')
B=P.B
FAMILY='3f95_r262_regenerated_native_family'
PERIOD='3f95_root_marked_period_multiphase_newton'
RIESZ='3f95_root_marked_period_full_riesz'

def field_info(path):
    with np.load(path,allow_pickle=False) as z:
        import hashlib
        c=z['c']
        return dict(archive=B.digest(path),coefficients=hashlib.sha256(np.ascontiguousarray(c,dtype='<f8').tobytes()).hexdigest(),shape=list(c.shape))

def observation(row):
    result={k:row[k] for k in ('stage','accepted','step','alpha','field','archive','parent','direction','unknowns','points',
        'period_rows','kept_rank','original_period_objective','period_objective','actual_period_objective','true_derivative',
        'projection_error','minimum_retained','all_physical_guards','paired_budget_met','retained_rays','retained',
        'max_K','best','status','accepted_restoration','scientific_steps','relative_cutoff','physical','coefficients')
        if k in row and isinstance(row[k],(str,int,float,bool,type(None)))}
    if isinstance(row.get('rows'),list):
        result['grids']=[{k:g[k] for k in ('peak','K','normal_pose_max_debt','minimum_area','coorientation_max_debt') if k in g} for g in row['rows']]
    if isinstance(row.get('material'),dict):
        result['material_lower']=row['material'].get('material_lower')
    elif isinstance(row.get('material'),(float,int)):
        result['material_lower']=row['material']
    if isinstance(row.get('peaks'),list):result['peaks']=row['peaks']
    if isinstance(row.get('merit_components'),dict):
        result['merit']={k:v for k,v in row['merit_components'].items() if isinstance(v,(float,int))}
    return result

class Run(P.Run):
    def identities(self):
        paths=((self.pub,'README.md'),(self.pub,B.TOPIC+'/README.md'),(self.priv,'README.md'))
        values=[self.git(repo,'rev-parse','origin/main:'+path).stdout.strip() for repo,path in paths]
        pub=self.git(self.pub,'rev-parse','origin/main').stdout.strip()
        priv=self.git(self.priv,'rev-parse','origin/main').stdout.strip()
        if tuple(values)!=B.RULES:
            for (repo,path),old,new in zip(paths,B.RULES,values,strict=True):
                if old!=new:
                    diff=self.git(repo,'diff',old,new).stdout
                    if repo==self.pub:print(diff,flush=True)
            B.emit('author-rule-change',public=pub,private=priv,readme_blobs=values)
            raise RuntimeError('read updated author rules before continuing this run')
        queue=self.git(self.priv,'show','origin/main:QUEUE.md').stdout
        rows=[line for line in queue.splitlines() if 'visible-flexible-closed-surface' in line]
        if len(rows)!=1 or P.D.SESSION not in rows[0] or '进行中' not in rows[0]:
            raise RuntimeError('private queue entry of this session requires review')
        return pub,priv,values

    def publish(self,title,summary):
        if title.startswith('Actual four-stage prefix field'):
            self.prefix.append(dict(index=summary['index'],field=summary['field']['coefficients'],
                 archive=summary['field']['archive'],source=summary['producer_source']))
            return
        with self.lock:
            self.sequence+=1
            path=self.pub/B.TOPIC/'notes'/('2026-12-01-3f95-replayed-native-period-'+self.run_id+'-'+str(self.sequence).zfill(3)+'.md')
            content='# '+title+'\n\nRun '+self.run_id+' on '+os.environ['GITHUB_SHA']+'.\n\n```json\n'+json.dumps(summary,indent=2,allow_nan=False)+'\n```\n'
            if len(content.encode())>18500:raise ValueError('oversized scientific summary')
            path.parent.mkdir(parents=True,exist_ok=True)
            path.write_text(content)
            self.commit([str(path.relative_to(self.pub))],title)

    def execute(self,label,argv,report=True):
        if self.failure:raise RuntimeError(self.failure)
        argv=list(map(str,argv))
        B.emit('actual-scientific-command',label=label,argv=argv)
        env={key:value for key,value in os.environ.items() if key not in ('MR_TOKEN','PUBLIC_WRITE_TOKEN','GITHUB_TOKEN')}
        target=self.directory/(label+'.log')
        proc=subprocess.Popen(argv,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,
               text=True,bufsize=1,env=env,start_new_session=True)
        self.child=proc
        tail=collections.deque(maxlen=4)
        with target.open('w') as log:
            for line in proc.stdout:
                log.write(line);log.flush()
                try:row=json.loads(line)
                except ValueError:
                    if len(line.strip())<500:tail.append(line.strip())
                    continue
                if not isinstance(row,dict):continue
                stage=row.get('stage','')
                if stage in ('accepted-complete-feasibility-restoration-step','actual-period-preserving-contact-KKT',
                    'actual-period-full-normal-direction','actual-period-full-normal-trial','actual-period-full-normal-terminal',
                    'actual-period-full-normal-input','complete-feasibility-restoration-terminal','actual-complete-feasibility-restoration-start',
                    'actual-multiphase-marked-period-Newton-direction','actual-current-native-principal-ray-bank'):
                    out=observation(row)
                    B.emit('scientific-observation',label=label,result=out)
                    if stage=='accepted-complete-feasibility-restoration-step':
                        self.publish('Five-grid paired discovery step in '+label,out)
        status=proc.wait();self.child=None
        B.emit('actual-scientific-command-end',label=label,status=status,log_sha256=B.digest(target))
        if status or self.failure:
            self.publish('Actual stopped stage '+label,dict(status=status,log_sha256=B.digest(target),tail=list(tail)))
            raise RuntimeError(self.failure or ('scientific process stop '+label+' '+str(status)))

    def latest_step(self,work,label):
        logs=[json.loads(line) for line in (self.directory/(label+'.log')).read_text().splitlines() if line.startswith('{"stage": "accepted-complete-feasibility-restoration-step"')]
        if not logs:
            for line in (self.directory/(label+'.log')).read_text().splitlines():
                try:z=json.loads(line)
                except ValueError:continue
                if isinstance(z,dict) and z.get('stage')=='accepted-complete-feasibility-restoration-step':logs.append(z)
        if not logs:return None
        step=int(logs[-1]['step']);alpha=float(logs[-1]['alpha'])
        src=work/('field-'+str(step-1)+'.npz');dst=work/('field-'+str(step)+'.npz')
        a=field_info(src);b=field_info(dst)
        if b['coefficients']!=logs[-1]['field'] or b['archive']!=logs[-1]['archive']:
            raise ValueError('accepted field or archive identity mismatch')
        with np.load(src,allow_pickle=False) as za,np.load(dst,allow_pickle=False) as zb:
            c,y=za['c'],zb['c']
            for path in sorted((work/'trial-directions').glob(a['coefficients'][:16]+'-*.npz')):
                with np.load(path,allow_pickle=False) as z:
                    d=z['direction'].reshape(c.shape)
                    if np.array_equal(c+alpha*d,y):return (src,path,alpha)
        raise ValueError('missing actual source direction of accepted five-grid parent')

    def main(self):
        self.prefix=[]
        self.clone(self.pub,'https://github.com/Rogerhu12/math-research-public.git')
        self.clone(self.priv,'https://github.com/Rogerhu12/math-research.git')
        self.refresh()
        threading.Thread(target=self.watch,daemon=True).start()
        src=self.source;work=self.directory/'fields';work.mkdir(exist_ok=True)
        def cmd(script,*args):return [self.python,'-u',src/(script+'.py'),*args]
        parent,reference=self.original_prefix(self.original_sources(),work/'prefix')
        for idx,(n,k,a,steps,cg) in enumerate(((64,25,35,5,100),(128,43,55,7,220),(128,49,67,10,220))):
            out=work/('native'+str(idx))
            self.execute('native'+str(idx),cmd('3f95_strong_waist_r410_modal_gauss_newton',parent,reference,out,
                 '--spans',n,'--degree',k,'--angles-sector',a,'--steps',steps,'--iterations',cg,
                 '--powers',2,12,32,*(['--direct','--damping',1e-8] if idx==2 else ['--damping',2e-5])))
            parent=out/'field.npz'
        factory=src/(FAMILY+'.py')
        native=load(FAMILY).load_family(parent,reference)
        self.publish('Regenerated six-chart native family for paired and period solves',dict(prefix=self.prefix,
              native=field_info(parent),whitening=field_info(reference),physical=native.physical,
              root_hex=native.identity['numerical_radial_roots'],factory=B.digest(factory),
              registered_c493_certificate_inherited=False))
        base=['--parent',parent,'--reference',reference,'--family-factory',factory,'--family-inputs',parent,reference,
             '--basis-rotation-rate',1,'--compact-edge','--normal-pose','--material-witness','triangle',
             '--material-floor',.1848,'--material-headroom',.00003,'--diameter-search',3.694,'--curvature-search',2.704,
             '--discover-common-metric','--discover-own-coorientation','--release-initial-curvature','--feasibility-restoration',
             '--near-metric-discovery',.0002,'--positive-branch-mean','--radial',7,'--angles',67,'--phases',3,
             '--include-independent-fit','--exchange-radial',24,'--exchange-angles',98,'--exchange-phases',9,
             '--additional-fit',30,120,11]
        frozen=src/'3f95_r262_frozen_discovery_family.py'
        previous=None;ancestry=None
        for level,(n,k,l) in enumerate(((12,3,2),(24,5,3))):
            label='paired-'+str(n);out=work/label
            basis=['--spans',n,'--modes',k,'--time-degree',l]
            warm=[] if previous is None else ['--warm',previous]
            history=[] if ancestry is None else ['--retained-step',*ancestry]
            self.execute(label,cmd('3f95_root_c493_complementarity',*base,*basis,*warm,*history,'--steps',2,'--out',out))
            new_step=self.latest_step(out,label)
            if new_step:ancestry=new_step
            current=out/'field.npz'
            # Use field-N (the saved acceptance event). Different save times
            # may change ZIP metadata, while the physical controls must match.
            if new_step:
                candidates=sorted(out.glob('field-[0-9]*.npz'),key=lambda z:int(z.stem.split('-')[-1]))
                current=candidates[-1]
            mark=work/('hodge-'+str(n));mark.mkdir(exist_ok=True)
            linear=mark/'period.npz'
            self.execute('period-D-'+str(n),cmd(PERIOD,'--factory',frozen,'--inputs',factory,current,reference,parent,parent,reference,
                '--radial',8,'--angles',24,'--degree',3,'--quadrature',5,'--time-nodes',5,'--endpoint-weight',.2,
                '--shift-rate',1,'--normalize','--directions',1,'--fd-step',1e-5,'--checkpoint',mark/'potential',
                '--save',linear))
            linear_info=json.loads(linear.with_suffix('.json').read_text())
            self.publish('Actual six positive-time period differential at '+str(n)+' radial spans',dict(
                native=native.physical,parent=field_info(current),period_objective=linear_info['period_objective'],
                rows=linear_info['residual_rows'],variables=linear_info['actual_position_unknowns'],
                fd=linear_info['finite_difference'],normalized=True,stage_sha256=B.digest(linear),
                whole_continuous_proof=False))
            outqp=work/('normal-contact-'+str(n))
            initial=[] if ancestry else ['--initial-trial-directory',out/'trial-directions']
            driver=RIESZ if ancestry else '3f95_r262_fresh_native_period_rays'
            history=[] if ancestry is None else ['--retained-step',*ancestry]
            self.execute('period-N-'+str(n),cmd(driver,*initial,'--physical-solver-source',src,
                '--period-linearization',linear,'--period-adjoint-module',src/'3f95_root_marked_period_shape_adjoint.py',
                '--period-energy-module',src/'3f95_r262_conformal_period_energies.py','--period-residual-module',src/(PERIOD+'.py'),
                '--frozen-family-module',frozen,'--period-native-factory',factory,'--period-native-inputs',parent,reference,
                '--period-contact-module',src/'3f95_root_period_preserving_contact_qp.py','--period-shift-rate',1,
                '--period-checkpoint',mark/'potential','--retained-grid-count',5,'--continuous-grid-bridge-start',current,
                *base,*basis,'--warm',current,*history,'--out',outqp))
            previous=current
            summary=outqp/'period-riesz-summary.json'
            trial=json.loads(summary.read_text()) if summary.exists() else None
            if trial and trial['accepted']:
                previous=outqp/'field.npz'
                ancestry=(current,outqp/'period-riesz-direction.npz',trial['accepted_alpha'])
            kkt_path=outqp/'period-contact-KKT.json'
            kkt=json.loads(kkt_path.read_text()) if kkt_path.exists() else None
            self.publish('Five-grid full-normal and period result at '+str(n)+' radial spans',
               dict(parent=field_info(current),selected=field_info(previous),accepted=bool(trial and trial['accepted']),
               original_contact_KKT=kkt,trials=trial['trials'] if trial else [],log_sha256=B.digest(self.directory/('period-N-'+str(n)+'.log')),
               period_objective=linear_info['period_objective'],fixed_metric_convergence=False,whole_continuous_proof=False))
        # The paired phases above were free to change their initial material
        # metric. Only now select, and name, the actual final initial form.
        original_argv=sys.argv
        try:
            sys.argv=[sys.argv[0],'--out',str(work/'final-fixed-definition')]
            final=load('3f95_r262_frozen_discovery_family').load_family(
                factory,previous,reference,parent,parent,reference)
        finally:
            sys.argv=original_argv
        self.publish('Freeze the actual selected discovery initial metric',dict(
            native=native.physical,discovery_parent=field_info(previous),fixed_metric=final.original.metric_id,
            physical=final.physical,native_whitening=native.original.metric_id,
            source_time_domain=final.identity['source_time_domain'],rotation_rate=final.rate,
            fixed_metric_solver_steps=0,whole_continuous_proof=False))
        self.stop.set()

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--source',required=True,type=Path);ap.add_argument('--out',required=True,type=Path)
    opts=ap.parse_args();worker=Run(opts.source,opts.out)
    try:worker.main()
    finally:worker.stop.set()
