"""Directed full-area exclusion and compact arclength metrics for the polar receiver."""
from fractions import Fraction as F
from math import comb,isqrt
from pathlib import Path
import json,sys,time
from flint import arb,fmpq,ctx
ctx.prec=150
def A(v):
    n=F(v);return arb(fmpq(n.numerator,n.denominator))
q=F(23,20);w=1+q*q
def split(co,u):
    a=[list(co)]
    for step in range(1,len(co)):a.append([(1-u)*x+u*y for x,y in zip(a[-1][:-1],a[-1][1:])])
    return [v[0] for v in a],[v[-1] for v in reversed(a)]
def segment(co,l,h):
    x,_=split(co,h);return split(x,l/h)[1] if l else x
def evalp(co,t):return split(co,t)[0][-1]
def lower_square(co):
    lo=min(co);hi=max(co)
    return lo*lo if lo>0 else hi*hi if hi<0 else F(0)
def downroot(a,bits=80):
    if a<0:raise ValueError(a)
    return F(isqrt((a.numerator<<(2*bits))//a.denominator),1<<bits)
def bump_primitive(x):
    return 630*sum((-1)**j*comb(4,j)*x**(5+j)/(5+j) for j in range(5))
def diameter_gate(L,stretch):
    start=[q,-q**3/3,q*q,F(0)];end=[F(1,4),0,0,F(-5,2)]
    v=[1/w,-q*q/w,2*q/w,F(0)];acc=[-2*q/w**3,-2*q/w**3,2*(1-q*q)/w**3,F(0)];ve=[-1,0,0,0]
    co=[[a,a+L*b/5,a+2*L*b/5+L*L*c/20,z-2*L*e/5,z-L*e/5,z] for a,b,c,z,e in zip(start,v,acc,end,ve)]
    width=F(9,10);assert abs(evalp(co[0],width)-end[0])>F(2,5)
    # On every earlier station there remains more than .4 actual arclength:
    # the last 10% alone has at least its first-component endpoint displacement.
    total=F(0);N=180;cost=[]
    for j in range(N):
        lo=width*j/N;hi=width*(j+1)/N
        local=[segment(c,lo,hi) for c in co]
        p=downroot(sum(k*lower_square(x) for k,x in zip([1,9,2],local[:3])))
        delta=[x[-1]-x[0] for x in local]
        length=downroot(sum(k*x*x for k,x in zip([1,1,F(1,2),1],delta)))
        length+=L*stretch*(bump_primitive(hi)-bump_primitive(lo))
        total+=p*length;cost.append(float(p*length))
    ratio=q*q+q**4+q**6/3+F(1,16)+2*total
    # Area/pi bound for closed genus zero, r=D/10 and max donor curvature 2.
    assert ratio>F(107,3)
    return dict(clock=str(L),stretch=str(stretch),pieces=N,area_lower_over_pi=str(ratio),
                area_lower=str((A(ratio)*arb.pi()).lower()),required_upper=str((A(F(107,3))*arb.pi()).upper()),
                ordered_cell_prices=cost,tail_free_region='material fraction [0,0.9]')
def metric_points(L):
    return [[F(0),q*w,(1+3*q*q)/w,4*q/w**3],
            [F(3,5),F(83,25),F(0),F(-3)],
            [F(5,2),F(9,5),F(-4,5),F(0)],
            [F(4),F(29,20),F(0),F(0)],
            [F(103,20),F(61,50),-F(21,25),-F(3,25)],
            [L,F(1,4),F(-1),F(0)]]
def hermite(left,right):
    l,p,m,k=left;s,a,d,e=right;h=s-l
    return [p,p+h*m/5,p+2*h*m/5+h*h*k/20,a-2*h*d/5+h*h*e/20,a-h*d/5,a]
def certify_compact(L):
    nodes=metric_points(L);total=F(0);pmin=F(10);pmax=F(0);maxk=F(0)
    for left,right in zip(nodes,nodes[1:]):
        s=right[0]-left[0];c=hermite(left,right);total+=s*sum(c)/6
        d1=[5*(y-x)/s for x,y in zip(c,c[1:])]
        d2=[4*(y-x)/s for x,y in zip(d1,d1[1:])]
        for j in range(32):
            l=F(j,32);h=F(j+1,32);p=segment(c,l,h);pp=segment(d2,l,h)
            assert min(p)>0
            pmin=min(pmin,min(p));pmax=max(pmax,max(p));maxk=max(maxk,max(abs(x) for x in pp)/min(p))
    area=q*q+q**4+q**6/3+F(1,16)+2*total
    return dict(L=str(L),area_over_pi=str(area),area=str(A(area)*arb.pi()),pmin=str(pmin),pmax=str(pmax),absKupper=str(A(maxk).upper()),
                area_below_necessary_budget=(area<F(428,3)*F(23,50)**2),knots=[[str(y) for y in n] for n in nodes])
def main(out):
    start=time.perf_counter()
    old=[diameter_gate(F(29,5),F(9,50)),diameter_gate(F(31,5),F(19,100))]
    new=[certify_compact(F(31,5)),certify_compact(F(129,20))]
    out.mkdir(exist_ok=True);z=dict(excluded=old,compact=new,elapsed=time.perf_counter()-start)
    (out/'summary.json').write_text(json.dumps(z,indent=2)+'\n')
    print('ENNEPER_ALL_AREA_RETURN',json.dumps(dict(excluded=[{k:v for k,v in a.items() if k not in ['ordered_cell_prices','area_lower_over_pi']} for a in old],compact=new,seconds=z['elapsed'])),flush=True)
if __name__=='__main__':main(Path(sys.argv[3]))
