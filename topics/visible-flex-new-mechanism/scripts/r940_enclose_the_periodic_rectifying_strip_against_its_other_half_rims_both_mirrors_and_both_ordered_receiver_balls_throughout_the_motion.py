"""Directed self rolling and receiver comparison for the explicit periodic helix strip across every phase."""
import json
import sys
from pathlib import Path
from fractions import Fraction as F
from functools import lru_cache
from flint import arb,ctx
import r940_develop_the_explicit_helical_return_of_both_true_translation_rims_and_certify_the_fixed_material_domain_over_the_whole_bending_parameter as he

Q=he.aq
box=he.ball
W=Q(.15);H=Q(5.89);rate=Q(.985);extra=Q(.03)
def interval(l,r):return Q(l) if l==r else box(Q(l),Q(r))
def V(*x):return list(x)
def add(a,b):return [x+y for x,y in zip(a,b)]
def sub(a,b):return [x-y for x,y in zip(a,b)]
def mul(s,a):return [s*x for x in a]
def comb(a,X,b,Y):return add(mul(a,X),mul(b,Y))

def positive(x):
    return x if x>0 else arb(0)
def sq(x):
    return x*x if (x>0 or x<0) else abs(x)**2

def hard_x(lam,P,Pmax):
    b=(1-lam**2).sqrt()
    sh=(Q(.99)*Q(3.2)).sinh()
    x=(b*(b*sh).asinh()+lam*(lam*sh/(1+(b*sh)**2).sqrt()).atan())/Q(.99)
    co=(1-(lam*P)**2).sqrt()
    return x+Q(.05)*co+Q(.02)*box((1-(lam*Pmax)**2).sqrt(),co)

@lru_cache(maxsize=10000)
def data(lo,hi):
    lam=interval(lo,hi);P=(Q(.99)*Q(3.2)).tanh();Pmax=(Q(.99)*Q(3.21)).tanh()
    si=lam*P;co=(1-si**2).sqrt();n0=V(-si,Q(0),co);L=V(co,Q(0),si);ey=V(Q(0),Q(1),Q(0));ez=V(Q(0),Q(0),Q(1))
    qs=Q(.004)/Q(.3)*(Q(.3)*Q(.85)).tanh();qm=Q(.004)/Q(.3)*(Q(.3)*Q(.86)).tanh()
    pp=(1-(P*qs)**2).sqrt();m=(lam**(-2)-P**2).sqrt();a=m*qs/pp;c=(1-(qs/lam)**2).sqrt()/pp
    T=comb(c,ey,a,n0);D=comb(a,ey,-c,n0);B=L;J=mul(-1,L);U=si/(1+T[2])
    om=(1+U**2).sqrt();cos=-(1+U**2)*T[2]-U**2;sin=-om*D[2]
    angle=arb.pi()/2+(-cos/sin).atan()
    CA=(Q(.99)*Q(3.2)).cosh().log()/Q(.99)+Q(.05)*P+Q(.02)*box(P,Pmax)
    y=box(Q(.9973),Q(.9974))
    fy=Q(.004)/(Q(.3)**2)*(Q(.3)*Q(.85)).cosh().log()+Q(.02)*box(qs,qm)+qs*(y-Q(.87))
    by=y*box((1-(qm/lam)**2).sqrt(),Q(1))
    ax=box(hard_x(Q(hi),P,Pmax),hard_x(Q(lo),P,Pmax))
    A=V(ax,Q(0),lam*CA)
    start=add(A,comb(by,ey,m*fy,n0))
    C0=mul(1/om**2,comb(U**2,T,U,J));C1=mul(1/om**2,comb(1,T,-U,J));C2=mul(1/om,D)
    Len=om*angle/rate+extra
    cm=om/rate*angle.sin()+extra*(angle/2).cos()*he.jzero(angle/2)
    sm=om/rate*(1-angle.cos())+extra*(angle/2).sin()*he.jzero(angle/2)
    disp=add(comb(Len,C0,cm,C1),mul(sm,C2))
    first=(H-Len-(start[2]+Q(1.015))-disp[2])/(1+T[2]);last=H-Len-first
    return locals()

