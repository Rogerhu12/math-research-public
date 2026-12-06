"""Directed initial diameter with the independent short receiver removed, plus the full terminal hard width."""
import json,math,sys
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
from flint import arb,arb_mat,ctx
import r940_enclose_the_two_exact_common_length_mirror_geodesics_at_every_phase_of_the_smaller_oblique_round_cap_with_positive_turn_durations_and_two_sided_planar_reach as arc
import r940_complete_the_remaining_shallow_polar_meridian_duration_cones_by_midpoint_conditioned_exact_endpoint_projections as probe
Q=arc.Q;band=arc.band;S=arc.S;r=arc.r;w=arc.bw;K=arc.K
def coord(t,coeff,z,n=16):
    x=Q(0);y=Q(0)
    for j in range(n):
        g=coeff(z*band.interval(F(j,n),F(j+1,n)));x+=g.cos();y+=g.sin()
    return x*z*t/n,y*z*t/n
def stages(a,b):
    kn=arc.clipped((b-a)/w,-K,K);mid=arc.pos(abs(a-b)/K-w)
    P=[(w,lambda t:a+kn*w*arc.quart(t)),(mid,lambda t:a+kn*w/2+mid*kn*t),(w,lambda t:b-kn*w/2+kn*w*(t-arc.quart(t)))]
    return [((du,func),(
        (lambda z,L=du,h=func:coord(L,h,z)) if k!=1 else
        (lambda z,L=du,h=func:((h(z).sin()-h(Q(0)).sin())/kn,(h(Q(0)).cos()-h(z).cos())/kn))))
        for k,(du,func) in enumerate(P) if du>0]
def sqr(v):
    lower=max(Q(0),v.lower(),-v.upper());upper=max(v.upper(),-v.lower())
    return band.box(lower*lower,upper*upper)
def exact_rail(cfg,p):
    x,y,g=probe.heading_frame(F(1),F(1),p)
    row=cfg['paths'][p][0];c,a,b=map(Q,row[1:4]);heads=[g,a,(a+b)/2,b,arc.gEnd+w/(2*S)]
    T=[stages(a,b) for a,b in zip(heads,heads[1:])];ph=lambda u:heads[-1]-w/S*arc.quart(u)
    T.append([((w,ph),lambda z:coord(w,ph,z))]);B=[Q(cfg['lengths'][p]),c+arc.dx-x,arc.R-y]
    for turn in T:
        for (dt,_),P in turn:
            X,Y=P(Q(1));B[0]-=dt;B[1]-=X;B[2]-=Y
    V=[[Q(1)]*5,[a.cos() for a in heads],[a.sin() for a in heads]]
    piv=cfg['initial_pivots'][p];spare=[i for i in range(5) if i not in piv];du=[Q(t) for t in cfg['initial_durations'][p]]
    du=[arb(v) for v in cfg['original_Arb_duration_enclosures'][p]]
    assert all(v>0 for v in du)
    boxes=[];enddata=[];gap=Q(100);recovered=[x,y];lower=Q(0)
    for j,turn in enumerate(T):
        h0=heads[j];left=((du[j],lambda t,h=h0:h),lambda t,L=du[j],h=h0:(t*L*h.cos(),t*L*h.sin()))
        for (dt,theta),P in [left,*turn]:
            n=max(1,math.ceil(float(dt.upper())/.028))
            for k in range(n):
                tm=Q(F(2*k+1,2*n));xx,yy=P(tm);xx+=x;yy+=y
                # Unit speed encloses the entire marked physical subarc around the true midpoint.
                pad=dt.upper()/(2*n);X=xx+band.box(-pad,pad);Y=yy+band.box(-pad,pad)
                G=theta(band.interval(F(k,n),F(k+1,n)));gap=min(gap,(Y-r*G.cos()).lower())
                boxes.append([X,Y]);lower=max(lower,(2*yy).lower())
            xx,yy=P(Q(1));x+=xx;y+=yy
            enddata.append([str(x),str(y),str(theta(Q(1)))])
    assert gap>0 and x.overlaps(c+arc.dx) and y.overlaps(arc.R)
    return boxes,dict(durations=list(map(str,du)),pivots=piv,original_clearance=str(gap),two_point_diameter_lower=str(lower),ends=enddata),lower
