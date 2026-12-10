"""Finish the three saved radial gains omitted by the two-entry held shortlist."""
import json,shutil
from pathlib import Path
import numpy as np
from flint import arb,ctx
from coupled_affine_and_local_physical_cones import restore,prices,actual_matrix
from mixed_affine_displacement_metric_cones import physical_jets
from actual_integrable_bent_cylinder_torus_step import points,unique_rows,sample_disks,report
from finite_cylindrical_world_cones import shape
from protect_tensor_peaks_and_move_actual_marked_periods import jets,curve,DEN


def main():
    ctx.prec=172;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    fname='physical_affine_and_local_displacement_fields_fitted_together_on_the_fixed_first_metric.json'
    cname='integrable_affine_and_dual_displacement_controls_for_the_actual_first_metric.npz'
    old=json.loads((p/fname).read_text());a=np.load(p/cname)
    B,data,previous,_,_=restore(p,expected_run=48509993186)
    if (old['actual_parent']['run']!=48497379316 or old['chosen']!=0 or old['held_gains']!=[0,1,2]
            or old['physically_eligible'] or B.bound['sha256']!='c7455dbe43f73d43c49a9ed74e112e341d1161207254f3ca7cb3e1172dacb45e'
            or int(a['denominator'])!=DEN or int(a['incoming'])!=previous['selected']):
        raise ArithmeticError('changed actual gain table or world')
    active=np.asarray(previous['active']).reshape(-1,3);centers=a['centers'];rad=float(a['radius'])
    clock=a['clock'];ws=a['world'];ps=a['matrix'];gains=old['gains']
    q=unique_rows(np.vstack((active[:,1:],points((41,49),.343),data['material_sites'][::5],sample_disks(B.patches,19))))
    qq=unique_rows(np.vstack((q,data['material_sites'],points((59,67),.261),active[:,1:])))
    tt=np.unique(np.r_[data['reference_times'],clock,(np.arange(97)+.287)/97])
    gq=unique_rows(np.vstack((points((43,47),.617),B.g['q'][::4],sample_disks(B.patches,21))))
    gx=unique_rows(np.vstack((gq,points((57,65),.419),sample_disks(B.patches,41))))
    ht=np.unique(np.r_[data['period_times'],clock,(np.arange(41)+.731)/41])
    gt=np.unique(np.r_[B.ts,ht,(np.arange(83)+.793)/83])
    if [len(tt),len(qq)]!=old['held_grid'] or [len(gt),len(gx)]!=old['geometry_grid']:
        raise ArithmeticError('independent material or geometry grid changed')
    base=np.max(old['held'][0]);hb=old['marked_periods_and_area']['0'][0]
    ids=[i for i,h in enumerate(gains) if i not in old['held_gains'] and max(old['work'][i])<max(old['work'][0])-1e-8
         and old['marked_periods_and_area'][str(i)][0]<=hb+2e-8 and min(map(arb,old['signed'][i]))>arb(3)/10 and arb(old['image'][i])>0]
    if ids!=[3,4,5]:raise ArithmeticError(('genuine residual shortlist',ids))
    held,where,wide=prices(B,qq,tt,jets(qq,centers,rad),clock,ws,ps,[gains[i] for i in ids],True)
    eligible=[i for j,i in enumerate(ids) if held[j].max()<base-1e-8];basis=jets(gx,centers,rad)
    costs={i:np.zeros(4) for i in eligible};fail={}
    for t in gt:
        if all(i in fail for i in eligible):break
        Y=B.jets(t,gx);dx=basis@curve(ws,t,clock);pc=curve(ps,t,clock)
        for i in eligible:
            if i in fail:continue
            Z=physical_jets(Y,gains[i]*dx,actual_matrix(gains[i]*pc))
            v=shape(Z,B.g['fun'],float(B.cap)/10)[0].max(axis=0)
            if not np.all(np.isfinite(v)):raise ArithmeticError('nonfinite candidate geometry')
            costs[i]=np.maximum(costs[i],v)
            if v.max()>=1:fail[i]=[float(t),float(v.max())]
    good=[i for i in eligible if i not in fail]
    pick=min(good,key=lambda i:(wide[ids.index(i)].max(),held[ids.index(i)].max())) if good else 0
    rec=old.copy()
    for name,extra in (('held_gains',ids),('held',held.tolist()),('area_normalization_window',wide.tolist()),
            ('worst',where.tolist()),('spectrally_eligible',eligible),('physically_eligible',good)):
        rec[name]=old[name]+extra
    rec['sampled_geometry']={**old['sampled_geometry'],**{str(i):v.tolist() for i,v in costs.items()}}
    rec['failed_geometry']={**old['failed_geometry'],**{str(i):v for i,v in fail.items()}}
    rec['omitted_gain_completion']=B.bound;rec['chosen']=pick
    shutil.copyfile(p/cname,o/cname);report(o,fname,rec)
    print('three previously untested integrations',ids,held.tolist(),wide.tolist(),rec['sampled_geometry'],fail,pick,flush=True)


if __name__=='__main__':main()
