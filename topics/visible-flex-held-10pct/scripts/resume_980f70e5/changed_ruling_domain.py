"""Bound the full four-derivative Frenet data and straight generators of an actually changed raw Fourier rim."""
import argparse,json
from fractions import Fraction as F
from pathlib import Path
import numpy as np
import tensor_interval_geometry as I
from arc_port_domain import components,length,dot
from cartesian_rim_registration import table,number,vmax
from cartesian_band_domain import sha,read,low,up
from certify_conical_rulings import times,select,bounds

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('base','new','direction','fixed-cone','out'):p.add_argument('--'+key,type=Path,required=True)
    p.add_argument('--quarter',type=int,default=2048);a=p.parse_args()
    base,new,dir0,old=map(read,(a.base,a.new,a.direction,a.fixed_cone));hx=float.fromhex
    assert sha(a.base)==new['starting_raw_curve']==old['raw'] and new['direction_sha256']==sha(a.direction)
    assert sha(a.fixed_cone)=='0c87cefcd759bbadfa8b77a59a7096899a8daf3f0fe7b62149e17c13ace46fbe'
    def raw(j):return [hx(x) for x in j['x_odd_cos_hex']+j['y_odd_sin_hex']+[j['z_mean_hex']]+j['z_even_cos_hex']]
    oldv,co=raw(base),raw(new);fac=F(new['direction_fraction'])
    assert len(oldv)==len(co)==len(dir0['delta_X_hex']) and co==[float(F(v)+fac*F(hx(d))) for v,d in zip(oldv,dir0['delta_X_hex'])]
    for k in ('odd','even','R_hex','W_hex'):assert base[k]==new[k]
    R=F(hx(new['R_hex']));W=F(hx(new['W_hex']));E=number(1+W*W);E1=I.sqrt(E);rmax=old['terminal_outward_radius'][1]
    cb=table(a.quarter);X,p1,p2,p3,p4=[components(co,new['odd'],new['even'],k,cb) for k in range(5)]
    speed=length(p1);mu=(low(sum(map(F,speed[0]))/a.quarter),up(sum(map(F,speed[1]))/a.quarter))
    P=I.square(speed);Pt=I.scale(dot(p1,p2),2);Ptt=I.scale(I.add(dot(p2,p2),dot(p1,p3)),2)
    D=I.cross(p1,p2);Dt=I.cross(p1,p3);Dtt=I.add(I.cross(p2,p3),I.cross(p1,p4))
    H=I.norm2(D);Ht=I.scale(dot(D,Dt),2);Htt=I.scale(I.add(dot(Dt,Dt),dot(D,Dtt)),2)
    L=dot(D,p3);Lt=dot(D,p4)
    A=I.sub(I.scale(I.mul(Pt,H),3),I.mul(P,Ht))
    At=I.sub(I.add(I.scale(I.mul(Ptt,H),3),I.scale(I.mul(Pt,Ht),2)),I.mul(P,Htt))
    Em2=I.mul(E,I.square(mu));Q=I.sub(I.mul(Em2,H),I.mul(I.square(P),P));Qt=I.sub(I.mul(Em2,Ht),I.scale(I.mul(I.square(P),Pt),3));sq=I.sqrt(Q)
    G=I.sub(I.div(L,sq),I.div(A,I.scale(Q,2)))
    Gt=I.add(I.sub(I.div(Lt,sq),I.div(I.mul(L,Qt),I.scale(I.mul(Q,sq),2))),
             I.sub(I.div(I.mul(A,Qt),I.scale(I.square(Q),2)),I.div(At,I.scale(Q,2))))
    factor=I.neg(I.div(I.mul(I.mul(E1,mu),I.mul(P,speed)),H))
    b=I.mul(factor,G)
    bpsi=I.mul(factor,I.add(Gt,I.mul(G,I.sub(I.scale(I.div(Pt,P),1.5),I.div(Ht,H)))))
    btheta=I.mul(I.div(mu,speed),bpsi);bm=vmax(b);amax=I.div(number(R),I.exact(rmax))[0]
    Dmax=I.sub(number(F(1)),I.div(I.exact(amax),I.sqrt(I.add(number(F(1)),I.square((-bm,bm))))))[1]
    J=I.add(number(F(1)),I.mul(I.mul(E1,btheta),(0.,Dmax)))
    assert bounds(J)[0]>0
    T=times(I.div(number(F(1)),speed),p1);B=times(I.div(number(F(1)),I.sqrt(H)),D);N=I.cross(B,T)
    k=I.div(I.sqrt(H),I.mul(P,speed));fa=I.neg(I.div(number(F(1)),I.mul(mu,k)));fb=I.neg(I.sqrt(I.sub(E,I.square(fa))))
    V=I.add(times(fa,N),times(fb,B));V0=times(I.div(number(F(1)),E1),V)
    n=times(I.div(number(F(1)),E1),I.sub(times(fb,N),times(fa,B)))
    ctr=I.exact(np.array((0.,0.,hx(new['z_mean_hex']))));X=I.add(ctr,times(I.div(number(R),mu),I.sub(X,ctr)))
    d=times(E1,I.add(V0,times(b,T)));Y=I.add(X,times((0.,up(F(rmax)-R)),d))
    ci=(low(1-F(bm)**2/2),1.);si=(-bm,bm);Tloc=I.sub(times(ci,T),times(si,V0))
    nz=select(n,2);rh=select(Y,0);den=select(I.cross(Y,Tloc),2);support=dot(X,n)
    C0=I.neg(I.div(I.mul(I.mul(mu,k),fb),E1));K=I.div(I.mul(C0,I.add(number(F(1)),I.square(b))),I.mul(number(R),I.mul(J,ci)))
    assert min(bounds(x)[0] for x in (nz,rh,den,support))>0
    ans=dict(source=sha(Path(__file__)),changed_raw=sha(a.new),direction=sha(a.direction),base_raw=sha(a.base),fixed_cone=sha(a.fixed_cone),
             fixed_metric=old['metric'],physical_profile=old['physical_meridian'],quarter=a.quarter,mean_speed=mu,
             Q=bounds(Q),b=bounds(b),b_theta=bounds(btheta),jacobian=bounds(J),normal_z=bounds(nz),positive_radial=bounds(rh),
             positive_angle=bounds(den),support=bounds(support),radius_upper=bounds(length(Y))[1],curvature_upper=bounds(K)[1],gaussian=0)
    a.out.write_text(json.dumps(ans,indent=2)+'\n');print(ans['b_theta'],ans['jacobian'],ans['curvature_upper'],ans['support'])
if __name__=='__main__':main()
