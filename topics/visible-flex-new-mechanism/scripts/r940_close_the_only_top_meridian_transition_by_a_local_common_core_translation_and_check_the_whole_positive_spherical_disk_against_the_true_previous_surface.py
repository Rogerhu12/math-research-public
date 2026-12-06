"""Retain all previous positive intervals outside the changed center schedule and check the full positive-K core."""
import json,os,sys
from fractions import Fraction as F
from pathlib import Path
from flint import arb,ctx
import r940_complete_the_remaining_shallow_polar_meridian_duration_cones_by_midpoint_conditioned_exact_endpoint_projections as test
Q=test.Q;band=test.band;r=test.old.r;S=test.old.S;alpha=test.old.alpha
H=Q(1.015);cut=Q(9.9047031)
def runs(d,p,cfg):
    data=d['remaining']+d['queue']
    lo,hi=F(55,100),F(58,100)
    # [(lo,hi)] changes even the former successful intervals within these three phase cells.
    parts={}
    for k in range(98):
        x,y=map(F,[str(cfg['paths'][p][k+1][0]),str(cfg['paths'][p][k][0])])
        if x>=lo and y<=hi:parts[k]=[(x,y)]
    for aa,bb,k,*_ in data:
        x,y=F(aa),F(bb)
        if lo<=x and y<=hi:continue
        assert y<=lo or x>=hi
        parts.setdefault(k,[]).append((x,y))
    result=[]
    for k,values in sorted(parts.items()):
        lst=[]
        for x,y in sorted(values):
            if not lst or lst[-1][1]<x:lst.append([x,y])
            else:lst[-1][1]=max(lst[-1][1],y)
        result.extend((x,y,k,0) for x,y in lst)
    return result
def center(cfg,lo,hi,k):
    a,b=cfg['paths'][0][k:k+2];v=(Q(a[0])-band.interval(lo,hi))/(Q(a[0])-Q(b[0]))
    return test.old.mix(a[1],b[1],v)
def lower_positive(x):return max(Q(0),x.lower())
def round_lower(b):
    n=int(float(b.lower())*1e8)-1;assert b>Q(F(n,10**8));return n
def diam(cfg):
    d=band.data(F(1),F(1));c=Q(cfg['paths'][0][0][1]);Smax=c+S;rr=S*alpha.sin()
    xmax=d['ax']+Q(.03)*d['co'];zz=d['CA']+Q(.03)*d['P']+Q(.004)+H
    out={'native':((Smax+xmax)**2+((1+zz**2).sqrt()+rr)**2).sqrt(),
         'hard_sleeve':(Smax**2+((1+(zz+Q(.15))**2).sqrt()+rr)**2).sqrt(),
         'receiver':((((Smax**2+(Q(4.4)+rr)**2).sqrt()+Q(1.15))**2+(rr+Q(.2))**2)).sqrt(),
         'self':2*rr+S*(1-alpha.cos())}
    initial=[]
    for kind in range(3):
        todo=[(F(0),F(1),F(0),F(3,20),0)];hi=Q(0)
        while todo:
            a,b,u,v,j=todo.pop()
            X,_,_=band.state(d,kind,band.interval(a,b),band.interval(u,v),8)
            dist=(band.sq(band.box(c+S*alpha.cos(),Smax)-X[0])+((band.sq(X[1])+band.sq(X[2]+H)).sqrt()+rr)**2).sqrt()
            if dist<cut:hi=max(hi,dist.upper());initial.append([kind,str(a),str(b),str(u),str(v)]);continue
            if j>=18:return {k:str(q) for k,q in out.items()},initial,False
            if b-a>v-u:
                m=(a+b)/2;todo.extend([(a,m,u,v,j+1),(m,b,u,v,j+1)])
            else:
                m=(u+v)/2;todo.extend([(a,b,u,m,j+1),(a,b,m,v,j+1)])
        out[str(kind)]=hi
    return {k:str(q) for k,q in out.items()},initial,all(v<cut for v in out.values())
