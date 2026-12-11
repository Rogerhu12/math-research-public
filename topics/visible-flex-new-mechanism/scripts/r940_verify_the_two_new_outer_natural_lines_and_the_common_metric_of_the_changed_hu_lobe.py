"""Validated two-mode matching for the outer member of the changed two-lobe radial cap."""
import importlib.util
import json
import math
import sys
from fractions import Fraction as F
from pathlib import Path


def load(path):
    spec=importlib.util.spec_from_file_location('proven_hu_ports',path)
    c=importlib.util.module_from_spec(spec);spec.loader.exec_module(c);return c


def central(c):
    A=c.A;a=c.a;step=c.rat(1,80)
    def series(x,v,n):
        R=[v[0]];V=[v[1]]
        for i in range(n):
            z=2*a*V[i]+(x*x-c.A0)*R[i]
            if i>=1:z+=2*x*R[i-1]
            if i>=2:z+=R[i-2]
            R.append(V[i]/(i+1));V.append(z/(i+1))
        return R,V
    state=[c.rL,c.vL]
    for j in range(32):
        x=-c.T+j*step
        a0,b0=series(x,state,19)
        box=x.union(x+step)
        k=1+2*c.a+c.mag(box*box-c.A0)
        span=max(c.mag(w) for w in state)*((step*k).exp()-1)
        a1,b1=series(box,[v+c.err(span) for v in state],20)
        state=[sum(a0[i]*step**i for i in range(20))+c.err(a1[-1]*step**20),
               sum(b0[i]*step**i for i in range(20))+c.err(b1[-1]*step**20)]
    return state


