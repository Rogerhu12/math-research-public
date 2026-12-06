"""Enclose four physical space curves on a specified fixed-metric Goursat disk."""
import json
from fractions import Fraction
from pathlib import Path
import sys
from flint import arb, arb_mat, ctx

ctx.prec = 140

def number(value):
    value = Fraction(value)
    return arb(value.numerator) / value.denominator

def step(x):
    if x <= 0:
        return arb(0)
    if x >= 1:
        return arb(1)
    x = number(x)
    return 1 / (1 + (1/x - 1/(1-x)).exp())

def column(*x):
    return arb_mat(len(x), 1, list(x))

def entries(v):
    return [v[i,0] for i in range(v.nrows())]

def length(v):
    # abs_upper is used for component boxes spanning zero in upper error bounds.
    a = sum((x**2 for x in entries(v)), arb(0))
    return a.nonnegative_part().sqrt()

def upper_length(v):
    return sum((x.abs_upper()**2 for x in entries(v)), arb(0)).sqrt().upper()

def rotation(axis, h):
    x,y,z = entries(axis)
    a = length(axis)
    skew = arb_mat([[0,-z,y],[z,0,-x],[-y,x,0]])
    return ID + skew*((h*a).sin()/a) + (skew*skew)*((1-(h*a).cos())/a**2)

def xyz(x,y):
    return column(x+x**3/3-x*y*y, y+y**3/3-x*x*y, 2*x*y)

def normal(x,y):
    d = 1+x*x+y*y
    return column(-2*y/d,-2*x/d,(1-x*x-y*y)/d)

def midpoint(v):
    return column(*(x.mid() for x in entries(v)))

def lower(x):
    # Convert through the exact rational represented by the decimal output;
    # the floating report is supplementary to the archived positive cut tests.
    import math
    return math.nextafter(float(x.lower()),-math.inf)

ID = arb_mat([[1,0,0],[0,1,0],[0,0,1]])
EZ = column(0,0,1)

def develop(rows, coeff, axis_id, n):
    sign = 1 if axis_id in (0,2) else -1
    h = arb(1)/n
    frame, pos = ID, column(0,0,0)
    frame_error, pos_error = arb(0), arb(0)
    integral = arb(0)
    trace = [step((-a)/w) for a,w in rows]
    audits = []
    for i in range(83*n//100):
        left,right = Fraction(i,n),Fraction(i+1,n)
        next_trace = [step((right-a)/w) for a,w in rows]
        trace_box = sum((wt*t.union(t1) for wt,t,t1 in zip(coeff,trace,next_trace)), arb(0))
        trace = next_trace
        int_box = integral + arb(0).union(h)*trace_box
        d = sign*number(left).union(number(right))
        if axis_id < 2:
            x,y = d,-sign*int_box
        else:
            x,y = -sign*int_box,d
        D = 1+x**2+y**2
        if axis_id < 2:
            omega = column(2/D,-2*trace_box/D,-2*(y+trace_box*x)/D)*sign
            speed = column(D,-D*trace_box,0)*sign
        else:
            omega = column(2*trace_box/D,-2/D,2*(x+trace_box*y)/D)*sign
            speed = column(-D*trace_box,D,0)*sign
        w0,v0 = midpoint(omega),midpoint(speed)
        dw,dv = upper_length(omega-w0),upper_length(speed-v0)
        angle = frame_error + h*dw + h*upper_length(w0)/2
        pos_error = (pos_error + h*(dv+upper_length(speed)*angle)).upper()
        frame_error = (frame_error+h*dw).upper()
        pos = pos + (frame*rotation(w0,h/2)*v0)*h
        frame = frame*rotation(w0,h)
        integral = integral+h*trace_box
        if ((i+1)%(n//100) != 0):
            continue
        t = sign*number(right)
        x,y = (t,-sign*integral) if axis_id<2 else (-sign*integral,t)
        if not (x**2+y**2 < number('.8352')**2):
            continue
        original = xyz(x,y)
        audits.append((axis_id,str(right),pos,original,pos_error,
                       length(pos-original)-pos_error,
                       length(frame*EZ-normal(x,y))-frame_error))
    return audits

def main(cfg,save,subdivisions):
    n=int(subdivisions)
    assert n%100==0
    table = [line.split() for line in Path(cfg).read_text().splitlines()[1:]]
    rows = [(Fraction(row[0]),Fraction(row[1])) for row in table]
    pts = [(4,'0',column(0,0,0),column(0,0,0),arb(0),arb(0),arb(0))]
    for k in range(4):
        pts.extend(develop(rows,[number(row[2+k]) for row in table],k,n))
    a=max(pts,key=lambda p:lower(p[5]))
    b=max(pts,key=lambda p:lower(p[6]))
    chord = (None,None,arb(0))
    for j,P in enumerate(pts):
        for Q in pts[:j]:
            diff=(abs(length(P[2]-Q[2])-length(P[3]-Q[3]))-P[4]-Q[4])/2
            if diff.lower() > chord[2].lower():
                chord = P,Q,diff
    assert chord[0] is not None and chord[2] > number('.0001')
    assert a[5] > number('.001') and b[6] > number('.001')
    result=dict(n=n,verified_points=len(pts),
                largest_position=dict(axis=a[0],t=a[1],lower=lower(a[5])),
                largest_normal=dict(axis=b[0],t=b[1],lower=lower(b[6])),
                rigid_invariant_half_chord=dict(first=chord[0][:2],second=chord[1][:2],
                                                lower=lower(chord[2])),
                max_position_error=max(float(v[4].upper()) for v in pts))
    print('TRUE_SPACE_CURVES',json.dumps(result),flush=True)
    dest=Path(save);dest.mkdir(exist_ok=True,parents=True)
    (dest/'rigid-half-chord.json').write_text(json.dumps(result,indent=2,allow_nan=False))
    (dest/'all-four-curves.tsv').write_text('\n'.join('\t'.join(map(str,[v[0],v[1],*entries(v[2]),*entries(v[3]),*v[4:]])) for v in pts))
if __name__=='__main__':
    main(*sys.argv[1:])
