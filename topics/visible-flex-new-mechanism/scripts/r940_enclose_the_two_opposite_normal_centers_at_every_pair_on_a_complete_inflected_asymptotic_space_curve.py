"""Prove the signed hard-circle tests away from the analytic short diagonal."""
from fractions import Fraction as F
from flint import arb,ctx
import json
ctx.prec=105


def num(x):
    q=F(x)
    return arb(q.numerator)/q.denominator


def box(a,b):
    lo,hi=num(a),num(b)
    return (lo+hi)/2+arb(0,(hi-lo)/2)


def world(t):
    c=(2*t).cos(); s=(2*t).sin()
    ct=t.cos(); st=t.sin()
    a=-8*st*(5-c); b=-4*ct*(4+c); h=6*ct*(11-c)
    length=(a*a+b*b+h*h).sqrt()
    return ((5+c)*ct,(5+c)*st,s),((a*ct-b*st)/length,(a*st+b*ct)/length,h/length)


def dot(u,v): return sum(a*b for a,b in zip(u,v))


def price(t0,t1,d0,d1):
    # t fraction of pi; angular difference in real radians.
    t=box(t0,t1)*arb.pi(); d=box(d0,d1)
    x,n=world(t); y,m=world(t+d)
    a=[y[i]-x[i] for i in range(3)]
    ns=[n[i]+m[i] for i in range(3)]
    nd=[n[i]-m[i] for i in range(3)]
    r=num(F(7,5))
    ds=dot(a,a)
    # Dividing by d² improves comparability between output leaves.
    return [(ds-2*r*abs(dot(a,n)))/(d*d),(ds-2*r*abs(dot(a,m)))/(d*d),
            (ds-2*r*abs(dot(a,ns))-r*r*dot(nd,nd))/(d*d)]


def main():
    # Full ordered pairs up to their period; d>0 covers both source signs
    # since both ordinary sources and the two opposite orders are evaluated.
    # Half-turn about z swaps the oriented N; the absolute tests are invariant.
    # Reflection in t reverses ordering, already included by both-source tests.
    # Use full t/pi in [0,1] and d in [1/8,8/5], with no extra reflection needed.
    lo=F(1,8); hi=F(8,5)
    stack=[(F(i,64),F(i+1,64),lo+(hi-lo)*j/40,lo+(hi-lo)*(j+1)/40,0)
           for i in range(64) for j in range(40)]
    nodes=leaves=0; unresolved=[]; lower=[float('inf')]*3; maxdepth=0
    while stack:
        a,b,c,d,dep=stack.pop(); nodes+=1
        z=price(a,b,c,d)
        if all(v.is_finite() and v>0 for v in z):
            leaves+=1;maxdepth=max(maxdepth,dep)
            lower=[min(x,float(y.lower())) for x,y in zip(lower,z)]
            continue
        if dep>=22 or nodes>=1500000:
            unresolved.append([str(a),str(b),str(c),str(d),dep])
            if len(unresolved)>=32: break
            continue
        if 3*(b-a)>d-c:
            m=(a+b)/2
            stack.extend([(a,m,c,d,dep+1),(m,b,c,d,dep+1)])
        else:
            m=(c+d)/2
            stack.extend([(a,b,c,m,dep+1),(a,b,m,d,dep+1)])
    res=dict(nodes=nodes,leaves=leaves,maxdepth=maxdepth,
             unresolved=unresolved,pending=len(stack),min_normalized_margins=lower,
             radius='7/5',angle_domain=['0','pi','1/8','8/5'])
    print(json.dumps(res));open('directed-signed-balls-on-the-inflected-spine.json','w').write(json.dumps(res))


if __name__=='__main__': main()
