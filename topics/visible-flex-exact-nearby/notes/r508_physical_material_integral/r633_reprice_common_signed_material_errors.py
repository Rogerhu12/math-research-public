"""Reprice the observations at a certified radius of the same material solution."""
import argparse
from fractions import Fraction as F
from itertools import combinations, product
from math import isqrt
import hashlib
import json
from pathlib import Path
from zipfile import ZipFile

EXPECTED = {
    'original.zip': '1eb511eeba9c791c88f9549a3c3e793333414629f7b1012a8c51be7704fcb23f',
    'domain-lower.zip': '1cc3feb0d8e179176d758708a0e8279187cd73c44ebd84452385121cbf180f0e',
    'mixed.zip': 'd2b60d191cffd70c8dff7849450ebe0b1dca8b89edec97b42d42d53fb3f8f663',
}
E0 = F('7.082200e-10')  # Radius originally used in the certified sourceWeights entries.
WHOLE = F('6.712251e-10')
RESTORE = F('1.870001e-14')
C = [(6098764,-93810),(-526766,1035693),(1672,2044),(6,2623)]


def read(root, artifact, name):
    path = root / artifact
    if hashlib.sha256(path.read_bytes()).hexdigest() != EXPECTED[artifact]:
        raise ValueError('different original material data')
    with ZipFile(path) as archive:
        return json.loads(archive.read(name))


