"""Independent all-chart, all-six-jet observer on actual rolled shoulder + two separate Cartesian bands."""
import argparse,importlib.util,json,hashlib
from pathlib import Path
import numpy as np
def load(n,path=None):
    spec=importlib.util.spec_from_file_location(n,path or Path(__file__).with_name(n+'.py'))
    val=importlib.util.module_from_spec(spec);spec.loader.exec_module(val);return val
S=load('3f95_short_waist_rolled_two_bands')
def main():
    q=argparse.ArgumentParser();q.add_argument('seed',type=Path);q.add_argument('field',type=Path)
    q.add_argument('--parent-source',type=Path);q.add_argument('--rad',type=int,default=52)
    q.add_argument('--angles',type=int,default=131);q.add_argument('--phases',type=int,default=7)
    o=q.parse_args();R=load('3f95_strong_waist_complete_rolled_shoulder',o.parent_source)
    m=R.Outer(o.seed);W=load('3f95_short_waist_rolled_material');mat=W.verify(o.field)
    with np.load(o.field,allow_pickle=False) as raw:
        n=int(raw['spans']);modes=raw['ks'];co=raw['c']
        assert str(raw['physics'])==R.EXPECTED and str(raw['target'])==S.TARGET
    s=S.Bands(m,n,len(modes))
    class Field:
        def __init__(self):
            self.__dict__.update(m.__dict__);self.__dict__['target']=m.target
        def six(self,j,t,u,theta=0.,mark=True):
            base=m.six(j,t,u,theta,mark)
            fm=s.factors(j,t);u=np.atleast_1d(u)
            rot=np.array([[np.cos(theta),np.sin(theta),0],[-np.sin(theta),np.cos(theta),0],[0,0,1.]])
            harm=[S.X.A.J.fs(u-theta,s.ks,k) for k in range(3)]
            for z,(a,b) in zip(base,S.X.J.JET):
                coef=(fm[a]@co.reshape(s.nr,-1)).reshape(len(t),s.nu,3)
                z+=np.einsum('rmc,um->ruc',coef,harm[b],optimize=True)@rot
            return base
    ff=Field()
    # The inherited bare evaluator uses the original meridional factors for the mark target.
    ff.sheet=m.sheet
    obs=R.observe(ff,o.rad,o.angles,o.phases)
    print(json.dumps(dict(field=S.X.sha(co),archive=hashlib.sha256(o.field.read_bytes()).hexdigest(),material=mat,independent=obs)))
if __name__=='__main__':main()
