#!/usr/bin/env python3
"""Select a physical torus correction against all six material grids and its three final integral estimates."""
import argparse,importlib.util,json,os
from pathlib import Path
for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):os.environ[k]='1'
import numpy as np
HERE=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location('chart',HERE/'3f95_short_toroidal_chart_strain.py')
X=importlib.util.module_from_spec(sp);sp.loader.exec_module(X);A,B,D=X.A,X.B,X.D
def original_grids(p,spdir,s):
 hg=next(q for q in map(json.loads,(spdir/'spectral-96/accepted.jsonl').read_text().splitlines()) if q['field_sha']==s['child'])
 wide,_,ang=B.torus.grid(139,631,p.port,True)
 rings={.045906474820143886,.16101438848920863,hg['common']['peak'][0],hg['training']['peak'][0]}
 rings.update(q['at'][0] for q in s['comparison']['independent_full_circle'][:2]);nu=s['comparison']['dense_matched_circles'][2]['angular']
 ht=np.unique(np.r_[0.,1.,np.linspace(0.,.225,122),(.533+np.arange(97))/97])
 hu=np.unique(np.r_[0.,np.pi/3,(np.arange(233)+.417)*np.pi/(3*233)])
 sets=[('parent_training',*A.coefficient_grid((48,27))),('child_training',*A.coefficient_grid(A.SPACE)),('original_common',*B.common_grid(p.port)),('independent_full_circle',wide,ang),('dense_matched_circles',np.array(sorted(rings)),2*np.pi*np.arange(nu)/(3*nu)),('holdout',ht,hu)]
 return sets
def staggered_grid():
 t=np.unique(np.r_[0.,1.,(np.arange(231)+.714)/231,np.linspace(.015,.214,88)])
 u=np.unique(np.r_[0.,np.pi/3,(np.arange(139)+.651)*np.pi/(3*139)])
 return t,u

