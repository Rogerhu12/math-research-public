"""Continuous physical metric of real fixed-g shoulder fields in the canonical material atlas."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import sys

import numpy as np

from run_angular_refinement import digest,read,rules,run,write


BASE_TENSOR='a25fbebcbd0acdb2a516e350294b8407a29dcdd722316aa072bffaa3394fb5e6'
METRIC='7dbece97bee21ef7c3c7ea5c340752e391896712bd0edc115d6dd1c910ca077c'
CASES={
    'r170':('0180993252f0a8396e87223cfee0d8b79d1d5435e2876ab83467b14b3970f06e','de5ba9a3b537445861d7da4b81b1c5d69142d81ac3056efabf055cf4012d4dd0',32),
    'native32':('a17cef96631f95b67a8820847f0e5a667522838d0f5f339a5832d459184da20c','d63dbc011d4b601009eb6177a62ab2cd3ae2d09068bac721212abed61eebf38f',32),
    'free42':('054cc63e744c04b91ebc881dc159f3a1748ea9172cb69a6541aada05d39e13b4','050cb9a7fcf4ac8dfb936f193b79df40dec4b93d583e1854591c3cfc07989af7',42)
}
HERE=Path(__file__).resolve().parent
SCRIPTS=HERE.parents[1]
TWO=HERE.parent/'twofold'
PROFILE=SCRIPTS/'resume_605683e0/regular_prefix/true_profile.py'


def locate(folder,name,sha):
    candidates=sorted(p for p in folder.rglob(name) if digest(p)==sha)
    if not candidates:raise FileNotFoundError(f'{folder}/{name} at {sha}')
    return candidates[0]


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root',type=Path,required=True);p.add_argument('--case',choices=CASES,required=True)
    ns=p.parse_args();r=ns.root.resolve();label=ns.case;raw,physical,modes=CASES[label]
    out=r/'whole-shoulder-metric';out.mkdir()
    def invoke(script,*args):
        code=run([sys.executable,'-u',script,*args],r)
        if code:raise RuntimeError(f'{script} exited {code}')
    trained=locate(r/'certified','tensor.npz',BASE_TENSOR)
    anchor=read(trained.with_name('tensor-binding.json'))
    assert anchor['tensor_sha256']==BASE_TENSOR and anchor['source_metric']==METRIC
    assert (anchor['source_raw_sha256'],anchor['source_physical_sha256'])==CASES['r170'][:2]
    with np.load(trained) as base:
        peak=float(base['physical_peak']);caps=np.asarray(base['turn_caps']).copy()
        L=float(base['physical_end']);rs=float(base['radius_jets'][1,0,-1])
        assert L==float(base['knots'][-1]) and float(base['radius_jets'][2,0,-1])==0.
    if label=='r170':
        file=trained;binding=anchor
    else:
        packet=locate(r/'origin','state.npz',raw).parent
        summary=read(packet/'summary.json')
        assert summary['annular_metric']==METRIC and summary['solver_success'] and summary['fixed']
        assert summary['modes']==modes and digest(packet/'physical.npz')==summary['quintic_sha256']==physical
        assert float(summary['peak'])==peak and np.array_equal(summary['turn_caps'],caps)
        if label=='free42':
            selected=read(r/'origin/m42/selected.json')
            assert selected['label']=='free-002' and selected['raw_sha256']==raw and selected['physical_sha256']==physical
            assert (r/'origin'/selected['packet']).resolve()==packet and selected['metric']==METRIC
        invoke(TWO/'restore_sources.py','--repo',os.environ['GITHUB_WORKSPACE'],'--out',r/'native-shoulder')
        from e459_shoulder_diameter import build
        tensor_dir=out/'cartesian';tensor_dir.mkdir()
        _,binding=build(packet,r/'native-shoulder/bundle/topics/visible-flexible-closed-surface',tensor_dir,1024,175,1)
        file=tensor_dir/'tensor.npz';assert binding['tensor_sha256']==digest(file)
        assert (binding['source_raw_sha256'],binding['source_physical_sha256'])==(raw,physical)
    assert binding['source_metric']==METRIC
    with np.load(file) as data:
        L_here=float(data['physical_end']);rs_here=float(data['radius_jets'][1,0,-1])
        atlas=dict(reference_tensor=BASE_TENSOR,metric=METRIC,peak=peak.hex(),turn_caps=[float(x).hex() for x in caps],
                   reference_L=L.hex(),reference_rs=rs.hex(),current_L=L_here.hex(),current_rs=rs_here.hex(),rss=float(data['radius_jets'][2,0,-1]).hex())
        write(out/'atlas.json',atlas)
        assert float(data['physical_peak'])==peak and np.array_equal(data['turn_caps'],caps)
        assert L==L_here==data['knots'][-1] and rs==rs_here and float(data['radius_jets'][2,0,-1])==0.
    # These are the frozen dyadic meridian inputs. The auxiliary quintic radius
    # is used only in the interval norm transfer, never as the physical target.
    R=.295;W=.06395095586840946
    meta=dict(physical_cut=dict(radius=R,backgroundSlope=W),frozen_peak=peak,turn_caps=caps.tolist())
    write(out/'fixed-target.json',meta)
    invoke(TWO/'analytic_center_metric.py','--data',file,'--out',out/'auxiliary.json','--center-boxes',512,'--threshold','8e-7')
    invoke(PROFILE,'--data',file,'--provenance',out/'fixed-target.json','--auxiliary',out/'auxiliary.json','--out',out/'physical.json')
    a=read(out/'auxiliary.json');b=read(out/'physical.json')
    assert b['physical_metric_transfer_paid'] and b['fixed_target_independent_of_auxiliary_mesh'] and b['auxiliary_metric_upper']==a['auxiliary_full_metric_upper']
    result=dict(case=label,metric=METRIC,shoulder_raw=raw,shoulder_physical=physical,meridian_fixed_atlas=atlas,
                tensor=digest(file),tensor_binding=binding,analytic_center_and_auxiliary=digest(out/'auxiliary.json'),physical_transfer=digest(out/'physical.json'),
                relative_metric_upper=b['full_physical_metric_upper'],within_1e_6=b['passes_1e_6'],auxiliary_max=a['worst'],all_angular_lifts=a['center_differential_upper'],
                R=R.hex(),W=W.hex(),scope='Whole finite shoulder, all material angles, analytic central lift and full fixed physical meridian. The cap rim and the coupled surface are separate requirements.')
    write(out/'receipt.json',result)
    print('REAL_WHOLE_SHOULDER_FIXED_PHYSICAL_METRIC',json.dumps(result),flush=True)
    rules(r)


if __name__=='__main__':main()
