"""Full horizontal and normal spatial-center velocities on the same frozen material disk."""
import argparse
from fractions import Fraction
import importlib.util
from pathlib import Path
import numpy as np
from scipy.integrate import cumulative_trapezoid

p=Path(__file__).with_name('3f95_strong_tilted_profile_bvp.py')
sp=importlib.util.spec_from_file_location('profiles',p)
B=importlib.util.module_from_spec(sp);sp.loader.exec_module(B)
M=B.M
KEYS=B.KEYS+('lateral0','lateral1','lateral2')
ns=len(KEYS)


def lateral(x,par):
    k0,k1,k2=par[-3:]
    w=-3*x*(1-x)*(1-x)
    poly=k0+x*(k1+x*k2)
    return w*poly,-3*(1-x)*(1-3*x)*poly+w*(k1+2*x*k2)


def jets(mesh,z,jac=False):
    x,u,e,aa,hh=mesh
    shape=z[-ns:];c=z[:-ns];cut=aa[0].shape[1]
    d,p,k=1+aa[0]@c[:cut],1+aa[1]@c[:cut],aa[2]@c[:cut]
    theta=u+hh[0]@c[cut:];q=hh[1]@c[cut:];l=1+hh[2]@c[cut:]
    y=x*d*d;T0=np.cos(theta);T1=np.sin(theta)
    _,bx,bxx,a,ax,_,co,si=B.data_at(y,shape[:8],np.pi,np.cos,np.sin)
    h,hx=lateral(y,shape);w=2*y*bx
    t=a+w*T0;E=1+h*h+2*h*T0+t*t;F=-h*T1
    v=np.stack([p/np.sqrt(e),k]);vv=np.stack([d*q/np.sqrt(e),d*l])
    g1=E*v+F*vv;g2=F*v+vv
    pairs=((0,0),(0,1),(1,1))
    res=np.stack([v[i]*g1[j]+vv[i]*g2[j]-int(i==j) for i,j in pairs])
    if not jac:return M.S.spectral(res)
    E_y=2*(h+T0)*hx+2*t*(ax+(2*bx+2*y*bxx)*T0)
    E_u=-2*(h+t*w)*T1;F_y=-hx*T1;F_u=-h*T0
    base=-3*y*(1-y)**2
    eb=2*y*T0
    dt=np.column_stack([2*base*T0,base*co,-base*shape[1]*2*np.pi*y*si,
                        eb*(1-y)**2*(1-4*y),eb*y*(1-y)**2*(2-5*y),base,base*y,base*y*y])
    dh=np.column_stack([base,base*y,base*y*y]);J=[]
    for i,j in pairs:
        eweight=v[i]*v[j]
        fweight=v[i]*vv[j]+vv[i]*v[j]
        dE=eweight*(2*t)
        sh=np.column_stack([dE[:,None]*dt,(2*(h+T0)*eweight-T1*fweight)[:,None]*dh])
        dv=np.zeros_like(v);dv2=np.zeros_like(v)
        dv[i]+=g1[j];dv[j]+=g1[i];dv2[i]+=g2[j];dv2[j]+=g2[i]
        direct_d=dv2[0]*q/np.sqrt(e)+dv2[1]*l
        r0=direct_d+2*x*d*(eweight*E_y+fweight*F_y)
        r1=dv[0]/np.sqrt(e);r2=dv[1]
        t0=eweight*E_u+fweight*F_u;t1=dv2[0]*d/np.sqrt(e);t2=dv2[1]*d
        J.append(np.column_stack([r0[:,None]*aa[0]+r1[:,None]*aa[1]+r2[:,None]*aa[2],
                                  t0[:,None]*hh[0]+t1[:,None]*hh[1]+t2[:,None]*hh[2],sh]))
    return res,np.array(J)


