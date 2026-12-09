"""The original physical borders of two explicitly calibrated eight-column material trial families."""
from fractions import Fraction as Q
from pathlib import Path
import json
import math

def q(x):return Q.from_float(x) if isinstance(x,float) else Q(x)
def point(x):
    x=q(x);return (x,x)
def pm(x):
    x=q(x);return (-x,x)
def plus(a,b):return (a[0]+b[0],a[1]+b[1])
def times(a,b):
    v=[k*l for k in a for l in b];return (min(v),max(v))
def hull(c,r):
    a,b=q(c),q(r);return (a-b,a+b)
def value(a):return [math.nextafter(float(a[0]),-math.inf),math.nextafter(float(a[1]),math.inf)]

def read(root,name):
    files=list(root.rglob(name))
    if len(files)!=1:raise ValueError(('missing unique measurement',name))
    return json.loads(files[0].read_text())

def apply(v,x):
    s=point(0)
    for a,b in zip(v,x,strict=True):s=plus(s,times(a,b))
    return s

def main(root,out):
    f=read(root,'complete-true-scalar-material-actions.json')
    p=read(root,'eight-physical-scalar-phase-actions.json')
    c=read(root,'original-compact-control-on-eight.json')
    if f['names']!=p['names'] or f['names']!=c['names'] or f['parameters']!=p['parameters']:
        raise ValueError('different material probes')
    params=[[point(b) for b in v] for v in f['parameters']]
    if len(params)!=2 or any(len(v)!=8 for v in params):raise ValueError('unexpected physical parameters')
    gauge1=[pm('.000336809'),pm('.000531610')]
    gauge2=[(q('2.074366666826659e-18'),q('2.074366666826667e-18')),
            (q('-1.615302616341709e-18'),q('-1.615302616341706e-18'))]
    eta=[pm('.00008548550'),pm('.00006777758')]
    kappa=[pm('.00003268784'),pm('.00004013333')]
    # This interval is the full original rotation row on unit scaled metric,
    # including the moving true roots and northern homothety. Pure curvature
    # multiplier has zero direct phase action.
    direct=(q('-.024499381013'),q('.033474298406'))
    a=[[hull(u,r) for u,r in zip(row,rad,strict=True)] for row,rad in zip(f['center'],f['radius'],strict=True)]
    phase=[hull(u,r) for u,r in zip(p['signed'],p['radius'],strict=True)]
    control=[hull(u,r) for u,r in zip(c['center'],c['radius'],strict=True)]
    X=[];Y=[]
    for j in range(2):
        t=[point(0)]*8;t[j]=point(1);t[4]=gauge1[j];t[5]=gauge2[j];X.append(t)
        t=[point(0)]*8;t[2+j]=point(1);t[6]=eta[j];t[7]=kappa[j];Y.append(t)
    BX=[];TY=[]
    for i in range(2):
        row=[];tr=[]
        for j in range(2):
            current=apply(a[i],X[j]);left=apply(a[j],Y[i])
            for t,s,h in zip(params,(eta[i],kappa[i]),(gauge1[j],gauge2[j]),strict=True):
                current=plus(current,times(s,apply(t,X[j])))
                left=plus(left,times(h,apply(t,Y[i])))
            row.append(value(current));tr.append(value(left))
        BX.append(row);TY.append(tr)
    diagonals={side:read(root,side+'-tightened-remote-quadratic-energy.json') for side in ('north','south')}
    record=dict(names=f['names'],primalPhysicalRowOnNormalTrial=BX,adjointPhysicalRowOnTransposeTrial=TY,
        normalScalarPhase=[value(apply(phase,v)) for v in X],
        normalFullPhase=[value(plus(apply(phase,v),times(direct,apply(params[0],v)))) for v in X],
        transposeCompactControl=[value(apply(control,v)) for v in Y],
        normalScaledEtaAndCurvature=[[value(apply(t,v)) for t in params] for v in X],
        transposeGaugeMultipliers=[[value(apply(t,v)) for t in params] for v in Y],
        constantMaterialPhase=p['constantScalar'],retainedPhysicalDiagonals=diagonals,
        scope='Physical pairings on explicitly specified affine trial families. Direct metric and both original gauge rows are included. The residuals for replacing these probes by the exact inverse on the full continuous meridian space are additional terms.')
    out.mkdir(parents=True,exist_ok=True);dest=out/'physical-borders-on-two-material-trial-families.json'
    dest.write_text(json.dumps(record,sort_keys=True)+'\n')
    print('TRUE_BORDERED_ACTIONS_ON_EXPLICIT_MATERIAL_CANDIDATES',json.dumps(record,sort_keys=True),flush=True)

if __name__=='__main__':
    import sys
    main(Path(sys.argv[1]),Path(sys.argv[2]))
