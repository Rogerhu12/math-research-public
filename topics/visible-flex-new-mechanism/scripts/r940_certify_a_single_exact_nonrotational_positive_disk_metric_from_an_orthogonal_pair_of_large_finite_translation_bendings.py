"""Certify both positive translation disks and all seven moving cylinder comparisons."""
from pathlib import Path
import json
from flint import arb, ctx

ctx.prec = 128
R = arb(1)
S = arb(16)/5
K = arb(99)/100
H = -arb(203)/200
D = arb(25)/4
A = arb(23)/20
L = arb(1)/5
Q = arb(1)/4000
LAST = arb(1)/50
ANGLE = LAST.acos()
GATES = ((0,0,2),(1,0,1),(-1,0,1),(0,1,1),(0,-1,1),(1,1,2),(-1,-1,2))


def box(j, n):
    return arb(2*j+1,1)/(2*n)


def positive_part_lower(x):
    assert x.is_finite()
    return max(arb(0),x.lower())


def horizontal(a, b, v):
    # a=lambda, b=sqrt(1-lambda^2), v=k*x.
    sh = v.sinh()
    den = (1+(b*sh)**2).sqrt()
    return (b*(b*sh).asinh() + a*(a*sh/den).atan())/K


def read_gate(ta, xx):
    angle, s = ANGLE*ta, S*xx
    lam, bb = angle.cos(), angle.sin()
    v = K*s
    X = horizontal(lam,bb,v)
    Z = lam*v.cosh().log()/K
    sine = lam*v.tanh()
    # sqrt(1-sin^2) can lose accuracy near lambda one; the exact
    # hyperbolic identity keeps the argument strictly positive.
    cosine = (1+(bb*v.sinh())**2).sqrt()/v.cosh()
    if not all(w.is_finite() for w in (X,Z,sine,cosine)):
        return None  # the coarse rectangle will be split without accepting a bound
    worst = arb(10)
    for j,k,t in GATES:
        dx = D-A-k-(X-j*sine)
        dz = positive_part_lower(abs(Z+j*cosine-H)-L)
        if not dx>0:
            return None
        gap = (dx.lower()**2+dz**2).sqrt()-t
        if not gap.is_finite() or not gap>arb(55)/1000:
            return None
        worst = min(worst,gap.lower())
    return worst


def record_all_gates():
    allocated=[(0,0,0)]
    area=0
    count=0
    depth=0
    minimum=arb(10)
    while allocated:
        lev, i, j = allocated.pop()
        den=1<<lev
        value=read_gate(box(i,den),box(j,den))
        if value is None:
            if lev>=15:
                raise RuntimeError(f'unresolved physical cell {lev} {i} {j}')
            allocated.extend((lev+1,2*i+a,2*j+b) for a in (0,1) for b in (0,1))
        else:
            area += 1<<(2*(15-lev))
            count+=1
            depth=max(depth,lev)
            minimum=min(minimum,value)
    assert area==1<<30
    return count,depth,minimum


def diameter():
    hard=arb(0)
    cross=arb(0)
    for j in range(2048):
        s=S*box(j,2048)
        v=K*s
        X=v.sinh().atan()/K
        Z=v.cosh().log()/K
        nx=X-v.tanh()
        nz=Z+1/v.cosh()
        y2=(S**2-(s**2).lower()).upper()
        assert y2>0
        dh=2+2*(nx**2+y2+(nz-H)**2).sqrt()
        dc=2+((((D+nx)**2+y2).sqrt()+A-1)**2+(nz-H+L)**2).sqrt()
        assert dh.is_finite() and dc.is_finite()
        hard=max(hard,dh.upper());cross=max(cross,dc.upper())
    assert hard<arb(958)/100 and cross<arb(989)/100
    return hard,cross


def main():
    count,depth,gap=record_all_gates()
    hd,cd=diameter()
    # Perturbation of B(y) from a straight y line, and of its unit normal.
    def extra(t):
        T=Q/t
        position=S*T*T + T*S.cosh().log()
        # For the true N, the meridian-normal rotation angle has tangent <=T/sqrt(1-T^2).
        normal=T/(1-T*T).sqrt()
        return position+normal
    change=extra(LAST); initial_change=extra(arb(1))
    assert change<arb(45)/1000
    assert initial_change<arb(9)/10000
    total_d=max(hd+2*initial_change,cd+initial_change)
    assert total_d<arb(990)/100
    v=K*S
    x0=v.sinh().atan()/K
    z0=v.cosh().log()/K
    x1=horizontal(LAST,(1-LAST**2).sqrt(),v)
    z1=LAST*z0
    delta=((x0-x1)**2+(z0-z1)**2).sqrt()
    assert delta>arb(2982)/1000
    assert delta>arb(3)/10*total_d
    shape=(K/(1-Q)/(1-Q**2).sqrt()).upper()
    assert shape<arb(991)/1000
    row=dict(rectangles=count,depth=depth,dimensionless_area=1,
             straight_cross_margin_lower=float(gap.lower()),full_disk_center_transfer=float(change.upper()),
             full_cross_margin_lower=float((gap-change).lower()),
             hard_inscribed_ball_diameter_upper=float((hd+2*initial_change).upper()),
             joint_diameter_upper=float(total_d.upper()),marked_lower=float(delta.lower()),
             max_curvature_upper=float(shape.upper()))
    print('WHOLE_POSITIVE_TRANSLATION_DISK',json.dumps(row),flush=True)
    out=Path('result');out.mkdir(exist_ok=True)
    (out/'positive-disk-joint-hard-window.json').write_text(json.dumps(row,indent=2)+'\n')

if __name__=='__main__':
    main()