def outline(params,only_held=False,n=400):
    r=np.linspace(0,1,n+1);x=r*r
    b,bx,bxx,a,ax,sh,_,_=B.data_at(x,params[:8],np.pi,np.cos,np.sin)
    h,hx=lateral(x,params)
    cb,sb=np.cos(b),np.sin(b)
    def primitive(g):
        f=cumulative_trapezoid(g,r,initial=0.)
        return f-f[-1]
    cy=primitive(h*cb-a*sb);cz=.66437213550388+primitive(h*sb+a*cb)
    j=3*n//8;held=0.
    for sign in (-1,1):
        yy=cy[j]+sign*r[j]*cb[j];zz=cz[j]+sign*r[j]*sb[j]
        dy,dz=yy+cy,zz-cz
        held=max(held,np.min(np.hypot(r-abs(dy*cb-dz*sb),dy*sb+dz*cb)))
    if only_held:return held
    bp=2*r*bx;bpp=2*bx+4*x*bxx;w=r*bp
    rp=-3*r*(1-x)**2*sh
    rr,bb,bp,bpp,a,ap,ar,w,c,cp,y,z=[v[:,None] for v in (r,b,bp,bpp,a,2*r*ax,rp,w,h,2*r*hx,cy,cz)]
    v=np.linspace(-1,1,65);cs=np.sqrt(1-v*v)
    d=1+c*v;t=a+w*v;N=np.hypot(d,t);kt=c*cs
    raw=d*(ap+bp*c+(2*bp+rr*bpp)*v)-t*v*(cp-bp*t)
    tur=ar+bp*v
    m=(raw-2*kt*d*bp*cs+kt*kt*tur)/N**3
    p=(d*bp*cs-kt*tur)/N**2
    q=tur/N
    k=(abs(m+q)+np.hypot(m-q,2*p))/2
    cn=-y*np.sin(bb)+(z+.12)*np.cos(bb);ct=y*np.cos(bb)+(z+.12)*np.sin(bb)
    support=(d*cn-t*(rr+ct*v))/N
    return float(held),float(np.max(k)),float(np.min(support))


def retract(z):
    j=len(z)-ns
    def held_at(b):
        v=z[-ns:].copy();v[0]=b
        return outline(v,True)
    lo=z[j]
    if held_at(lo)>=.157:return z
    hi=min(.68,lo+.10)
    if held_at(hi)<.15702:return None
    for _ in range(24):
        mid=(lo+hi)/2
        if held_at(mid)>.15702:hi=mid
        else:lo=mid
    out=z.copy();out[j]=hi
    return out


def spec(z):return {**{k:str(Fraction(float(v))) for k,v in zip(KEYS,z[-ns:])},'target':'1/2'}


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('parent',type=Path);ap.add_argument('out',type=Path)
    ap.add_argument('--degree',type=int,default=9);ap.add_argument('--modes',type=int,default=6)
    ap.add_argument('--steps',type=int,default=24);ap.add_argument('--fixture',action='store_true')
    o=ap.parse_args()
    limits=np.array([[.12,.68],[.15,1.7],[.2,1.4],[-1.,1.],[-1.,1.],[-1.,1.],[-3.,3.],[-3.,3.],[-1.6,1.6],[-3.,3.],[-3.,3.]])
    if o.fixture:
        import json
        d=json.loads(o.parent.read_text())
        z=M.unpack(d,o.degree,o.modes,KEYS);z[-3:]=[.13,-.21,.11]
        mesh=M.S.polynomial_basis(o.degree,o.modes,11,9,.28)
        r,j=jets(mesh,z,True)
        rng=np.random.default_rng(14256);dz=rng.normal(size=len(z));dz/=np.linalg.norm(dz)
        h=1e-5;rp=jets(mesh,z+h*dz,True)[0];rm=jets(mesh,z-h*dz,True)[0]
        err=np.max(abs((rp-rm)/(2*h)-np.einsum('csp,p->cs',j,dz)))
        assert err<5e-8
        print(json.dumps({'physical_jac_fd':float(err),'geometry':outline(z[-ns:])}))
    else:
        M.run(o.parent,o.out,o.degree,o.modes,o.steps,(KEYS,jets,outline,spec,limits,retract))
