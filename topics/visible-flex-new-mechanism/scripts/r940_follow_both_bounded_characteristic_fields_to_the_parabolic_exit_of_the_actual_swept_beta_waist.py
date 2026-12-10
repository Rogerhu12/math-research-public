"""Characteristic integration with exact exchange at the parabolic endpoint. Complete physical frames and the position are recovered on every reached circle."""
import json,sys
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from r940_develop_one_complete_analytic_waist_split_position_with_a_literal_swept_rotation_on_the_beta_belt import Waist,theta_data,K,reprice
from r940_reconstruct_the_genuine_swept_beta_belt_by_integrating_the_angular_frame_and_differentiating_the_same_position import integral,der
def interpolation(v,x):
    i=np.floor(x).astype(np.int64);q=x-i;stencil=np.arange(-2,4);vv=v[(i[:,None]+stencil[None,:])%len(v)]
    val=0.
    for a in stencil:
        w=1.
        for b in stencil:
            if a!=b:w=w*(q-b)/(a-b)
        val+=w*vv[:,a+2]
    return np.clip(val,vv.min(axis=1),vv.max(axis=1))
def exchange(R,S,f):
    mean=(R+S)/2;gap=(R-S)*(.5*f);return mean+gap,mean-gap
def source(R,S,dt):
    def rhs(a,b):return -b*(1+a*a),-a*(1+b*b)
    a,b=rhs(R,S);d,e=rhs(R+dt/2*a,S+dt/2*b);f,g=rhs(R+dt/2*d,S+dt/2*e);i,j=rhs(R+dt*f,S+dt*g)
    return R+dt*(a+2*d+2*f+i)/6,S+dt*(b+2*e+2*g+j)/6
def advance(R,S,z,h,Jfun,ix,rho,K):
    D0=np.sqrt(max(0,-K(z)));D1=np.sqrt(max(0,-K(z+h)));Dm=np.sqrt(max(0,-K(z+h/2)));J,Jp,_=Jfun(z+h/2)
    a,b=exchange(R,S,Dm/D0);a,b=source(a,b,h*Jp/(2*J))
    scale=h*len(ix)/(2*np.pi*J);aa=interpolation(a,ix+.5*scale*b/rho);bb=interpolation(b,ix+.5*scale*a/rho)
    fa=interpolation(a,ix+scale*interpolation(bb/rho,ix+.5*scale*bb/rho))
    fb=interpolation(b,ix+scale*interpolation(aa/rho,ix+.5*scale*aa/rho))
    fa,fb=source(fa,fb,h*Jp/(2*J));gap=fa-fb
    if Dm<=0 or np.min(gap)<=0:return None
    k=2*Dm/gap;m=k*(fa+fb)/2;R1,S1=exchange(fa,fb,D1/Dm)
    return R1,S1,k,m
def rotate(T,V,N,m,b,h):
    om=np.hypot(m,b);sn=h*np.sinc(h*om/np.pi);cm=-.5*h*h*np.sinc(h*om/(2*np.pi))**2
    L=m[:,None]*T+b[:,None]*V;z=cm[:,None]*L-sn[:,None]*N
    return T+m[:,None]*z,V+b[:,None]*z,N+sn[:,None]*L+(cm*om*om)[:,None]*N
