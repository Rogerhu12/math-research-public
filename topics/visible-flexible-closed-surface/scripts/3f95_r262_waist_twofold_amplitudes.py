"""Independent fixed-amplitude twofold cuffs and their physical full-shoulder jets."""
import argparse
from fractions import Fraction as Q
from pathlib import Path
import importlib.util
import hashlib
import json

HERE=Path(__file__).resolve().parent
SOURCE='955468fbf5d4ec1aa06e520924febbc8bc10f4640b78f06147abdccd54b2ccfe'


def model(alpha):
    """Return one physical field evaluator with an immutable selected cuff amplitude."""
    a=Q(alpha)
    if a not in (Q(1,32),Q(2,25),Q(9,50),Q(23,100)):
        raise ValueError('Select one of the four registered independent fixed cuff amplitudes')
    path=HERE/'3f95_r262_waist_twofold_shoulder.py'
    if hashlib.sha256(path.read_bytes()).hexdigest()!=SOURCE:raise ValueError('Different position source')
    spec=importlib.util.spec_from_file_location('rolled_twofold_'+str(a.numerator)+'_'+str(a.denominator),path)
    result=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    result.AMPLITUDE=float(a)
    return result


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--amplitude',type=Q,required=True)
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--mode',type=int,default=72)
    p.add_argument('--angles',type=int,default=304)
    p.add_argument('--step',type=float,default=.00032)
    p.add_argument('--cells',type=int,default=144)
    p.add_argument('--observation',type=int,nargs=2,default=(289,457))
    a=p.parse_args();base=model(a.amplitude)
    loc=a.out/(str(a.amplitude.numerator)+'-'+str(a.amplitude.denominator))
    result=base.run(a.mode,a.angles,a.step,a.cells,loc)
    print(json.dumps(dict(amplitude=str(a.amplitude),**result)),flush=True)
    print(json.dumps(dict(amplitude=str(a.amplitude),**base.observe(loc/f'compensated-m{a.mode}.npz',*a.observation))),flush=True)
