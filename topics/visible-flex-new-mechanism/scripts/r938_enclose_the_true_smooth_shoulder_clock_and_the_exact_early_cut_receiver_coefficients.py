"""Certify the true smooth scalar shoulder clock and only read the previously paid long-cut candidates."""
import argparse
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path
import time
import traceback
from flint import arb,ctx


def ar(x):
    if isinstance(x,F):return arb(x.numerator)/arb(x.denominator)
    return arb(x)


def const(x,n):return [ar(x)]+[arb(0) for _ in range(n)]


def add(a,b):return [x+y for x,y in zip(a,b,strict=True)]


def scale(a,b):return [x*b for x in a]


def mul(a,b):
    return [sum((a[j]*b[i-j] for j in range(i+1)),arb(0)) for i in range(len(a))]


def inverse(a):
    out=[1/a[0]]
    for i in range(1,len(a)):
        out.append(-sum((a[j]*out[i-j] for j in range(1,i+1)),arb(0))/a[0])
    return out


def root(a):
    out=[a[0].sqrt()]
    for i in range(1,len(a)):
        out.append((a[i]-sum((out[j]*out[i-j] for j in range(1,i)),arb(0)))/(2*out[0]))
    return out


def power(a,n):
    out=const(1,len(a)-1)
    for _ in range(n):out=mul(out,a)
    return out


def logistic(E):
    # E=1/t-1/(1-t). The differential identity avoids the exponentially
    # inflated derivative intervals of independently inverting exp(E).
    n=len(E)-1
    chi=[1/(1+E[0].exp())]
    for j in range(n):
        c=chi+[arb(0)]*(n+1-len(chi))
        Q=[x-y for x,y in zip(c,mul(c,c),strict=True)]
        chi.append(-sum(((i+1)*E[i+1]*Q[j-i] for i in range(j+1)),arb(0))/(j+1))
    return chi


def coefficient_jet(s,R,floor,window,rise,n):
    # Coefficients enclose derivatives divided by factorial at every center
    # represented by s[0], including when that center is an entire cell.
    one=const(1,n)
    shape=add(one,scale(power(scale(s,1/R),4),ar(F(1,64))))
    old=scale(mul(s,inverse(root(shape))),(ar(F(3,16))).sqrt()/R**2)
    t=scale(add(s,const(-floor,n)),1/ar(window))
    E=add(inverse(t),scale(inverse(add(one,scale(t,-1))),-1))
    chi=logistic(E)
    q=add(mul(add(one,scale(chi,-1)),old),scale(chi,ar(rise)))
    return mul(q,q)


def state_jet(A,P,V):
    n=len(A)-1
    out=[P,V]
    for k in range(n+1):
        out.append(sum((A[j]*out[k-j] for j in range(k+1)),arb(0))/((k+1)*(k+2)))
    return out


def value(a,h):
    out=arb(0)
    for x in a[::-1]:out=out*h+x
    return out


def propagation(P,V,rise,h):
    q=ar(rise);z=q*h;c=z.cosh();s=z.sinh()
    return P*c+V*s/q,q*P*s+V*c


def surround(x,r):
    return x+(-arb(r)).union(arb(r))


def exact_old(s,R):
    return R*(1+(s/R)**4/64),(s/R)**3/16


def record(P,V,rise):
    return dict(p=str(P),p_s=str(V),p_ss=str(ar(rise)**2*P),
                p_width=str((arb(P.upper())-arb(P.lower())).upper()),
                p_s_width=str((arb(V.upper())-arb(V.lower())).upper()))


def prove_clock(opt,out,checkpoint):
    ctx.prec=opt['precision'];N=opt['order'];count=opt['middle_cells']
    floor=F(1,200);end=F(3,100);window=end-floor;rise=F(23,50)
    R=ar(F(64,25))/arb.pi()
    if not (ar(F(3,16)).sqrt()*ar(end)/R**2<ar(rise)):
        raise ArithmeticError('The old quartic curvature is not below the prescribed plateau')
    epsilon=ar(-48+F(48,47)).exp()
    left=floor+window/F(48);right=end-window/F(48);h=ar(window/F(48))
    P,V=exact_old(ar(left),R)
    # On the left tail the true coefficient differs from the old analytic
    # quartic coefficient by at most 2 rise^2 epsilon. The matrix infinity
    # norm is at most 1, so variation of constants bounds both components.
    tail_error=(2*ar(rise)**2*epsilon*P*h*h.exp()).upper()
    P=surround(P,tail_error);V=surround(V,tail_error)
    head=dict(R=str(R),floor=str(floor),plateau=str(end),rise=str(rise),
        cutoff_tail_upper=str(epsilon.upper()),left_tail_error=str(tail_error),
        left_tail_end=str(left),left_tail_state=record(P,V,rise),middle_cells=count,order=N)
    audit=[];checkpoint(dict(stage='left_tail',**head))
    for i in range(count):
        s0=left+(right-left)*F(i,count);s1=left+(right-left)*F(i+1,count);dt=ar(s1-s0)
        if not(P>0 and V>0):raise ArithmeticError('The positive scalar solution left its comparison chamber')
        upP,upV=propagation(arb(P.upper()),arb(V.upper()),rise,dt)
        pbox=arb(P.lower()).union(arb(upP.upper()))
        vbox=arb(V.lower()).union(arb(upV.upper()))
        point=const(ar(s0),N);point[1]=arb(1)
        box=const(ar(s0).union(ar(s1)),N);box[1]=arb(1)
        A=coefficient_jet(point,R,floor,window,rise,N)
        AB=coefficient_jet(box,R,floor,window,rise,N)
        T=state_jet(A,P,V);TB=state_jet(AB,pbox,vbox)
        rp=TB[N+1]*dt**(N+1);rv=(N+2)*TB[N+2]*dt**(N+1)
        P=value(T[:N+1],dt)+rp
        V=value([(j+1)*T[j+1] for j in range(N+1)],dt)+rv
        audit.append(dict(s0=str(s0),s1=str(s1),p=str(P),v=str(V),
                          p_remainder=str(rp),v_remainder=str(rv)))
        if i%32==31:checkpoint(dict(stage='middle',cells_done=i+1,current=record(P,V,rise),**head))
    # Right tail: replace q by rise, bounding the coefficient perturbation
    # by the same 2 rise^2 epsilon and using its positive comparison solution.
    P,V=propagation(P,V,rise,h)
    error=(2*ar(rise)**2*epsilon*arb(P.upper())*h*h.exp()).upper()
    P=surround(P,error);V=surround(V,error)
    head.update(right_tail_error=str(error),plateau_state=record(P,V,rise))
    f=out/'true-shoulder-scalar-intervals.json'
    f.write_text(json.dumps(dict(definition=head,intervals=audit),sort_keys=True)+'\n')
    head['record']=dict(name=f.name,bytes=f.stat().st_size,sha256=hashlib.sha256(f.read_bytes()).hexdigest())
    return P,V,rise,end,head


