"""Directed proof for one actual moving witness of the half-disk overhang."""
import argparse
import json
import time
from fractions import Fraction as Q
from functools import lru_cache
from math import isqrt
from pathlib import Path

DEN=1<<72

def ceil(a,b): return -((-a)//b)

class I:
    def __init__(self,lo,hi=None):
        if hi is None:
            x=Q(lo)
            self.lo=x.numerator*DEN//x.denominator
            self.hi=ceil(x.numerator*DEN,x.denominator)
        else: self.lo,self.hi=lo,hi

    def __add__(self,b):
        b=box(b);return I(self.lo+b.lo,self.hi+b.hi)
    __radd__=__add__
    def __neg__(self): return I(-self.hi,-self.lo)
    def __sub__(self,b):return self+-box(b)
    def __rsub__(self,b):return box(b)+-self
    def __mul__(self,b):
        b=box(b);v=[x*y for x in (self.lo,self.hi) for y in (b.lo,b.hi)]
        return I(min(v)//DEN,ceil(max(v),DEN))
    __rmul__=__mul__
    def __truediv__(self,b):
        b=box(b)
        if b.lo<=0:raise ValueError('expected strictly positive denominator')
        return self*I(DEN**2//b.hi,ceil(DEN**2,b.lo))
    def __pow__(self,n):
        if self.lo<0:
            if n%2: return I(self.lo**n//DEN**(n-1),ceil(self.hi**n,DEN**(n-1)))
            lower=0 if self.hi>=0 else (-self.hi)**n
            return I(lower//DEN**(n-1),ceil(max(abs(self.lo),abs(self.hi))**n,DEN**(n-1)))
        return I(self.lo**n//DEN**(n-1),ceil(self.hi**n,DEN**(n-1)))
    def root(self):
        if self.hi<0:raise ValueError('negative radicand')
        return I(isqrt(max(0,self.lo)*DEN),isqrt(self.hi*DEN)+1)
    def clip(self,L,H):
        l,h=I(L).lo,I(H).hi
        return I(max(l,min(h,self.lo)),max(l,min(h,self.hi)))
    def split(self):
        m=(self.lo+self.hi)//2;return I(self.lo,m),I(m,self.hi)
    def mid(self):
        m=(self.lo+self.hi)//2;return I(m,m)
    def show(self):return [self.lo,self.hi]

def box(x):return x if isinstance(x,I) else I(x)
def mono(t,f):
    return I(f(I(t.lo,t.lo)).lo,f(I(t.hi,t.hi)).hi)
def smooth(t):
    return mono(t.clip(0,1),lambda u:u**3*(10+u*(-15+6*u)))
def sat(t):
    return mono(t.clip(0,1),lambda u:u-u**4*(I('2.5')+u*(-3+u)))

T=I('.5');EDGE=I(Q(1,200));FLAT=I(Q(1,32));SPAN=I(Q(15,4))
WIDTH=I('.12');RB=I(Q.from_float(1.37));ZT=I(Q.from_float(-1.30))
THRESH=I(Q(6,5))**2

@lru_cache(maxsize=32768)
def inverse_at(k):
    lo,hi=0,DEN
    while hi-lo>1:
        m=(lo+hi)//2
        if 3*m*DEN**2+m**3<=3*k*DEN**2:lo=m
        else:hi=m
    return lo,hi
def inverse(y):
    return I(inverse_at(y.lo)[0],inverse_at(y.hi)[1])
def cart(r,c):
    sn=(1-c**2).root()
    z=r**2*(2*c**2-1)
    b=r**3/3
    return c*(r+b*(3-4*c**2)),sn*(r+b*(4*c**2-1)),z
def active(u,c,power,boost,stretch):
    sa=EDGE+WIDTH*sat(SPAN*u/WIDTH)
    rb=inverse(T+T**3/3+sa)
    rr=RB-(FLAT+WIDTH*sat(SPAN*(1-u)/WIDTH))
    v=smooth(u)
    a=(1-v)*rb+v*rr;b=(1-v)*rb**3/3
    r=((a-b)**2+16*a*b*c**2*(1-c**2)).root().clip('.45','1.371')
    ct=(c*(a+b*(3-4*c**2))/r).clip(-1,1)
    sn=((1-c**2).root()*(a+b*(4*c**2-1))/r).clip(0,1)
    h=(1-v)*rb**2*(2*c**2-1)+v*ZT
    chi=((1+ct)/2)**power
    f=smooth(u/I('.16'))*smooth(4*(1-u))
    z=(ZT+(h-ZT)*(1+f*(box('.18')-1+(boost-I('.18'))*chi))).clip('-1.3001','.532')
    # The smooth lower minimum is below both the target cylinder bound and 1.85.
    C=(I('3.595')**2-(z+I('1.75'))**2).root()-I('1.38')
    cap=(C+I('1.85')-((C-I('1.85'))**2+I('.0001')**2).root())/2
    w=stretch*chi*smooth((u-I('.025'))/I('.110'))*smooth((z+I('.9'))/I('.55'))
    r1=(r+w*(cap-r)).clip('.45','1.85')
    return r1*ct,r1*sn,z

def square_distance(xyz,R,Z):
    x,y,z=xyz
    return x**2+(y-R)**2+(z-Z)**2

def verify(name,domain,fn):
    todo=[(domain,0)];low=None;leaf=visited=0;deep=0;bad=None;unresolved=[]
    while todo:
        args,d=todo.pop();visited+=1;deep=max(deep,d)
        r=fn(*args)
        if r.lo>THRESH.hi:
            leaf+=1;low=r.lo if low is None else min(low,r.lo);continue
        center=tuple(a.mid() for a in args)
        test=fn(*center)
        if test.hi<THRESH.lo:
            bad={'arguments':[x.show() for x in center],'squared_distance':test.show()};break
        if d>=32 or visited>=300000:
            unresolved.append([x.show() for x in args])
            if visited>=300000:break
            continue
        i=d%2
        for child in reversed(args[i].split()):
            row=list(args);row[i]=child;todo.append((row,d+1))
    return {'piece':name,'visited':visited,'positive':leaf,'max_depth':deep,
            'min_lower_numerator':low,'counterexample_to_six_fifths':bad,
            'unresolved':unresolved,'unvisited_count':len(todo),
            'proved':bad is None and not unresolved and not todo}

def main():
    p=argparse.ArgumentParser();p.add_argument('out',type=Path);args=p.parse_args()
    args.out.mkdir(parents=True,exist_ok=True)
    out=[];finished=False;global_start=time.perf_counter_ns()
    choices=[(16,'1.10','.999','.16'),(24,'1.08','.999','.16'),
             (32,'1.10','.999','.18'),(32,'1.14','.999','.16'),
             (48,'1.10','.999','.16')]
    for power,boost,stretch,at in choices:
        start=time.perf_counter_ns();b=I(boost);l=I(stretch)
        R,_,Z=active(I(at),I(1),power,b,l)
        H=inverse(T+T**3/3+EDGE)
        core=verify('entire Enneper disk and authentic extension',
                    (I(0,H.hi),I(-DEN,DEN)),
                    lambda r,c:square_distance(cart(r,c),R,Z))
        wing=verify('whole moving sleeve', (I(0,DEN),I(-DEN,DEN)),
                    lambda u,c:square_distance(active(u,c,power,b,l),R,Z)) if core['proved'] else None
        static=(Z-ZT).lo>I('1.2').hi and R.lo>I('1.2').hi
        passed=core['proved'] and wing and wing['proved'] and static
        row={'power':power,'boost':boost,'stretch':stretch,'witness_u':at,
             'R':R.show(),'Z':Z.show(),'disk':core,'sleeve':wing,'static_and_negative_y':static,
             'strictly_above_six_fifths':bool(passed),'exclusive_ns':time.perf_counter_ns()-start}
        out.append(row)
        (args.out/'attempts.json').write_text(json.dumps(out,separators=(',',':'))+'\n')
        print('R938_MACRO_CELL_SCAN',json.dumps(row,sort_keys=True),flush=True)
        if passed:finished=True;break
    print('R938_MACRO_FINAL',json.dumps({'actual_worlds':len(out),'proved':finished,'den':DEN,
          'exclusive_science_ns':sum(r['exclusive_ns'] for r in out),'complete_reach':False,
          'complete_isometry':False}),flush=True)
if __name__=='__main__':main()
