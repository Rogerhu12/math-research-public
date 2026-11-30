"""Continue the already solved R=.52 W=.30 disk on its ordinary convex equator, then freeze the physical shoulder."""
import argparse,json,sys
from functools import partial
from pathlib import Path
from types import SimpleNamespace
from regular_cap_darboux import digest,write
from regular_cap_factory import FIXED_R052_W030
SOFT=Path(__file__).resolve().parents[2]/'geometry_605683e0_cone/soft_turns'
sys.path.insert(0,str(SOFT))
from plateau_profile import PlateauTurns
from steep_joint import step,disk_port

def actual(a,prior,dest,q,m,tol,freeze=None):
    disk=FIXED_R052_W030
    inp=json.loads((prior/'summary.json').read_text())
    if not (inp['solver_success'] and inp['protection_homotopy']==0 and inp['true_inlet_lift']==0 and
            inp['config_sha256']==disk.sha256 and inp['turn_caps']==[2.7,2.35]):
        raise ValueError('A complete ordinary-equator physical parent is required')
    ar=SimpleNamespace(source=a.source,out=dest,restart=prior,freeze=freeze,variant='r052',
                       q=q,modes=m,lam=0.,tol=tol)
    try:
        step(ar,disk=disk,port_provider=partial(disk_port,disk),profile=PlateauTurns,
             control=(2.7,2.35),profile_source=SOFT/'plateau_profile.py')
    except (RuntimeError,ValueError,FloatingPointError,ArithmeticError) as err:
        dest.mkdir(exist_ok=True);write(dest/'failure.json',dict(source=inp['raw_sha256'],q=q,M=m,error=repr(err)))
        print('ORIGINAL-R52-STOP',q,m,repr(err),flush=True)
        return False
    out=json.loads((dest/'summary.json').read_text());res=json.loads((dest/'response.json').read_text())
    if freeze:
        assert out['fixed'] and out['peak']==json.loads((freeze/'summary.json').read_text())['peak']
    else:assert not out['fixed'] and abs(out['actual_primary']-q)<1e-12
    assert out['protection_homotopy']==0 and out['true_inlet_lift']==0 and out['cap_metric_sha256']==disk.sha256
    assert abs(out['axis_support_gap']-2*out['actual_primary'])<2e-11 and out['solver_success']
    assert res['cap_field_sha256']==digest(dest/'cap-field.npz')
    print('ORIGINAL-R52-ACCEPT',json.dumps(dict(q=out['actual_primary'],G=out['axis_support_gap'],peak=out['peak'],
          M=m,nodes=out['nodes'],tol=tol,fixed=out['fixed'],shoulder_metric=out['audit']['metric_l1'],
          first=res['all_represented_first_gap'],second=res['all_represented_second_gap'],cap_full=res['full_darboux_grid_max'],
          disk_A=res['minimum_A'],state=out['raw_sha256'],cap_state=res['cap_field_sha256'])),flush=True)
    return True

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('source','seed','out'):p.add_argument('--'+k,type=Path,required=True)
    a=p.parse_args();a.out.mkdir()
    meta=json.loads((a.seed/'summary.json').read_text())
    assert meta['raw_sha256']=='76d691af2053dd38101315f6ed6009b75133f24cb78a8c94c179db69c8bc3783'
    prior=a.seed;q=.08;m=8;inc=.01;count=0;rejected_upgrades=set();goal=.165
    while q<goal-1e-12 and count<65:
        target_level=8 if q<.095 else 10 if q<.125 else 12 if q<.148 else 14
        desire_up=m<target_level and (round(q,6),m) not in rejected_upgrades
        new_m=m+2 if desire_up else m
        v=q if desire_up else min(q+inc,goal)
        count+=1;dest=a.out/f'design-{count:03d}'
        if actual(a,prior,dest,v,new_m,3e-7):
            prior=dest;m=new_m;q=v
            if not desire_up:inc=min(.01,inc*1.4)
        elif desire_up:rejected_upgrades.add((round(q,6),m))
        else:
            inc/=2
            if inc<.0002:break
    frozen=[]
    if q>=.15:
        datum=prior
        for lev in sorted(set([m,m+2,m+4,min(22,m+6)])):
            target=a.out/f'frozen-{lev:03d}'
            if not actual(a,prior,target,q,lev,1.2e-7 if lev<=m+2 else 7e-8,freeze=datum):break
            frozen.append(digest(target/'state.npz'));prior=target
    write(a.out/'terminal.json',dict(last_design_q=q,last_design_modes=m,fixed_g_fields=frozen,
          last_true_field=digest(prior/'state.npz'),target_q=goal,
          scope='Ordinary equator with two regular disks. The frozen stages retain one specified physical metric and R/W, while the earlier amplitude designs can have different peaks. The pole flattening, complete metric and reach require the same final tensor.'))

if __name__=='__main__':main()
