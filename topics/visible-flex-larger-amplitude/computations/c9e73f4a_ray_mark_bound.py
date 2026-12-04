"""Bound a saved native 3 by 12 radial graph and its material-ray cosine correction."""
import argparse
import json
from fractions import Fraction as Q
from math import comb
from pathlib import Path
import numpy as np


def range_of_cosine(coeff,depth):
    vals=[Q.from_float(float(v)) for v in coeff];n=len(vals)-1
    # The angle polynomial is sum c_j T_j(y) on the whole closed interval -1<=y<=1.
    pol=[Q(0)]*(n+1);a=[Q(1)];b=[Q(0),Q(1)]
    for j,value in enumerate(vals):
        for i,v in enumerate(a):pol[i]+=value*v
        nxt=[Q(0)]+[2*v for v in b]
        for i,v in enumerate(a):nxt[i]-=v
        a,b=b,nxt
    unit=[sum(pol[j]*comb(j,i)*2**i*(-1)**(j-i) for j in range(i,n+1)) for i in range(n+1)]
    controls=[sum(unit[i]*Q(comb(k,i),comb(n,i)) for i in range(k+1)) for k in range(n+1)]
    def split(row,level):
        if not level:return min(row),max(row)
        left=[];right=[]
        while row:
            left.append(row[0]);right.append(row[-1]);row=[(a+b)/2 for a,b in zip(row,row[1:])]
        a,b=split(left,level-1);c,d=split(right[::-1],level-1)
        return min(a,c),max(b,d)
    return split(controls,depth)


def bound(z,lc,depth):
    rows=np.asarray(z,dtype=np.float64).reshape(3,12)
    (a,b),(c,d),(e,f), (u,v)=[range_of_cosine(t,depth) for t in (*rows,lc)]
    # From max (1-x^2)^3 |x|, whose square is 6^6/7^7; max for x^2 is 27/256.
    w1=Q(11901,50000)
    if w1*w1<=Q(6**6,7**7):raise ArithmeticError('invalid first meridian weight')
    w2=Q(27,256);odd=w1*max(abs(c),abs(d))
    low=1+min(0,a+u)-odd+w2*min(0,e);high=1+max(0,b+v)+odd+w2*max(0,f)
    D=Q(2566299,1000000)*high;delta=Q(51840466,100000000)
    return dict(min_multiplier_lower=str(low),max_multiplier_upper=str(high),diameter_upper=str(D),
                marked_displacement_lower=str(delta),marked_ratio_lower=str(delta/D),
                positive=bool(low>0),strict_point_two=bool(low>0 and delta>D/5),
                min_multiplier_display=float(low),upper_diameter_display=float(D),lower_ratio_display=float(delta/D))


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('state',type=Path)
    p.add_argument('--physical',type=Path);p.add_argument('--depth',type=int,default=4);a=p.parse_args()
    with np.load(a.state,allow_pickle=False) as f:
        z=np.load(a.physical,allow_pickle=False) if a.physical else f['z']
        result=bound(z,f['lambda_cosine'],a.depth)
    print(json.dumps(result))
