"""Export exactly enclosed physical coefficients and check the two offset Jacobians on geometric cube faces."""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from flint import arb,ctx

import r940_certify_the_actual_six_material_witnesses_of_the_fourth_spherical_shape_and_its_nine_layer_full_positive_clock as exact


def interval(value):
    x=arb(value);lo=np.nextafter(float(x.lower()),-np.inf);hi=np.nextafter(float(x.upper()),np.inf)
    if not np.isfinite(lo+hi):raise ArithmeticError('nonfinite exported coefficient')
    return f'{lo:.17g} {hi:.17g}'


def serialize(base,stages,r):
    entries=[interval(r),interval(base['normalization'][0]),interval(base['normalization'][1]),str(len(base['field']))]
    for i,(v,a) in enumerate(zip(base['field'],base['axes'])):
        entries.extend([str(int(np.sqrt(i))),interval(v),*(interval(z) for z in a)])
    entries.append(str(len(stages)))
    for g,s,q in stages:
        active=[(a,z) for a,z in zip(g.a,g.z) if any(x!=0 for x in a)]
        entries.extend([interval(s),interval(q),interval(g.var),str(len(active))])
        for a,z in active:entries.extend([*(interval(x) for x in z),*(interval(x) for x in a)])
    return '\n'.join(entries)+'\n'


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True);ctx.prec=192
    get=lambda name:np.load(next(root.rglob(name)))
    first=get('physical-shortcut-and-chord-correction.npz');last=get('physical-corrections-of-both-ends-and-recomputed-initial-diameter.npz')
    route=get('two-physically-scaled-endpoints-and-all-six-relaxed-intrinsic-paths.npz')
    peak=get('time-local-focal-repair-on-the-two-changed-three-mark-endpoints.npz')
    fourth=get('actual-reselected-three-intrinsic-sides-and-both-changed-fourth-layer-spherical-sections.npz')
    model=exact.core.fit.bank.old.Actual(root,cfg);base=exact.core.make_base(root,model)
    stages,profiles=exact.physical_stages(first,last,route,peak,fourth)
    cpp=Path(__file__).with_name('r940_interval_geometric_rays_for_four_successive_spherical_deformations.cpp')
    binary=out.parent/'four_layer_interval_rays'
    subprocess.run(['g++','-std=c++17','-O3','-fno-fast-math','-ffp-contract=off',str(cpp),'-o',str(binary)],check=True)
    for i in cfg['endpoints']:
        coeff=out/f'endpoint-{i}-exported-intervals.txt';coeff.write_text(serialize(base[i],stages[i],arb(cfg['radius'])))
        unresolved=out/f'endpoint-{i}-unresolved-cube-addresses.txt'
        result=subprocess.run([str(binary.resolve()),str(coeff),str(unresolved),str(cfg['start']),str(cfg['depth'])],
                stdout=subprocess.PIPE,text=True,check=False)
        print('ENDPOINT',i,'radius',cfg['radius'],result.stdout,flush=True)
        if result.returncode not in (0,3):raise RuntimeError(('unexpected interval evaluator exit',result.returncode))
        if result.returncode==3:
            (out/f'endpoint-{i}-specific-obstruction.txt').write_text(result.stdout)
            continue
        data=np.loadtxt(unresolved,dtype=np.int32,ndmin=2) if unresolved.stat().st_size else np.zeros((0,4),np.int32)
        np.savez_compressed(out/f'endpoint-{i}-initial-directed-spatial-cover.npz',remaining=data,radius=cfg['radius'],statistics=result.stdout)
        unresolved.unlink()
        print('DIRECTED TRUE TWO-SIDED FOCAL AND SUPPORT COVER',i,'UNRESOLVED',len(data),flush=True)
if __name__=='__main__':main()
