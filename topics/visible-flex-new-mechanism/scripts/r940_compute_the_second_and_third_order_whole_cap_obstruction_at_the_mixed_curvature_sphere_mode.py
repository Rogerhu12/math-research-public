"""Compute the material second- and third-order matching equations on the entire two-cap sphere.

The prescribed metric, the half-length and the reflection plane stay fixed at
each nonlinear order. Each positive cap uses its full regular-pole condition.
"""
import argparse,json
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq

MODE=3
def solve(fun,a,b,x):
    result=solve_ivp(fun,(a,b),np.atleast_1d(x),method='DOP853',rtol=2.e-11,atol=4.e-14,dense_output=True)
    if not result.success:raise ValueError(result.message)
    return result.sol

def belt_base(L):
    def rad(s):return np.pi/2+(L/np.pi)*np.sin(np.pi*s/L)
    def n(s):return np.cos(np.pi*s/L)
    radius=solve(lambda t,y:np.array([np.cos(rad(t))]),0.,L,[1.])
    return lambda s:(rad(s),radius(s)[0],n(s))

def homogeneous(m,base,a,b):
    def fun(s,y):
        alpha,P,n=base(s);sn=np.sin(alpha)
        return [m*P*n*y[1]/sn**2,m*sn*y[0]/P**2]
    return solve(fun,a,b,[1.,1.])

def sphere_base(s):return s,np.sin(s),np.ones_like(s)
def rootfun(L):return homogeneous(MODE,belt_base(L),0,L)(L)[0]
def angles(x,t,base):
    alpha,P,n=base(x)
    er=np.stack([np.cos(t),np.sin(t),np.zeros(len(t))],axis=-1)[None,:,:]
    et=np.stack([-np.sin(t),np.cos(t),np.zeros(len(t))],axis=-1)[None,:,:]
    ez=np.array([0.,0.,1.])
    ca=np.cos(alpha)[:,None,None];sa=np.sin(alpha)[:,None,None]
    return ca*er-sa*ez,et,sa*er+ca*ez
def positions(x,t,base,m,u,v,angular_strain):
    alpha,P,n=base(x);sa=np.sin(alpha);pprime=np.cos(alpha)
    A=sa*u;B=P*v;C=(angular_strain/P-m*B-pprime*A)/sa
    E,H,N=angles(x,t,base)
    return (A[:,None,None]*E+C[:,None,None]*N)*np.cos(m*t)[None,:,None]+B[:,None,None]*H*np.sin(m*t)[None,:,None]
def derivatives(x,Y):
    mer=CubicSpline(x,Y)(x,1)
    freq=np.fft.fftfreq(Y.shape[1],d=1/Y.shape[1])
    angular=np.fft.ifft(np.fft.fft(Y,axis=1)*(1j*freq)[None,:,None],axis=1).real
    return mer,angular
def dot(a,b):return np.sum(a*b,axis=-1)
def force(x,t,base,m,first,other=None):
    a,b=first
    if other is None:
        raw=[-.5*dot(a,a),-.5*dot(a,b),-.5*dot(b,b)]
    else:
        c,d=other;raw=[-dot(a,c),-.5*(dot(a,d)+dot(b,c)),-dot(b,d)]
    co=np.cos(m*t);si=np.sin(m*t);factor=1 if m==0 else 2
    vals=np.stack([factor*np.mean(raw[0]*co[None,:],axis=1),
                   factor*np.mean(raw[1]*si[None,:],axis=1),
                   factor*np.mean(raw[2]*co[None,:],axis=1)])
    al,P,n=base(x);sn=np.sin(al)
    f=vals[0]/sn-n*vals[2]/(P*sn**2);g=2*vals[1]/P**2
    return CubicSpline(x,np.stack([f,g],axis=1)),vals[2]
def forced_belt(m,L,base,fg,start):
    def fun(s,y):
        al,P,n=base(s);sn=np.sin(al);a,b=fg(s)
        return [m*P*n*y[1]/sn**2+a,m*sn*y[0]/P**2+b]
    return solve(fun,0,L,start)

def regular_difference(m,fc,lo,hi):
    def minus(s,z):
        a,b=fc(s);return [-m*z[0]/np.sin(s)+a-b]
    return solve(minus,lo,hi,[0.])

