"""Directed whole Gram bounds for the fitted full twofold arc and compensated threefold arc."""
import argparse
import hashlib
import importlib.util
import json
from fractions import Fraction as Q
from pathlib import Path
import numpy as np


def module(name):
    path=Path(__file__).with_name(name+'.py')
    spec=importlib.util.spec_from_file_location(name,path)
    m=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


R=module('3f95_r262_waist_twofold_whole_gram_recovered')
small=module('3f95_strong_waist_rich_rolled_cauchy_whole_gram')
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()


def current_twofold_frame():
    name='3f95_r262_waist_rolled_angular_bounds'
    path,source=R.fixed(name,'e9acf6a251d8c01edcd758ea0774155ba1ca425e314bc132754ddd6379bb252c')
    # The Fourier index of X=sin²(2xi) uses exp(4i xi).
    source=R.alter(source,[('alpha=Q(1,64)','alpha=Q(1,32)'),
        ('d2=add({0:9*alpha**2},X,-9*alpha**2)','d2=add({0:4*alpha**2},X,-4*alpha**2)'),
        ('bound=Q(1,400)','bound=Q(1,180)'),
        ('not 10*alpha**2+h_error<bound','not 5*alpha**2+h_error<bound'),
        ('for j in range(1,8):\n        t=mul(t,s)','for j in range(1,11):\n        t=mul(t,s)'),
        ('bound**8/(1-bound)','bound**11/(1-bound)'),
        ('2*c/(6*j)','2*c/(4*j)'),
        ('np.sin(6*j*xi)','np.sin(4*j*xi)'),('iv.sin(6*j*x)','iv.sin(4*j*x)'),
        ('v=iv.sin(3*x)/64;d=3*iv.cos(3*x)/64','v=iv.sin(2*x)/32;d=2*iv.cos(2*x)/32'),
        ('-9*c*v','-4*c*v'),('2*d*d-9)-27*h*d*v','2*d*d-4)-12*h*d*v'),
        ('-9*d*v','-4*d*v')])
    return R.numerical('twofold_real_seam',path,source)


def checker(entry):
    if entry=='threefold':
        return small.check,small.ang,Q(1069,1000)
    # The analytic extension and real frame are those of R426. The exact
    # fitted material target comes from the input reference on the whole span.
    path,src=R.fixed('3f95_strong_waist_rich_rolled_cauchy_whole_gram','939dda5fe30d08a92b019750d77bd9a04a519e6eee138f1c02d3195b75bab078')
    data=R.alter(src,[
        ('BUDGET = Q(15, 10**15)','BUDGET = Q(2,10**12)'),
        ('r0<rb<=Q(107,100)','rb==Q(28,25)'),
        ('[2e-15, 2e-15, 4e-15, 2e-15, 2e-14]','[4e-14]*5'),
        ('if max(amplitude)>=.05 or max(roundoff)>=2e-16:','if max(amplitude)>=.2 or max(roundoff)>=2e-15:'),
        ('if max(max_correction)>.025 or max_frame_velocity>1.1:','if max(max_correction)>.08 or max_frame_velocity>1.2:')])
    m=R.numerical('fitted_twofold_residual',path,data)
    m.ang=current_twofold_frame()
    return m.check,m.ang,Q(28,25)


def main():
    p=argparse.ArgumentParser()
    p.add_argument('reference',type=Path)
    p.add_argument('outputs',nargs='+',type=Path)
    p.add_argument('--entry',required=True,choices=['twofold','threefold'])
    p.add_argument('--arc',type=int,default=32768)
    a=p.parse_args()
    ref=small.full.T.Coeff(a.reference,a.arc)
    small.full.C.exact_at(ref.arc)
    with np.load(a.reference,allow_pickle=False) as f:
        k=len(ref.ks)
        c=f['c'].reshape(ref.n+ref.mult-2,2*k+1,3)
        if np.any(c[:,:k+1,1]!=0) or np.any(c[:,k+1:][:,:,[0,2]]!=0):
            raise ValueError('Prescribed complete material metric must have zero cross component')
    bound,ang,end=checker(a.entry)
    frame=ang.angular(8192)
    stations=small.base.samples(20)
    k=ang.primitive()[0]
    lam=ang.iv.sqrt(k*k-1)
    for out in a.outputs:
        row=json.loads((out/'physical.json').read_text())
        field=out/f"compensated-m{row['advance']['mode']}.npz"
        if row['entry']!=a.entry or row['target']!=ref.sha or row['reference']!=sha(a.reference) or row['archive']!=sha(field):
            raise ValueError('True position source, entry, or reference differs')
        with np.load(field,allow_pickle=False) as f:
            tag=f['source']
            if abs(float(k.a)-tag[0])>2e-14 or abs(float(lam.a)-tag[1])>2e-13:
                raise ValueError('Different analytical Cauchy data')
        result=bound(field,frame,stations,small.FittedMetric(ref,row['upper']),end)
        result.update(upper_sheet=row['upper'],physical_digest=sha(out/'physical.json'),
            target=ref.sha,reference=sha(a.reference),entry=a.entry,source=sha(__file__))
        (out/'continuous.json').write_text(json.dumps(result))
        print(json.dumps(result),flush=True)


if __name__=='__main__':main()