def new_polynomial(P,V,acc,abc):
    a,b,c=map(ar,abc);w=1-c
    q1=1/P;qx=(1+V)/(2*P)
    e0=q1-a-b;e1=(qx-b)*w
    e2=(qx*qx/q1-qx-acc/4)*w*w
    return [a+b*c,b*w,arb(0),arb(0),arb(0),
            21*e0-6*e1+e2/2,-35*e0+11*e1-e2,15*e0-5*e1+e2/2,arb(0)]


def main():
    ap=argparse.ArgumentParser()
    for key in ('config','input','out'):ap.add_argument('--'+key,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());out=args.out;out.mkdir(exist_ok=True)
    started=time.perf_counter_ns()
    doc=dict(status='entered',new_shoulder_PDE_solves=0,old_screening_repeated=0,old_mirror_fits_repeated=0,new_annulus_fits=0)
    def save():
        doc['inner_ns']=time.perf_counter_ns()-started
        f=out/'summary.tmp';f.write_text(json.dumps(doc,allow_nan=False)+'\n');f.replace(out/'summary.json')
    def checkpoint(row):
        doc['progress']=row;save()
    save()
    try:
        got={}
        for pin in cfg['inputs']:
            f=args.input/pin['folder']/pin['name'];raw=f.read_bytes()
            if len(raw)!=pin['bytes'] or hashlib.sha256(raw).hexdigest()!=pin['sha256']:
                raise ValueError('A previously paid summary changed')
            got[pin['folder']]=json.loads(raw)
        parent=got['long_clock'];entries=parent['two_axes']
        if len(entries)!=50:raise ValueError('The original fifty actual mirror fits changed')
        doc['previous_long_cut_candidates']=[dict(original_index=i,record=x) for i,x in enumerate(entries)
            if abs(float(x['actual_cut'])-.24)<1e-12]
        doc['all_previous_axis_scores']=[dict(index=i,cut=x['actual_cut'],score=x.get('score')) for i,x in enumerate(entries)]
        print('PREVIOUS_PAID_LONG_CUT_CANDIDATES',json.dumps(doc['previous_long_cut_candidates']),flush=True)
        save()
        sector=got['sector']['surviving_circular_sector']
        if not sector['excluded'] or sector['physical_intervals_evaluated']!=57:
            raise ValueError('The strict returned circular-sector witness changed')
        P,V,q,s0,proof=prove_clock(cfg['proof'],out,checkpoint)
        doc['true_scalar_proof']=proof
        center=list(map(F,sector['polynomial_y_coefficients']))
        c=F(sector['cut']);abc=[F(9,25),F(19,20),c];eps=F(sector['coefficient_box_radius'])
        ports={}
        for label,s in [('early',F(201,2000)),('complete',F(6,25))]:
            delta=F(1,10**12)
            t=ar(s-delta-s0).union(ar(s+delta-s0))
            p,v=propagation(P,V,q,t);acc=ar(q)**2*p
            co=new_polynomial(p,v,acc,abc)
            differences=[z-ar(k) for z,k in zip(co,center,strict=True)]
            ports[label]=dict(cut_interval=list(map(str,(s-delta,s+delta))),
                **record(p,v,q),polynomial_y_coefficients=list(map(str,co)),
                comparison_to_early_center=list(map(str,differences)),
                each_early_box_margin=[str((ar(eps)-abs(z)).lower()) for z in differences],
                in_early_box=all(abs(z)<ar(eps) for z in differences))
        doc['ports']=ports
        doc['exact_smooth_early_cut_clock_excluded']=bool(ports['early']['in_early_box'] and
            F(ports['early']['cut_interval'][1])<=F(sector['old_shoulder_s_upper']))
        doc.update(status='complete',scope='Only the original scalar ODE is rigorously integrated, with analytic endpoint tails and interval Taylor remainder bounds. The positive comparison solution encloses every cell. Exact endpoint-to-polynomial formulas test membership in the already proved coefficient box. Old .24 candidate records are only read; no old screening, spatial shoulder PDE, mirror fit or annulus solve runs.')
        save()
        print('TRUE_SCALAR_SHOULDER_AND_RECEIVER',json.dumps({k:v for k,v in doc.items() if k not in ('progress','previous_long_cut_candidates','all_previous_axis_scores')},allow_nan=False),flush=True)
    except Exception as exc:
        doc.update(status='failed',error=repr(exc),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
