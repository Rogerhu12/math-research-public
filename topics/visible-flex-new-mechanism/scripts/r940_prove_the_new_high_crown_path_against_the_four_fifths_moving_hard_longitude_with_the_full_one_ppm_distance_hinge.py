"""Verify retained high-station routes and reprice the finite radial cone, without rebuilding the graph."""
import json,math
from pathlib import Path
from fractions import Fraction as F
import numpy as np
from flint import arb
import directed as d
import rangegate as rg
q0=d.q
def q(v):return v if isinstance(v,arb) else q0(v)
d.q=q
def position_at(obj,l):
    j,u=obj.nearest_label(d.nominal(l))
    true=sum(obj.lengths[:j],q(0))+q(u)*obj.lengths[j]
    c,t=obj.loc(j,u);rad=abs(true-l)
    return c,rad
def decode(obj,sections,p1,p2):
    raw=[];lmap=[];jsonlabels=[];roofxy=[]
    for i,(sec,l,v) in enumerate(zip(sections,p1,p2)):
        if sec=='roof':
            z=[F(float(l)),F(float(v))];roofxy.append(z)
            Y,n=d.roof([q(t) for t in z]);X=d.add(Y,d.scale(d.R,n));mat=None
            stamp=[sec,*map(str,z)]
        elif sec in ('wall','fan','mark'):
            j,u=obj.nearest_label(float(l));c,t=obj.loc(j,u);mat=sum(obj.lengths[:j],q(0))+q(u)*obj.lengths[j]
            if sec=='mark':sec='wall';v=0.
            y=q(F(float(v)));Q=d.inner(c,t);Y,n=d.roof(Q)
            if sec=='wall':
                if not (y>=0 and y<Y[1]):raise ArithmeticError(('material wall condition',i))
                X=[c[0],y,c[1]];stamp=[sec,j,str(u),str(F(float(v)))]
            else:
                n0=[t[1],q(0),-t[0]];dot=sum(x*y for x,y in zip(n0,n));ph=dot.acos()
                w=F(round(np.clip(float(v)/d.nominal(ph),0,1)*10**8),10**8);a=q(w)*ph
                U=d.scale(1/ph.sin(),d.diff(n,d.scale(dot,n0)))
                X=d.add(Y,d.scale(d.R,d.add(d.scale(a.cos(),n0),d.scale(a.sin(),U))))
                stamp=[sec,j,str(u),str(w)]
        else:raise ValueError(sec)
        if not all(x.is_finite() for x in X):raise ArithmeticError(('nonfinite true point',i))
        raw.append(X);lmap.append(mat);jsonlabels.append(stamp)
    if roofxy:count,clear,wind=d.boundary_cert(obj,roofxy)
    else:count,clear,wind=0,'unused',0
    spans=[d.nonnegative_root(d.length2(d.diff(x,y))) for x,y in zip(raw,raw[1:])]
    # At high endpoints pick the actual outer-cylinder material point at the
    # designated height, within 2*eps horizontally; other feet within eps.
    lengths=[]
    for i,a in enumerate(spans):
        b=a+(3 if i in (0,len(spans)-1) else 2)*d.eps
        if not b<2*d.rr:raise ArithmeticError('outside directed BLW radius')
        lengths.append(2*d.rr*(b/(2*d.rr)).asin())
    return lmap[0],lmap[-1],sum(lengths),dict(labels=jsonlabels,xyz=[[str(x) for x in v] for v in raw],
        lengths=[str(x) for x in lengths],roof_count=len(roofxy),winding=wind,roof_clearance=clear,boundary_vertices=count)