def separate(cfg,out):
    # A convex superset of the entire oblique spherical disk has this two-coordinate projection.
    rr=S*alpha.sin();dx=S*alpha.cos();data=[]
    for kind in range(3):
        q=[(F(str(v[0])),F(str(u[0])),k,F(0),F(1),F(0),F(3,20),0) for k,(u,v) in enumerate(zip(cfg['paths'][0],cfg['paths'][0][1:]))];passed=[];left=[];n=0
        while q and n<20000:
            a,b,k,u,v,s,t,j=q.pop();n+=1;d=band.data(a,b);c=center(cfg,a,b,k)
            X,_,_=band.state(d,kind,band.interval(u,v),band.interval(s,t),8)
            radial=(band.sq(X[1])+band.sq(X[2]+H)).sqrt();margin=lower_positive(c+dx-X[0])**2+lower_positive(radial-rr)**2-(2*r)**2
            if margin>0:passed.append([*[str(z) for z in (a,b,u,v,s,t)],round_lower(margin)]);continue
            if j>=23:left.append([str(z) for z in (a,b,u,v,s,t)]);continue
            spans=[3*float(b-a),float(v-u),float(t-s)];i=spans.index(max(spans));ls=[a,u,s];rs=[b,v,t];m=(ls[i]+rs[i])/2
            for side in (0,1):
                l=ls.copy();z=rs.copy()
                if side:l[i]=m
                else:z[i]=m
                q.append((l[0],z[0],k,l[1],z[1],l[2],z[2],j+1))
        row=dict(kind=kind,converted=len(passed),remaining=len(left),queue=len(q),margin_1e8=min((v[-1] for v in passed),default=None));data.append(row);print('TRUE_SPHERICAL_SECTOR_SEPARATION',row,flush=True)
        (out/f'full-sector-{kind}.json').write_text(json.dumps(dict(passed=passed,remaining=left,queue=[[str(z) for z in item] for item in q]))+'\n')
    # For the full native disk |x|<=3.3 in the axial primitive, plus any q-height is ≤.004/.02 by the slope estimate on |y|<=1; the hard sleeve adds at most .15. The receiver has x<=1.15.
    axial=min(Q(z[1]).lower() for z in cfg['paths'][0])+dx-Q(3.65)-2*r
    assert axial>0
    return data,round_lower(axial)
def main(cfg,out):
    ctx.prec=128;out.mkdir(exist_ok=True);rows=[]
    for p in range(2):
        f=Path(os.environ['RUNNER_TEMP'])/'registered'/f'conditioned-side-{p}.json';d=json.loads(f.read_text())
        q=runs(d,p,cfg);region=sum((b-a for a,b,_,_ in q),F(0));counts=0;yes=[];bad=[]
        while q and counts<cfg['budget']:
            a,b,k,j=q.pop();counts+=1
            try:z,why=test.box(a,b,k,p,cfg)
            except (ArithmeticError,ValueError,ZeroDivisionError):z,why=None,'interval'
            if z:yes.append(z);continue
            if j>=cfg['depth']:
                bad.append([str(a),str(b),k,why]);continue
            m=(a+b)/2;q.extend(((a,m,k,j+1),(m,b,k,j+1)))
        missing=sum((F(b)-F(a) for a,b,*_ in bad),F(0))+sum((b-a for a,b,_,_ in q),F(0))
        assert sum((F(b)-F(a) for a,b,*_ in yes),F(0))+missing==region
        rows.append(dict(plane=p,tests=counts,covered=len(yes),remaining=len(bad),queue=len(q),changed_or_uncovered=str(region),unresolved=str(missing),minima=[min((z[i] for z in yes),default=None) for i in (-2,-1)]))
        print('CORRECTED_FULL_MERIDIAN',rows[-1],flush=True)
        (out/f'final-directed-meridian-{p}.json').write_text(json.dumps(dict(passed=yes,remaining=bad,queue=[[str(a),str(b),k,j] for a,b,k,j in q]))+'\n')
    dia,reg,fit=diam(cfg);print('NEW_SECTOR_INITIAL_DIAMETER',dia,fit,flush=True);(out/'sector-diameter.json').write_text(json.dumps([dia,reg,fit])+'\n')
    balls,ax=separate(cfg,out);(out/'summary.json').write_text(json.dumps(dict(meridians=rows,diameter=dia,diameter_pass=fit,balls=balls,axial_margin_1e8=ax))+'\n')
if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
