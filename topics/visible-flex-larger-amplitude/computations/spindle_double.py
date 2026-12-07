#!/usr/bin/env python3
"""Complete h=0 double-spindle recipient, optional material-labelled OBJ and geodesic ports.

Requires numpy and scipy. The exact target family has free complement metric.
The separate C++ verifier bounds diameter, curvature and signed tube on all phases.
"""
import argparse
import json
import numpy as np
from scipy.special import ellipeinc, ellipkinc
from scipy.integrate import solve_ivp

A0 = 27 / 40
R = 23 / 20
RB = R + 1 / 1000
CUT, LENGTH, FRACTION, TURN, TAIL = -.095, .16, .18, .02, -1.75
XC = CUT - LENGTH
CENTER = np.array([XC, 0., 0.])

def smooth(t):
    t = np.clip(t, 0., 1.)
    return t**3 * (10 - 15*t + 6*t**2)

def primitive1(t):
    return t**3 * (1 - t/2)

def primitive2(t):
    return t**4 * (.25 - t/10)

def spindle(a, s, q):
    u = np.arcsin(np.sin(s)*np.sin(q))
    psi = np.arctan2(np.sin(s)*np.cos(q), np.cos(s))/a
    d = np.cos(u)
    return np.stack((a*d*np.cos(psi), a*d*np.sin(psi), ellipeinc(u,a*a)),axis=-1)

def north_jet(a, s, q):
    u = np.arcsin(np.sin(s)*np.sin(q)); d = np.cos(u)
    psi = np.arctan2(np.sin(s)*np.cos(q),np.cos(s))/a
    e = np.sqrt(1-a*a*np.sin(u)**2)
    su = np.array([-a*np.sin(u)*np.cos(psi), -a*np.sin(u)*np.sin(psi), e])
    sf = np.array([-d*np.sin(psi),d*np.cos(psi),0.])
    return su*(np.cos(s)*np.sin(q)/d)+sf*np.cos(q)/d**2

def vfield(x):
    z = np.abs(x-XC); sign = np.sign(x-XC); t=z/LENGTH
    v = np.clip((t-(1-FRACTION))/FRACTION,0.,1.)
    k=(-2*CUT/LENGTH+FRACTION)/(1-FRACTION/2)
    v0=CUT**2+LENGTH**2*(k/2-(2+k)*FRACTION**2*primitive2(1))
    t=np.minimum(t,1.)
    y=v0+LENGTH**2*(-k*t*t/2+(2+k)*FRACTION**2*primitive2(v))
    d=LENGTH*(-k*t+(2+k)*FRACTION*primitive1(v))
    dd=-k+(2+k)*v*v*(3-2*v)
    direct=z>=LENGTH; act=XC+z
    return np.where(direct,act**2,y), sign*np.where(direct,2*act,d), np.where(direct,2.,dd)

def inv_ellipe(z,a):
    u=np.array(z,dtype=float)
    for _ in range(5):
        u -= (ellipeinc(u,a*a)-z)/np.sqrt(1-a*a*np.sin(u)**2)
    return u

def center_data(a,u):
    s,c=np.sin(u),np.cos(u); e2=1-a*a*s*s
    return a*a*c*c,-2*a*a*c*s/np.sqrt(e2),-2*a*a*((c*c-s*s)/e2+a*a*c*c*s*s/e2**2)

def qfield(z,a):
    za=np.abs(z); zr=ellipeinc(RB,a*a)
    u=inv_ellipe(np.minimum(za,zr),a)
    q0,qp0,qpp0=center_data(a,RB)
    h=np.maximum(0.,za-zr); t=np.minimum(1.,h/TURN); s=t*TURN
    d=TAIL-qpp0; q=q0+qp0*s+qpp0*s*s/2+d*TURN**2*primitive2(t)
    qp=qp0+qpp0*s+d*TURN*primitive1(t); qpp=qpp0+d*t*t*(3-2*t)
    f=np.maximum(0.,h-TURN); q+=qp*f+TAIL*f*f/2; qp+=TAIL*f
    a0,a1,a2=center_data(a,u)
    return np.where(za<=zr,a0,q), np.sign(z)*np.where(za<=zr,a1,qp), np.where(za<=zr,a2,qpp)

def level(x,a):
    return vfield(x[...,0])[0]+x[...,1]**2-qfield(x[...,2],a)[0]

def ray(omega,a):
    lo=np.zeros(omega.shape[:-1]); hi=np.full_like(lo,2.)
    for _ in range(44):
        mid=(lo+hi)/2; x=CENTER+mid[...,None]*omega
        mask=level(x,a)<0
        lo=np.where(mask,mid,lo); hi=np.where(mask,hi,mid)
    return CENTER+(0.5*(lo+hi))[...,None]*omega

def directions(x):
    u=x-CENTER
    return u/np.linalg.norm(u,axis=-1,keepdims=True)

def labels(x,a):
    side=np.where(x[:,0]>=XC,1.,-1.)
    xx=XC+np.abs(x[:,0]-XC); zz=x[:,2]
    zr=ellipeinc(RB,a*a); ok=(xx>=CUT-1e-12)&(np.abs(zz)<=zr+1e-12)
    u=inv_ellipe(np.clip(zz,-zr,zr),a)
    phi=a*np.arctan2(x[:,1],xx)
    s=np.arccos(np.clip(np.cos(u)*np.cos(phi),-1.,1.))
    q=np.arctan2(np.sin(u),np.cos(u)*np.sin(phi))
    ok &= (s<=RB) & (np.abs(xx*xx+x[:,1]**2-a*a*np.cos(u)**2)<1e-8)
    return side,ok,u,phi,s,q