def budgets():
    xi=d.nonnegative_root(q(F(999999,1000001)));r=(2*(d.S+d.R)-2*d.eps)/10
    h=q(F(181,200));h1=q(F(4201,10000));mix=2*d.rr*((h1-q(F(38,100))+2*d.eps)/(2*d.rr)).asin()
    al=(1/d.rr+1/r)*mix;base=(1/d.rr+1/r)*mix**2/2+2*d.eps
    exact=base+(h-h1)*al.sin()
    a=q(F(1,4));l=h-q(F(3,10))
    low=xi*(l-2*d.eps);hi=(l+mix-(h1-q(F(38,100))))/xi
    c=xi*(a+l-2*d.eps);half=d.nonnegative_root((((a+hi)/r).cosh()-(c/r).cosh())/(2*(a/r).sinh()*(low/r).sinh()))
    turn=2*half.asin()
    if not turn+hi/r<arb.pi()/2:raise ArithmeticError('horizontal sine not monotone')
    horiz=r*(turn.cos()-(turn+hi/r).cos())
    return xi,exact,horiz
def position_price(obj,A,B):
    x,e=position_at(obj,A);y,f=position_at(obj,B)
    return d.nonnegative_root(d.length2(d.diff(x,y)))-e-f
def main():
    out=Path('out');out.mkdir(exist_ok=True);obj=d.Longitude(F(261125,262144));z=np.load('high.npz')
    xi,exact,finite=budgets();paths={};details={};report={}
    for stem in ('0.7700','0.8000','0.8150'):
        material=z[stem+'_height_angle_or_roof_z']
        if not max(abs(material[[0,-1]]-.905))<1e-14:raise ArithmeticError('expected two high stations')
        A,B,P,detail=decode(obj,z[stem+'_labels'],z[stem+'_meridian_or_roof_x'],material)
        paths[stem]=(A,B,P);details[stem]=detail
    (out/'three-verified-initial-polylines.json').write_text(json.dumps(details))
    for l in (F(19,25),F(77,100),F(39,50),F(79,100),F(4,5),F(81,100),F(13,16),F(163,200),F(817,1000),F(41,50)):
        term=d.Longitude(l);rows={}
        for stem,(A,B,P) in paths.items():
            chord=position_price(term,A,B);rows[stem]=dict(chordlo=rg.lo(chord),pathhi=rg.hi(P),
                exact_gap=rg.lo(chord-2*exact-P),finite_ppm_gap=rg.lo(chord-2*finite-P/xi))
        row=dict(lam=str(l),paths=rows);report[str(l)]=row
        print('CERTIFIED_HIGH_CROWN_POINTWISE_PHASE',json.dumps(row),flush=True)
    (out/'pointwise-certified-shoulder-phases.json').write_text(json.dumps(dict(finite_horizontal=str(finite.upper()),exact_horizontal=str(exact.upper()),report=report),indent=2))
    selected=paths['0.8000'];selected2=paths['0.8150']
    leaves=[]
    def cover(a,b):
        for aa,bb in [(a,b)]:
            best=-10**20;which=None
            try:
                term=d.Longitude(d.bnd(q(aa),q(bb)))
                for st,(A,B,P) in [('0.8000',selected),('0.8150',selected2)]:
                    v=position_price(term,A,B)-2*finite-P/xi
                    if not v.is_finite():continue
                    gap=rg.lo(v)
                    if gap>best:best=gap;which=st
            except (ValueError,OverflowError,ZeroDivisionError):pass
            if best>0:leaves.append([str(aa),str(bb),which,int(best)]);continue
            if bb-aa<=F(1,100000):return False
            mid=(aa+bb)/2
            if not cover(aa,mid) or not cover(mid,bb):return False
        return True
    # The two original intervals share their exact boundary. Preserve a valid
    # partial row where the directed phase pricing cannot decide the last tip.
    spans=[]
    for a,b in [(F(19,25),F(4,5)),(F(4,5),F(13,16)),(F(13,16),F(163,200))]:
        ok=cover(a,b);spans.append([str(a),str(b),ok])
    (out/'continuous-one-ppm-upper-shoulder-exclusion.json').write_text(json.dumps(dict(spans=spans,leaves=leaves),indent=2))
    print('CERTIFIED_HIGH_CROWN_CONTINUOUS_PHASE',json.dumps(dict(spans=spans,leaves=len(leaves),minimum=min((v[3] for v in leaves),default=None))),flush=True)
if __name__=='__main__':main()
