"""Outward-rounded quarter-perimeter, marked displacement, local swept seat, and negative-curvature characteristic distance for one new flat-sector Beta waist."""
import json,sys,math
from pathlib import Path
from flint import arb,arb_poly,ctx
ctx.prec=160
def Q(a,b=1):return arb(a)/b
def power(x,n):
    if n==0:return arb(1)
    z=power(x,n//2);return z*z*x if n%2 else z*z
def step(t):return power(t,4)*(35-84*t+70*t*t-20*power(t,3))
def upper(x):return float(x.upper())+1e-11
def lower(x):return float(x.lower())-1e-11
def hull(a,b):return a.union(b)
def main():
    g=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
    t=arb.pi()/2;c=Q(63,200);gap=Q(1769,2000);dd=Q(41,200);ww=Q(1,25);eps=Q(8,25);mu=Q(13,25);p=6
    # Split exactly at both protected-sector breakpoints. All factors are monotone in each quarter, so node value hulls bound entire cells.
    aa=arb(0);bb=arb(0);iq=arb(0)
    def fn(x,dist,part):
        sn=x.sin();co=x.cos();z=sn*sn;i=power(z,55)*sum(math.comb(54+j,j)*power(co,2*j) for j in range(5))
        if part==0:v=i
        elif part==2:v=arb(1)
        else:v=1+(i-1)*step((dist-dd)/ww)
        return v,sn,co
    for lo,hi,n,part in [(arb(0),t-dd-ww,g['bulk'],0),(t-dd-ww,t-dd,g['blend'],1),(t-dd,t,g['flat'],2)]:
        delta=(hi-lo)/n;prev=fn(lo,t-lo,part)
        for j in range(1,n+1):
            x=hi if j==n else lo+delta*j;now=fn(x,t-x,part);v,s,co=[hull(a,b) for a,b in zip(prev,now)]
            aa+=delta*v*s;bb+=delta*v*co;iq+=delta*v;prev=now
    d=gap/(aa-bb);rho=c+d;A=c+d*aa;B=c+d*bb;quarter=c*t+d*iq
    seat=2*rho*dd-quarter;deltaell=Q(1,500);m=mu.sqrt();jfull=rho*m*(m*eps).sinh();jseat=rho*m*(m*deltaell).sinh()
    assert 0<jfull and jfull<1
    # Characteristic arclength divided by rho. A monotone lower sum avoids the integrable endpoint square-root singularity.
    n=g['char'];v=arb(0)
    for j in range(1,n+1):v+=((1-Q(j,n)**p).sqrt() if j!=n else arb(0))/n
    travel=eps*m*v;skirt=rho*deltaell*m/(1-jseat*jseat).sqrt()
    reserve=seat/2-skirt-Q(1,100);required_D=gap/Q(3,10);axis_separation=rho-required_D
    assert seat>0 and reserve>0 and travel>dd and axis_separation>0
    # Full rotational comparison on the weak normal fan, including an outward-rounded support bound.
    coef=[arb(1),arb(0)];a2=eps*eps*mu
    for j in range(63):coef.append(a2*(coef[j]-(coef[j-6] if j>=6 else 0))/((j+1)*(j+2)))
    polynomial=arb_poly(coef);x=arb_poly([0,1]);forcing=polynomial.derivative().derivative()-a2*(1-x**6)*polynomial
    rem=2*sum(abs(f) for f in forcing.coeffs());err=arb(0,upper(rem));assert a2<1 and rem<1e-16
    count=2048;zheight=arb(0);support=arb(1);kmax=arb(0);norm=arb(0);O=B-rho;dp=polynomial.derivative()
    for j in range(count):
        u=hull(Q(j,count),Q(j+1,count));J=polynomial(u)+err;Jp=(dp(u)+err)/eps;ww=(1-power(rho*Jp,2)).sqrt()
        hz=zheight+eps*ww/count;zs=hull(zheight,hz);zheight=hz
        # Min support occurs at the center of this symmetric weak sector; the maximum point norm at its edge.
        h=ww*(O+rho*J)-zs*rho*Jp;kv=abs(mu*(power(u,6)-1))*rho*J/ww
        support=min(support,h.lower());kmax=max(kmax,kv.upper(),(ww/(rho*J)).upper())
        norm=max(norm,(power(O+rho*J,2)-2*O*rho*J*(1-dd.cos())+power(zs,2)).sqrt().upper())
    assert support>Q(297,1000) and Q(295,1000)*kmax<1 and norm<1.47
    z=dict(weak_comparison_support_lower=lower(support),weak_comparison_maximum_principal_curvature=upper(kmax),weak_comparison_point_radius_upper=upper(norm),weak_terminal_height=[lower(zheight),upper(zheight)],normal_radius=[lower(rho),upper(rho)],A=[lower(A),upper(A)],B=[lower(B),upper(B)],quarter=[lower(quarter),upper(quarter)],weak_arc=[lower(2*rho*dd),upper(2*rho*dd)],untrimmed_sweep_surplus=lower(seat),max_abs_rho_Jprime=upper(jfull),negative_characteristic_angle_lower=lower(travel),negative_characteristic_arclength_surplus=lower(rho*(travel-dd)),protected_two_sided_meridional_halfwidth=float(deltaell),longitudinal_patch_halfwidth=.01,remaining_one_sided_registration_margin=lower(reserve),maximum_waist_norm=upper(A),true_marked_axis_difference='1769/2000',axis_distance_exceeds_every_macro_compatible_initial_D_by=lower(axis_separation))
    print(json.dumps(z),flush=True);(out/'enclosed-rotational-seat-and-characteristic-window.json').write_text(json.dumps(z))
if __name__=='__main__':main()
