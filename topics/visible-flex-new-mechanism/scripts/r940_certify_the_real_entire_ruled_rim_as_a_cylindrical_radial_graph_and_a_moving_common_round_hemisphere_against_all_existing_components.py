"""Enclose the genuine x/bearing chart and both signed-ball orders of a whole positive hemisphere with the already assembled pieces."""
import json
import sys
from fractions import Fraction as F
from pathlib import Path
from flint import arb,ctx
import r940_enclose_the_periodic_rectifying_strip_against_its_other_half_rims_both_mirrors_and_both_ordered_receiver_balls_throughout_the_motion as band
Q=band.Q
R=Q(1.05);H=Q(1.015)
def center(lam):
    return Q(6.25)+Q(1.75)*(1-lam)/Q(.98)
def accept(d,kind,v,s):
    X,N,_=band.state(d,kind,v,s,8);T=d['T']
    if kind==2:T=[Q(0),Q(0),Q(-1)]
    if kind==1:
        th=d['angle']*(1-(arb.pi()*v).cos())/2
        T=band.add(band.add(d['C0'],band.mul(th.cos(),d['C1'])),band.mul(th.sin(),d['C2']))
    Z=X[2]+H;Y=X[1]
    nr=Y*N[1]+Z*N[2];velocity=Z*T[1]-Y*T[2]
    clearance=center(d['lam'])-X[0]-2
    # At all phases the hemisphere lies on the x>=center side.
    return bool(nr>0 and velocity>0 and clearance>0),[nr,velocity,clearance]
def diameter():
    d=band.data(F(1),F(1));c=center(Q(1))
    xmax=d['ax']+Q(.03)*d['co']
    zmax=d['CA']+Q(.03)*d['P']+Q(.004)
    vals={'native':((c+xmax)**2+1+(zmax+H)**2).sqrt()+R,
          'receiver':(((c**2+Q(4.4)**2).sqrt()+Q(1.15))**2+Q(.2)**2).sqrt()+R,
          'hemisphere':2*R}
    for kind in range(3):
        todo=[(F(0),F(1),F(0),F(3,20),0)];largest=Q(0)
        while todo:
            a,b,s,t,dpt=todo.pop()
            X,N,_=band.state(d,kind,band.interval(a,b),band.interval(s,t),8)
            dist=(band.sq(X[0]-c)+band.sq(X[1])+band.sq(X[2]+H)).sqrt()+R
            if dist<Q(9.9047031):
                largest=max(largest,dist.upper());continue
            assert dpt<20
            if b-a>t-s:
                m=(a+b)/2;todo.extend([(a,m,s,t,dpt+1),(m,b,s,t,dpt+1)])
            else:
                m=(s+t)/2;todo.extend([(a,b,s,m,dpt+1),(a,b,m,t,dpt+1)])
        vals[str(kind)]=largest
    # Cylindrical hard sleeve x>=0,y<=1, and its z exceeds the native max by at most .15.
    vals['hard_sleeve']=(c**2+1+(zmax+H+Q(.15))**2).sqrt()+R
    assert all(v<Q(9.9047031) for v in vals.values())
    return {k:str(v) for k,v in vals.items()}

def main(cfg,out):
    ctx.prec=112;out.mkdir(exist_ok=True);outcome=[];diam=diameter()
    print('SEPARATE_POSITIVE_HEMISPHERE_INITIAL_DIAMETER',json.dumps(diam),flush=True)
    for kind in range(3):
        queue=[(F(1,50),F(1),F(0),F(1),F(0),F(3,20),0)];left=[];passes=[];calls=0
        while queue and calls<cfg['budget']:
            lo,hi,v,w,s,t,depth=queue.pop();calls+=1
            ok,vals=accept(band.data(lo,hi),kind,band.interval(v,w),band.interval(s,t))
            if ok:
                lowers=[]
                for p in vals:
                    # A decimal lower endpoint is written only after a comparison against the enclosed true value.
                    k=int(float(p.lower())*1e7)-1
                    assert p>Q(F(k,10**7));lowers.append(k)
                passes.append([lo,hi,v,w,s,t,*lowers]);continue
            if depth>=29:left.append([lo,hi,v,w,s,t,depth]);continue
            spans=[float(hi-lo)*3,float(w-v)*2,float(t-s)*.7];j=spans.index(max(spans));L=[lo,v,s];U=[hi,w,t];m=(L[j]+U[j])/2
            for side in (0,1):
                l=L.copy();u=U.copy()
                if side:l[j]=m
                else:u[j]=m
                queue.append((l[0],u[0],l[1],u[1],l[2],u[2],depth+1))
        row=dict(kind=kind,calls=calls,passed=len(passes),left=len(left),queued=len(queue),directed_1e7_lower=[min(j[k] for j in passes) for k in (-3,-2,-1)])
        (out/f'whole-radial-chart-piece-{kind}.json').write_text(json.dumps(dict(passed=[[str(i) for i in j] for j in passes],remaining=[[str(i) for i in j] for j in left+queue]))+'\n')
        print('FULL_MOVING_RADIAL_CHART',json.dumps(row),flush=True);outcome.append(row)
    (out/'summary.json').write_text(json.dumps(dict(diameter=diam,chart=outcome,core_radius='21/20',core_gauss_integral='2*pi',core_area='2*pi*(21/20)^2'))+'\n')
if __name__=='__main__':
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
