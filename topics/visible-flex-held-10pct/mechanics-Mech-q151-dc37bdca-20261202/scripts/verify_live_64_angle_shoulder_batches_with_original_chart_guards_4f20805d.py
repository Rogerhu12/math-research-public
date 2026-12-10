"""Use the measured 64-angle products only within a live, checked geometry.

This module does not construct an operator, select a step or re-integrate a
material block. Its spot checks call only the original undeformed chart.
"""
from contextlib import contextmanager
from copy import copy
from hashlib import sha256
import importlib
import json
from pathlib import Path
from unittest.mock import patch
import numpy as np

PROBE=["scripts/compare_the_original_64_angle_shoulder_products_in_reversible_order_4f20805d.py","8518c3706b0ec87745bfcb1c7e226bfa862a2f43df0b24002bc7c59d2c5d0953"]
PARAMETERS=["parameters/compare_the_original_64_angle_shoulder_products_in_reversible_order_4f20805d.json","9afa13355f49fba28d0ffaa75e8e2bb6e1b279f5e24458834f050e9084482aa9"]
MEASURED=["results/runs/48538716252/extension-1-measure-two-jet-angular-products-with-reversible-expression-order/output/observed_shoulder_jet_bit_patterns_and_timings.json","d4e25b10f5740852287586b46345b6c9b4153de7c71a5356ff8949965196c8de"]
BASE=Path(__file__).resolve().parents[1]


def check(v,why):
    if not v:raise ValueError(why)


def source(ref):
    path=(BASE/ref[0]).resolve()
    check(path.is_relative_to(BASE) and sha256(path.read_bytes()).hexdigest()==ref[1],
          'Different fixed shoulder source '+str(ref[0]))
    return path


def ready():
    original=source(PROBE)
    controller=importlib.import_module(original.stem)
    result=json.loads(source(MEASURED).read_bytes())
    check(Path(controller.__file__).resolve()==original and
          result['complete'] is True and result['entry']==PROBE and result['request']==PARAMETERS and
          result['all_sampled_bytes_equal'] is True and result['new_material_integrals']==result['new_equilibria']==0
          and len(result['checks'])==30 and all(len(set(t['raw']))==1 and len(t['raw'])==4 and
             t['bitwise'] and t['n'] in (1024,2048,4096) and t['rings'] in (1,2) for t in result['checks']),
          'Expected a completed bitwise natural-geometry comparison')
    source(PARAMETERS)
    return controller


def region(src,q):
    if len(q)>4:return None
    if not np.isfinite(q).all():return None
    lift=float(src.data['lift_width'])
    # Each two-ring call can be common, changing or a mixture of charts.
    return tuple(0 if s<=lift else 1 if s<=.75*src.L else 2 if s<src.L else 3 for s in q)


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
                or len(u) not in (1024,2048,4096)):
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
