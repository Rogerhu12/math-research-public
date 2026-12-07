"""Whole-phase interval bounds for the literal two-sided saddle return to the high convex caps."""
import json
import sys
from pathlib import Path
from flint import arb, ctx
ctx.prec=128
cfg=json.loads(Path(sys.argv[1]).read_text())
out=Path(sys.argv[2]); out.mkdir(parents=True,exist_ok=True)
def q(n,d=1): return arb(n)/d
pi=arb.pi(); s=q(55,1000); B=q(355,100); emax=q(55,1000); J=q(1,2)+q(2,5)/pi
ds=s*J; R=q(322); z=R*(ds*J).cosh()/(1-(ds*R*(ds*J).sinh())**2).sqrt()
assert z<334
M=334*s**2
def at(i,n,segment):
    # Each box is constructed as the complete midpoint/radius interval.
    u=arb(q(2*i+1,2*n),q(1,2*n))
    if segment==0: return u/2,u/2,q(1),q(0)
    if segment==1:
        a=(pi*u).sin(); b=(pi*u).cos()
        return q(1,2)+q(2,5)*u,q(1,2)+q(2,5)*a/pi,b,-pi*a/q(2,5)
    if segment==2: return q(9,10)+q(45,100)*u,q(1,2)-q(45,100)*u,-q(1),q(0)
    return q(135,100)+q(1,10)*u,q(1,20)*(1-u)**3*(1+u),-(1-u)**2*(1+2*u),60*u*(1-u)
smin=q(100); kmax=q(0); dmax=q(0)
for part in range(4):
    for i in range(cfg['boxes_per_clock_piece']):
        y,j,jp,jpp=at(i,cfg['boxes_per_clock_piece'],part)
        j=abs(j); u=abs(jp); l=abs(1-jp)
        E=M*j**3/3
        h=1-l*E**2/2
        assert h>.99
        beta=s*j*j/2; b=u*E/h
        drift=M*j**4/12
        supp=q(103,100)*(1-beta**2-b*b).sqrt()-q(31,10)*beta-(q(1,4)+y)*b-drift
        D=l*E*beta
        k=q(100000,98408)+ds**2*J*l*E/h
        m=(u*s*j+D*k)/h
        n=((u**2*M*j**2+abs(jpp)*E)/h+2*D*u*s*j+D**2*k)/h**2
        operator=(k+n+((k-n)**2+4*m*m).sqrt())/2
        assert supp>q(934,1000) and operator<q(1020,1000)
        assert ((q(41,10)**2+(q(1,4)+y)**2).sqrt()+drift)<q(447,100)
        if float(supp.lower())<float(smin):smin=supp.lower()
        if float(operator.upper())>float(kmax):kmax=operator.upper()
diam0=2*(1+(B**2+q(3,100)**2).sqrt())
differ=q(25,1000)*4*q(3,100)*q(93,100)/q(31,10)*((q(31,10)/4+emax)/emax).log()/(2*pi)
eps=q(1,1000000)
deltar=differ+(1-eps).sqrt()*(B**2+q(3,100)**2).sqrt()-(B**2+emax**2).sqrt()
assert diam0<q(9101,1000) and deltar>q(8,100000)
assert (q(31,10)**2+q(17,10)**2)/B**2 <q(993,1000)
print('all clock cells, least support, largest shape bound',4*cfg['boxes_per_clock_piece'],smin,kmax,flush=True)
print('diameter upper, half diameter decrease, untapered integral ratio bound',diam0,deltar,z,flush=True)
(out/'continuous-return-and-caps.json').write_text(json.dumps(dict(cells=4*cfg['boxes_per_clock_piece'],
    support_lower=str(smin),operator_bound=str(kmax),diameter_upper=str(diam0),half_diameter_decrease=str(deltar),
    rising_radius_upper=str(z)),indent=2))