def take(out,k,d):
    if not d.is_finite():raise ArithmeticError(('nonfinite',k,str(d)))
    if k not in out or d.upper()>out[k]:out[k]=d.upper()
def main(cfg,out):
    ctx.prec=144;out.mkdir(exist_ok=True)
    R=[];details=[];Dlow=Q(0)
    for p in range(2):
        boxes,row,lo=exact_rail(cfg,p);R.append(boxes);details.append(row);Dlow=max(Dlow,lo)
        print('NO_RECEIVER_TRUE_MIRROR_CURVE',p,len(boxes),row['durations'],row['original_clearance'],str(lo),flush=True)
    d=band.data(F(1),F(1));c=Q(cfg['paths'][0][0][1]);xmax=d['ax']+Q(.03)*d['co']
    zmax=d['CA']+Q(.03)*d['P']+Q(.004)+Q(1.015);Xc=band.box(c+arc.dx,c+S);peak={}
    for p,parts in enumerate(R):
        for x,y in parts:
            if p==0:
                take(peak,'native-to-top',(x+xmax)**2+1+(y+zmax)**2)
                take(peak,'hard-sleeve-to-top',sqr(x-band.box(Q(0),xmax+Q(.15)))+1+(y+zmax+Q(.15))**2)
            else:
                take(peak,'native-to-side',(x+xmax)**2+(1+y)**2+zmax**2)
                take(peak,'hard-sleeve-to-side',sqr(x-band.box(Q(0),xmax+Q(.15)))+(y+1)**2+(zmax+Q(.15))**2)
            take(peak,'whole-sector-to-rail',sqr(x-Xc)+(y+arc.R)**2)
        for q,Qset in enumerate(R[:p+1]):
            for x,y in parts:
                for X,Y in Qset:
                    cross=(y+Y)**2 if p==q else y*y+Y*Y
                    take(peak,'rail-pair-'+str(p)+str(q),sqr(x-X)+cross)
    for kind in range(3):
        for k in range(56):
            for i in range(4):
                X,_,_=band.state(d,kind,band.interval(F(k,56),F(k+1,56)),band.interval(F(3*i,80),F(3*(i+1),80)),12)
                yy=abs(X[1]);zz=abs(X[2]+Q(1.015))
                for p,parts in enumerate(R):
                    for x,y in parts:
                        side=sqr(yy)+(zz+y)**2 if p==0 else (yy+y)**2+sqr(zz)
                        take(peak,'whole-return-'+str(kind)+'-rail-'+str(p),sqr(x-X[0])+side)
    (out/'saved-squared-suprema.json').write_text(json.dumps({k:str(v) for k,v in peak.items()})+'\n')
    high={k:q.sqrt() for k,q in peak.items()};ok=all(j<Q(cfg['diameter_budget']) for j in high.values())
    # The old data bound the old assembly; the previous sector certificate covered every old-to-sector pair.
    prev=Q(9.9047031);whole=max(prev,max(q.upper() for q in high.values()));q=probe.heading_frame(F(1,50),F(1,50),1)
    final=(2*q[1]).lower();visible=(final-whole)/2;marks=Q(2.982138)-Q(.3)*whole
    # A real interior old receiver witness for the discarded placement.
    witness=Q(0)
    for X,Y in R[1]:
        val=(((sqr(X)+sqr(Y+Q(4.4))).sqrt()+Q(1.15))**2+Q(.2)**2).sqrt()
        witness=max(witness,val.lower())
    row=dict(diameter_upper=str(whole),diameter_lower=str(Dlow),initial_pairwise_upper={k:str(q) for k,q in high.items()},budget_pass=ok,terminal_diameter_lower=str(final),unmarked_lower=str(visible),marked_margin=str(marks),removed_receiver_diameter_lower=str(witness),number_of_initial_subarcs=[len(t) for t in R])
    print('ACTUAL_NO_RECEIVER_WIRES_AND_SECTOR',json.dumps(row),flush=True)
    (out/'summary.json').write_text(json.dumps(row)+'\n')
    (out/'honest-initial-curves.json').write_text(json.dumps(details)+'\n')
    (out/'all-initial-subarc-enclosures.json').write_text(json.dumps([[[str(x),str(y)] for x,y in p] for p in R])+'\n')
if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
