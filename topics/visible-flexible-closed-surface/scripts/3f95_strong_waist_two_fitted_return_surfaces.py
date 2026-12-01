"""Combine the independently fitted inner equator and normal-directed exterior of one analytic waist."""
import argparse
import importlib.util
import json
from pathlib import Path


def load(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    return m


K=load('3f95_strong_waist_clamped_inner_equator')
N=load('3f95_strong_waist_normal_directed_exterior')
Z=load('3f95_strong_waist_circle_mean_pose_budget')
Q,S,C,W=K.Q,K.S,K.C,K.W


class Family:
    def __init__(self,inner,outer):
        self.inner,self.outer=inner,outer
        if (inner.base.rings.physical!=outer.base.rings.physical
                or inner.original.metric_id!=outer.original.metric_id):
            raise ValueError('the two sides have different moving shoulders or latitude translations')
        self.original,self.m,self.rb=inner.original,inner.m,inner.rb
        self.flat,self.width,self.bs,self.rf=self.m.flat,self.m.width,self.m.bs,self.m.rf
        self.identity=dict(inner=inner.identity,outer=outer.identity,
                           shared_rings=inner.base.rings.physical,g=self.original.metric_id,
                           source=C.sha(__file__),charts='2,3 from inner; 0,1,4,5 from outer')
        self.physical=S.identity(self.identity)
    def six(self,j,x,u,h=0.):
        f=self.inner if j in (2,3) else self.outer
        return f.six(j,x,u,h)


def load_family(exterior,opening,donor,centerfield,outerfield,lam,profile,turn,analytic=True):
    original=K.M.load_family(exterior,opening,donor,1,None,analytic,float(lam))
    inner=K.Family(original,centerfield)
    normal=N.Family(original.rings,N.T.PROFILES[int(profile)],float(turn))
    outer=Q.Band(normal,outerfield,'outer')
    return Family(inner,outer)


def result(log,stage):
    for line in reversed(Path(log).read_text().splitlines()):
        if line.startswith('{'):
            obj=json.loads(line)
            if obj.get('stage')==stage:return obj
    raise ValueError(('missing completed physical stage',stage))


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('exterior','opening','donor','inner','outer','meanlog','outerlog'):
        p.add_argument(k,type=Path)
    args=p.parse_args()
    base=result(args.meanlog,'continuous-phase-latitude-terminal')
    ext=result(args.outerlog,'physical-normal-continued-terminal')
    f=load_family(args.exterior,args.opening,args.donor,args.inner,args.outer,
                  base['horizontal'],ext['profile'],ext['turn'])
    if f.outer.physical!=ext['physical'] or f.inner.base.physical!=base['physical']:
        raise ValueError('terminal physical identities differ on readback')
    C.complete(f,97,199,25)
    print(json.dumps(dict(stage='actual-combined-two-return-surfaces',physical=f.physical,identity=f.identity,
                        center_archive=C.sha(args.inner),outer_archive=C.sha(args.outer),
                        material=W.material(*W.witnesses(f)),seams=C.H.H.checks(f))),flush=True)
    Z.run(f,81,157,9)
