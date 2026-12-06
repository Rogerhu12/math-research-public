"""Certify only the leftover phase boxes, using a strict feasible midpoint with a verified endpoint correction."""
import json,os,sys
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from flint import arb,ctx,arb_mat
import r940_enclose_the_two_exact_common_length_mirror_geodesics_at_every_phase_of_the_smaller_oblique_round_cap_with_positive_turn_durations_and_two_sided_planar_reach as old
Q=old.Q;band=old.band
def value(a):return float(a.mid())
def heading_frame(lo,hi,p):
    if p==0:return old.frame(lo,hi,0)
    x,y,_=old.frame(lo,hi,1);d=band.data(lo,hi);U=d['U']
    return x,y,(-U*d['c']/(d['co']+U*d['a']*d['si'])).atan()
def positive_turn(a,b):
    delta=b-a;k=old.clipped(delta/old.bw,-old.K,old.K);mid=old.pos(abs(delta)/old.K-old.bw)
    l=a+k*old.bw/2;h=b-k*old.bw/2
    def integ(f):
        xy=[Q(0),Q(0)];n=6
        for j in range(n):
            g=f(Q(F(2*j+1,2*n)));xy[0]+=g.cos();xy[1]+=g.sin()
        e=((old.bw*old.K)**2+Q(F(15,8))*old.bw*old.K)/(24*n**2)
        return [(z/n+band.box(-e,e))*old.bw for z in xy]
    first=integ(lambda t:a+k*old.bw*old.quart(t));last=integ(lambda t:h+k*old.bw*(t-old.quart(t)))
    if mid==0:core=[Q(0),Q(0)]
    elif k>0 or k<0:
        end=l+k*mid;core=[(end.sin()-l.sin())/k,(l.cos()-end.cos())/k]
    else:core=old.vint(lambda t:l+k*mid*t,mid)
    x,y=[sum(v[j] for v in (first,core,last)) for j in (0,1)]
    options=[-old.r*a.cos(),y-old.r*b.cos()]
    if not(a>0 or b<0):
        if not l<0:options.append(old.bw*min(0,a.sin().lower())-old.r)
        if not h>0:options.append(first[1]+core[1]+old.bw*min(0,h.sin().lower())-old.r)
        if not (l>0 or h<0 or mid==0):
            options.append(first[1]+((l.cos()-1)/k if k>0 else -mid)-old.r)
    return 2*old.bw+mid,x,y,min(z.lower() for z in options)
def constants(lo,hi,k,p,cfg):
    seq=cfg['paths'][p];t0,c0,a0,b0,_=seq[k];t1,c1,a1,b1,_=seq[k+1];u=(Q(t0)-band.interval(lo,hi))/(Q(t0)-Q(t1))
    x,y,g=heading_frame(lo,hi,p)
    c=old.mix(c0,c1,u);a=old.mix(a0,a1,u);b=old.mix(b0,b1,u)
    heads=[g,a,(a+b)/2,b,old.gEnd+old.bw/(2*old.S)]
    if not all(abs(z)<arb.pi()/2 for z in heads):raise ArithmeticError('angle')
    turns=[positive_turn(x,z) for x,z in zip(heads,heads[1:])]
    tx,ty=old.vint(lambda t:heads[-1]-old.bw/old.S*old.quart(t),old.bw,12)
    turns.append((old.bw,tx,ty,ty-old.r*old.gEnd.cos()))
    B=[Q(cfg['lengths'][p])-sum(q[0] for q in turns),c+old.dx-x-sum(q[1] for q in turns),old.R-y-sum(q[2] for q in turns)]
    V=[[Q(1) for _ in heads],[q.cos() for q in heads],[q.sin() for q in heads]]
    Y=[];terms=[];ht=y
    if not y-old.r*g.cos()>0:raise ArithmeticError("entry normal reaches the symmetry axis")
    for j,z in enumerate(heads):
        Y.append([V[2][i] if i<=j else Q(0) for i in range(5)])
        terms.append(ht+turns[j][3]);ht+=turns[j][2]
    return V,B,Y,terms
def box(lo,hi,k,p,cfg):
    V,B,Y,C=constants(lo,hi,k,p,cfg)
    v=np.array([[value(z) for z in row] for row in V])
    h=np.array([[value(z) for z in row] for row in Y])
    d=np.r_[np.zeros(5),[value(z) for z in C]]
    opt=linprog([0,0,0,0,0,-1],A_eq=np.column_stack((v,np.zeros(3))),b_eq=[value(z) for z in B],A_ub=np.column_stack((-np.row_stack((np.eye(5),h)),np.ones(10))),b_ub=d,bounds=[(None,None)]*6,method='highs')
    if not opt.success or opt.x[-1]<=0:return None, 'no-midpoint'
    z0=[Q(float(k)) for k in opt.x[:5]]
    # Choose a dyadic numerical right inverse as a parameter-independent direction;
    # no floating equation or optimizer bound is trusted.
    L=arb_mat([[Q(float(z)) for z in row] for row in np.linalg.pinv(v)])
    A=arb_mat(V);b=arb_mat([[z] for z in B]);q=arb_mat([[z] for z in z0]);M=A*L
    d=b-A*q
    try:z=q+L*M.solve(d)
    except (ZeroDivisionError,ValueError):return None,'correction'
    time=min(z[i,0].lower() for i in range(5))
    height=min((C[j]+sum((Y[j][i]*z[i,0] for i in range(5)),Q(0))).lower() for j in range(5))
    if not time>0 or not height>0:return None,'duration' if not time>0 else 'clearance'
    vals=[int(float(a)*1e8)-1 for a in (time,height)]
    assert all(a>=Q(F(b,10**8)) for a,b in zip((time,height),vals))
    return [str(lo),str(hi),*vals],None
def main(cfg,out):
    ctx.prec=128;out.mkdir(exist_ok=True);rows=[]
    for p in range(2):
        f=Path(os.environ['RUNNER_TEMP'])/'registered'/f'every-phase-side-{p}.json';d=json.loads(f.read_text())
        todo=[(F(a),F(b),k,0) for a,b,k,*_ in d['remaining']+d['queue']];origin=sum((b-a for a,b,_,_ in todo),F(0));good=[];bad=[];n=0;reasons={}
        while todo and n<cfg['budget']:
            a,b,k,j=todo.pop();n+=1
            try:yes,why=box(a,b,k,p,cfg)
            except (ArithmeticError,ValueError,ZeroDivisionError):yes,why=None,'interval'
            if yes:good.append(yes);continue
            if j>=cfg['depth']:
                bad.append([str(a),str(b),k,j,why]);reasons[why]=reasons.get(why,0)+1;continue
            m=(a+b)/2;todo.extend(((a,m,k,j+1),(m,b,k,j+1)))
        residual=sum((F(y)-F(x) for x,y,*_ in bad),F(0))+sum((b-a for a,b,_,_ in todo),F(0));assert sum((F(y)-F(x) for x,y,*_ in good),F(0))+residual==origin
        row=dict(plane=p,tests=n,certified=len(good),remaining=len(bad),queue=len(todo),reason=reasons,original_length=str(origin),unresolved_length=str(residual),minima=[min((v[i] for v in good),default=None) for i in (-2,-1)])
        print('ACTUAL_CONDITIONED_RAILS',json.dumps(row),flush=True);rows.append(row)
        (out/f'conditioned-side-{p}.json').write_text(json.dumps(dict(accepted=good,remaining=bad,queue=[[str(a),str(b),k,j] for a,b,k,j in todo]))+'\n')
    (out/'summary.json').write_text(json.dumps(rows)+'\n')
if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
