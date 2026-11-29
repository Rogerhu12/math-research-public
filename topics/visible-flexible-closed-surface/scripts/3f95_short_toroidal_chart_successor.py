#!/usr/bin/env python3
"""Continue a physically archived chart-corrected torus with the same complete frozen metric."""
from pathlib import Path
import os,sys,json,importlib.util
import numpy as np
HERE=Path(__file__).resolve().parent
def load(name):
 sp=importlib.util.spec_from_file_location(name,HERE/(name+'.py'))
 m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);return m
def install(X,receipt,archive):
 chain=(json.loads(Path(receipt).read_text()) if archive=='chain' else [[str(receipt),str(archive)]])
 if not chain:raise ValueError('Empty physical provenance')
 oldinit,oldfield=X.init,X.field
 def init(o):
  p=oldinit(o);p.extras=[]
  for rec,pack in chain:
   r=json.loads(Path(rec).read_text());pack=Path(pack)
   if not r['unchanged_six_grids_decrease'] or r['parent']!=p.result['selected_field'] or r['target']!=p.frozen.identity or X.A.sha(pack)!=r['field']:raise ValueError('Wrong actual starting chart correction')
   with np.load(pack) as z:
    c=z['c'].copy()
    if str(z['target'])!=p.frozen.identity or str(z['parent'])!=r['parent'] or X.D.arrsha(c)!=r['coefficient']:raise ValueError('Wrong source/parent/coefficient')
   p.extras.append(c);p.result=dict(p.result,selected_field=r['field'],after=r['after'],before=r['before'])
  return p
 def field(p,t,u):
  q=oldfield(p,t,u)
  for c in p.extras:
   added=X.eval_delta(c,p.port.length,t,u);q=[v+added[k] for k,v in zip(X.A.K,q)]
  return q
 X.init=init;X.field=field
def main():
 if len(sys.argv)<4:raise ValueError('phase[fit|mix|six] previous-result.json previous-selected.npz [original arguments]')
 stage,receipt,archive=sys.argv[1:4];sys.argv=sys.argv[:1]+sys.argv[4:]
 modules={'fit':'3f95_short_toroidal_chart_strain','mix':'3f95_short_toroidal_chart_mixture','six':'3f95_short_toroidal_chart_six','wall':'3f95_short_toroidal_chart_wall'}
 m=load(modules[stage]);install(m if stage=='fit' else m.X,Path(receipt),archive);m.main()
if __name__=='__main__':main()
