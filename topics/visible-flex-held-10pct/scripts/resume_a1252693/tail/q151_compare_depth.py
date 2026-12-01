"""Compare two genuinely re-solved physical depths at the identical twofold Dirichlet height and fixed metric."""
import argparse,json
from pathlib import Path
import numpy as np
from q151_annulus import digest

def load(p):return json.loads(p.read_text())

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for n in ('old-work','new-work','old-patch','new-patch','out'):p.add_argument('--'+n,type=Path,required=True)
    a=p.parse_args();w0,w1=(load(z/'binding.json') for z in (a.old_work,a.new_work));u,v=(load(z/'patch.json') for z in (a.old_patch,a.new_patch));c0,c1=(load(z/'circles.json') for z in (a.old_patch,a.new_patch));r0,r1=(load(z/'runtime.json') for z in (a.old_work,a.new_work));h=w0['h']
    for k in ('annulus_sha256','annulus_geometry','annulus_scale','h','physical_ri','physical_w','normalized_U','computational_H','template','graph'):assert w0[k]==w1[k]
    for k in ('linearFar','linearSteps','steps','quadrature','spacing','modes','physicalSlopeFactor','shootingParts'):assert r0[k]==r1[k]
    assert u['depth']==r0['depth']<v['depth']==r1['depth'] and u['cuff']==v['cuff'] and u['physical_metric']==v['physical_metric']==w0['annulus_geometry'];n=u['depth'];assert len(c0['circles'])==n and len(c1['circles'])==v['depth']
    comps=[]
    for i in range(n):
        old,new=c0['circles'][i],c1['circles'][i];assert old['n']==new['n']==144*(i+1) and old['radius']==new['radius']
        vals=lambda q:(h*np.asarray(q['height']),np.r_[q['meanSlopeCorrection'],q['slope']],np.r_[q['meanSecondCorrection'],q['second']]/h)
        diff=[float(max(abs(x-y))) for x,y in zip(vals(old),vals(new))];comps.append(dict(raw=i+1,physical_radius=h*old['radius'],height_max=diff[0],slope_max=diff[1],second_max=diff[2]))
    report=dict(metric=u['physical_metric'],annulus_sha=w0['annulus_sha256'],stages=[144*n,144*v['depth']],physical_cut=w0['physical_ri'],cuff=u['cuff'],same_complete_outer_H=True,linear_far=r0['linearFar'],linear_steps=r0['linearSteps'],original_state_hashes=[u['source_state'],v['source_state']],shared_circles=comps,patch_radius=[u['terminal'],v['terminal']],patch_metric_bound=[u['relative_metric_correction_bound'],v['relative_metric_correction_bound']],patch_hessian_bound=[u['euclidean_polar_hessian_correction_bound'],v['euclidean_polar_hessian_correction_bound']],scope='Two fully recomputed nonlinear physical shooting domains on exactly the same deep meridian and boundary height. Changes in the terminal patch bounds describe that local C2 reconstruction alone.')
    a.out.write_text(json.dumps(report,indent=2)+'\n');print(report)
if __name__=='__main__':main()