def state(d,kind,v,s,parts):
    g=d;U=g['U'];om=g['om'];ang=g['angle'];T=g['T'];D=g['D'];J=g['J'];B=g['B'];X0=g['start']
    A=g['first'];K=g['Len'];E=g['last']
    if kind==0:
        X=add(X0,comb(s,B,v*(A-s*U),T))
        return X,mul(-1,D),v*A
    base=add(X0,mul(A,T));axis=comb(1,B,-U,T)
    if kind==2:
        x=add(add(base,g['disp']),mul(s,axis))
        # Vertical leg keeps B constant and T=-ez, with u increasing to zero.
        x[2]-=v*(E+s*U)
        tt=ang
        n=add(comb(tt.sin()/om,T,-tt.cos(),D),mul(-U*tt.sin()/om,J))
        return x,n,A+K+v*E
    th=ang*(1-(arb.pi()*v).cos())/2
    ci=om/rate*th.sin();sj=om/rate*(1-th.cos())
    for j in range(parts):
        t=v*interval(F(j,parts),F(j+1,parts))
        phase=ang*(1-(arb.pi()*t).cos())/2
        ci+=extra*v/parts*phase.cos();sj+=extra*v/parts*phase.sin()
    length=om*th/rate+extra*v
    X=add(add(base,mul(s,axis)),add(comb(length,g['C0'],ci,g['C1']),mul(sj,g['C2'])))
    n=add(comb(th.sin()/om,T,-th.cos(),D),mul(-U*th.sin()/om,J))
    return X,n,A+length

def dist_to_ring(X,r):
    radius=(sq(X[0])+sq(X[1]-Q(4.4))).sqrt()
    horizontal=abs(radius-r)
    z=X[2]; dz=Q(0)
    if z>Q(-.815):dz=z+Q(.815)
    if z<Q(-1.215):dz=Q(-1.215)-z
    return sq(horizontal)+sq(dz)

def check(d,kind,v,s,parts):
    X,n,l=state(d,kind,v,s,parts)
    # The hard foot y is bounded by l-2.13 unless the material segment is at most pi.
    Y=X[1];ny=abs(n[1])
    local=l<Q(2.13)
    from_soft=Y-ny>2 or Y-ny>1+l-Q(2.13)
    from_hard=Y>Q(2.205) or Y>1+Q(1.205)*(l-Q(2.13))
    cross=local or (from_soft and from_hard)
    linked=all(dist_to_ring(add(X,mul(sign,n)),Q(1.15))>1 for sign in [-1,1]) and all(dist_to_ring(X,r)>1 for r in [Q(.15),Q(2.15)])
    return bool(cross),bool(linked)

def main(cfg,out):
    ctx.prec=128;out.mkdir(exist_ok=True);report=[]
    terminal,_,_=state(data(F(1,50),F(1,50)),2,Q(1),Q(0),8)
    width=2*terminal[1];delta=(width-Q(9.9047031))/2
    assert width>Q(10.8) and delta>Q(.44)
    print('HELICAL_MIRROR_WIDTH',str(width),str(delta),flush=True)
    (out/'new-hard-image-displacement.json').write_text(json.dumps(dict(terminal_width=str(width),hausdorff_lower=str(delta)))+'\n')
    for kind in range(3):
        tasks=[(F(1,50),F(1),F(0),F(1),F(0),F(3,20),0)]
        n=0;passed=[];left=[]
        while tasks and n<cfg['budget']:
            lo,hi,v,w,s,t,dep=tasks.pop();n+=1
            d=data(lo,hi)
            a,b=check(d,kind,interval(v,w),interval(s,t),4 if dep<16 else 12)
            if a and b:
                passed.append([str(j) for j in (lo,hi,v,w,s,t)]);continue
            if dep>=22:
                left.append([[str(j) for j in (lo,hi,v,w,s,t)],a,b]);continue
            # Material and phase variation dominate the narrow straight ruling.
            widths=[float(hi-lo)*3,float(w-v)*2,float(t-s)*.9]
            k=widths.index(max(widths));L=[lo,v,s];R=[hi,w,t];m=(L[k]+R[k])/2
            for side in [0,1]:
                ll=L.copy();rr=R.copy()
                if side:ll[k]=m
                else:rr[k]=m
                tasks.append((ll[0],rr[0],ll[1],rr[1],ll[2],rr[2],dep+1))
        row=dict(piece=kind,calls=n,passed=len(passed),unresolved_leaves=len(left),queued=len(tasks))
        report.append(row)
        (out/f'whole-band-directed-partition-{kind}.json').write_text(json.dumps(dict(passed=passed,leaves=left,queued=[[str(j) for j in a] for a in tasks]))+'\n')
        (out/'summary.json').write_text(json.dumps(report)+'\n');print('ROLLING_PERIODIC_BAND',json.dumps(row),flush=True)
if __name__=='__main__':
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
