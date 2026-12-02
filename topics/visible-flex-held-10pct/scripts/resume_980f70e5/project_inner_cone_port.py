"""Project the exact outgoing cone at its interior material cut into finite shared angular jets."""
import argparse
import json
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from arc_port_jet import dot,evaluate,multiply as mul,norm,project,sha
from true_profile import TrueTurns, v as exact


def parameters(raw, fixed, physical, s):
    d=json.loads(raw.read_bytes());f=json.loads(fixed.read_bytes());p=json.loads(physical.read_bytes())["profile"]
    R=float.fromhex(d["R_hex"]);W=float.fromhex(d["W_hex"])
    assert R==f["physical_cut"]["radius"] and W==f["physical_cut"]["backgroundSlope"]
    L=p["stored_domain_end"];z=np.zeros((3,1,2));z[1,0,-1]=p["exact_terminal_atlas_rs"]
    assert p["exact_terminal_atlas_rss"]==0
    # These are the three original atlas inputs consumed by TrueTurns, including exact right rs/r_ss.
    turn=TrueTurns(f,dict(knots=[0.,L],radius_jets=z));rad=turn.jets(exact(s))
    assert float(turn.coordinate(exact(s))[0].mid)>float(turn.pieces[-1]["start"].mid) and s<L
    z=4*F(s)/F(L)-3
    if z<0 or z>1:raise ValueError("Expected the active part of the original angular warp")
    e0=F(.45299999999999996)
    warp=e0*(1-z**3*(10-15*z+6*z*z))
    ep=-120*e0*z*z*(1-z)**2/F(L)
    epp=-960*e0*z*(1-z)*(1-2*z)/F(L)**2
    return d,R,W,rad,(warp,ep,epp)


def source(d):
    hx=float.fromhex
    co=np.array([hx(x) for x in d["x_odd_cos_hex"]+d["y_odd_sin_hex"]+[d["z_mean_hex"]]+d["z_even_cos_hex"]])
    return co,np.array(d["odd"]),np.array(d["even"])