def up(x):
    scale = 10**44
    r = isqrt(x.numerator*scale**2//x.denominator)
    r += r*r*x.denominator < x.numerator*scale**2
    return F(r,scale)


def flat(y):
    return min(WHOLE,up(F('7.082200e-11')**2+F('36.927315')*y*y))


def inverse(a):
    n = len(a)
    m = [list(row)+[F(i==j) for j in range(n)] for i,row in enumerate(a)]
    for i in range(n):
        p = m[i][i]
        m[i] = [v/p for v in m[i]]
        for j in range(n):
            if i!=j:
                c=m[j][i]
                m[j]=[x-c*y for x,y in zip(m[j],m[i],strict=True)]
    return [row[n:] for row in m]


def vertices(gi, box, errors, strips):
    lines=[]
    for (a,b),(l,h),(el,eh) in zip(C,box,errors,strict=True):
        lines += [(a,b,v-e) for v,e in product((l,h),(el,eh))]
    for (a,b),lo,hi in strips:
        lines.extend([(a,b,lo),(a,b,hi)])
    best=F(-1);count=0
    for (a,b,g),(c,d,k) in combinations(lines,2):
        det=a*d-b*c
        if det==0:continue
        t=((d*g-b*k)/det,(a*k-c*g)/det)
        if any(not lo<=a*t[0]+b*t[1]<=hi for (a,b),lo,hi in strips):continue
        seg=[]
        for (a,b),(lo,hi),(el,eh) in zip(C,box,errors,strict=True):
            v=a*t[0]+b*t[1]
            seg.append((max(lo,v+el),min(hi,v+eh)))
        if any(l>h for l,h in seg):continue
        for x in product(*seg):
            count+=1
            best=max(best,sum(x[i]*gi[i][j]*x[j] for i in range(4) for j in range(4)))
    if best<0:raise ValueError('empty physical section')
    return up(best),count


def hull(group):
    return [(min(v[0] for v in col),max(v[1] for v in col)) for col in zip(*group,strict=True)]


def evaluate(root, eq, zero, steps=30, correlated=None):
    g=read(root,'domain-lower.zip','domain-lower-global-observations.json')['gram']
    gi=inverse([[F(x) for x in row[:4]] for row in g[:4]])
    orig=read(root,'original.zip','actual-controlled-distributed-source.json')
    old=read(root,'original.zip','distributed-four-scalar-defects.json')
    mix=read(root,'mixed.zip','mixed-material-observation-feedback.json')
    oldv=list(map(F,mix['residualYOnOriginal']))
    # Bound the common endpoint/radial-complement addition in the published
    # E_P.  The exact nodes of 3b722cd7... give h_max < .011979894.
    beta=18*(1+1/F('.065'))/F('.0998')
    kz=F('1.000002')*F('.061151')*F('.011979894')*up(F(1+1062**2))
    extra=kz*up(beta)*F('6.035906e-14')
    boxes=[];source=[]
    for case,mb in zip(orig['boxes'],mix['boxes'],strict=True):
        ctr=list(map(F,case['center']));rad=list(map(F,case['radii']))
        boxes.append([(max(c-r,-F(n)),min(c+r,F(n))) for c,r,n in zip(ctr,rad,mb['observation'])])
        source.append([(c,r-F(v)) for c,r,v in zip(ctr,rad,old['feedback'])])
    box=hull(boxes)
    y=F('7.088885e-10')
    history=[]
    # A feasibility check in the measured majorant system is separate from
    # the certified upper bound. It never asserts this field actually occurs.
    sw=(F('7e-16'),F(0))
    nu=[a*sw[0]+b*sw[1] for a,b in C]
    nu_lower2=nu[0]**2/F(g[0][0])
    for _ in range(steps):
        ez=flat(y)
        ratio=(ez+extra)/(E0+extra)
        def factor(lam):
            return up(1-lam+lam*ratio**2)
        v=[min(oldv[i],min(factor(F(j,32))*F(r[i]) for j,r in enumerate(mix['sourceWeights'])))
           for i in range(4)]
        # enc(old min) padded the old exact minimum by 1.000002 and 1e-95.
        # Dividing by 1.000004 and subtracting another 1e-94 gives a genuine
        # lower bound on the original accrued term.  The other outward
        # allowances in mix.remaining stay in full.
        fix=[min(F(r),F(r)-max(F(0),f/F('1.000004')-F('1e-94')-p))
             for r,f,p in zip(mix['remaining'],oldv,v)]
        errors=hull([[(c-s-f,c+s+f) for (c,s),f in zip(case,fix)] for case in source])
        if correlated is not None:
            R=[[F(x) for x in row] for row in correlated['center']]
            Rrad=[[F(x) for x in row] for row in correlated['radius']]
            if len(R)!=5 or len(Rrad)!=5 or correlated['coefficientMatrix']!=[list(r) for r in zip(*C)]:
                raise ValueError('different four signed residual fields')
            errors=hull([[(c-h-f,c+h+f) for c,h,f in zip(row,rad,fix,strict=True)]
                         for row,rad in zip(R,Rrad,strict=True)])
        witness=(correlated is not None and ez==WHOLE and
                 F('7.082200e-11')**2+F('36.927315')*nu_lower2>=WHOLE**2 and
                 all(lo<=x<=hi for case in boxes for x,(lo,hi) in zip(nu,case,strict=True)) and
                 all(abs(c)<=r for cs,rs in zip(R,Rrad,strict=True) for c,r in zip(cs,rs,strict=True)))
        if zero:
            strips=[((1,0),F(0),F(0)),((0,1),F(0),F(0))]
        else:
            dirs=[[F(x) for x in d] for d in eq['signedDirections']]
            strips=[]
            for m,d in enumerate(dirs):
                values=[]
                for row in eq['controls']:
                    if row['direction']!=m:continue
                    sc=factor(F(row['lambdaValue']))
                    if correlated is not None:
                        # For s=t+r[Q], each single fitted equation is
                        # d s = r[V] u + Pp[g] + B709(g,Pi6 z) + A(g,Z) - Delta(Vu,Pi6 z).
                        # Here g=Qd-Vu. Lift the stored component prices before using them.
                        lift=F('1.000000001')
                        u=[F(k,row['den']) for k in row['u']]
                        base=(sc*F(row['p6'])+F(row['zero'])+F(row['twoParameters'])
                              +min(F(row['differenceOfV']),sum(abs(x)*h for x,h in zip(u,v))))*lift+F('1e-93')
                        witness=witness and abs(d[0]*sw[0]+d[1]*sw[1])<=base
                        rr=[sum(x*y for x,y in zip(u,ctr,strict=True)) for ctr in R]
                        rad=[base+sum(abs(x)*h for x,h in zip(u,er,strict=True)) for er in Rrad]
                        values.append((min(x-h for x,h in zip(rr,rad)),max(x+h for x,h in zip(rr,rad))))
                        continue
                    saved=max(F(0),F(row['p6'])*(1-sc)*(1-F('1e-10'))-F('1e-95'))
                    saved+=sum(abs(F(k,row['den']))*max(F(0),o-n) for k,o,n in zip(row['u'],oldv,v))*(1-F('1e-10'))
                    saved=max(F(0),saved-F('1e-94'))
                    values.append((min(F(q[0]) for q in row['intervals'])+saved,
                                   max(F(q[1]) for q in row['intervals'])-saved))
                strips.append((d,max(v[0] for v in values),min(v[1] for v in values)))
        yy,n=vertices(gi,box,errors,strips)
        newy=min(y,yy)
        history.append(dict(y=str(newy),flat=str(flat(newy)),vertices=n,remaining=list(map(str,fix)),
                            relaxedWitness=bool(witness),witnessYLowerSquared=str(nu_lower2)))
        if newy==y or y-newy<F('1e-24'):break
        y=newy
    return history


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('root',type=Path)
    p.add_argument('--equations',type=Path)
    p.add_argument('--correlated',type=Path)
    args=p.parse_args()
    eq=json.loads(args.equations.read_text()) if args.equations else None
    cor=json.loads(args.correlated.read_text()) if args.correlated else None
    result={'zeroTrialOnly':eq is None,'shiftedVariable':cor is not None,'iterations':evaluate(args.root,eq,eq is None,correlated=cor)}
    x=F(result['iterations'][-1]['y'])
    result.update(y=float(x),unheld=float(RESTORE+flat(x)))
    print(json.dumps(result,sort_keys=True))
