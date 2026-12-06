"""Outward costate budgets for a fixed metric, a free flare, and a genuinely bent pipe."""
import importlib
import json
import sys
from pathlib import Path

from flint import arb,ctx
import schurfit

old=importlib.import_module('r940_enclose_the_entire_initial_diameter_and_the_true_marked_and_unmarked_motion_of_a_long_handle_with_a_fixed_eccentric_base_plate')
turn=old.base.turn
rat=old.base.binary
zero,one=arb(0),arb(1)


def tube(x):return zero.union(x)
def allsum(v):return sum(v,zero)
def norm(v):return allsum(abs(a).upper()**2 for a in v).sqrt().upper()
def lin(*terms):return [allsum(s*q[i] for s,q in terms) for i in range(3)]
def scal(w,h):return allsum(q*a for q,a in zip(w,h))
def support(p,q,d2):
    p=p.upper();q=q.upper();d2=d2.upper()
    if d2<0:raise ArithmeticError('negative angular budget')
    d=d2.sqrt().upper()
    if q>=2*p*d:return (q*d).upper()
    if p.lower()>0 and q<=2*p*d:return (p*d2+q*q/(4*p)).upper()
    return (p*d2+q*d).upper()


def rate(t):
    e=rat(.024)
    if t<e:u=t/e
    elif t>1-e:u=(1-t)/e
    else:return one
    return u*u*(3-2*u)


def cellrate(i,n):
    u=arb(i)/n;v=arb(i+1)/n
    r=rate(u).union(rate(v))
    if i*2<=n<=(i+1)*2:r=r.union(one)
    return r


