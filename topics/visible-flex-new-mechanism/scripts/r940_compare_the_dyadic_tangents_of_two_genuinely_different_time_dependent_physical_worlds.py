"""Prove a signed comparison of two genuine material-time spectra without assuming where either maximum occurs."""
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from exact_product_metric_window import complete_window

def binary(v):
    v=F(v);d=v.denominator
    if d&(d-1) or F(float(v))!=v:raise ValueError('an exact binary comparison coefficient is required')
    return float(v).hex()

def comparison(Y,X,yd,xd,ref,rd,w,c,f,fd,L,eta,cpp_file,scale=F(1)):
    L=F(L);eta=F(eta)
    if not 0<eta<L<1:raise ValueError('expected a positive old lower bound and a smaller gain')
    if Y.shape!=X.shape or Y.shape!=(436,97,101,3):raise ValueError('unaligned real physical torus movies')
    denominators=[int(n) for n in (yd,xd,rd)];common=max(denominators)
    if any(n<=0 or n&(n-1) for n in denominators):raise ValueError('physical denominators must be binary')
    uy,ux=[common//n for n in denominators[:2]]
    if int(np.max(abs(Y)))*uy+int(np.max(abs(X)))*ux>=2**53:raise ValueError('nonexact binary differences')
    raw=Path('new-minus-old-exact-world.f64')
    with raw.open('wb') as o:
        for new,old in zip(Y,X):((new*uy-old*ux).astype('<f8')/common).tofile(o)
    Path('static-log-factor.meta').write_text(f'{f.shape[0]} {f.shape[1]} {fd}\n'+' '.join(str(int(v)) for v in f.ravel())+'\n')
    h=Path('frozen_product_tile.hpp');cpp=Path('joined_metric.cpp');hs=h.read_text();cs=cpp.read_text()
    line='bool pass(';key='    rest.open("world/continuous-joined-material-boxes-remaining.txt");'
    if hs.count(line)!=1 or cs.count(key)!=1:raise ValueError('unrecognized material cover')
    hh=Path(cpp_file).read_text()
    if hh.count('THRESHOLD')!=1 or hh.count('GAIN')!=1:raise ValueError('mixed physical comparison code mismatch')
    native=hs[:hs.index(line)]+hh.replace('THRESHOLD',binary(L-eta)).replace('GAIN',binary(eta))
    if min(scale.numerator,scale.denominator)<=0 or max(scale.numerator,scale.denominator)>=2**52:raise ValueError('scale must be a pair of exactly representable positive integers')
    native=native.replace('SCALE_NUM',str(scale.numerator)+'.0').replace('SCALE_DEN',str(scale.denominator)+'.0')
    addition=r'''
    if(shears.size()!=4)return 14;
    ifstream diff("new-minus-old-exact-world.f64",ios::binary);Grid dd{5,nx,ny,3,nt,{}};
    read_values(diff,dd.c,size_t(nt)*nx*ny*3);
    if(diff.peek()!=ifstream::traits_type::eof())return 15;
    shears.push_back(std::move(dd));
    read_logfactor();
    if(shears.size()!=6||shears[4].dim!=3||shears[4].nt!=nt||shears.back().dim!=1||shears.back().nt!=1)return 16;
'''
    try:
        h.write_text(native);cpp.write_text(cs.replace(key,key+addition))
        v,n,left=complete_window(Y,ref,w,c,L-eta,net_den=yd,reference_den=rd)
    finally:h.write_text(hs);cpp.write_text(cs);raw.unlink(missing_ok=True)
    return dict(visits=v,positive=n,remaining=left,complete=left==0,old_lower=[L.numerator,L.denominator],decrease=[eta.numerator,eta.denominator])
