"""Directed hard geometry and distance gates for a nonround material bay of a single true Enneper disk."""
from fractions import Fraction as Q
from pathlib import Path
import json,math,sys
from flint import arb, fmpq,ctx
ctx.prec=150
def ar(v):
    q=Q(str(v));return arb(fmpq(q.numerator,q.denominator))
def interval(a,b):return ar(a).union(ar(b))
def up(x):return math.nextafter(float(x.upper()),math.inf)
def low(x):return math.nextafter(float(x.lower()),-math.inf)
def root(x):
    lo=x.lower();hi=x.upper()
    if hi<=0:return arb(0)
    return (lo.sqrt() if lo>0 else arb(0)).union(hi.sqrt())
def step(t):
    if t.upper()<=0:return arb(0)
    if t.lower()>=1:return arb(1)
    fn=lambda x:x**3*(10-15*x+6*x*x)
    return fn(t.lower() if t.lower()>0 else arb(0)).union(fn(t.upper() if t.upper()<1 else arb(1)))
r=ar('.4997');q=ar('.865766');H=ar('2.15');P=ar('1.4');ell=ar('1.041');rs=ar('.5002');side=ar('.002')
a,b,c,d=map(ar,['-.945','-.906','-.815','-.73'])
def radius(U):return q+(P-q)*step((U-a)/(b-a))*step((d-U)/(d-c))
def geometry():
    results=[];minz=10.;margin=10.;mxlo=0.;mxhi=0.
    for j in range(512):
        U=interval(Q('-.945')+Q('.215')*j/512,Q('-.945')+Q('.215')*(j+1)/512)
        pmax=radius(U)
        p=q.union(pmax.upper())
        C=(2*U).cos()
        # The interval [2u,2u+pi] contains 0. Its minimum cos is -|cos(2u)|.
        zlower=H-p*p*abs(C);nz=ar(str(max(up(abs((1-q*q)/(1+q*q))),up(abs((1-pmax*pmax)/(1+pmax*pmax))))))
        z0=H+p*p*C;hh=p+p**3/3
        fixed=rs+root((hh+ell+ar('.05')+ar('.0002')+ar('.0005'))**2+(z0+rs+side+ar('.001'))**2)
        minz=min(minz,low(zlower));margin=min(margin,low(zlower-r*(3+nz)))
        mxlo=max(mxlo,up(fixed));mxhi=max(mxhi,up(z0))
        results.append([j,low(zlower),low(zlower-r*(3+nz)),up(fixed)])
    # At the very last material time the horizontal position equals its initial value.
    u=b;z=H-P*P*(2*u).cos()
    horizontal=P*root(1+P**4/9-2*P*P*(4*u).cos()/3)
    roll=rs/root(arb(2))
    # Lower exterior point at the reflected quarter's 45-degree normal.
    terminal=root((horizontal+ell+roll)**2+(z+rs+side+roll)**2)
    allinit=ar('4.992856228')
    lower_upper=root((P+P**3/3+q+q**3/3)**2+(ar('2.91')-ar('1.65'))**2)
    lower_new=root((2*(P+P**3/3))**2+(ar(str(mxhi))-ar(str(minz)))**2)
    if not (margin>0 and mxlo<4.992856228 and minz>1.65 and mxhi<2.65 and up(lower_upper)<4.992856228 and up(lower_new)<4.992856228):
        raise ArithmeticError(('outer hard estimates',minz,margin,mxlo,mxhi,up(lower_upper),up(lower_new)))
    assert terminal>ar('5.02')
    return dict(minimum_new_height=minz,signed_six_vertical_gap=margin,initial_new_static_upper=mxlo,
        initial_new_old_upper=up(lower_upper),initial_new_new_upper=up(lower_new),initial_hard_upper=up(allinit),
        terminal_witness_z_lower=low(z),terminal_horizontal_lower=low(horizontal),terminal_true_chord_lower=low(terminal),
        conditional_unmarked_lower=low((terminal-ar('4.99699'))/2),
        initial_material_radial_extension=low(P+P**3/3-q-q**3/3),angle_boxes=results)
