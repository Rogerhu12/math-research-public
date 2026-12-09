"""Use the completed terminal integrals to reprice both registered signed
motions. Bound each position-error radius above before taking its RMS."""
from pathlib import Path
import json
import numpy as np
from flint import arb,ctx
from true_changed_terminal_and_parallel_motion import qa,ev
from certify_complete_areas_and_material_motion import at,quadratic
def main():
 ctx.prec=192;p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
 q=np.load(p/'five_actual_world_sections_per_segment_with_a_positive_material_dependent_denominator.npz')
 k=np.load(p/'actual_world_endpoint_strains_curvature_pressure_and_the_registered_endpoint_mean.npz')
 res=np.load(p/'true_area_preserving_parallel_torus_schedule_and_one_positive_common_density.npz')
 K=q['controls'];D=int(q['denominator']);c=res['reference_controls'][-1];field=[]
 if not np.all(res['reference_controls'][0]==0):raise ArithmeticError('initial must be the original world')
 for i in np.flatnonzero(c):field.append((int(k['kind'][i]),k['center'][i],k['axis'][i],k['width'][i],k['direction'][i],c[i]))
 result=(p/'complete-terminal-physical-integrals.txt').read_text().split()
 if int(result[-1]):raise ArithmeticError(('terminal cells unpriced',result))
 def iv(lo,hi):return qa(float(lo)).union(qa(float(hi)))
 delta=iv(*result[:2]);mean=iv(*result[2:4]);g=json.loads((p/'accurate_real_area_and_certified_surviving_focal_and_ball_ratios_on_actual_positive_pairs.json').read_text())
 full=json.loads((p/'globally-bounded-initial-and-terminal-areas-of-the-direct-cartesian-torus.json').read_text())
 A0=arb(g['initial_area'][0]).union(arb(g['initial_area'][1]));s0=full['all_records'][-1]['areas'][-1];A=arb(s0[0]).union(arb(s0[1]))+delta;S=(A0/A).sqrt();hm=mean/(S*A)
 dr=arb(263241983)/10**8;marks=full['exact_material_labels'];X=np.array([at(K[0],u,D) for u in marks],object)
 allpoints=marks+q['raw_chord_labels'].tolist();R,N=zip(*(ev(K[-1],D,z,field) for z in allpoints));R,N=np.array(R,object),np.array(N,object);z=[]
 for d in (arb(0),qa(res['offset'][-1])):
    mul=1/(1-2*d*hm).sqrt();sx=mul*S;sy=mul*d;tx=qa(float(sx.mid()));ty=qa(float(sy.mid()));Y=R*tx+N*ty
    # The centers of the two global scalars are exact binary values. Deduct
    # the actual simultaneous position uncertainty in the registered norm.
    err=[(abs(sx-tx).upper()*(r@r).sqrt().upper()+abs(sy-ty).upper()*(n@n).sqrt().upper()).upper() for r,n in zip(R,N)]
    gains=[]
    for w in full['signed_measures']:
        aa,bb,cc=quadratic(X,Y[:len(marks)],w);ids=w['labels'];ww=[qa(q) for q in w['weights']];e=(sum(a*err[j]**2 for a,j in zip(ww,ids))/sum(ww)).upper().sqrt().upper()
        if not (aa+bb-2*cc)>0 or not e.is_finite():raise ArithmeticError(('uncertified signed input',str(aa+bb-2*cc),str(e)))
        gains.append(str(((aa+bb-2*cc).sqrt()-e).lower()/dr))
    a,b=Y[-1]-Y[-2],err[-1]+err[-2];un=((a@a).sqrt()-b-dr)/2
    if not all(arb(v).is_finite() for v in gains):raise ArithmeticError('non-finite signed return')
    z.append(dict(offset=str(d),signed_motion_over_initial_diameter_cap=gains,unmarked_absolute_lower=str(un.lower())))
 rr=dict(cells=result[4:],changed_terminal_area=str(A),total_signed_mean_curvature_raw=str(mean),normalized_mean_curvature=str(hm),physical_scale=str(S),endpoints=z,diameter_cap=str(dr))
 (out/'finite-directed-terminal-marked-motions-after-restoring-the-true-integrals.json').write_text(json.dumps(rr));print('true-compact-bump-terminal-motion',rr,flush=True)
if __name__=='__main__':main()
