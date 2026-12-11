"""Exact endpoint marks on a second conformal image of the actual isoperiodic torus."""
from fractions import Fraction as F
from pathlib import Path
import numpy as np
import json
import quartic_endpoint_world_and_witnesses as old
import marks


def down(q):
    return float(np.nextafter(float(q),-np.inf))


class MarkedEndpoints:
    def __init__(self,p):
        am={}
        for f in p.glob('all-area-controls-*.txt'):
            for line in f.read_text().splitlines():
                w=line.split();am[int(w[0])]=[old.q(x) for x in w]
        z=np.load(p/'retained-canonical-witness-labels.npz')['labels']
        c=np.load(p/'geometry-reserved-canonical-conformal-controls.npz')['coeff']
        pred=np.load(p/'physical-quartic-predictor-and-intrinsic-period-data.npz')['predictors'][:,6:].reshape(-1,5,3,3)
        raw=np.memmap(p/'canonical-period-world-knots.bin',dtype='<f8',mode='r').reshape(-1,81,89,3)
        report=json.loads((p/'actual-corrected-physical-endpoint-motion-witnesses.json').read_text())
        self.chord=tuple(report['rational_marked_terminal_pair'])
        self.rec=[(r['sign'],r['witness_labels'],r['weights']) for r in report['motions']]
        scale=(old.lower_sqrt(am[0][7]/am[len(c)-2][16])+old.upper_sqrt(am[0][8]/am[len(c)-2][15]))/2
        self.terr=F(446877,10**9);self.cap=F(266501,100000)
        if report['all_point_terminal_world_error']>=float(self.terr) or c[0].any():
            raise ArithmeticError('original directed physical marks')
        marks.N,marks.M=81,89;ids=set(self.chord)
        for s,active,weights in self.rec:ids.update(active)
        self.st=[{},{}]
        for j,k,pp in [(0,0,pred[0,0]),(1,-1,pred[-1,-1])]:
            M=[old.as_rational(row) for row in pp]
            for i in ids:
                v=old.endpoint_world(k,old.as_rational(z[i]),raw,M,old.as_rational(c[k,:3]),old.as_rational(c[k,3:]))
                self.st[j][i]=v if j==0 else [scale*x for x in v]

    @staticmethod
    def stationary_bound(X,Y,W,sign,sl,su):
        # The same unknown positive normalization multiplies every physical label.
        # Bound its weighted Davenport maximum once and minimize a scalar quadratic exactly.
        Q=10**8;pos=[[ [F(round(v*Q),Q) for v in p] for p in Z] for Z in (X,Y)]
        snap=old.upper_sqrt(F(3))/(2*Q)
        w=[F(i,sum(W)) for i in W]
        grouped=[]
        for j,Z in enumerate(pos):
            center=[sum(wi*p[i] for wi,p in zip(w,Z)) for i in range(3)]
            grouped.append([[ (v-center[i])*(sign if j==1 and i==2 else 1) for i,v in enumerate(p)] for p in Z])
        x,y=grouped
        C=[[sum(wi*p[i]*q[j] for wi,p,q in zip(w,x,y)) for j in range(3)] for i in range(3)]
        tr=sum(C[i][i] for i in range(3));v=[C[1][2]-C[2][1],C[2][0]-C[0][2],C[0][1]-C[1][0]]
        K=[[tr]+v]+[[v[i]]+[C[i][j]+C[j][i]-(tr if i==j else 0) for j in range(3)] for i in range(3)]
        # Trace zero gives lambda_max>=0; rational row sums give an initial upper bound.
        lo=F(0);hi=max(sum(abs(z) for z in r) for r in K)
        for _ in range(38):
            q=(lo+hi)/2;B=[[(q if i==j else 0)-K[i][j] for j in range(4)] for i in range(4)]
            if all(marks.det([r[:h] for r in B[:h]])>0 for h in (1,2,3,4)):hi=q
            else:lo=q
        A,B=[sum(wi*sum(q*q for q in p) for wi,p in zip(w,Z)) for Z in (x,y)]
        k=min(su,max(sl,hi/B)) if B else sl
        val=max(F(0),A+B*k*k-2*hi*k)
        return old.lower_sqrt(val)-(1+su)*snap

    def compare(self,b,S):
        a=old.upper_sqrt(sum(z*z for z in b));alpha=a*S
        if alpha+a*self.terr>=1:raise ArithmeticError('pole enters endpoint bounding ball')
        sl=(1-alpha)**2;su=(1+alpha)**2
        error=self.terr/((1-alpha)*(1-alpha-a*self.terr))
        X,T=self.st;Y={i:old.mob(x,b) for i,x in T.items()}
        values=[]
        for sign,ids,w in self.rec:
            lower=self.stationary_bound([X[i] for i in ids],[Y[i] for i in ids],w,sign,sl,su)-su*error
            values.append([int(sign),down(lower/self.cap)])
        v,w=[Y[i] for i in self.chord]
        chord=sl*(old.lower_sqrt(sum((a-b)**2 for a,b in zip(v,w)))-2*error)
        return dict(signed=values,hausdorff=down((chord-self.cap)/2))
