"""Evaluate all six Cartesian jets of the exact ruled cone in the numerical shoulder's original material atlas."""
import argparse,json
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
from arc_port_jet import arclength_inverse,evaluate,sha,dot,norm,multiply,project
from readback_closed_step import eval_field
from smallcut_c2_representative import SharedJetQuintic
from true_profile import TrueTurns,low,high,v

def outer_frame(c,odd,even,R,W,theta):
    E=1+W*W
    psi,mu,_=arclength_inverse(c,odd,even,theta)
    G,p,q,j=[evaluate(c,odd,even,psi,i) for i in range(4)]
    speed=norm(p);D=np.cross(p,q);Dmag=norm(D);T=multiply(1/speed,p);B=multiply(1/Dmag,D);N=np.cross(B,T)
    curvature=Dmag/speed**3;tau=dot(D,j)/Dmag**2
    kp=curvature*(dot(D,np.cross(p,j))/Dmag**2-3*dot(p,q)/speed**2)
    a=-1/(mu*curvature);bf=-np.sqrt(E-a*a);at=kp/(speed*curvature**2);bt=-a*at/bf
    V=multiply(a,N)+multiply(bf,B);A=V/np.sqrt(E);n=(multiply(bf,N)-multiply(a,B))/np.sqrt(E)
    Vtheta=T+multiply(at-bf*mu*tau,N)+multiply(bt+a*mu*tau,B)
    C0=mu*curvature*bf/np.sqrt(E);M=dot(n,Vtheta);b=-M/(np.sqrt(E)*C0)
    center=np.array([0.,0.,c[2*len(odd)]]);X=center+R/mu*(G-center)
    return X,A,T,n,b,C0

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('initial','shoulder','fixed','field','cone','out'):p.add_argument('--'+key,type=Path,required=True)
    p.add_argument('--samples',type=int,default=2048);a=p.parse_args();cert=json.loads(a.cone.read_bytes())
    assert cert['shoulder']==sha(a.initial) and cert['physical_meridian']==sha(a.fixed)
    with np.load(a.initial) as z:c=z['jets'][0,:,-1];odd=z['odd'];even=z['even']
    with np.load(a.field) as z:R=z['R'].item();W=z['W'].item()
    with np.load(a.shoulder) as z:
        k=z['knots'];end=k[-1];warp=z['chart_warp'].item();rep=SharedJetQuintic(k,z['jets']);physical=TrueTurns(json.loads(a.fixed.read_bytes()),z)
        oo,ee=z['odd'],z['even'];width=z['lift_width'].item()
    E=1+W*W;tt=np.arange(a.samples)*2*np.pi/a.samples;ns=len(tt)
    X,A,T,n,b,C0=outer_frame(c,odd,even,R,W,tt)
    bp=np.fft.irfft(1j*np.arange(ns//2+1)*np.fft.rfft(b),ns)
    curve=physical.pieces[-1];start=float(curve['start'].mid)
    initial=brentq(lambda s:float(physical.coordinate(v(s))[0].mid)-start,end-.6,end,xtol=5e-15)
    out=[];numbers=['X','Xs','Xt','Xss','Xst','Xtt']
    for s in np.r_[end,1.86,1.80,1.74,1.68,1.62,initial]:
        assert s>width; r,rp,rpp=[float(x.mid) for x in physical.jets(v(s))]
        if s==end:r=R
        u=R/r;dtheta=np.arctan(b)-np.arcsin(u*b/np.sqrt(1+b*b));ci=np.cos(dtheta);si=np.sin(dtheta)
        J=1+np.sqrt(E)*(1-u/np.sqrt(1+(1-u*u)*b*b))/(1+b*b)*bp
        t=(r*r-R*R)/(R+np.sqrt(R*R+(1+b*b)*(r*r-R*R)))
        Y=X+multiply(t*np.sqrt(E),A+multiply(b,T));Yr=np.sqrt(E)*(multiply(ci,A)+multiply(si,T));Yp=r*(multiply(ci,T)-multiply(si,A))
        h=np.sqrt(1+b*b);kr=C0*(1+b*b)/(r*J*(ci+b*si));qr=np.sqrt(E)*(si-b*ci)/h;qt=r*(ci+b*si)/h
        Yrr=multiply(kr*qr*qr,n);Yrp=Yp/r+multiply(kr*qr*qt,n);Ypp=-r/E*Yr+multiply(kr*qt*qt,n)
        z=np.clip(4*s/end-3,0,1);w=warp*(1-z**3*(10-15*z+6*z*z));wp=-120*warp*z**2*(1-z)**2/end;wpp=-960*warp*z*(1-z)*(1-2*z)/end**2
        phi=tt+np.sqrt(E)*dtheta;psi=phi.copy()
        for _ in range(5):psi-=(psi-.5*w*np.sin(2*psi)-phi)/(1-w*np.cos(2*psi))
        ps=-.5*wp*np.sin(2*psi);pt=1-w*np.cos(2*psi);pss=-.5*wpp*np.sin(2*psi);pst=-wp*np.cos(2*psi);ptt=2*w*np.sin(2*psi)
        K=[Y,rp*Yr+multiply(ps,Yp),multiply(pt,Yp),rp*rp*Yrr+multiply(2*rp*ps,Yrp)+multiply(ps*ps,Ypp)+rpp*Yr+multiply(pss,Yp),
           multiply(rp*pt,Yrp)+multiply(ps*pt,Ypp)+multiply(pst,Yp),multiply(pt*pt,Ypp)+multiply(ptt,Yp)]
        Kold=[eval_field(rep,np.array([s]),i,psi,oo,ee,False,j)[:,0] for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]
        err={name:float(norm(x-y).max()) for name,x,y in zip(numbers,K,Kold)}
        gx=[dot(Yr,Yr)-E,dot(Yr,Yp),dot(Yp,Yp)-r*r]
        out.append(dict(s=float(s),r=r,cartesian=err,metric=max(float(np.max(abs(x))) for x in gx),material_inverse=float(np.max(abs(psi-.5*w*np.sin(2*psi)-phi)))))
    result=dict(source=sha(Path(__file__)),cone=sha(a.cone),field=sha(a.field),original=sha(a.initial),shoulder=sha(a.shoulder),fixed=sha(a.fixed),
                samples=ns,rows=out,scope='Direct signed field evaluation in a common material atlas and placement. This area is numerical; the separate source cone certificate is continuous.')
    a.out.write_text(json.dumps(result,indent=2)+'\n');print([(q['s'],q['cartesian']) for q in [out[0],out[-1]]])
if __name__=='__main__':main()