def compare(box):
    xa,xb,ya,yb,ga,gb=box
    p=interval(xa,xb);q=interval(ya,yb);c=interval(ga,gb)
    A=1+p*p;B=1+q*q;S=(p-q)**2+2*p*q*(1-c);M=(p-q)**2/4+p*q*(1+c)/2;E=(p*p-q*q)/2
    C=1+(M-S/12)**2+E*E/3+2*M;bare=C-S/6
    peak=bare-4*r*r/(A*B)
    V=(p/A-q/B)**2+2*p*q*(1+c)/(A*B)
    circle=peak-4*r*root(S*V)/3
    # If the coarse triangle estimate is inconclusive, retain the exact relative phase.
    if not circle>0:
        ca=abs((p*q*c-p*p)/A+(q*q-p*q*c)/B)
        sa=p*q*root(1-c*c)*(1/A+1/B)
        cc=C+S/6-4*r*r/(A*B);lower=math.inf
        for y in range(24):
            co=interval(Q(y,24),Q(y+1,24));si=root(1-co*co)
            lower=min(lower,low(cc-S*co*co/3-4*r*(ca*co+sa*si)/3))
        if lower>0:circle=ar(str(math.nextafter(lower,-math.inf)))
    # For the shortest phase chord b and longest B, B²-b²=S²/3.
    # Either b>=2r, or b⁴>=4r²S² supplies the cubic BLW allowance.
    okshort=bare>2*r or S*bare>4*r*r
    return bool(circle>0 and okshort),low(circle),max(low(bare-2*r),low(S*bare-4*r*r))
def cover(tag,Y,C):
    a,b=Q('.865766'),Q('1.4');queue=[((a,b,*Y,*C),0)]
    volume=Q(0);tested=passed=0;worst=math.inf;wshort=math.inf;left=[];depth=0
    while queue:
        box,n=queue.pop();tested+=1;ok,x,y=compare(box)
        if ok:
            volume+=(box[1]-box[0])*(box[3]-box[2])*(box[5]-box[4]);passed+=1;worst=min(worst,x);wshort=min(wshort,y);depth=max(depth,n);continue
        if n==27 or tested>380000:
            left.append([list(map(str,box)),x,y]);continue
        axes=[float((box[2*i+1]-box[2*i])/(d1-d0)) for i,(d0,d1) in enumerate(((a,b),Y,C))]
        j=2*max(range(3),key=axes.__getitem__);v=(box[j]+box[j+1])/2
        box1=list(box);box1[j+1]=v;box2=list(box);box2[j]=v
        queue.append((tuple(box1),n+1));queue.append((tuple(box2),n+1))
    ratio=volume/((b-a)*(Y[1]-Y[0])*(C[1]-C[0]))
    receipt=dict(name=tag,tested=tested,passed=passed,undecided=len(left),volume=str(ratio),depth=depth,
              scaled_opposite_center_surplus_lower=worst,short_chord_criterion_lower=wshort,first_undecided=left[:12])
    print('BAY_ALL_PHASE_PAIRS',json.dumps(receipt),flush=True)
    return receipt
def main(out):
    out.mkdir(parents=True,exist_ok=True);geo=geometry()
    (out/'actual-bay-height-and-diameter.json').write_text(json.dumps(geo))
    print('NEW_ENNEPER_BAY',json.dumps({k:v for k,v in geo.items() if k!='angle_boxes'}),flush=True)
    pair=[cover('new_to_original',(Q(0),Q('.865766')),(Q(-1),Q(1))),
          cover('within_the_new_material_bay',(Q('.865766'),Q('1.4')),(Q('.97'),Q(1)))]
    (out/'complete-new-hard-pairs.json').write_text(json.dumps(pair))
if __name__=='__main__':main(Path(sys.argv[1]))