def main():
 ap=argparse.ArgumentParser(description=__doc__)
 for k in ('archive','manifest','data','out','position','searched'):ap.add_argument('--'+k,type=Path,required=True)
 ap.add_argument('--signed-energy-audit',type=Path)
 ap.add_argument('--with-final-staggered',action='store_true')
 o=ap.parse_args();o.kind='pairs';o.out.mkdir(exist_ok=False)
 p=X.init(o);spdir=o.archive/'spectral-pairs'
 s=json.loads((spdir/'actual-torus-spectral-96.json').read_text())
 result=json.loads(o.searched.read_text());before=p.result['after'];possha=A.sha(o.position)
 with np.load(o.position) as z:
  co=z['c'].copy()
  if str(z['base'])!=p.result['selected_field'] or str(z['target'])!=p.frozen.identity:raise ValueError('Wrong position or target')
 if result['parent']!=p.result['selected_field'] or result['target']!=p.frozen.identity or not result['history']:raise ValueError('No true accepted material update')
 # Use the same physical chain installed in X by chart_clock_continue.
 mspec=importlib.util.spec_from_file_location('physical_measure',HERE/'3f95_short_toroidal_chart_measure_wall.py')
 measure=importlib.util.module_from_spec(mspec);mspec.loader.exec_module(measure);measure.X=X
 inv=measure.Invariants(p,co.shape)
 baseline=inv.values(np.zeros_like(co))
 bound=np.maximum(1.e-6,np.abs(baseline))
 measured={a:inv.values(a*co) for a in [0.,1.,.75,.5,.25,.125]}
 promoted=np.asarray(result['history'][-1]['true_integrals'])
 if promoted.shape!=(3,) or not np.allclose(measured[1.],promoted,atol=2.e-12,rtol=0.):
  raise ArithmeticError(('Full physical position changed before the integral audit',measured[1.],promoted))
 sets=original_grids(p,spdir,s)
 if o.with_final_staggered:
  if len(result["before"])!=7 or len(result["after"])!=7:
   raise ValueError("Missing original seventh physical search grid")
  sets.append(("staggered",*staggered_grid()))
 alphas=[0.,1.,.75,.5,.25,.125];rows={a:[] for a in alphas}
 for idx,(name,t,u) in enumerate(sets):
  st={a:[0.,0.,0.,9.,9.,0.,0.,[0.,0.]] for a in alphas}
  for i in range(0,len(t),20):
   for j in range(0,len(u),64):
    t0,u0=t[i:i+20],u[j:j+64];old=X.field(p,t0,u0);dc=X.eval_delta(co,p.port.length,t0,u0);g=p.frozen(t0)
    for a in alphas:
     new={k:v+a*dc[k] for k,v in zip(A.K,old)}
     z=B.torus.observe_field(p.port,A.JetView(t0,u0,new),None,g,.115);y=st[a]
     if z['gram']>y[0]:y[0]=float(z['gram']);y[-1]=list(map(float,z['peak']))
     y[1]=max(y[1],float(max(z['geometry_violations'].values())));y[2]=max(y[2],float(z['k']))
     y[3]=min(y[3],float(z['support']));y[4]=min(y[4],float(z['area']));y[5]=max(y[5],float(z['norm']));y[6]=max(y[6],float(z['mixed']))
  for a in alphas:rows[a].append(dict(grid=name,gram=st[a][0],violation=st[a][1],K=st[a][2],W=st[a][3],area=st[a][4],norm=st[a][5],mixed=st[a][6],peak=st[a][7]))
  want=before[idx]['gram'] if idx<6 else result['before'][idx]
  if abs(st[0.][0]-want)>3e-12:raise ArithmeticError(('Changed actual matched parent',name,st[0.],want))
  if o.with_final_staggered and abs(st[1.][0]-result['after'][idx][0])>3e-12:
   raise ArithmeticError(('Different physical search candidate on the final material audit',name,st[1.][0],result['after'][idx][0]))
  print(json.dumps(dict(stage='six_grid_actual_nonlinear_check',grid=name,old=st[0.][0],full=st[1.][0],K=st[1.][2],violation=st[1.][1])),flush=True)
 diagnostics=os.environ.get("ASTRA_TORUS_MEASURE_POLICY")=="observe"
 if diagnostics and (result.get("measure_policy")!="observe" or not all(np.all(np.isfinite(v)) for v in measured.values())):
  raise ValueError("Missing actual physical integral diagnostics")
 eligible=[a for a in alphas if a and (diagnostics or np.all(np.abs(measured[a])<bound)) and all(x['gram']<y['gram'] and x['violation']==0 for x,y in zip(rows[a],rows[0.]))]
 if o.with_final_staggered:
  eligible=[a for a in eligible if all(q["K"]<=max(8.615,z["K"]-.000015) for q,z in zip(rows[a],rows[0.],strict=True))]
 extra=None
 if o.signed_energy_audit:
  extra=json.loads(o.signed_energy_audit.read_bytes());tab=extra['trials'];cap=float(extra['physical_bound'])
  if (extra['target']!=p.frozen.identity or extra['parent']!=p.result['selected_field'] or extra['candidate']!=possha or
      extra['candidate_coefficient']!=D.arrsha(co) or cap!=max(1e-6,float(extra['baseline'])) or
      set(tab)!={str(v) for v in alphas} or float(tab['0.0']['full_matrix_obstruction'])!=float(extra['baseline'])):
   raise ValueError('The nonlinear two-rim energy audit belongs to another actual position')
  if not all(np.isfinite(float(v['full_matrix_obstruction'])) for v in tab.values()):raise ValueError('Nonfinite marked energy diagnostic')
  if not diagnostics:eligible=[v for v in eligible if tab[str(v)]['admissible'] and float(tab[str(v)]['full_matrix_obstruction'])<cap]
 a=min(eligible,key=lambda k:max(x['gram'] for x in rows[k])) if eligible else 0.;c=a*co
 np.savez(o.out/'selected.npz',c=c,shape=c.shape,target=p.frozen.identity,parent=p.result['selected_field'],position=possha,coef=D.arrsha(c))
 sc=dict(source=A.sha(Path(__file__)),parent=p.result['selected_field'],input=possha,train_result=A.sha(o.searched),target=p.frozen.identity,
  field=A.sha(o.out/'selected.npz'),coefficient=D.arrsha(c),factor=a,unchanged_six_grids_decrease=bool(a),before=rows[0.],after=rows[a])
 if diagnostics:sc["measure_policy"]="observe"
 sc['final_integrals']=dict(labels=['area_ratio_minus_one','dirichlet_upper_ratio_minus_one','flux_lower_ratio_minus_one'],
  numerical_quadrature=[257,145],before=baseline.tolist(),accept_abs_below=bound.tolist(),
  by_factor={str(v):measured[v].tolist() for v in alphas},selected=measured[a].tolist(),
  checked_position_coefficient=D.arrsha(c),strict_with_floor=bool(a and np.all(np.abs(measured[a])<bound)))
 if o.with_final_staggered:
  q=rows[a][-1];base7=rows[0.][-1]
  sc['final_staggered']=dict(old=base7,selected=q,checked_position_coefficient=D.arrsha(c),
    passed=bool(a and q["gram"]<base7["gram"] and q["violation"]==0 and q["K"]<=max(8.615,base7["K"]-.000015)),
    all_factors={str(v):dict(seventh=rows[v][-1],integral_excess=(abs(measured[v])-bound).tolist(),
       marked_excess=(float(tab[str(v)]["full_matrix_obstruction"])-cap) if extra is not None else None,
       grid_excesses=[dict(grid=y["grid"],peak_excess=y["gram"]-b["gram"],peak_at=y["peak"],
                           curvature_excess=y["K"]-max(8.615,b["K"]-.000015),geometry_violation=y["violation"])
                      for y,b in zip(rows[v],rows[0.],strict=True)]) for v in alphas if v})
  sc['before']=rows[0.][:6]
  sc['after']=rows[a][:6]
 if extra is not None:
  sc['final_marked_energies']=dict(receipt=A.sha(o.signed_energy_audit),baseline=extra['baseline'],bound=cap,
   selected=tab[str(a)]['full_matrix_obstruction'],checked_position_coefficient=D.arrsha(c),
   resolution=extra['resolution'],modes=extra['modes'],passed=bool(a and tab[str(a)]['admissible'] and tab[str(a)]['full_matrix_obstruction']<cap))
 f=o.out/'result.json';f.write_bytes(B.canonical(sc)+b'\n')
 print(json.dumps(dict(stage='genuine_complete_torus_fixed_goal_comparison',receipt=A.sha(f),**sc)),flush=True)
if __name__=='__main__':main()
