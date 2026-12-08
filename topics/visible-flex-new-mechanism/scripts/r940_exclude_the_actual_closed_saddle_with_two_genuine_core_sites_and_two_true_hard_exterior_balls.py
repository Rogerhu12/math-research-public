"""An independent four-site obstruction to the actual radius-.482 closing."""
from pathlib import Path
import json
from flint import ctx
import seam as s
from mounted import rat,sq,sc,n2,dot,v,un
ctx.prec=180
def save(x):return str(x)
def run():
    intervals=[list(map(int,line.split())) for line in Path('seam-record/true-intervals.txt').read_text().splitlines()]
    if not any(lo<71000<=hi for lo,hi in intervals):raise ArithmeticError('requested parameter not in the certified actual core')
    A=s.A;C=s.exact0();L=rat(972,1000);R=rat(49,100);target=rat(482,1000);B=2*R
    h=-rat(71,100);dh=v(A,C,-1);d0=n2(dh)-B*B;k=sq(h)/(B+(B*B-sq(h)).sqrt());dr=dot(dh,s.er);de=dot(dh,s.et);dz=dh[2];den=sq(dr)+sq(dz)
    E=-B-(d0+2*h*de)/(2*k);root=(den-sq(E)).sqrt()
    n=v(sc(s.er,(E*dr+root*dz)/den),s.up,(E*dz-root*dr)/den)
    P=v(v(A,s.et,h),n,k);b=v(A,n,B)
    lam=rat(18,25);m=v(sc(A,1-lam),P,lam);var=lam*(1-lam)*n2(v(P,A,-1));K=(sq(L)-var).sqrt()
    u=un(v(b,m,-1));db=v(C,m,-1);f=un(v(db,u,-dot(db,u)))
    w=un(v(u,f,rat(29,200)));safety=rat(1,100000);X=v(m,w,K-target-safety)
    # Every point of B(X,target) lies in an OPEN L-ball centered on A or P, with a strict margin.
    rad=(n2(v(X,m,-1)).sqrt()+target)**2+var
    if not rad<sq(L):raise ArithmeticError('whole closed ball did not fit in true union')
    delta=v(X,b,-1);d=n2(delta).sqrt();ex=sc(delta,1/d);z=v(X,C,-1);D=n2(z);t=dot(z,ex);perp=(D-sq(t)).sqrt()
    cases={}
    for num in [482,480,478,477,476]:
        rho=rat(num,1000);l=R+rho
        kap=(sq(l)-sq(d)-sq(rho))/(2*d*rho)
        if not (kap>0 and kap<1 and d<l and t<kap*D.sqrt()):raise ArithmeticError('cap extremum branch changed')
        upper=(D+sq(rho)+2*rho*(t*kap+perp*(1-sq(kap)).sqrt())).sqrt()
        cases[str(num)]=dict(kappa=save(kap),upper=save(upper),required=save(l),gap=save(l-upper),verified=bool(upper<l))
    if not all(cases[str(i)]['verified'] for i in [482,480,478,477]):raise ArithmeticError(cases)
    report=dict(core_pair=[list(map(save,A)),list(map(save,P))],exterior_pair=[list(map(save,b)),list(map(save,C))],m=list(map(save,m)),x=list(map(save,X)),variance=save(var),inner_squared_margin=save(sq(L)-rad),largest_required_closing_radius=save(target),distance_x_first_outer=save(d),actual_caps=cases,admitted_interval_count=len(intervals))
    out=Path('result');out.mkdir(exist_ok=True);(out/'exact-four-site-obstruction-to-the-physical-closing.json').write_text(json.dumps(report,indent=1)+'\n')
    print('entire_actual_four_site_obstruction',json.dumps(report,separators=(',',':')),flush=True)
if __name__=='__main__':run()
