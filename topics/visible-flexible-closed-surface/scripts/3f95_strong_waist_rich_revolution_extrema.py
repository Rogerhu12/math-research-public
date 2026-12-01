"""Directed centered Horner extension for the factored fitted-shoulder polynomials."""
import importlib.util
from pathlib import Path
import numpy as np

spec=importlib.util.spec_from_file_location('disc',Path(__file__).with_name('3f95_strong_waist_rich_revolution_discriminant.py'))
C=importlib.util.module_from_spec(spec)
spec.loader.exec_module(C)
horner=C.value

def mean_value(p,v):
    mid=C.I((v.l+v.h)/2)
    raw=horner(p,v)
    center=horner(p,mid)+(v-mid)*horner(C.diff(p),v)
    lower=np.maximum(raw.l,center.l)
    upper=np.minimum(raw.h,center.h)
    if np.any(lower>upper):raise ArithmeticError('inconsistent polynomial enclosures')
    return C.I(lower,upper)

if __name__=='__main__':
    C.value=mean_value
    C.main()
