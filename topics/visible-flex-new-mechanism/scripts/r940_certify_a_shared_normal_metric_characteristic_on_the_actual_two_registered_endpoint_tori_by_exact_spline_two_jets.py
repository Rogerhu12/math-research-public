"""Use a true published material point and the entire validated affine root ball to enclose a pair of second forms."""
from pathlib import Path
from fractions import Fraction as F
from math import isqrt
import json
import numpy as np
import geometry as E
import marks
from harmonic_world import grid
from normal_density import transform
from density_mob import Family
from fullcheck import B


def dot(x,y):return sum(a*b for a,b in zip(x,y))
def cross(x,y):return [x[(i+1)%3]*y[(i+2)%3]-x[(i+2)%3]*y[(i+1)%3] for i in range(3)]
def rootup(x):return F(isqrt((x.numerator<<180)//x.denominator)+1,1<<90) if x else F(0)
def band(v,e):return B(v-e,v+e)
def precise_form(W,z,L,b,shift,delta):
    native=[a+h for a,h in zip(z,shift)]
    arr=[]
    for i,j in [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]:
        v=marks.exact_at(W,native,i,j);arr.append([dot(row,v) for row in L])
    X,u,v=arr[:3];c=cross(u,v);bn=dot(b,b);xn=rootup(dot(X,X));bc=rootup(bn)
    D=band(1-2*dot(b,X)+bn*dot(X,X),2*bc*delta*xn+bn*(2*delta+delta**2)*xn**2)
    wn=band(2*(bn*dot(X,c)-dot(b,c)),2*bc*rootup(dot(c,c))*delta/(1-delta))
    assert D.lo>0
    out=[]
    for T,S,raw in zip((u,u,v),(u,v,v),arr[3:]):
        G=band(dot(T,S),(2*delta+delta**2)*rootup(dot(T,T)*dot(S,S)))
        out.append(D*dot(c,raw)+wn*G)
    denom=max(max(abs(q.lo),abs(q.hi)) for q in out);assert denom>0
    return [v*(1/denom) for v in out]
def resultant(A,B):
    a,b,c=A;d,e,f=B
    return (c*d-a*f)*(c*d-a*f)-4*(b*f-c*e)*(a*e-b*d)
def down(x):
    s=10**10
    return F((x*s).numerator//(x*s).denominator,s)
def up(x):return -down(-x)

def main():
    p=Path('previous');w=Path('world');w.mkdir(exist_ok=True);family=Family(p)
    tab=np.load(p/'geometry-reserved-canonical-conformal-controls.npz')['coeff'];n,m=57,65
    ij=np.array(np.meshgrid(np.arange(n),np.arange(m),indexing='ij')).reshape(2,-1).T
    z=ij/np.array([n,m]);forms=[]
    for i,t in [(0,0.),(-1,1.)]:
        q=tab[i];W=transform(E.Basis(z+q[3:],81,89,2).jets(family.at(t)),q[:3])
        N=np.cross(W[:,1],W[:,2]);Bf=np.einsum('pi,pji->pj',N,W[:,3:])
        Bf/=np.linalg.norm(Bf,axis=1)[:,None];forms.append(Bf)
    rr=resultant(forms[0].T,forms[1].T);order=np.argsort(rr);marks.N,marks.M=81,89
    A=np.load(p/'physical-quartic-predictor-and-intrinsic-period-data.npz')['predictors'][:,6:].reshape(-1,5,3,3)
    delta=rootup(F(5))*F(34791,10**9)
    for k in order[:40]:
        zz=[F(int(ij[k,0]),n),F(int(ij[k,1]),m)];cert=[]
        for ti,li,de in [(0,0,F(0)),(-1,-1,delta)]:
            L=[[F(float(v)) for v in row] for row in A[ti,li]]
            q=list(map(lambda v:F(float(v)),tab[ti]));cert.append(precise_form(family.W[ti],zz,L,q[:3],q[3:],de))
        res=resultant(*cert)
        if res.hi<0:break
    else:raise ArithmeticError('no certified negative resultant at the proposed material marks')
    out=dict(material=list(map(str,zz)),resultant=[str(down(res.lo)),str(up(res.hi))],
        upper=float(up(res.hi)),forms=[[[str(down(c.lo)),str(up(c.hi))] for c in f] for f in cert],
        initial_direction_control='identity',terminal_affine_op_error=str(up(delta)),
        finite_normalized_minimum=float(rr.min()))
    (w/'one-strict-original-material-interlacing-and-global-symbol-obstruction.json').write_text(json.dumps(out))
    print('exact original material interlacing interval for two true corrected endpoint shape operators',out,flush=True)
if __name__=='__main__':main()
