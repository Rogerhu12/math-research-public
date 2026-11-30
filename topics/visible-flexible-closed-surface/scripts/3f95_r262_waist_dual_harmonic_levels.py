"""Continuous Gram and curvature for higher Fourier levels of the fixed two-harmonic shoulder."""
import argparse
from fractions import Fraction as Q
import hashlib
import importlib.util
import inspect
import json
from math import factorial
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
GRAM = '8d08883e0ca2e91a6539eaf9acd70863ccd681b90003b3fbc02ea814d80e32a5'
GEOMETRY = 'd4f22c9975a7a063bb1592d90772566bd89d05d845058895bd5d7a587f9a0e6d'
OLD_LOWER = Q(478383351577306439, 360287970189639680000000000)
POINT = Q(2, 10**11)


def load(name, digest):
    file = HERE / (name + '.py')
    if hashlib.sha256(file.read_bytes()).hexdigest() != digest:
        raise ValueError('Changed original consumer ' + name)
    spec = importlib.util.spec_from_file_location(name, file)
    obj = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(obj)
    return obj


def altered(func, pairs, extra):
    src = inspect.getsource(func)
    for a, b in pairs:
        if not src.count(a) == 1:
            raise ValueError('Source binding ' + a)
        src = src.replace(a, b)
    env = dict(func.__globals__, **extra)
    exec(compile(src, inspect.getfile(func), 'exec'), env)
    return env[func.__name__]


def exponential_upper(x):
    return sum(x**j/factorial(j) for j in range(90)) + x**90/factorial(90)/(1-x/91)


def make(mode):
    if mode not in (72, 96, 108, 144):
        raise ValueError('Unsupported physical spectral level')
    original = load('3f95_r262_waist_dual_harmonic_gram', GRAM)
    # Full complex bound for every mode and its first radial and angular jets.
    expo = exponential_upper(mode*Q(9,100))
    tangent = 10000 + (2*mode+1)*6*Q('.9')*128*2500*expo
    if 3*tangent**2+2 >= 10**54:
        raise ArithmeticError('Whole-strip Gram estimate')
    build = altered(original.make, [
        ("'kmax > 72'", "f'kmax > {mode}'"),
        ("'BUDGET = Q(1,2500000000)'", "'BUDGET = Q(2,10**11)'")
    ], dict(mode=mode))
    gram, meta, budget = build()
    if Q(float(budget)) + Q(1, 10**24) >= POINT:
        raise ArithmeticError('Finite Gram evaluation error')
    return gram, dict(**meta, checked_mode=mode, derived_point_budget=budget)


def check_metric(field, mode):
    gram, info = make(mode)
    frame = gram.ang.angular(8192)
    result = gram.check(field, frame, gram.base.samples(20))
    if result['mode'] != mode:
        raise ValueError('Wrong Fourier level')
    return dict(**info, **result, old_field_lower=str(OLD_LOWER),
                strict_vs_original_72=(Q(result['exact_upper']) < OLD_LOWER))


def check_geometry(field, mode, receipt):
    obj = load('3f95_r262_waist_dual_harmonic_geometry', GEOMETRY)
    result = json.loads(receipt.read_text())
    if result['mode'] != mode or result['checked_mode'] != mode:
        raise ValueError('Mismatched mode in whole Gram receipt')
    gram, info = make(mode)
    # Each of six Hermite polynomials and its first two derivatives is bounded
    # by 600 on [0,1]. The controls, physical widths and uncentred tangent
    # Fourier factors are bounded in the original geometry/metric consumers.
    component = Q(2*10**10)+(2*mode+1)*6*600*2500**2*mode**2*exponential_upper(mode*Q(8,100))
    if 12*(10*component)**2 >= 10**60:
        raise ArithmeticError('Whole-strip curvature estimate')
    check = altered(obj.geom, [
        ('g,meta,_=src.make()', 'g,meta=bound_gram,bound_info'),
        ("data['sample_budget']!='1/2500000000'", "data['sample_budget']!=str(point)"),
        ('coeff.shape!=(145,3,73,3)', 'coeff.shape!=(145,3,modes_count+1,3)'),
        ('modes=np.arange(73)', 'modes=np.arange(modes_count+1)'),
        ('component=Q(2*10**10)+145*6*600*2500**2*72**2*1000', 'component=full_component'),
        ('reshape(6,73,3)','reshape(6,modes_count+1,3)'),
        ('reshape(73,-1)','reshape(modes_count+1,-1)'),
        ("'one real dual harmonic 72-mode full shoulder'", "f'one real dual harmonic {modes_count}-mode full shoulder'"),
    ], dict(bound_gram=gram, bound_info=info, point=POINT, modes_count=mode, full_component=component))
    return check(field, receipt)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('field', type=Path)
    ap.add_argument('--mode', required=True, type=int)
    ap.add_argument('--geometry', type=Path)
    args = ap.parse_args()
    with np.load(args.field, allow_pickle=False) as f:
        if f['coeff'].shape != (145,3,args.mode+1,3):
            raise ValueError('Wrong physical archive')
    result = (check_geometry(args.field, args.mode, args.geometry) if args.geometry else
              check_metric(args.field, args.mode))
    print(json.dumps(result, allow_nan=False), flush=True)