def values(d,R,W,rad,warp,points,offset=0.):
    co,oo,ee=source(d);E=1+W*W;S=np.sqrt(E)
    r,rs,rss=[float(x.mid) for x in rad];e,ep,epp=map(float,warp)
    grid=2*np.pi*np.arange(points)/points
    speed=norm(evaluate(co,oo,ee,grid,1))
    fs=np.fft.rfft(speed)/points;mu=fs[0].real
    k=np.flatnonzero(abs(fs[1:])>mu*2e-17)+1
    t=grid+offset*2*np.pi/points;phi=t-e*np.sin(2*t)/2
    def calc(x):
        X,p,q,j,f=[evaluate(co,oo,ee,x,b) for b in range(5)]
        P=dot(p,p);h=np.sqrt(P);Pt=2*dot(p,q);Ptt=2*(dot(q,q)+dot(p,j))
        D=np.cross(p,q);Dt=np.cross(p,j);Dtt=np.cross(q,j)+np.cross(p,f)
        H=dot(D,D);Ht=2*dot(D,Dt);Htt=2*(dot(Dt,Dt)+dot(D,Dtt))
        tors=dot(D,j);tors1=dot(D,f);A=3*Pt*H-P*Ht;At=3*Ptt*H+2*Pt*Ht-P*Htt
        Q=E*mu**2*H-P**3;Qt=E*mu**2*Ht-3*P**2*Pt;sq=np.sqrt(Q)
        G=tors/sq-A/(2*Q);Gt=tors1/sq-tors*Qt/(2*Q*sq)+A*Qt/(2*Q**2)-At/(2*Q)
        factor=-S*mu*P*h/H;b=factor*G;bt=mu/h*factor*(Gt+G*(1.5*Pt/P-Ht/H))
        length=(r*r-R*R)/(R+np.sqrt(r*r+b*b*(r*r-R*R)))
        cs=(R+length)/r;sn=b*length/r;angle=np.arctan2(b*length,R+length)
        J=1+S*bt*(1-(R/r)/np.sqrt(1+(1-(R/r)**2)*b*b))/(1+b*b)
        trig=np.outer(x,k)
        arcl=x+(np.sin(trig)@(2*fs[k].real/k)+(np.cos(trig)-1)@(2*fs[k].imag/k))/mu
        T=mul(1/h,p);B=mul(1/np.sqrt(H),D);N=np.cross(B,T);kap=np.sqrt(H)/(P*h)
        aa=-1/(mu*kap);bb=-np.sqrt(E-aa**2);A0=mul(aa/S,N)+mul(bb/S,B);n=mul(bb/S,N)-mul(aa/S,B)
        ctr=np.array([0.,0.,co[2*len(oo)]]);Y=ctr+(R/mu)*(X-ctr)+mul(length*S,A0+mul(b,T))
        Yr=S*(mul(cs,A0)+mul(sn,T));Yp=r*(mul(-sn,A0)+mul(cs,T))
        C=mu*kap*bb/S;u0=cs+b*sn;v0=b*cs-sn
        Yrr=mul(C*E*v0*v0/(r*J*u0),n);Yrp=Yp/r-mul(C*S*v0/J,n);Ypp=-r*Yr/E+mul(C*r*u0/J,n)
        ps=-ep*np.sin(2*t)/2;pss=-epp*np.sin(2*t)/2
        ys=rs*Yr+mul(ps,Yp)
        yss=rs*rs*Yrr+mul(2*rs*ps,Yrp)+mul(ps*ps,Ypp)+rss*Yr+mul(pss,Yp)
        return (Y,ys,yss),arcl+S*angle,J*h/mu
    x=phi.copy()
    for _ in range(6):
        _,y,dy=calc(x);x-=(y-phi)/dy
    jets,y,dy=calc(x)
    return jets,t,dict(inverse_residual=float(np.max(np.abs(y-phi))),minimum_angular_derivative=float(dy.min()),mean_speed=float(mu))


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ("raw","fixed","physical","out"):p.add_argument("--"+name,type=Path,required=True)
    p.add_argument("--s",type=float,default=1.5949426040405668);p.add_argument("--order",type=int,default=387)
    p.add_argument("--grid",type=int,default=8192)
    a=p.parse_args();d,R,W,rad,warp=parameters(a.raw,a.fixed,a.physical,a.s)
    assert a.order%2==1 and a.grid>4*a.order and a.grid%4==0
    jets,theta,stats=values(d,R,W,rad,warp,a.grid)
    odd=np.arange(1,a.order+1,2);even=np.arange(2,a.order+2,2)
    co=np.array([project(v,odd,even) for v in jets])
    compare,ct,ind=values(d,R,W,rad,warp,a.grid//2,.237)
    peak=[float(np.max(norm(v-evaluate(z,odd,even,ct,0)))) for v,z in zip(compare,co)]
    path=a.out.with_suffix(".npz");tmp=path.with_suffix(".partial")
    with tmp.open("wb") as f:np.savez_compressed(f,odd=odd,even=even,jets=co,inner_end=a.s)
    tmp.replace(path)
    report=dict(source=sha(Path(__file__)),raw=sha(a.raw),fixed=sha(a.fixed),physical=sha(a.physical),
        arrays=sha(path),inner_end=a.s,order=a.order,grid=a.grid,center=stats,independent=ind,
        sample_only_difference_l2=peak,radius_derivative_centers=[float(x.mid) for x in rad],
        material_angular_warp=[str(v) for v in warp],scope="A finite numerical port definition. Its certified full-circle error requires the separate original-Fourier Wiener calculation.")
    a.out.write_text(json.dumps(report,indent=2)+"\n")
    print(report["arrays"],peak)

if __name__=="__main__":
    main()
