"""Exact Gaussian curvature at the two original equatorial axial landmarks."""
import argparse
from pathlib import Path
from fractions import Fraction as Q
from math import comb
import json
import numpy as np
from c9e73f4a_mobile_embedding import inputs


def axes(source,warm):
    _,raw,multiplier,*_=inputs(source,warm)
    def endpoint(s):
        knots,c,_=s.tables[1]
        return s.val(Q(0),0),s.val(Q(0),1),2*(c[1]-c[0])/(knots[3]-knots[1])
    X,M=endpoint(raw),endpoint(multiplier);cos=(1,0,-1,0);sin=(0,1,0,-1)
    values=[]
    for axis in (0,1):
        def base(i,j):
            return np.array([sum(z*n**j*tr[(axis*n+j)%4] for n,z in enumerate(row))
                             for row,tr in zip(X[i],(cos,sin,cos))],dtype=object)
        def scalar(i,j):return sum(z*(2*n)**j*cos[(2*n*axis+j)%4] for n,z in enumerate(M[i]))
        def jet(i,j):
            return sum(comb(i,k)*comb(j,l)*scalar(k,l)*base(i-k,j-l) for k in range(i+1) for l in range(j+1))
        t,u,tt,tu,uu=jet(1,0),jet(0,1),jet(2,0),jet(1,1),jet(0,2)
        n=np.cross(t,u);dot=lambda x,y:sum(a*b for a,b in zip(x,y))
        k=(dot(n,tt)*dot(n,uu)-dot(n,tu)**2)/dot(n,n)**2;values.append(k)
    if not (values[0]>0>values[1]):raise ArithmeticError('axial signs did not separate')
    return values


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('source',type=Path);p.add_argument('shape',type=Path);a=p.parse_args()
    ks=axes(a.source,a.shape);print(json.dumps(dict(K0=str(ks[0]),Kpi_over_two=str(ks[1]),decimal=list(map(float,ks)))))
