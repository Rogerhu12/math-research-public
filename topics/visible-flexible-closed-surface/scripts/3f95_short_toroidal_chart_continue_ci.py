#!/usr/bin/env python3
"""Continue one genuine noncircular torus using its received archives, physical clock, and integral constraints."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys

HERE=Path(__file__).resolve().parent
TARGET='a3da69d008d0f6f31853d2bfd80c97c4ae172b3c807f377be13211c364ff0275'
HISTORICAL=('915d2999fab325ba0e1835b227adc7cd3489a0fc6f02dcb6427725fd45fb89a0',
 '037c40f0b421afc02d48bf109c44fdd8474f56c49f003a283bf181efb5352bd6','7529ee7cb0424c846ff44e0bec5a55f85920e1ce6d41ff7a09b01e69cfb4cdbe')
def digest(path):
 h=hashlib.sha256()
 with path.open('rb') as f:
  for b in iter(lambda:f.read(1<<20),b''):h.update(b)
 return h.hexdigest()
def read(path):return json.loads(path.read_bytes())
def emit(label,**v):print(json.dumps(dict(stage=label,**v),separators=(',',':')),flush=True)
def main():
 p=argparse.ArgumentParser(description=__doc__)
 for key in ('out','base-work','spectral-work','native-work','manifest','data'):p.add_argument('--'+key,type=Path,required=True)
 p.add_argument('--local-work',type=Path)
 p.add_argument('--existing-first-audit',type=Path)
 p.add_argument('--existing-second-audit',type=Path)
 p.add_argument('--allow-new-target',action='store_true',help='Bind the independently regenerated actual target and field if frozen identities differ')
 p.add_argument('--third-steps',type=int,default=14)
 o=p.parse_args()
 if o.existing_second_audit and not o.existing_first_audit:p.error('Both material ancestry archives are needed for a direct 7529 replay')
 if o.third_steps<=0:p.error('Use a positive physical search budget')
 o.out.mkdir(parents=True,exist_ok=False);bundle=o.out/'archive';bundle.mkdir()
 for name,d in [('base-pairs',o.base_work),('spectral-pairs',o.spectral_work),('native-pairs',o.native_work)]:
  if not d.is_dir():raise ValueError(('No physical source',str(d)))
  (bundle/name).symlink_to(d.resolve(),target_is_directory=True)
 def run(script,*args):
  cmd=[sys.executable,'-u',str(HERE/('3f95_short_toroidal_'+script+'.py')),*map(str,args)]
  print(json.dumps(dict(stage='physical_chart_command',command=cmd)),flush=True)
  subprocess.run(cmd,check=True)
 if not o.local_work:
  o.local_work=o.out/'generated-local72'
  run('local_harmonics','--kind','pairs','--manifest',o.manifest,'--data',o.data,'--base-work',o.base_work,'--spectral-work',o.spectral_work,
   '--native-work',o.native_work,'--out',o.local_work,'--radial',24,'--high',72,'--steps',12,'--top',4)
 (bundle/'local72').symlink_to(o.local_work.resolve(),target_is_directory=True)
 local=read(o.local_work/'localized-torus-result.json');native=read(o.native_work/'native-atom-result.json')
 spec=read(o.spectral_work/'actual-torus-spectral-96.json');root=read(o.base_work/'physical-toroidal-solve.json')
 target=local['target'];base=local['selected_field']
 if (len({target,native['parent'][0],spec['target'],root['metric_id']})!=1 or base!=digest(o.local_work/'local-spectral-selected.npz') or
  local['physical_parent']!=digest(o.native_work/'native-atom-field.npz') or native['extended_field']!=local['physical_parent'] or
  tuple(native['parent'][1:])!=(spec['child'],spec['child_coefficient']) or spec['target_packet']!=digest(o.base_work/'complete-frozen-metric.npz') or
  not local['same_target_six_grid_descent'] or not native['five_strict']):raise ArithmeticError('The received physical input, its immutable function or its accepted ancestry changed')
 if (target,base)!=(TARGET,HISTORICAL[0]) and not o.allow_new_target:raise ValueError(('Historical frozen target or starting field mismatch; optional new branch is explicit',target,base))
 manifest=read(o.manifest)
 if manifest['payload_sha256']!='5db6aaf166a1e43c03b1afde8d0e62847ca426b552fdb4a8ddf53a554fd67d90' or digest(o.manifest.parent/manifest['payload_file'])!=manifest['payload_sha256'] or digest(o.data)!='359d491cd592962d467fdd538013977ee9a92070346de41c227d9ca3e1ef3bd0':raise ValueError('Authoritative native source missing')
 common=['--archive',bundle,'--manifest',o.manifest,'--data',o.data];chain=[];ids=[base]
 def allowed(stage,d):
  z=read(d/'result.json');f=d/'selected.npz'
  if z['parent']!=ids[-1] or z['target']!=target or digest(f)!=z['field'] or not z['unchanged_six_grids_decrease']:raise ValueError(('No genuine six-grid successor',stage,z))
  if stage==3:
   measure=z['final_integrals']
   if not measure['strict_with_floor'] or measure['checked_position_coefficient']!=z['coefficient']:raise ValueError('The final six-grid coefficient failed its three physical integral checks')
   emit('final_selected_physical_integrals',target=target,coefficient=z['coefficient'],factor=z['factor'],**measure)
  if stage<3 and z['field']!=HISTORICAL[stage] and not o.allow_new_target:raise ValueError(('Historical physical field mismatch',stage,z['field']))
  chain.append([str((d/'result.json').resolve()),str(f.resolve())]);ids.append(z['field'])
  emit('accepted_physical_chart_ancestor',level=stage,target=target,historical_target=target==TARGET,same_original_ancestry=ids==list(HISTORICAL[:len(ids)]),
   actual=z['field'],parent=z['parent'],coefficient=z['coefficient'],receipt=digest(d/'result.json'),
   independent=z['after'][3],dense=z['after'][4],holdout=z['after'][5])
 def prior_file(i):
  f=o.out/('actual-ancestry-for-%d.json'%i);f.write_text(json.dumps(chain)+'\n');return f
 for stage in (1,2,3):
  supplied={1:o.existing_first_audit,2:o.existing_second_audit,3:None}[stage]
  if supplied:
   allowed(stage,supplied);continue
  prior=prior_file(stage) if stage>1 else None
  def call(phase,*args):
   if prior:
    run('chart_clock_continue' if stage==3 else 'chart_successor',phase,prior,'chain',*common,*args)
   else:run({'fit':'chart_strain','mix':'chart_mixture','six':'chart_six'}[phase],*common,*args)
  s1=o.out/('stage-%d-fit-a'%stage);s2=o.out/('stage-%d-fit-b'%stage);mix=o.out/('stage-%d-position'%stage);audit=o.out/('stage-%d-audit'%stage)
  if stage==1:
   call('fit','--out',s1,'--iterations',450,'--power',0,'--ridge','.007')
   call('fit','--out',s2,'--iterations',640,'--power',12,'--ridge','.04')
   solver='mix';steps=16
  elif stage==2:
   call('fit','--out',s1,'--iterations',600,'--power',2,'--ridge','.21','--radial',52,'--modes',42)
   call('fit','--out',s2,'--iterations',500,'--power',10,'--ridge','.2','--radial',52,'--modes',42)
   solver='wall';steps=8
  else:
   call('clock','--out',s1,'--iterations',700,'--power',12,'--ridge','.12','--radial',60,'--modes',44)
   call('fit','--out',s2,'--iterations',650,'--power',2,'--ridge','.16','--radial',60,'--modes',44)
   solver='measure';steps=o.third_steps
  call(solver,'--out',mix,'--positions',s1/'position.npz',s2/'position.npz','--steps',steps)
  if not (mix/'accepted.npz').is_file():
   emit('no_feasible_physical_chart_step',stage_index=stage,target=target,parent=ids[-1],search=digest(mix/'result.json'))
   raise SystemExit(1)
  call('six','--out',audit,'--position',mix/'accepted.npz','--searched',mix/'result.json')
  allowed(stage,audit)
 summary=dict(target=target,reference=digest(o.base_work/'complete-frozen-metric.npz'),fields=ids,ancestors=chain,historical_target=target==TARGET,
   reproduced_three_historical_fields=tuple(ids[:3])==HISTORICAL,source=digest(Path(__file__)))
 f=o.out/'complete-chart-continuation.json';f.write_text(json.dumps(summary,separators=(',',':'))+'\n')
 emit('completed_measured_true_toroidal_continuation',**summary,receipt=digest(f))
if __name__=='__main__':main()
