"""Directed arithmetic from the two complete-cap integral receipts."""
from fractions import Fraction as Q
import argparse,json
from math import isqrt
from pathlib import Path

def up(x):
    return -((-x.numerator)//x.denominator)

def sqrt_up(x):
    y=x*(1<<320)
    a=isqrt(y.numerator//y.denominator)
    return Q(a+(a*a<y),1<<160)

def disp(x,d=9):
    return up(x*10**d)/10**d

def lower(x,d=9):
    return -disp(-x,d)

def calculate(d):
    res=[]
    for side,cap in enumerate(d['caps']):
        rows={};pays=[]
        rawdelta=Q('.036196' if side else '.047797')
        for row in cap['columns']:
            j,s,sr,l,lr,m,mr,h,g,eh,mom=row
            s,sr,l,lr,m,mr,h,g,eh,mom=map(Q,row[1:])
            R=sqrt_up(s+sr)+l+lr;D=m+mr
            rows[j]=(R,D,h,g,eh)
            pays.append([j,disp(R+g),disp(D+Q('1.72')*eh),
                        disp(D+Q('1.72')*eh+mom)])
        e=[(Q(a),Q(b)) for a,b in cap['energyCenterRadius']]
        ids=[10,13];ges=[sqrt_up(e[k][0]+e[k][1]+Q('1.72')*rows[j][2]**2) for k,j in zip([0,2],ids)]
        block=[]
        for i,j,k in [(0,0,0),(0,1,1),(1,1,2)]:
            r,_,h,g,eh=rows[ids[i]];s,_,h2,f,ef=rows[ids[j]]
            fee=r*s/(1-rawdelta)+g*ges[j]+f*ges[i]+g*f+Q('1.72')*(eh*h2+ef*h+eh*ef)
            a,b=e[k];block.append([lower(a-b-fee),disp(a+b+fee)])
        res.append({'orders_R_D_Dold':pays,'graph_1010_1013_1313':block})
    return res

if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('observations',type=Path);o=a.parse_args()
    print(json.dumps(calculate(json.loads(o.observations.read_text())),indent=2))
