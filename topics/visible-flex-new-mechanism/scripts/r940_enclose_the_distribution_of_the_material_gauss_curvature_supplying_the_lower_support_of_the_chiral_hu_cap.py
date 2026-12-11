"""Enclose the material curvature distribution behind all exposed rolling-cap directions."""
import json
import sys
from fractions import Fraction as F
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

import numpy as np
import r940_certify_the_total_gauss_area_of_the_upward_definite_part_of_the_actual_chiral_hu_initial_disk as src

LEVELS=np.array([.5,.5625,.625,.6875,.75,.8125,.875,1.,1.125,1.25,1.5,1.75,2.,2.5,3.,4.,6.,8.,12.])
THRESHOLDS=np.array([.25,.5,1.,1.5,2.,3.,4.,5.,6.,8.,10.,12.,13.,14.])


def sum_upper(arr):
    return src.up(np.sum(arr)/(1-len(arr)*np.finfo(float).eps))


def bound(surface,width,n):
    angle=src.angular(n);da=src.ia(2*src.A.pi()/n)[1];maximum=0.;bands=0
    budget=np.zeros(len(LEVELS));tail=np.zeros(len(THRESHOLDS));place=None
    for rr,dr,h,hr,hrr in surface.bands(width):
        m=surface.modes(rr,h,hr,hrr)
        U,V,UU,UV,VV=[src.evaluate(m,angle,p,q) for p,q in ((1,0),(0,1),(2,0),(1,1),(0,2))]
        normal=src.cross(U,V);d=src.mag2(normal)[0]
        if d.min()<=0:raise ArithmeticError(('subdivide a true immersion band',str(rr),float(d.min())))
        l,mixed,p=src.dot(normal,UU),src.dot(normal,UV),src.dot(normal,VV)
        allowed=(l[1]>0)&(p[1]>0)
        num=np.where(allowed,np.maximum(0.,src.minus(src.mult(l,p),src.sq(mixed))[1]),0.)
        K=src.up(num/src.dn(d*d));density=src.up(num/src.dn(d*src.dn(np.sqrt(d))))
        i=int(np.argmax(K))
        if K[i]>maximum:maximum=float(K[i]);place=[str(rr),i,n]
        area=src.up(src.ia(dr)[1]*da);root=src.up(np.sqrt(K))
        # An inactive cell has zero curvature mass exactly.
        inv=np.divide(2.,root,out=np.full_like(root,np.inf),where=num>0)
        lo=src.dn(inv)
        for k,T in enumerate(LEVELS):
            amt=src.up(density*np.maximum(0.,src.up(T-lo)))
            budget[k]=src.up(budget[k]+src.up(area*sum_upper(amt)))
        for k,T in enumerate(THRESHOLDS):
            tail[k]=src.up(tail[k]+src.up(area*sum_upper(np.where(K>=T,density,0.))))
        bands+=1
    return dict(width=width,angular=n,cells=n*bands,positive_K_upper=maximum,
                largest_cell=place,levels=LEVELS.tolist(),dual_deficits=budget.tolist(),
                thresholds=THRESHOLDS.tolist(),curvature_mass_above=tail.tolist())


def main(iv,folder,out):
    spec=spec_from_file_location('certified_profile',iv);lib=module_from_spec(spec);spec.loader.exec_module(lib)
    path=next(Path(folder).rglob('attained-chiral-hu-caps-and-the-full-registered-mean-metric.json'))
    num=len(json.loads(path.read_text())['records'])
    with np.load(path.parent/('complete-chiral-hu-cap-and-metric-%02d.npz'%num)) as data:coef=data['coefficient'].copy()
    S=src.Surface(lib,coef);rows=[];out=Path(out);out.mkdir(parents=True,exist_ok=True)
    file=out/'all-material-curvature-quotas-for-the-fully-exposed-hu-crown.json'
    for width,n in ((.00043,733),(.00022,1193)):
        row=bound(S,width,n)
        rows.append(row);tmp=file.with_suffix('.partial');tmp.write_text(json.dumps(rows,separators=(',',':')));tmp.replace(file)
        print('DIRECTED CURVATURE QUANTILES OF THE INITIAL POSITIVE-DEFINITE MATERIAL',json.dumps(row,separators=(',',':')),flush=True)
        if not row['positive_K_upper']>0:raise ArithmeticError('the real positive material has positive Gaussian mass')
    for tag in ('.005','.01','.02','.04','.08','.14','.20'):
        mass=F(tag)
        lower=max([2*F('.27')*mass]+[mass*F.from_float(float(t))-F.from_float(f) for row in rows for t,f in zip(LEVELS,row['dual_deficits'])])
        printed=(10**14*lower.numerator)//lower.denominator
        print('TRACE LOWER FOR THE INVERSE GAUSS SHAPE OVER A NORMAL DISK',tag,printed,'units 1e-14',flush=True)


if __name__=='__main__':main(*sys.argv[1:])
