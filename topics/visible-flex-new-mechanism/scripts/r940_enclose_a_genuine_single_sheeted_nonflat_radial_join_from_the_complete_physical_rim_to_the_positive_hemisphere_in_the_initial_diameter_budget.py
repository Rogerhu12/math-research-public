"""Directed geometric margins for a single physical radial annulus sewn through both jets to the helix and a positive hemisphere.

Use the original accepted chart leaves as source cells. Test only additional inequalities and the released hemisphere pose.
"""
import json
import os
import sys
from fractions import Fraction as F
from pathlib import Path
from flint import arb,ctx
import r940_enclose_the_periodic_rectifying_strip_against_its_other_half_rims_both_mirrors_and_both_ordered_receiver_balls_throughout_the_motion as band
Q=band.Q
anchor=list(map(F,['.02','.2','.5','.75','1']))
W=Q(.15);H=Q(1.015)
def center(L,k,c):
    return c[k]+(L-Q(anchor[k]))*(c[k+1]-c[k])/Q(anchor[k+1]-anchor[k])
def vals(lo,hi,v,w,s,t,kind,k,cs):
    d=band.data(lo,hi).copy();d['start']=d['start'].copy();d['start'][0]=-d['si']*d['m']*d['fy']
    S=band.interval(s,t);V=band.interval(v,w)
    X,N,_=band.state(d,kind,V,S,6)
    B,_,_=band.state(d,kind,V,W,6)
    T=d['T']
    if kind==2:T=[Q(0),Q(0),Q(-1)]
    if kind==1:
        th=d['angle']*(1-(arb.pi()*V).cos())/2;T=band.add(band.add(d['C0'],band.mul(th.cos(),d['C1'])),band.mul(th.sin(),d['C2']))
    Y=X[1];Z=X[2]+H;radius=(band.sq(Y)+band.sq(Z)).sqrt()
    nr=Y*N[1]+Z*N[2];vbeta=Z*T[1]-Y*T[2]
    return [B[0]-Q(.03)*d['co'],nr-Q(.02)*vbeta,64*nr-abs(N[0])*radius,radius-Q(.5),Q(16)-radius,center(d['lam'],k,cs)-X[0]-d['ax']-2]
def main(cfg,out):
    out.mkdir(exist_ok=True);ctx.prec=112;root=Path(os.environ['RUNNER_TEMP'])/'registered'
    source=json.loads((root/'five-anchor-turns-and-dwells.json').read_text());cs=[Q(c) for c in source['centers'][::-1]]
    assert all(c>Q(6.2) for c in cs) and cs[-1]<Q(6.25)
    report=[]
    for kind in range(3):
        raw=json.loads((root/f'whole-radial-chart-piece-{kind}.json').read_text())
        assert not raw['remaining'];stack=[]
        for row in raw['passed']:
            lo,hi,v,w,s,t=map(F,row[:6])
            for k in range(4):
                a=max(lo,anchor[k]);b=min(hi,anchor[k+1])
                if a<b:stack.append((a,b,v,w,s,t,k,0))
        start=len(stack);passed=[];remaining=[];calls=0
        while stack and calls<cfg['budget']:
            a,b,v,w,s,t,k,depth=stack.pop();calls+=1
            m=vals(a,b,v,w,s,t,kind,k,cs)
            if all(x>0 for x in m):
                nn=[int(float(x.lower())*10**8)-1 for x in m]
                assert all(x>Q(F(j,10**8)) for x,j in zip(m,nn))
                passed.append([*[str(j) for j in (a,b,v,w,s,t)],k,*nn]);continue
            if depth>=26:
                remaining.append([*[str(j) for j in (a,b,v,w,s,t)],k,depth,*map(str,m)]);continue
            score=[4*float(b-a),2*float(w-v),.15*float(t-s)];i=score.index(max(score));L=[a,v,s];U=[b,w,t];c=(L[i]+U[i])/2
            for high in (0,1):
                ll=L.copy();uu=U.copy()
                if high:ll[i]=c
                else:uu[i]=c
                stack.append((ll[0],uu[0],ll[1],uu[1],ll[2],uu[2],k,depth+1))
        oo=dict(kind=kind,source_time_cells=start,calls=calls,passed=len(passed),left=len(remaining),queue=len(stack),lower_1e8=[min((q[7+j] for q in passed),default=None) for j in range(6)])
        (out/f'actual-radial-join-{kind}.json').write_text(json.dumps(dict(passed=passed,remaining=remaining,queue=[[str(c) for c in r] for r in stack]))+'\n')
        print('ACTUAL_RADIAL_JOIN_PROOF',json.dumps(oo),flush=True);report.append(oo)
    (out/'summary.json').write_text(json.dumps(dict(rows=report,centers=[str(c) for c in cs],slope_bound=64,inward_x_width='.003',old_radii=['.5','16'],sewing_width='1e-7'))+'\n')
if __name__=='__main__':
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
