"""Bound the spherical tensor, world position, and orientation of a full finite Fourier correction up to the parabolic rim."""
import hashlib,json,sys
from pathlib import Path
from flint import arb,ctx

def box(x,y):return arb((x+y)/2,(y-x)/2)
def bounds(power,n):
    # F=y^2*(y/W)^(p/2)*(1-y/W)^5. Use x=sqrt(y/W), so all bounds are polynomial, even for p=1.
    F=arb(0);F1=arb(0);F2=arb(0);Sder=arb(0);p=arb(power)/2
    for k in range(n):
        x=box(arb(k)/n,arb(k+1)/n);z=x*x
        # Clamp bases by interval range. z powers are all nonnegative.
        u=1-z;h=x**(4+power)*u**5
        h1=(2+p)*x**(2+power)*u**5-5*x**(4+power)*u**4
        h2=(2+p)*(1+p)*x**power*u**5-10*(2+p)*x**(2+power)*u**4+20*x**(4+power)*u**3
        F=max(F,abs(h).upper());F1=max(F1,abs(h1).upper());F2=max(F2,abs(h2).upper())
        # d/dx of x²(1-x)^5 in the material s variable.
        sder=2*x*(1-x)**5-5*x*x*(1-x)**4;Sder=max(Sder,abs(sder).upper())
    return F,F1,F2,Sder

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True);ctx.prec=192
    path=next(root.rglob('actual-directed-continuum-thermal-cap-budget.json'));source=json.loads(path.read_text())
    if source['input_sha']!=cfg['raw_member']:raise ValueError('incorrect thermal source')
    # Use strict outward decimal constants already certified by the source, rather than rounding its output toward the estimates.
    assert source['absolute_boundary_bounds'][0]<2.148 and source['absolute_boundary_bounds'][1]<3217 and source['C_lower']>.277
    low=arb('-.562');high=arb('-.044');assert source['z_min']>float(low) and source['z_max']<float(high)
    W=arb(cfg['width']);m=arb(cfg['frequencies']);Cmin=arb('.277');n=cfg['parts'];r0=arb('.29602587090');P=arb('.00004752760');D=arb('1.41267529');budget=arb(143)/500
    arc=box(low,high+W);co=arc.cos().lower();tv=abs(arc.tan()).upper();invco=1/co
    g=(1+(arb('2.148')*invco)**2).sqrt();H=3217*invco**2+tv+arb('2.148')*tv*invco
    item=[]
    for p in (0,1):
        f,d,e,sd=bounds(p,n);f*=W**2;d*=W
        sphere_hess=e*g*g+d*H+2*d*m*invco*g+f*(1+m*m*invco**2+m*tv*invco)
        move=f+d*g+f*m*invco
        item.append(dict(p=p,f=float(f.upper()),first=float(d.upper()),second=float(e.upper()),position=float(move.upper()),tensor=float(sphere_hess.upper()),
            parameter=float((4*W.sqrt()*sd/(3*Cmin)).upper()) if p==0 else 0))
    amp=arb(2)**(-cfg['dyadic_exponent'])
    # inflate binary reports before consumption; scientific numerics use the same rational budget for all 4m+2 coefficients total.
    def up(k):return max(arb(str(a[k]))+arb('1e-10') for a in item)
    radius=r0-amp*up('tensor');flow=P-amp*up('position');ball=D+amp*up('position');jac=1-amp*up('parameter')
    assert radius>budget and flow>0 and ball<arb('1.43') and jac>0
    result=dict(bound=cfg,source_report_sha=hashlib.sha256(path.read_bytes()).hexdigest(),rows=item,full_rolling_radius_lower=float(radius.lower()),whole_P_lower=float(flow.lower()),
        centered_ball_upper=float(ball.upper()),global_chart_radial_derivative_lower=float(jac.lower()))
    print(json.dumps(result),flush=True);(out/'directed-collar-deformations-with-a-positive-compensated-material-map.json').write_text(json.dumps(result))
if __name__=='__main__':main()
