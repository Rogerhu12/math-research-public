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
def clock(X):
 from scipy.interpolate import PchipInterpolator
 inherited=X.Strain.__init__
 def init(self,p,t,u,rt,au):
  sample=np.linspace(0.,1.,513)
  root=[]
  for ids in np.array_split(np.arange(len(sample)),25):
   root.extend(np.sqrt(p.frozen(sample[ids])[:,0]));p.frozen.port.modal_cache.clear()
  if min(root)<=0:raise ValueError('Nonpositive true target speed')
  self.clock=PchipInterpolator(sample,root,extrapolate=False);self.integral=self.clock.antiderivative()
  self.arcscale=float(self.integral(1.)-self.integral(0.))
  print(json.dumps(dict(stage='actual_metric_spline_clock',sample_sha=X.D.arrsha(np.asarray(root)),samples=len(sample),
   native_speed_range=[min(root),max(root)],integral=self.arcscale)),flush=True)
  inherited(self,p,t,u,rt,au)
 def matrices(self,t,u):
  k=3*np.arange(self.au+1);a=u[:,None]*k
  tau=np.clip((self.integral(t)-self.integral(0.))/self.arcscale,0.,1.)
  r=X.D.base.radial(tau,self.rt,0);rs=X.D.base.radial(tau,self.rt,1)*(self.clock(t)/(self.L*self.arcscale))[:,None]
  return [r,rs],[[np.cos(a),-k*np.sin(a)],[np.sin(a),k*np.cos(a)]]
 X.Strain.__init__=init;X.Strain.matrices=matrices
def main():
 if len(sys.argv)<4:raise ValueError('phase[fit|mix|six] previous-result.json previous-selected.npz [original arguments]')
 stage,receipt,archive=sys.argv[1:4];sys.argv=sys.argv[:1]+sys.argv[4:]
 modules={'clock':'3f95_short_toroidal_chart_strain','fit':'3f95_short_toroidal_chart_strain','mix':'3f95_short_toroidal_chart_mixture','six':'3f95_short_toroidal_chart_measure_six','wall':'3f95_short_toroidal_chart_wall','measure':'3f95_short_toroidal_chart_measure_wall'}
 m=load(modules[stage]);install(m if stage in ('fit','clock') else m.X,Path(receipt),archive)
 if stage=='clock':clock(m)
 m.main()
if __name__=='__main__':main()