def intervals(cfg,data):
    n=cfg['directed_cells'];m=cfg['quadrature'];Rc,Rf,rn=map(rat,[cfg['shape'][key] for key in ('bend','flare','nose')])
    A,B,T,L=turn(arb.pi()/2,n,m);alpha=(one/128).atan()
    X,Y,U,Lf=turn(arb.pi()/2-alpha,n,m);cc=alpha.cos();ss=alpha.sin()
    Af=[cc*x-ss*y for x,y in zip(X,Y)];Bf=[ss*x+cc*y for x,y in zip(X,Y)]
    a=rn*B[-1];r1=a+Rf*Af[-1];r0=(one/4).exp()*r1;L0=rat(cfg['L'])
    ht=rat(data['tail_height'][0]).union(rat(data['tail_height'][1]))
    E=((r0*r0-r1*r1).sqrt()*ht/128).sqrt().upper();r=rat(cfg['r'])
    # Reversing the published directional-width inequality needs both
    # endpoints. Each synthetic high tail ring is within ht of its true
    # lower ring. All other listed stations are true material points.
    Dlow=(rat(data['Dupper'])*(3*arb.pi()/400).cos()-rat(data['meridian_error'])
          -arb(1024)/old.S-2*ht-arb(1)/2**38)
    if Dlow.lower()<=10*r or (r0-r1).lower()<=one/10:raise ValueError('insufficient diameter or tail for test')
    mu=a/r;b=((1+1/mu**2)/2).sqrt();delta2=mu**2-1;h0=one/10
    box=[2*E/h0+h0/(2*r),arb(2).sqrt()*b*E/r1,E]
    steps=[]
    for i in range(n):
        th=(alpha+U[i]).union(alpha+U[i+1]);co=th.cos();sn=th.sin()
        p=r1-Rf*Af[i].union(Af[i+1]);h=Rf*Lf/n
        l=r*r*co*sn*cellrate(i,n)/(Rf*p*p);d2=1-(r*sn/p)**2
        steps.append((True,h,l,d2,zero,zero))
    # Straight pipe: exact generator zero. Small steps still shrink the
    # enclosure of the costates inside a whole cell.
    for _ in range(n//4):steps.append((False,L0/(n//4),zero,delta2,zero,zero))
    for i in range(n):
        h=Rc*L/n;j=a*cellrate(i,n)/Rc
        steps.append((False,h,zero,delta2,j,b*(T[i+1]-T[i])))
    return dict(steps=steps,mu=mu,a=a,b=b,r=r,L0=L0,Rc=Rc,zv=ht+Rf*Bf[-1],widthlower=Dlow,
                measures=box,height=ht,oldturn=(A[-1],B[-1],L),n=n,m=m)


def step(state,flare,h,l,angle,partial):
    A,B,C,D=state
    if flare:
        fac=(h*l).exp()
        f=one.union(fac) if partial else fac
        g=tube(h*fac) if partial else h*one.union(fac)
        return (lin((f,A),(g,D)),B,C,D)
    co=angle.cos();sn=angle.sin()
    if partial:
        gc=tube(h);gs=tube(h*sn);co=co.union(one);sn=tube(sn)
    else:
        gc=h*co.union(one);gs=tube(h*sn)
    return (lin((co,A),(-sn,B),(gc,D)),lin((sn,A),(co,B),(gs,D)),C,D)


def target(x,probe,cache):
    d,psi,phase,L1=map(rat,probe)
    # Rebuild the exact decimal-input law from the true initial length.
    # The floating target was used only to select the dual functional.
    if probe[0]==0. and probe[3]<.27:L1=x['L0']+rat(-.96)
    if probe[0]!=0.:L1=x['L0']-x['Rc']*d/(1-rat(.024))
    if probe[0] not in cache:
        A,B,_,L=turn(arb.pi()/2+d,x['n'],x['m'])
        cache[probe[0]]=(A[-1],B[-1],L)
    aa,bb,L=cache[probe[0]];theta=arb.pi()/2+d;sn=theta.sin();co=theta.cos();b=x['b']
    A=[sn,zero,co];n=[co,zero,-sn];e=[zero,one,zero]
    P=lin((b*phase.cos(),n),(b*phase.sin(),e))
    Q=lin((b*phase.cos(),e),(-b*phase.sin(),n));Rc=x['Rc']
    C=[Rc*bb,zero,x['zv']+L1+Rc*aa]
    def rotate(v):return [psi.cos()*v[0]+psi.sin()*v[1],-psi.sin()*v[0]+psi.cos()*v[1],v[2]]
    return [rotate(v) for v in (A,P,Q,C)]


def prove(x,w,dest):
    w=[[rat(v) for v in q] for q in w];bound=zero;state=w;mu=x['mu'];a=x['a'];b=x['b'];r=x['r']
    for fl,h,l,d2,j,angle in reversed(x['steps']):
        A,B,C,D=step(state,fl,h,l,angle,True)
        if fl:
            p=norm(A)/r;q=arb(2).sqrt()*b/r*norm(B+C)
        else:
            p=(1+j)*norm(A)/(a*mu)
            v=lin((j,D),(-2*b/a,B))
            q=norm(v+lin((b*j/(2*a),B))+lin((2*b/a,C))+lin((b*j/(2*a),C)))/arb(2).sqrt()
        bound=(bound+h*support(p,q,d2)).upper()
        state=step(state,fl,h,l,angle,False)
    A,B,C,D=state;v,p,e=x['measures']
    ini=b*(B[0]+C[1]);extra=v*norm(A)+p*norm(B+C)+e*norm(D)
    measured=allsum(scal(u,v) for u,v in zip(w,dest))-ini
    resid=measured-bound-extra
    return dict(measured_lower=old.low(measured),allowance_upper=old.high(bound+extra),
                strict_separation_lower=old.low(resid),tail_uncertainty_upper=old.high(extra))


def run(cfg,prior,out):
    ctx.prec=100;out.mkdir(exist_ok=True,parents=True)
    schurfit.run(cfg,prior,out)
    props=json.loads((out/'terminal-tests.json').read_text());proofs=json.loads(next(prior.rglob('directed.json')).read_text())
    x=intervals(cfg,proofs[0]);cache={0.:x['oldturn']};ans=[]
    for row in props:
        y=target(x,row['target'],cache);res=prove(x,row['w'],y);res.update(target=row['target'],index=row['index'])
        ans.append(res);print('OUTWARD_WHOLE_FREE_ENTRY_AND_PIPE',json.dumps(res),flush=True)
        (out/'outward-twelve-vector-supports.json').write_text(json.dumps(ans,indent=1)+'\n')
    # A separate centerline-only exclusion for the radius-a repair of the
    # old shortened pose, with a fixed start and end center and conserved
    # pipe material domain. Both metrics are permitted symmetric 1 ppm.
    A,B,length=x['oldturn'];S=x['L0']+x['Rc']*length;ar=x['a']+x['r']
    eps=one/1000000;lengths=S*(1-eps)/(1+eps);lengthb=S*(1+eps)/(1-eps)
    if lengthb>=arb.pi()*ar:raise ArithmeticError('sine nonmonotone')
    chord=((x['Rc']*B)**2+(x['L0']+rat(-.96)+x['Rc']*A)**2).sqrt()
    lower=2*ar*(lengths/(2*ar)).sin()
    result=dict(physical_initial_diameter_lower=old.low(x['widthlower']),required_chord_lower=old.low(lower),
                prescribed_chord_upper=old.high(chord),strict_gap_lower=old.low(lower-chord))
    print('OUTWARD_SPATIAL_CONSTANT_AREA_CIRCULAR_REPAIR',json.dumps(result),flush=True)
    (out/'outward-whole-statistics.json').write_text(json.dumps(result,indent=1)+'\n')


if __name__=='__main__':run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
