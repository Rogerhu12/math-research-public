"""Evaluate the frozen R249, R253 and R252 consumers with lazy exact Bezier rows."""
import argparse
from fractions import Fraction as Q
import functools
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import sys

EXPECTED = {
    '2ecf-m12-local-material-two-jet-budget.py': 'c7e5f4c82616ed43103e234ca774a6e5e95cb46e93dc18c6b2463654911fb632',
    '2ecf-m12-regional-source-normal-geometry.py': '0b62fcd84c7e19155197d6a2719ecd7484ecf515ca5f469fe4d56e52ea921296',
    '2ecf-m12-tail-cross-gram-local-certificate.py': '138062ba3e48e7aecafdc3e38283c0833a0ffdf9e088832901930de49b393942',
    '6a65-m12-local-bernstein-angular-metric-budget.py': 'f69035fe51642d30f2a1a5079c3e67f36c8cb05257df89be650cb5b015327db9',
}
HELPER = '6a65-m12-local-bernstein-angular-metric-budget.py'


def sha(path):
    with Path(path).open('rb') as source:
        return hashlib.file_digest(source, 'sha256').hexdigest()


def load(path):
    if sha(path) != EXPECTED[Path(path).name]:
        raise ValueError('Changed frozen consumer: ' + str(path))
    spec = importlib.util.spec_from_file_location('r262_' + Path(path).stem, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def lazy_pieces(knots, coeff, p=5):
    if p != 5 or knots[:6] != [Q(0)]*6 or knots[-6:] != [Q(1)]*6 or any(b<a for a,b in zip(knots,knots[1:])):
        raise ValueError('Expected full clamped quintic knots')
    zero = [Q(0)] * len(coeff[0])
    controls = [zero]*3 + coeff + [zero]*3
    if len(controls) != len(knots)-p-1:
        raise ValueError('Wrong original coefficient count')
    @functools.lru_cache(maxsize=2)
    def block(i):
        # A blossom with p-j copies of the left endpoint and j of the right
        # endpoint is Bernstein control j. Generalized de Boor on this span
        # touches exactly controls i-p,...,i. First apply it to unit vectors.
        a,b = knots[i:i+2]
        out = []
        for j in range(p+1):
            w = [[int(k==t) for t in range(p+1)] for k in range(p+1)]
            for k,v in enumerate([a]*(p-j)+[b]*j, 1):
                for s in range(p,k-1,-1):
                    idx = i-p+s
                    scale = (v-knots[idx])/(knots[idx+p-k+1]-knots[idx])
                    w[s] = [(1-scale)*l+scale*r for l,r in zip(w[s-1],w[s])]
            active = [(t+i-p,c) for t,c in enumerate(w[-1]) if c]
            if sum(c for _,c in active)!=1:
                raise ArithmeticError('Invalid blossom weights')
            out.append([sum(c*controls[t][n] for t,c in active) for n in range(len(zero))])
        return out
    class Rows:
        def __init__(self,i):
            self.i=i
        def __len__(self):
            return p+1
        def __iter__(self):
            return iter(block(self.i))
        def __getitem__(self,key):
            return block(self.i)[key]
    return [(knots[i],knots[i+1],Rows(i)) for i in range(p,len(controls)) if knots[i]<knots[i+1]]


def fixture(scripts, field=None):
    original = load(scripts/HELPER)
    if field:
        import numpy as np
        with np.load(field,allow_pickle=False) as f:
            knots=list(map(Q,f['unit_knots'].tolist()))
            coeff=[[Q(float(x)) for x in row] for row in f['coefficients'][:,[0,17,-1]]]
    else:
        knots=[Q(0)]*6+[Q(1,8),Q(1,4),Q(1,4),Q(2,3),Q(2,3),Q(2,3)]+[Q(1)]*6
        coeff=[[Q((i+1)*(j-1),i+j+1) for j in range(4)] for i in range(len(knots)-12)]
    old=original.extract_bezier(knots,coeff)
    new=lazy_pieces(knots,coeff)
    if len(old)!=len(new) or any((a,b,c)!=(x,y,list(z)) for (a,b,c),(x,y,z) in zip(old,new)):
        raise ArithmeticError('Exact old and lazy Bezier extraction differ')
    print(json.dumps(dict(original_rational_Boehm_equal=True,spans=len(old),
                          controls_checked=len(old)*6*len(coeff[0]))),flush=True)


def retain(function, directory, multiple):
    def wrapped(obj,c,a,b,*args):
        key=hashlib.sha256((str(a)+' '+str(b)).encode()).hexdigest()
        f=directory/(key+'.json')
        if f.exists():
            d=json.loads(f.read_text())
            if d['ends'] != [str(a),str(b)] or d['row']['unit_interval'] != d['ends']:
                raise ValueError('Different cached material subinterval')
            values=tuple(map(Q,d['value']))
            return (values if multiple else values[0]),d['row']
        values,row=function(obj,c,a,b,*args)
        saved=list(map(str,values)) if multiple else [str(values)]
        if row['unit_interval'] != [str(a),str(b)]:
            raise ValueError('Different returned material subinterval')
        tmp=f.with_suffix('.pending')
        tmp.write_text(json.dumps(dict(ends=[str(a),str(b)],value=saved,row=row),sort_keys=True)+'\n')
        os.replace(tmp,f)
        return values,row
    return wrapped


def main():
    p=argparse.ArgumentParser(add_help=False)
    p.add_argument('--scripts',type=Path,required=True)
    p.add_argument('--fixture',action='store_true')
    p.add_argument('--fixture-field',type=Path)
    p.add_argument('--consume',choices=list(EXPECTED)[:3])
    p.add_argument('--checkpoint-dir',type=Path)
    opt,other=p.parse_known_args()
    scripts=opt.scripts.resolve()
    if opt.fixture:return fixture(scripts,opt.fixture_field)
    if not opt.consume or not opt.checkpoint_dir:
        raise ValueError('Supply the frozen consumer and the private row checkpoint directory')
    # Include every input digest and literal argument. Exclude only the output
    # filename and storage root. The interval endpoints then identify each
    # computed row in this fixed physical field and routing mode.
    args=list(other);binding=[sha(__file__),EXPECTED[opt.consume],EXPECTED[HELPER]]
    for k in range(0,len(args)):
        if args[k]=='--out' or (k and args[k-1]=='--out'):continue
        value=Path(args[k])
        binding.append(sha(value) if value.is_file() else args[k])
    d=opt.checkpoint_dir/hashlib.sha256(json.dumps(binding).encode()).hexdigest()
    d.mkdir(parents=True,exist_ok=True)
    m=load(scripts/opt.consume)
    old=m.load
    def nested(name,path):
        obj=old(name,path)
        if Path(path).name==HELPER:
            if sha(path)!=EXPECTED[HELPER]:raise ValueError('Changed exact-spline source')
            obj.extract_bezier=lazy_pieces
        return obj
    m.load=nested
    if hasattr(m,'Bounds'):m.Bounds.piece=retain(m.Bounds.piece,d,True)
    if hasattr(m,'TailCross'):m.TailCross.piece=retain(m.TailCross.piece,d,False)
    sys.argv=[str(scripts/opt.consume),'--scripts',str(scripts),*other]
    m.main()


if __name__=='__main__':
    main()