def remaining_tangent_lens_window(int_kernel):
    k=load(int_kernel);D=k.D;h=k.val(1,2000);R=k.R;m=k.val(34,10)
    centers=[(k.val(332,1000),k.val(3331,10000),k.val(94,100)),
             (k.val(799,1000),k.val(802,1000),k.val(815,1000))]
    w2=[];length=[0]
    for j in range(R//h):
        a=j*h;b=(j+1)*h
        v=max([0]+[p-k.mul(m,max(abs(a-u),abs(b-l))) for l,u,p in centers])
        nn=k.down(v,v);f=nn*D//(D-nn)
        w2.append(f);length.append(length[-1]+k.down(h,k.sqrtdown(D+f)))
    e=length[-1]-R
    rows=[]
    for j in range(0,len(w2),8):
        r=h*j;dv=k.sqrtdown(k.down(R,R)-k.mul(r,r));ex=0
        for i in range(j,len(w2)):
            if i==0:t=0
            else:
                x=k.rat(r,i*h);t=k.sqrtdown(max(0,D-k.mul(x,x)))
            f=w2[i]
            v=k.down(f,t)*D//(D+k.sqrtup(D+k.mul(f,k.mul(t,t))))
            ex+=k.down(h,v)
        rows.append((r,length[j],k.sqrtdown(k.down(ex,2*dv+ex))))
    global_lower=D*3;worst=None
    for i in range(200):
        lo=k.val(i,200);hi=k.val(i+1,200);best=0
        for r,s,kk in rows:
            def u(t):
                return min(2*s+2*k.down(D-t,e),2*kk+2*k.down(t,e),
                           2*k.down(t,s)+2*k.down(D-t,kk))
            offered=min(u(lo),u(hi))
            if offered>best:best=offered;bir=r
        if best<global_lower:global_lower=best;worst=(lo/D,hi/D,bir/D)
    assert global_lower>k.val(9,10)
    return dict(excess_lower=e/D,old_family_of_upper_bounds_lower=global_lower/D,
                worst_shift_interval_and_test_radius=worst)

def main(prior,int_kernel,data,out):
    c=load(prior);A=c.A;rr,v=central(c);x=-c.rat(3,4)
    fac=c.lam*(-2*c.a*x).exp();w=fac*v;q=w/(1+w*w).sqrt()
    cr=fac*(x*x-c.A0)*rr/(v*(1+w*w)*(1+w*w).sqrt())
    s=c.rat(34,10);d=c.rat(1,1000);b=c.b0/(1+c.b0*c.b0).sqrt()
    peak=c.rat(815,1000)-s*d*(c.rat(1,2)-2*c.it(c.rat(1,2)))
    early=b+s*d/2;late=q+d*(s+cr)/2
    sizes=[d,(peak-early)/s,d,(peak-late)/s,d]
    first=rr+sum(sizes);starts=[];current=first
    for h in sizes:starts.append(current);current-=h
    def shape(side,i,t):
        if i==0:return b+s*d*c.it(t),s*d*c.sm(t)
        if i==1:return early+s*sizes[i]*t,s*sizes[i]
        if i==2:return peak+s*d*(t-2*c.it(t)),s*d*(1-2*c.sm(t))
        if i==3:return peak-s*sizes[i]*t,-s*sizes[i]
        return late+d*(-s*t+(s-cr)*c.it(t)),d*(-s+(s-cr)*c.sm(t))
    gs=[None,(starts,[-u for u in sizes])]
    state={m:[A(1),rr/v*(c.a-math.isqrt(m)*x+(1/x if m==9 else 0))] for m in (4,9)}
    cells=0
    for i in reversed(range(5)):
        if i in (0,1):
            k=64 if i==0 else 15
            edges=[F(0),F(1,2**k)]
            for j in reversed(range(1,k+1)):
                low=F(1,2**j);edges.extend(low+n*low/40 for n in range(1,41))
        else:edges=[F(j,224) for j in range(225)]
        for u1,u0 in reversed(list(zip(edges[:-1],edges[1:]))):
            z=c.rat(u0.numerator,u0.denominator);y=c.rat(u1.numerator,u1.denominator);dt=y-z
            aa,bb=c.coefficients(z,dt,1,i,starts[i],-sizes[i],shape)
            ac,bc=c.coefficients(z.union(y),dt,1,i,starts[i],-sizes[i],shape)
            for m,t in state.items():
                k=c.mag(ac[0])+(m+1)*c.mag(bc[0])
                span=max(abs(j).abs_upper() for j in t)*(k.exp()-1)
                sn=[j+c.err(span) for j in t]
                f,p=c.taylor(t,m,aa,bb,c.ORDER);fb,pb=c.taylor(sn,m,ac,bc,c.ORDER+1)
                state[m]=[sum(f)+c.err(fb[-1]),sum(p)+c.err(pb[-1])]
            cells+=1
        print('NEW VERIFIED OUTER SEGMENT',i,cells,[c.bound(z[0]/z[1]) for z in state.values()],flush=True)
    targets={m:z[0]/z[1] for m,z in state.items()}
    if not all(z.is_finite() and c.mag(z).upper()<c.dec('.001') for z in targets.values()):
        raise ArithmeticError('Actual new outer projective returns unresolved')
    inp=json.loads(next(data.rglob('new-high-lobe-complete-mode-matches.json')).read_text())
    result=c.existence(1,targets,gs,inp)
    (inner_start,inner_w),_=c.geometry()[0]
    ip=inner_start[0]+inner_w[0]+inner_w[1]+inner_w[2]/2
    op=first-sizes[0]-sizes[1]-sizes[2]/2
    if not (ip.lower()>c.dec('.332') and ip.upper()<c.dec('.3331') and
            op.lower()>c.dec('.799') and op.upper()<c.dec('.802')):
        raise ArithmeticError('The new global tangent lower-bound peaks need different boxes')
    result.update(cells=cells,core_cut=[c.bound(rr),c.bound(v),c.bound(q),c.bound(cr)],
                  new_two_peaks=[c.bound(ip),c.bound(op)],outer_strong_radius=c.bound(first),
                  tested_tangent_window=remaining_tangent_lens_window(int_kernel))
    (out/'proved-two-lobe-outer-natural-lines.json').write_text(json.dumps(result,indent=2))
    print('REAL TWO-LOBE EXACT NATURAL OUTER LINES',json.dumps(result),flush=True)


if __name__=='__main__':
    pp,k,data,out=map(Path,sys.argv[1:]);out.mkdir(exist_ok=True,parents=True);main(pp,k,data,out)