def signed_spindle(a,s,q,side):
    x=spindle(a,s,q); x[:,0]=XC+side*(x[:,0]-XC); return x

def velocity(omega,a):
    x=ray(omega,a); side,ok,u,phi,s,_=labels(x,a)
    psi=phi/a; d=np.cos(u)
    da=np.stack((side*d*(np.cos(psi)+psi*np.sin(psi)),d*(np.sin(psi)-psi*np.cos(psi)),(ellipeinc(u,a*a)-ellipkinc(u,a*a))/a),axis=-1)
    cut=1-smooth((s-(R+.00055))/.00035)
    v=da-omega*np.sum(da*omega,axis=1)[:,None]
    return v*(ok*cut/np.linalg.norm(x-CENTER,axis=1))[:,None]

def material(omega,t):
    a=A0+t/4096; x=ray(omega,A0)
    side,ok,u,phi,s,q=labels(x,A0)
    spin=(np.pi/2)*smooth(4*t)*(1-smooth((s-R)/.00040))
    moved=ok & (s<R+.0004)
    if np.any(moved):
        x[moved]=signed_spindle(A0,s[moved],q[moved]+spin[moved],side[moved])
    o=directions(x); xout=ray(o,a)
    exact=ok & (s<=R+.00055)
    if np.any(exact):
        xout[exact]=signed_spindle(a,s[exact],q[exact]+spin[exact],side[exact])
    # A moving support may sweep over a direction initially outside it.
    # Integrate the complementary material labels through the full parameter interval.
    transit=(~exact) & (a!=A0)
    if np.any(transit):
        unit=lambda u:u/np.linalg.norm(u,axis=1,keepdims=True)
        u=o[transit].copy(); h=(a-A0)/12
        for i in range(12):
            ai=A0+i*h; k1=velocity(u,ai); k2=velocity(unit(u+h*k1/2),ai+h/2)
            k3=velocity(unit(u+h*k2/2),ai+h/2); k4=velocity(unit(u+h*k3),ai+h)
            u=unit(u+h*(k1+2*k2+2*k3+k4)/6)
        xout[transit]=ray(u,a)
    return xout

def obj(path,t,nr,nq):
    q=2*np.pi*np.arange(nq)/nq
    rings=[]
    for i in range(1,nr):
        b=np.pi*i/nr
        rings.append(np.stack((np.full(nq,np.cos(b)),np.sin(b)*np.cos(q),np.sin(b)*np.sin(q)),axis=-1))
    omega=np.concatenate(([[1.,0.,0.]],*rings,[[-1.,0.,0.]])); v=material(omega,t)
    with open(path,'w',encoding='ascii') as fp:
        for p in v: fp.write('v %.10g %.10g %.10g\n'%tuple(p))
        for j in range(nq): fp.write('f %d %d %d\n'%(1,2+j,2+(j+1)%nq))
        for i in range(nr-2):
            for j in range(nq):
                b=2+i*nq+j; c=2+i*nq+(j+1)%nq
                fp.write('f %d %d %d\n'%(b,b+nq,c+nq)); fp.write('f %d %d %d\n'%(b,c+nq,c))
        for j in range(nq): fp.write('f %d %d %d\n'%(len(v),2+(nr-2)*nq+(j+1)%nq,2+(nr-2)*nq+j))
    return len(v),float(np.max(np.abs(level(v,A0+t/4096))))

def geodesic(a,q):
    x=spindle(a,R,q); tangent=north_jet(a,R,q)
    def rhs(s,y):
        x=y[:3]; u=y[3:]; vv,vp,vpp=vfield(x[0]); qq,qp,qpp=qfield(x[2],a)
        g=np.array([vp,2*x[1],-qp]); h=np.array([vpp,2.,-qpp])
        return np.r_[u,-g*(h@(u*u))/(g@g)]
    def waist(s,y):return y[0]-XC
    waist.terminal=True; waist.direction=-1
    sol=solve_ivp(rhs,(0,3.),np.r_[x,tangent],events=waist,rtol=2e-9,atol=2e-11,max_step=.025,method='DOP853')
    if not len(sol.t_events[0]):return {'q':q,'arrived':False}
    y=sol.y_events[0][0]
    return {'q':q,'arrived':True,'arclength':float(sol.t_events[0][0]),'xyz':y[:3].tolist(),'unit_tangent':y[3:].tolist(),'normal_exit_error':float(np.linalg.norm(y[3:]+[1,0,0])),'level_error':float(abs(level(y[:3],a)))}

def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('--phase',type=float,default=0.);p.add_argument('--obj')
    p.add_argument('--rings',type=int,default=48);p.add_argument('--angles',type=int,default=96);p.add_argument('--geodesics',type=int,default=0)
    args=p.parse_args()
    if not 0<=args.phase<=1:raise ValueError('phase must be in [0,1]')
    record={'phase':args.phase,'a':A0+args.phase/4096,'xc':XC,'cap_radius':R,'protected_radius':RB}
    if args.obj:record['mesh_vertices'],record['max_level_residual']=obj(args.obj,args.phase,args.rings,args.angles)
    if args.geodesics:record['geodesic_returns']=[geodesic(record['a'],q) for q in np.linspace(0,np.pi/2,args.geodesics)]
    print(json.dumps(record,indent=2))
if __name__=='__main__':main()
