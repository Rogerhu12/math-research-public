"""Freeze the exact rational initial patch source and the Arb-enclosed coefficients of every genuine ambient map."""
from pathlib import Path
from fractions import Fraction as F
import math
import numpy as np
from flint import ctx
import r940_certify_the_repaired_torus_initial_diameter_and_both_physical_curvature_contacts_using_its_complete_ambient_maps as enclosure


def main():
    ctx.prec=128;U=2**40
    z=np.load(next(Path('genuine-repair').rglob('actual-focal-repair-field-on-the-whole-registered-torus.npz')))
    v=enclosure.Map(enclosure.first.driver.World(),z['controls'],z['labels'],F(0));o=v.under
    def scalar(x):
        l=enclosure.lower(x,U)*U;h=enclosure.upper(x,U)*U
        if l.denominator!=1 or h.denominator!=1 or max(abs(l),abs(h))>=2**52:raise ArithmeticError('world coefficient outside exact quantization')
        return [str(l.numerator),str(h.numerator)]
    def flatten(z):
        if isinstance(z,(list,tuple)):return sum((flatten(x) for x in z),[])
        return scalar(z)
    data=[]
    def put(v):data.append(' '.join(flatten(v)))
    put(o.Aworld);put(v.lin);put(v.s)
    data.append(str(len(o.one)))
    for c,b,m in o.one:put([c,b,enclosure.first.imul(m,enclosure.first.eye()),v.u1])
    data.append(str(len(o.two)))
    for c,b,m in o.two:put([c,b,m,v.u2])
    data.append(str(len(v.c)))
    for i,(c,n,k) in enumerate(zip(v.p,v.n,v.c)):put([c,n,v.inv[i%2],k])
    Path('true-world-intervals.txt').write_text('\n'.join(data)+'\n')
    with open('raw-rational-world-net.bin','wb') as f:
        np.array([o.denom],dtype='<i8').tofile(f);np.asarray(o.data,dtype='<i8').tofile(f)
if __name__=='__main__':main()
