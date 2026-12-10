"""Enclose the complete rolling-center curve by a polygon and price the actual marked arclength with directed Simpson remainders."""
import hashlib,json,math,sys
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from scipy.interpolate import BSpline
from flint import arb,ctx
from r940_enclose_all_horizontal_rolling_centers_and_test_the_actual_chiral_support_for_two_separated_maximizers import ar,box,diff_table
from r940_enclose_every_real_rolling_contact_and_the_complete_thermal_cap_on_the_constant_geodesic_curvature_port import Orbit
def bd(z):return [np.nextafter(float(z.lower()),-np.inf),np.nextafter(float(z.upper()),np.inf)]
def anorm(vec):return sum(v*v for v in vec).sqrt()
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True);ctx.prec=192
    f=next(root.rglob('constant-curvature-chiral-rim-with-exact-vanishing-codazzi-period.npz'));assert hashlib.sha256(f.read_bytes()).hexdigest()==cfg['input_sha']
    z=np.load(f);x=BSpline(z['knots'],z['position_controls'],9,extrapolate='periodic');b=BSpline(z['knots'],z['height_direction_controls'],9,extrapolate='periodic');S=SimpleNamespace(X=x,raw=b,r0=float(z['r']));_,kn,table,_=diff_table(S);lam=box(*map(ar,z['root_interval']));rc={k:(center,[[a,b,v+lam*d] for a,b,v,d in vals]) for k,(center,vals) in table.items()};o=Orbit(ar(z['c']));r=ar(z['r']);mult=cfg['sub'];h=arb(1)/(1024*mult)
    lanes=[];Y=[];X=[];U=[];sl=[];SX=[arb(0)]*3;mx2=arb(0);mx1=arb(0);sq=[];partial=arb(0);minhor=arb(10);az_num=arb(10)
    def one(k,t):
        A,T,N,V,P,sp=o.data(rc[k],t);y=[a[0]-r*n[0] for a,n in zip(A,N)]
        return y,[a[0] for a in A],sp[0]
    for k in rc:
        for j in range(mult):
            a=kn[k]+j*h;m=a+h/2;I=box(a,a+h)
            yy,xx,v0=one(k,a);_,_,vm=one(k,m);_,_,v1=one(k,a+h)
            A,T,N,V,P,sp=o.data(rc[k],I);lanes.append(np.array([[bd(q[0]) for q in Z] for Z in ([ [a[0]-r*n[0]] for a,n in zip(A,N)],N)]));d2=[2*(v[2]-r*n[2]) for v,n in zip(A,N)];d1=[v[1]-r*n[1] for v,n in zip(A,N)]
            # Sum of upper squares avoids taking a square root of an interval with negative lower endpoint.
            m2=sum(abs(v).upper()**2 for v in d2).sqrt().upper();m1=sum(abs(v).upper()**2 for v in d1).sqrt().upper()
            mx2=max(mx2,m2);mx1=max(mx1,m1);err=abs(24*sp[4]).upper()*h**5/2880
            sl.append(bd(partial));partial+=h/6*(v0+4*vm+v1)+arb(0,err.upper())
            Y.append([bd(v) for v in yy]);X.append([bd(v) for v in xx]);U.append(float(a));SX=[v+t for v,t in zip(SX,yy)]
            sq.append(([a[0] for a in A],[q[0] for q in P]))
    Omean=[v/len(Y) for v in SX];O=[ar(float(v.mid())) for v in Omean];center_error=anorm([abs(a-b).upper() for a,b in zip(O,Omean)])
    for x,d in sq:
        a=x[0]-O[0];b=x[1]-O[1];az_num=min(az_num,(a*d[1]-b*d[0]).lower());rxy=(a*a+b*b).sqrt();minhor=min(minhor,rxy.lower())
    assert az_num>0 and minhor>0 and center_error<arb('1e-10')
    heat=ar(2**-36);thermal=heat*(1+(mx1/(2*heat)).log());upper=mx2*h*h/8
    # The nonnegative original cusp contributes at most its previously certified world position norm.
    cusp=arb('1.4e-19');jet=arb('1e-38')
    # Inside: scaled polygon center balls need only pay the uniform thermal lowering and the signed second-jet perturbation.
    inner=r-thermal-jet;outer=r+upper+cusp+jet
    path=out/'flux-closed-chiral-cap-directed-polygon-and-normal-lanes.npz'
    np.savez_compressed(path,Y=np.array(Y),X=np.array(X),lanes=np.array(lanes),arclength=np.array(sl),period=np.array(bd(partial)),parameter=np.array(U),O=np.array([float(v) for v in O]),rho_inner=bd(inner)[0],rho_outer=bd(outer)[1],frozen_source=cfg['input_sha'])
    row=dict(curve=cfg['input_sha'],polygon=hashlib.sha256(path.read_bytes()).hexdigest(),nodes=len(Y),speed=float(mx1.upper()),accel=float(mx2.upper()),center_interpolation=float(upper.upper()),
       thermal_lowering=float(thermal.upper()),period=bd(partial),J=bd(partial/(2*arb.pi())),origin_error=float(center_error.upper()),azimuth_numerator=float(az_num.lower()),horizontal_chord=float(minhor.lower()),radii=[bd(inner)[0],bd(outer)[1]])
    print(json.dumps(row),flush=True);(out/'flux-closed-center-polygon.json').write_text(json.dumps(row))
if __name__=='__main__':main()
