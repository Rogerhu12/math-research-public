"""Jointly refine the actual tilt curve, spatial-center curve and material coordinates."""
import argparse
from fractions import Fraction
import importlib.util
from pathlib import Path

import numpy as np
from scipy.integrate import cumulative_trapezoid


def load(name):
    p=Path(__file__).with_name(name+'.py')
    s=importlib.util.spec_from_file_location(name,p)
    m=importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


M=load('3f95_strong_tilted_centers_minimax')
KEYS=('beta','center','frequency','tilt1','tilt2','center0','center1','center2')
ns=len(KEYS)


def specification(z):
    return {**{k:str(Fraction(float(v))) for k,v in zip(KEYS,z[-ns:])},'target':'1/2'}


def data_at(x,values,pi,cos,sin):
    b,amp,f,b1,b2,a0,a1,a2=values
    q=1-x
    core=b+x*(b1+x*b2)
    dc=b1+2*b2*x
    beta=q*q*q*core
    db=q*q*(q*dc-3*core)
    ddb=q*(6*core-6*q*dc+2*b2*q*q)
    angle=2*pi*f*x
    co,si=cos(angle),sin(angle)
    shift=amp*co+a0+x*(a1+x*a2)
    ds=-amp*2*pi*f*si+a1+2*x*a2
    w0=-3*x*q*q
    a=w0*shift
    ax=-3*q*(1-3*x)*shift+w0*ds
    return beta,db,ddb,a,ax,shift,co,si


def geometry(params):
    r=np.linspace(0,1,401)
    x=r*r
    beta,bx,bxx,a,ax,shift,_,_=data_at(x,params,np.pi,np.cos,np.sin)
    bp=2*r*bx;bpp=2*bx+4*x*bxx;w=r*bp
    ap=2*r*ax;ar=-3*r*(1-x)**2*shift
    def primitive(arr):
        val=cumulative_trapezoid(arr,r,initial=0.)
        return val-val[-1]
    cy=primitive(-a*np.sin(beta));cz=.66437213550388+primitive(a*np.cos(beta))
    j=150;held=0.
    for sign in (-1,1):
        yy=cy[j]+sign*r[j]*np.cos(beta[j]);zz=cz[j]+sign*r[j]*np.sin(beta[j])
        dy,dz=yy+cy,zz-cz
        held=max(held,np.hypot(r-abs(dy*np.cos(beta)-dz*np.sin(beta)),dy*np.sin(beta)+dz*np.cos(beta)).min())
    v=np.linspace(-1,1,65)
    rr,bb,bp,bpp,a,ap,ar,w,y,z=[arr[:,None] for arr in (r,beta,bp,bpp,a,ap,ar,w,cy,cz)]
    t=a+w*v
    N=np.sqrt(1+t*t)
    p=(ap+(2*bp+rr*bpp)*v+bp*t*t*v)/N**3
    q=bp*np.sqrt(1-v*v)/N**2
    s=(ar+bp*v)/N
    k=(abs(p+s)+np.hypot(p-s,2*q))/2
    cn=-y*np.sin(bb)+(z+.12)*np.cos(bb)
    ct=y*np.cos(bb)+(z+.12)*np.sin(bb)
    return float(held),float(np.max(k)),float(np.min((cn-t*(rr+ct*v))/N))


def values(mesh,z,with_jac):
    x,u,e,aa,hh=mesh
    c=z[:-ns];shape=z[-ns:]
    split=aa[0].shape[1]
    d,p,k=1+aa[0]@c[:split],1+aa[1]@c[:split],aa[2]@c[:split]
    du,q,l=hh[0]@c[split:],hh[1]@c[split:],1+hh[2]@c[split:]
    y,v=x*d*d,u+du
    _,bx,bxx,a,ax,shift,co,si=data_at(y,shape,np.pi,np.cos,np.sin)
    w=2*y*bx;ww0=-3*y*(1-y)**2
    t=a+w*np.cos(v);g=1+t*t
    residual=np.stack([(g*p*p+d*d*q*q)/e-1,(g*p*k+d*d*q*l)/np.sqrt(e),g*k*k+d*d*l*l-1])
    if not with_jac:return M.S.spectral(residual)
    my=2*t*(ax+(2*bx+2*y*bxx)*np.cos(v));mu=-2*t*w*np.sin(v)
    zero=np.zeros_like(y);dy=2*x*d
    f=np.sqrt(e)
    norm_p=p/f
    weights=((norm_p*norm_p,norm_p*k,k*k))
    eB=2*y*np.cos(v)
    dt=np.column_stack([2*ww0*np.cos(v),ww0*co,-ww0*shape[1]*2*np.pi*y*si,
                        eB*(1-y)**2*(1-4*y),eB*y*(1-y)**2*(2-5*y),
                        ww0,ww0*y,ww0*y*y])
    dm=2*t[:,None]*dt
    rows=[]
    factors=[((my*dy*p*p+2*d*q*q)/e,2*g*p/e,zero,mu*p*p/e,2*d*d*q/e,zero),
             ((my*dy*p*k+2*d*q*l)/f,g*k/f,g*p/f,mu*p*k/f,d*d*l/f,d*d*q/f),
             (my*dy*k*k+2*d*l*l,zero,2*g*k,mu*k*k,zero,2*d*d*l)]
    for component,(a0,a1,a2,h0,h1,h2) in enumerate(factors):
        rows.append(np.column_stack([a0[:,None]*aa[0]+a1[:,None]*aa[1]+a2[:,None]*aa[2],
                                    h0[:,None]*hh[0]+h1[:,None]*hh[1]+h2[:,None]*hh[2],
                                    weights[component][:,None]*dm]))
    return residual,np.array(rows)



def retract(z):
    # Correct the actual geometric inequality along a physical tilt parameter.
    # The joint linearized constraint is retained; this only repairs its second-order remainder.
    j=len(z)-ns
    def held_at(b):
        v=z[-ns:].copy()
        v[0]=b
        r=np.linspace(0,1,401)
        beta,_,_,a,_,_,_,_=data_at(r*r,v,np.pi,np.cos,np.sin)
        def integrate(g):
            c=cumulative_trapezoid(g,r,initial=0.)
            return c-c[-1]
        cy=integrate(-a*np.sin(beta));cz=integrate(a*np.cos(beta))
        w=150
        distances=[]
        for sign in (-1,1):
            yy=cy[w]+sign*r[w]*np.cos(beta[w])
            zz=cz[w]+sign*r[w]*np.sin(beta[w])
            dy,dz=yy+cy,zz-cz
            distances.append(np.hypot(r-abs(dy*np.cos(beta)-dz*np.sin(beta)),dy*np.sin(beta)+dz*np.cos(beta)).min())
        return max(distances)
    lower=z[j]
    if held_at(lower)>=.157:
        return z
    upper=min(.55,lower+.09)
    if held_at(upper)<.15702:
        return None
    for _ in range(26):
        middle=(lower+upper)/2
        if held_at(middle)>.15702: upper=middle
        else: lower=middle
    out=z.copy()
    out[j]=upper
    return out

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('parent',type=Path);ap.add_argument('out',type=Path)
    ap.add_argument('--degree',type=int,default=9);ap.add_argument('--modes',type=int,default=6)
    ap.add_argument('--steps',type=int,default=28)
    o=ap.parse_args()
    limits=np.array([[.18,.55],[.23,1.4],[.42,1.20],[-.55,.7],[-.7,.7],[-.7,.7],[-2.5,2.5],[-3.0,3.0]])
    M.run(o.parent,o.out,o.degree,o.modes,o.steps,(KEYS,values,geometry,specification,limits,retract))