def second_mode(m,x,z,t,L,base,dc,db):
    fc,hc=force(x,t,sphere_base,m,dc);fb,hb=force(z,t,base,m,db)
    if m==0:
        tmp=forced_belt(0,L,base,fb,[0,0])
        start=np.array([-tmp(L)[0],0.])
        us=solve(lambda s,q:[fc(s)[0]],x[-1],x[0],start[:1])(x)[0]
        vs=np.zeros_like(us);den=1.
    else:
        df=regular_difference(m,fc,x[0],x[-1]);D=df(x[-1])[0]
        particular=forced_belt(m,L,base,fb,[D/2,-D/2])
        hm=homogeneous(m,base,0.,L);den=hm(L)[0]
        amplitude=-particular(L)[0]/den
        start=np.array([D/2+amplitude,-D/2+amplitude])
        def plus(s,q):
            a,b=fc(s);return [m*q[0]/np.sin(s)+a+b]
        sm=solve(plus,x[-1],x[0],[sum(start)])(x)[0];dm=df(x)[0]
        us=(sm+dm)/2;vs=(sm-dm)/2
    ub,vb=forced_belt(m,L,base,fb,start)(z)
    return (positions(x,t,sphere_base,m,us,vs,hc),
            positions(z,t,base,m,ub,vb,hb),
            dict(mode=m,start=start.tolist(),mid=[float(ub[-1]),float(vb[-1])],homogeneous_mid_U=float(den)))
def strain_error(x,t,base,first,second):
    E,H,N=angles(x,t,base);al,P,n=base(x);a,b=first;c,d=second
    return float(max(np.abs(dot(E,c)+.5*dot(a,a)).max(),
                     np.abs(dot(E,d)+P[:,None]*dot(H,c)+dot(a,b)).max(),
                     np.abs(P[:,None]*dot(H,d)+.5*dot(b,b)).max()))

def calculation(n,L,out,extent):
    # The omitted cap goes only from the pole to lo. In the regular difference
    # equation for positive degree the propagated initial error decays as tan(s/2)^(-m).
    lo=extent;hi=np.pi/2;t=2*np.pi*np.arange(48)/48
    x=np.linspace(lo,hi,n+1);z=np.linspace(0.,L,n+1);base=belt_base(L)
    rs=np.tan(x/2)**MODE
    Vc=positions(x,t,sphere_base,MODE,rs,rs,np.zeros_like(x))
    u,v=homogeneous(MODE,base,0.,L)(z)
    Vb=positions(z,t,base,MODE,u,v,np.zeros_like(z))
    dc=derivatives(x,Vc);db=derivatives(z,Vb)
    Wc=np.zeros_like(Vc);Wb=np.zeros_like(Vb);second=[]
    for m in (0,6):
        cap,belt,r=second_mode(m,x,z,t,L,base,dc,db)
        Wc+=cap;Wb+=belt;second.append(r)
    wc=derivatives(x,Wc);wb=derivatives(z,Wb)
    fc,hc=force(x,t,sphere_base,MODE,dc,wc);fb,hb=force(z,t,base,MODE,db,wb)
    D=regular_difference(MODE,fc,lo,hi)(hi)[0]
    mid=forced_belt(MODE,L,base,fb,[D/2,-D/2])(L)
    cap_err=strain_error(x,t,sphere_base,dc,wc);belt_err=strain_error(z,t,base,db,wb)
    row=dict(n=n,north_pole_cut=lo,half_length=L,homogeneous_mid_U=float(u[-1]),regular_cubic_cap_D=float(D),
             forced_cubic_mid_U=float(mid[0]),forced_cubic_mid_W=float(mid[1]),order2=second,
             order2_cap_belt_position_join=float(np.max(abs(Wc[-1]-Wb[0]))),
             order2_cap_belt_merivative_join=float(np.max(abs(wc[0][-1]-wb[0][0]))),
             order2_maximum_metric_coefficient_error=[cap_err,belt_err],
             northern_unforced_mode_range=[float(rs.min()),float(rs.max())])
    np.savez_compressed(out/f'matched-sphere-n{n}.npz',north_s=x,belt_s=z,u=t,north_first=Vc,belt_first=Vb,
                        north_second=Wc,belt_second=Wb,north_cubic_rhs=fc(x),belt_cubic_rhs=fb(z),row=json.dumps(row))
    return row
def main(out):
    out.mkdir(parents=True,exist_ok=True);L=brentq(rootfun,.6,.62,xtol=7.e-15)
    rows=[]
    for n,lo in [(320,.004),(640,.002),(1280,.001)]:
        row=calculation(n,L,out,lo);rows.append(row);print('ACTUAL_SPHERE_ORDER_THREE',json.dumps(row),flush=True)
        (out/'cubic-convergence.json').write_text(json.dumps(rows,indent=2))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);main(p.parse_args().out)
