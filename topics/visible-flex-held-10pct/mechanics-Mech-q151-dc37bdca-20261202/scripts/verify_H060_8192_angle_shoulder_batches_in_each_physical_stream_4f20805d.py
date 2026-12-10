"""The 8192-only measured geometry guard for the primary F51 material points."""
from contextlib import contextmanager
from copy import copy
from unittest.mock import patch
import json
import numpy as np
import verify_live_64_angle_shoulder_batches_with_original_chart_guards_4f20805d as original

PROBE=["scripts/compare_H060_original_8192_angle_geometry_and_live_spline_shortcuts_4f20805d.py","72535b3676fb47c5d4ad192a2747a37e1b03760c5ab591dc8679e82a8d3e85e0"]
PLAN=["parameters/compare_H060_original_8192_angle_geometry_and_live_spline_shortcuts_4f20805d.json","b2e8630c6b9d1412474db7caaa68f9ce6d9d6aadf862ac67091b1516bd5a6138"]
MEASURED=["results/runs/48560006543/extension-1-compare-H060-8192-angle-jets-at-original-F51-order/output/H060_8192_angular_shoulder_jets_and_original_spline_comparison.json","a88c00bf6ace645537d1ba51449c2e3d003f530e2af0ea0e9a4db01a65df6406"]
GUARDS=["scripts/verify_live_64_angle_shoulder_batches_with_original_chart_guards_4f20805d.py","3cb759251e49d37379ae3ba3a594eba91da4331c935a529ed162950d33a2e93c"]
check,source,region=original.check,original.source,original.region


def ready():
    from pathlib import Path
    check(source(GUARDS)==Path(original.__file__).resolve(),'Different jet checks')
    source(PROBE)
    source(PLAN)
    result=json.loads(source(MEASURED).read_bytes())
    check(result['complete'] and result['all_sampled_bytes_equal'] and result['entry']==PROBE and
          result['request']==PLAN and result['new_equilibria']==result['new_material_integrals']==0
          and len(result['checks'])==10 and all(r['n']==8192 and r['rings'] in (1,2) and
          r['bitwise'] and len(r['raw'])==6 and len(set(r['raw']))==1 and
          r['scalar_count']==r['n']*r['rings']*18 for r in result['checks']),
          '8192 comparison not complete')
    return original.ready()


@contextmanager
def verified_geometry(stream):
    controller=ready()
    report=dict(measured=MEASURED,active=False,checks=[],original_calls=0,fast_calls=0,extra_material_work=0)
    target=getattr(getattr(stream,'old',None),'_geom',None)
    try:
        plain=copy(target)
        check('jets' not in vars(target) and '_shoulder' not in vars(plain.source),
              'Different live jet dispatch')
        fast,tables=controller.batched(plain,192*2**20)
    except (AttributeError,KeyError,TypeError,OSError,ValueError) as error:
        report.update(reason=str(error)[:240])
        yield report
        return
    report.update(active=True,tables=tables.stats)
    live={}
    def invoke(chart,q,u,**kwargs):
        def original():
            report['original_calls']+=1
            return plain.jets(chart,q,u,**kwargs)
        if (chart!='shoulder' or kwargs.get('reference','q151')!='q151' or not 1<=len(q)<=4
                or len(u)!=8192):
            return original()
        q,u=np.asarray(q),np.asarray(u)
        if q.ndim!=1 or u.ndim!=1 or q.dtype!=np.float64 or u.dtype!=np.float64:
            return original()
        kind=region(plain.source,q)
        if kind is None:return original()
        alpha=float(kwargs.get('alpha',0.))
        side=int(kwargs.get('side',1))
        key=(kind,side,alpha,len(u),controller.digest(u))
        count=live.get(key,0)
        if not count and len(live)>=24:return original()
        if count<0:return original()
        tested=count in (0,1) or (count+1)%512==0
        new=fast(chart,q,u,**kwargs)
        if tested:
            old=original()
            left,right=controller.digest(old),controller.digest(new)
            same=(old.shape==new.shape==(6,len(q),len(u),3) and
                  old.dtype==new.dtype==np.float64 and left==right)
            report['checks'].append(dict(key=list(key),q=controller.digest(q),ordinal=count,
                original=left,proposed=right,equal=same))
            if not same:
                check(count<2,'An active geometric region no longer matches the original jet bytes')
                live[key]=-1
                return old
            live[key]=count+1
            return old
        live[key]=count+1
        report['fast_calls']+=1
        return new
    with patch.object(target,'jets',invoke):
        yield report
