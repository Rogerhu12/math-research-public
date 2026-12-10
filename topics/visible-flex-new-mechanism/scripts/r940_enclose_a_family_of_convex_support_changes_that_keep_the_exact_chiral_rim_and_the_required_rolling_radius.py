"""Choose independently certified smooth support donors for true nonlinear physical changes on the same chiral rim."""
import hashlib,json,sys
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from scipy.interpolate import BSpline
from flint import arb,ctx
from r940_enclose_all_horizontal_rolling_centers_and_test_the_actual_chiral_support_for_two_separated_maximizers import ar,box,dot,diff_table
from r940_enclose_every_contact_normal_against_the_entire_actual_chiral_rolling_curve import vect

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text()); root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True);ctx.prec=192
    fn=next(root.rglob('true-horizontal-maximum-test-binary-spline-input.npz'))
    assert hashlib.sha256(fn.read_bytes()).hexdigest()==cfg['frozen_input']
    z=np.load(fn);degree=int(z['degree']);kn=z['knots']
    rad=float(np.load(next(root.rglob('actual-complete-spherical-support-cap-and-parabolic-boundary.npz')))['r0'])
    S=SimpleNamespace(X=BSpline(kn,z['position_controls'],degree,extrapolate='periodic'),raw=BSpline(kn,z['raw_normal_controls'],degree,extrapolate='periodic'),r0=rad)
    _,t,rec,_=diff_table(S);rho=ar(rad);req=arb(143)/500;rim=[]
    for k,table in rec.items():
        for j in range(2):
            step=(t[k+1]-t[k])/2;left=t[k]+j*step
            Y,N,_,_=vect(table,box(left,left+step),rho)
            rim.append((N,dot(Y,N)+rho)) # h=Y.N+rho exactly on the prescribed circle.
    zlo=min(n[2].lower() for n,h in rim);vlow=zlo.asin()
    rawR=arb('1.409550281');rawQ=arb('.29602587090');rawP=arb('.00004752760')
    accepted=[];record=[]
    for d in cfg['donors']:
        ax,ay,az,rd,cx,cy,cz,theta,width=map(ar,d)
        c,d0=theta.cos(),theta.sin();cent=[cx,cy,cz];margin=arb(10)
        for n,h in rim:
            nx,ny,nz=n
            A=c*nx+d0*ny;B=c*ny-d0*nx
            se=((ax*A)**2+(ay*B)**2+(az*nz)**2).sqrt()
            margin=min(margin,(h-dot(n,cent)-rd-se-width).lower())
        pmin=arb(10);rmax=arb(0)
        ch=(cx*cx+cy*cy).sqrt();sh=max(ax,ay);sa=min(ax,ay)
        for j in range(512):
            ang=-arb.pi()/2+arb.pi()*box(arb(j)/512,arb(j+1)/512)
            s,z=ang.cos(),ang.sin()
            emax=((sh*s)**2+(az*z)**2).sqrt()
            rmax=max(rmax,(rd+ch*abs(s)+cz*z+emax).upper())
            ang=vlow+(arb.pi()/2-vlow)*box(arb(j)/512,arb(j+1)/512);s,z=ang.cos(),ang.sin()
            emax=((sh*s)**2+(az*z)**2).sqrt()
            res=-ch*abs(s)+cz*z/100+(rd-req)*(s**2+z**2/100)+((sa*s)**2+(az*z)**2/100)/emax
            pmin=min(pmin,res.lower())
        radius_bound=max(rmax,rawR.upper())+5*width/32
        ok=(margin>0 and pmin>0 and radius_bound<arb('1.43') and rd>req)
        if ok:accepted.append(len(record))
        record.append(dict(parameters=d,boundary_inactive_min=float(margin.lower()),ellipsoid_P_min=float(pmin.lower()),
            support_ball_upper=float(radius_bound.upper()),regular_radius_lower=float(min(rd,rawQ).lower()),upper_P_lower=float(min(pmin,rawP).lower()),accepted=bool(ok)))
    result=dict(source_sha=cfg['frozen_input'],rim_boxes=len(rim),latitude_lower=float(vlow.lower()),accepted=accepted,donors=record)
    (out/'certified-admissible-rolling-support-donors.json').write_text(json.dumps(result,separators=(',',':')))
    print(json.dumps(dict(rim_boxes=len(rim),source_sha=cfg['frozen_input'],n=len(record),passed=len(accepted),indices=accepted,original=record[0],
        all_certified_min_rim=float(min((record[i]['boundary_inactive_min'] for i in accepted),default=0)),
        all_certified_min_flow=float(min((record[i]['upper_P_lower'] for i in accepted),default=0)),
        all_certified_radius=float(max((record[i]['support_ball_upper'] for i in accepted),default=0)))),flush=True)
    if 0 not in accepted:raise ArithmeticError('original raised donor failed the directed gates')
if __name__=='__main__':main()
