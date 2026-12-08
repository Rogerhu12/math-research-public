"""Read only previously unresolved pairs, then certify the two signed endpoint motion witnesses by exact integer determinants."""
from pathlib import Path
from itertools import permutations
from fractions import Fraction
from zipfile import ZipFile
from math import isqrt
import subprocess,json
import numpy as np
from scipy.spatial.distance import pdist
from sections import signed_witness
def det(a):
    n=len(a);out=0
    for p in permutations(range(n)):
        term=(-1)**sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))
        for i in range(n):term*=a[i][p[i]]
        out+=term
    return out
def certified(X,Y,record,Q):
    ids=record['labels'];w=[max(0,round(t*10**8)) for t in record['weights']];M=sum(w);sg=int(record['sign'])
    xx=[[int(k) for k in X[i]] for i in ids];yy=[[int(q)*(sg if k==0 else 1) for k,q in enumerate(Y[i])] for i in ids]
    sx=[sum(a*x[k] for a,x in zip(w,xx)) for k in range(3)];sy=[sum(a*y[k] for a,y in zip(w,yy)) for k in range(3)]
    P=[[M*sum(a*x[i]*y[j] for a,x,y in zip(w,xx,yy))-sx[i]*sy[j] for j in range(3)] for i in range(3)]
    V=M*sum(a*sum(t*t for t in x+y) for a,x,y in zip(w,xx,yy))-sum(t*t for t in sx+sy)
    tr=sum(P[i][i] for i in range(3));z=[P[1][2]-P[2][1],P[2][0]-P[0][2],P[0][1]-P[1][0]]
    K=[[tr]+z]+[[z[i]]+[P[i][j]+P[j][i]-(tr if i==j else 0) for j in range(3)] for i in range(3)]
    for k in range(int(1000*record['lower'])+1,0,-1):
        T=V*1000000-k*k*(M*Q)**2
        A=[[(T if i==j else 0)-2000000*K[i][j] for j in range(4)] for i in range(4)]
        minors=[det([r[:n] for r in A[:n]]) for n in range(1,5)]
        if min(minors)>0:return dict(lower_milli=k,ids=ids,integer_weights=w,positive_minors=[str(v) for v in minors])
    raise ArithmeticError('could not certify a positive movement')
def main():
    out=Path('world');out.mkdir(exist_ok=True)
    prior=json.loads((Path('previous')/'whole-new-unoffset-curve-directed.json').read_text())
    assert prior['totals'][2:5]==[0,0,0] and prior['totals'][-1]==559
    Path('actual-bour-parameters.txt').write_text(' '.join(format(x,'.17g') for x in prior['parameters']+prior['pitches'])+'\n')
    with ZipFile('../saved.zip') as f:
        allrows=''.join(f.read(n).decode() for n in f.namelist() if Path(n).name.startswith('pending-new-spine-'))
    assert len(allrows.splitlines())==559
    Path('pending.txt').write_text(allrows)
    subprocess.run(['g++','-O3','-std=c++17','-fno-fast-math','-ffp-contract=off','remain.cpp','-o','remain'],check=True)
    subprocess.run(['./remain'],check=True)
    Q=10**8;boxes=[];errors=[];outcome={}
    for j in range(2):
        dat=np.loadtxt(out/f'registered-end-{j}.txt').reshape(-1,3,2);A=np.rint(dat.mean(-1)*Q).astype(np.int64)
        E=max(abs(Fraction(int(x),Q)-Fraction.from_float(float(v))) for row,block in zip(A,dat) for x,iv in zip(row,block) for v in iv)
        E=3*E;errors.append(E);boxes.append(A)
    X,Y=boxes;wts=[signed_witness(X/Q,Y/Q,s) for s in (1,-1)];c=[certified(X,Y,w,Q) for w in wts]
    marked=min(Fraction(i['lower_milli'],1000) for i in c)-sum(errors);D0=Fraction.from_float(prior['D_upper'])
    ix=np.unravel_index(np.argmax(np.sum(((Y[:,None,:]-Y[None,:,:])/Q)**2,axis=-1)),(len(Y),len(Y)))
    dd=sum(int(k)**2 for k in Y[ix[0]]-Y[ix[1]])
    low=Fraction(isqrt(dd),Q)-2*errors[1];eu=(low-D0)/2
    outcome.update(diameter_upper=prior['D_upper'],endpoints=prior['pitches'],R=prior['R'],S=prior['S'],twofoot=list(map(int,(out/'pair-continuation-counts.txt').read_text().split())),
                   error=[str(z) for z in errors],marked=str(marked),marked_ratio=str(marked/D0),unmarked=str(eu),pair=[int(x) for x in ix],witness=c)
    print('actual strict round tube endpoint movements',float(marked/D0),float(eu),[float(z) for z in errors],outcome['twofoot'],flush=True)
    (out/'complete-directed-unoffset-endpoint-and-two-foot-receipt.json').write_text(json.dumps(outcome,indent=1))
if __name__=='__main__':main()