def solve(n,c,ws,out,kind):
    theta=np.arange(n)*2*np.pi/n;rho,dr,N,T=theta_data(theta,ws.d);T0=T.copy();V=np.tile([0.,0.,1.],(n,1));center=np.zeros(3);ix=np.arange(n)
    if kind=='constant-then-transverse':
        join=.42;width=1/8192;dep=join+width
        def curvature(z):return -.25*(1-(max(z-join,0)/width)**4)
        def ivp(lo,hi,y,step):
            return solve_ivp(lambda z,q:[q[1],-curvature(z)*q[0],np.sqrt(1-(ws.R*q[1])**2)],[lo,hi],y,dense_output=True,method='DOP853',rtol=2.3e-14,atol=1e-15,max_step=step)
        a=ivp(0,join,[1,0,0],.003);b=ivp(join,dep,a.y[:,-1],width/32)
        class Piecewise:
            def sol(self,z):return a.sol(z) if z<=join else b.sol(z)
        radial=Piecewise();grid=np.r_[np.linspace(0,join,c['radial_cells']+1),join+np.arange(1,7)*width/6];profile_meta=[.42,width,-.25,4]
    else:
        dep=.32;curvature=K
        radial=solve_ivp(lambda z,q:[q[1],-curvature(z)*q[0],np.sqrt(1-(ws.R*q[1])**2)],[0,dep],[1,0,0],dense_output=True,method='DOP853',rtol=2.3e-14,atol=1e-15,max_step=.003)
        grid=np.linspace(0,dep,c['radial_cells']+1);profile_meta=[.32,.52,6,.205,.04]
    nodes=np.unique(np.r_[grid,.002,.003]);D0=np.sqrt(-curvature(0));R=D0*rho;S=-R;k=1/rho;m=np.zeros(n);nn=curvature(0)/k;z=0.;stored=[];reached=[];count=0;failed=None;maxRs=0.;smallestk=1.;highest=0.
    for target in nodes:
        while z<target-1e-15:
            J=radial.sol(z)[0];v=np.maximum(abs(R),abs(S))/(J*rho);h=min(target-z,.003,c['cfl']*2*np.pi/(n*np.max(v)))
            # Step doubling computes the midpoint shape used in the SO(3) frame update.
            one=advance(R,S,z,h/2,radial.sol,ix,rho,curvature)
            if one is None:failed=dict(z=z,stage='midpoint',gap=float((R-S).min()));break
            Rm,Sm,km,mm=one;nm=(curvature(z+h/2)+mm*mm)/km
            two=advance(Rm,Sm,z+h/2,h/2,radial.sol,ix,rho,curvature)
            if two is None:failed=dict(z=z+h/2,stage='endpoint',gap=float((Rm-Sm).min()));break
            R,S,k,m=two;nn=(curvature(z+h)+m*m)/k;Th,Vh,Nh=rotate(T,V,N,mm,nm,h/2)
            center+=h*Vh.mean(axis=0);T,V,N=rotate(T,V,N,mm,nm,h);z+=h;count+=1
            maxRs=max(maxRs,abs(R).max(),abs(S).max());smallestk=min(smallestk,k.min());highest=max(highest,k.max(),abs(nn).max(),abs(m).max())
            if not np.all(np.isfinite(k)) or highest>40:failed=dict(z=z,stage='finite-shape',peak=float(highest));break
        if failed:break
        z=float(target);J,Jp,_=radial.sol(z);Kz=curvature(z);Tz=-m[:,None]*N;Nz=m[:,None]*T+nn[:,None]*V
        mz=der(nn)/(J*rho)-2*Jp/J*m;Tzz=-mz[:,None]*N-m[:,None]*Nz
        H=rho[:,None]*J*(T-T0);Hp=rho[:,None]*(Jp*(T-T0)+J*Tz);Hpp=rho[:,None]*(-Kz*J*(T-T0)+2*Jp*Tz+J*Tzz)
        stored.append(np.asarray([integral(H,center),integral(Hp,V.mean(axis=0)),integral(Hpp,(-nn[:,None]*N).mean(axis=0))]))
        reached.append(z);last=np.c_[k,m,T,V,N].copy()
        if len(stored)%8==1:print(json.dumps(dict(n=n,z=z,kmin=float(k.min()),peak_shape=float(highest),sup_r_s=float(maxRs))),flush=True)
    if failed:print(json.dumps(dict(n=n,stopped=failed,recovered=reached[-1])),flush=True)
    if len(reached)<2:return
    return reprice(n,ws,out,radial,np.asarray(reached),stored,last,count,failed,curvature,profile_meta)
def main():
    c=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True);w=Waist()
    for kind,resolutions in c['profiles'].items():
        dest=out/kind;dest.mkdir(exist_ok=True)
        for n in resolutions:solve(n,c,w,dest,kind)
if __name__=='__main__':main()
