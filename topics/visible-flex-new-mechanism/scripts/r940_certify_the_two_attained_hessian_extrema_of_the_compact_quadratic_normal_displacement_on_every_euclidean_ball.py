"""Certify both attained global Hessian extrema of the compact fifth-power quadratic on every Euclidean ball."""
from fractions import Fraction as Q
from math import comb
import json


def add(a,b):
    out=dict(a)
    for ij,v in b.items():
        out[ij]=out.get(ij,0)+v
    return {ij:v for ij,v in out.items() if v}


def scale(a,c):
    return {ij:v*c for ij,v in a.items()}


def prod(a,b):
    out={}
    for (i,j),p in a.items():
        for (k,l),q in b.items():
            ij=i+k,j+l
            out[ij]=out.get(ij,0)+p*q
    return {ij:v for ij,v in out.items() if v}


def power(a,n):
    b=unit
    for _ in range(n):
        b=prod(b,a)
    return b


def bernstein(f):
    n=max(i for i,j in f);m=max(j for i,j in f)
    return [[sum((Q(c*comb(k,i)*comb(l,j),comb(n,i)*comb(m,j))
                  for (i,j),c in f.items() if i<=k and j<=l),Q(0)) for l in range(m+1)] for k in range(n+1)]


def halves(values):
    rows=[values]
    while len(rows[-1])>1:
        p=rows[-1]
        rows.append([(v+w)/2 for v,w in zip(p,p[1:])])
    return [p[0] for p in rows],[p[-1] for p in rows[::-1]]


def split(matrix,axis):
    if axis==1:
        pairs=[halves(row) for row in matrix]
        return tuple([p[i] for p in pairs] for i in (0,1))
    return tuple([list(row) for row in zip(*child)] for child in split(list(zip(*matrix)),1))


def certify(polynomial):
    matrix=bernstein(polynomial)
    stack=[(matrix,0)]
    count=0;level=0;small=None
    while stack:
        mat,d=stack.pop();low=min(min(row) for row in mat)
        if low>=0:
            count+=1;level=max(level,d);small=low if small is None else min(small,low);continue
        if d>=24:
            raise ArithmeticError(("Undecided local Bernstein control",d,str(low)))
        children=split(mat,d%2)
        stack.extend((child,d+1) for child in children)
    return dict(cells=count,maximum_depth=level,lowest_control=str(small))


unit={(0,0):1};u={(1,0):1};s={(0,1):1}
q=add(unit,scale(u,-1));ss=add(unit,scale(s,-1))
A=prod(power(q,3),{(0,0):1,(1,0):-27,(2,0):66})
B=power(q,5);C=scale(prod(u,power(q,4)),-5)
D=prod(power(q,4),add(unit,scale(u,-11)))
rr=prod(s,A);tt=add(prod(ss,B),prod(s,C));transverse=prod(s,C)
off2=prod(prod(s,ss),power(D,2))
def restrict_u(f,left,right):
    out={}
    for (i,j),c in f.items():
        for k in range(i+1):
            key=k,j
            out[key]=out.get(key,0)+c*comb(i,k)*left**(i-k)*(right-left)**k
    return {ij:c for ij,c in out.items() if c}


def verify():
    result={}
    R=add(unit,scale(rr,-1));T=add(unit,scale(tt,-1))
    det=add(prod(R,T),scale(off2,-1))
    if any(i==0 for i,j in det):
        raise AssertionError("det(I-H) must have an exact factor u")
    for key,P in (("rr",R),("tt",T),("perp",add(unit,scale(transverse,-1))),
                  ("det_over_u",{(i-1,j):c for (i,j),c in det.items()})):
        result["upper_"+key]=certify(P)
    negative_A=scale(A,-1)
    cross_minor=add(prod(negative_A,add(C,negative_A)),scale(power(D,2),-1))
    for key,P in (("minus_A",negative_A),("cross",cross_minor)):
        result["middle_"+key]=certify(restrict_u(P,Q(1,8),Q(1,5)))
        assert Q(result["middle_"+key]["lowest_control"])>0
    t=Q(47,50);R=add(scale(unit,t),rr);T=add(scale(unit,t),tt)
    det=add(prod(R,T),scale(off2,-1))
    for tag,left,right in (("left",Q(0),Q(1,8)),("right",Q(1,5),Q(1))):
        for key,P in (("rr",R),("tt",T),("perp",add(scale(unit,t),transverse)),("det",det)):
            result[tag+"_"+key]=certify(restrict_u(P,left,right))
            assert Q(result[tag+"_"+key]["lowest_control"])>0
    assert Q(result["upper_det_over_u"]["lowest_control"])==Q(1,126)
    waypoint=Q(4,25)
    assert sum(c*waypoint**i for (i,j),c in A.items()) < -Q(47,50)
    return result


if __name__=="__main__":
    print(json.dumps(verify(),sort_keys=True))
