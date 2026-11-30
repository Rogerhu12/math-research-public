"""Physical six jets and a fixed 48-phase metric for the complete six-packet inlay.

The field uses the exact quotient of the closure integrals. The evaluator uses
composite Gauss-Legendre integration on the actual pulse-polynomial intervals.
Rows outside the active rectangle are the original material plane.
"""
from functools import lru_cache
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np
from numpy.polynomial import legendre as leg


WIDTH=.010
THETA=.0415
FLAT=.108
END=.374
LENGTH=END-FLAT
J=2877/12500
H_CENTER=WIDTH/2
FROZEN_PHASES=np.pi*np.arange(48)/48
P_KNOTS=np.array([0.,.47*.04,.47*(1-.04),.47,1-.47,1-.47*(1-.04),1-.47*.04,1.])
Y_KNOTS=np.unique(np.r_[np.concatenate([(-j-P_KNOTS)*WIDTH for j in range(3)]),
                          np.concatenate([(j+P_KNOTS)*WIDTH for j in range(3)])])


def _pulse(s):
    v=np.clip(np.minimum(s,1-s)/.47,0,1);z=v/.04;zr=(1-v)/.04
    value=np.where(v<.04,.04*z**3*(1-.5*z),
                   np.where(v>.96,.96-.04*zr**3*(1-.5*zr),v-.02))/.96
    speed=np.where(v<.04,z*z*(3-2*z),
                   np.where(v>.96,zr*zr*(3-2*zr),1))/(.47*.96)
    return value,speed*np.where(s<.5,1.,-1.)


def _taper(x):
    e=.04;sub=np.clip((np.abs(x)-FLAT)/LENGTH,0,1)
    intervals=[(0,e,[0,0,3/e**2,-2/e**3]),(e,.5-e,[1]),
               (.5-e,.5+e,[1,0,-1.5/e**2,.5/e**3]),(.5+e,1-e,[-1]),
               (1-e,1,[-1,0,3/e**2,-2/e**3])]
    v=z=0.;out=np.zeros((4,len(x)))
    for lo,hi,c in intervals:
        q=np.array(c,float);ic=np.polynomial.polynomial.polyint(q,k=[v])
        iic=np.polynomial.polynomial.polyint(ic,k=[z]);where=(sub>=lo)&(sub<=hi)
        t=sub[where]-lo
        val=np.polynomial.polynomial.polyval
        out[:,where]=[1-val(t,iic)/J,-val(t,ic)/(J*LENGTH)*np.sign(x[where]),
                      -val(t,q)/(J*LENGTH**2),
                      -val(t,np.polynomial.polynomial.polyder(q))/(J*LENGTH**3)*np.sign(x[where])]
        v=val(hi-lo,ic);z=val(hi-lo,iic)
    out[:,np.abs(x)<=FLAT]=np.array([[1],[0],[0],[0]])
    out[:,np.abs(x)>=END]=0
    return out


@lru_cache(maxsize=8)
def _integration(order):
    if order<4 or order>40:raise ValueError("quadrature order must be between 4 and 40")
    nodes,weights=leg.leggauss(order)
    V=leg.legvander(nodes,order-1)
    primitives=[]
    for j in range(order):
        c=np.zeros(order);c[j]=1
        integ=leg.legint(c)
        primitives.append(leg.legval(nodes,integ)-leg.legval(-1.,integ))
    partial=np.linalg.solve(V.T,np.array(primitives)).T
    p=[];w=[]
    for lo,hi in zip(P_KNOTS[:-1],P_KNOTS[1:]):
        s=(hi+lo)/2+(hi-lo)*nodes/2;p.extend(_pulse(s)[0]);w.extend((hi-lo)*weights/2)
    return nodes,weights,partial,np.array(p),np.array(w)


def _compensator(a,t,quad):
    _,_,_,p,weights=quad
    v=THETA*np.cos(t+2*np.pi*np.arange(3)/3)[:,None]*p[None,:]
    q=4*p*(1-p);v=v.ravel();w=np.tile(weights,3)/3;qw=np.tile(q,3)*w
    delta=a[:,None]*v;si=np.sin(delta);co=np.cos(delta)
    # The positive numerator at small amplitude avoids cancellation.
    n=[(2*np.sin(delta/2)**2)@w,(si*v)@w,(co*v**2)@w,(-si*v**3)@w]
    d=[co@qw,(-si*v)@qw,(-co*v**2)@qw,(si*v**3)@qw]
    b=n[0]/d[0];b1=(n[1]-b*d[1])/d[0]
    b2=(n[2]-b*d[2]-2*b1*d[1])/d[0]
    b3=(n[3]-b*d[3]-3*b1*d[2]-3*b2*d[1])/d[0]
    return np.column_stack((b,b1,b2,b3))


def _force(y,a,t,bs):
    loc=np.minimum(np.abs(y)/WIDTH,3)
    num=np.minimum(np.floor(loc).astype(int),2)
    p,dp=_pulse(loc-num);q=4*p*(1-p)
    c=THETA*np.cos(t+2*np.pi*num/3);v=c*p*np.sign(y)
    delta=a[:,None]*v;co=np.cos(delta);si=np.sin(delta)
    d=a[:,None]*c*dp/WIDTH;qy=4*(1-2*p)*dp*np.sign(y)/WIDTH
    b,b1,b2,b3=bs.T[:,:,None];L=1+b*q;A=b1*q;B=b2*q;C=b3*q
    return np.stack((L*co,L*si,A*co-L*v*si,A*si+L*v*co,
                     (B-L*v*v)*co-2*A*v*si,(B-L*v*v)*si+2*A*v*co,
                     (C-3*A*v*v)*co-(3*B*v-L*v**3)*si,
                     (C-3*A*v*v)*si+(3*B*v-L*v**3)*co,
                     b*qy*co-L*d*si,b*qy*si+L*d*co),axis=-1)


def _Q(g,f):
    pair=lambda i,j:g[...,i]*f[...,j]+g[...,i+1]*f[...,j+1]
    return np.stack((pair(2,0),pair(4,0)+pair(2,2),
                     pair(6,0)+2*pair(4,2)+pair(2,4)),axis=-1)


def _fill(x,ap,app,appp,g,q,f):
    Y,Z,Ya,Za,Yaa,Zaa=g.T[:6]
    Yy,Zy,Yay,Zay,_,_,_,_,Yyy,Zyy=f.T
    B,Ba,Baa=q.T
    By=Ya*Yy+Za*Zy
    Bay=Yaa*Yy+Zaa*Zy+Ya*Yay+Za*Zay
    Byy=Yay*Yy+Zay*Zy+Ya*Yyy+Za*Zyy
    vec=lambda *a:np.stack(a,axis=-1)
    return (vec(x-ap*B,Y,Z),
            vec(1-app*B-ap*ap*Ba,ap*Ya,ap*Za),
            vec(-ap*By,Yy,Zy),
            vec(-appp*B-3*ap*app*Ba-ap**3*Baa,app*Ya+ap**2*Yaa,app*Za+ap**2*Zaa),
            vec(-app*By-ap**2*Bay,ap*Yay,ap*Zay),
            vec(-ap*Byy,Yyy,Zyy))


def _one(x,y,t,order):
    quad=_integration(order);nodes,weights,partial,_,_=quad
    a,ap,app,appp=_taper(x);bs=_compensator(a,t,quad)
    shape=(len(x),len(y),3)
    out=tuple(np.zeros(shape) for _ in range(6))
    out[0][:,:,0]=x[:,None];out[0][:,:,1]=y;out[1][:,:,0]=1;out[2][:,:,1]=1
    ys,reverse=np.unique(y,return_inverse=True)
    # The physical endpoint jets are exactly the undeformed plane.
    inside=(ys>-3*WIDTH)&(ys<3*WIDTH)
    grid=np.unique(np.r_[Y_KNOTS,ys[inside]])
    gamma=np.zeros((len(x),8));gamma[:,0]=-3*WIDTH
    Q=np.zeros((len(x),3))
    for lo,hi in zip(grid[:-1],grid[1:]):
        half=(hi-lo)/2
        f=_force(lo+(1+nodes)*half,a,t,bs)
        g=gamma[:,None,:]+half*np.einsum('ij,xjk->xik',partial,f[:,:,:8],optimize=False)
        Q+=half*np.einsum('j,xjk->xk',weights,_Q(g,f),optimize=False)
        gamma+=half*np.einsum('j,xjk->xk',weights,f[:,:,:8],optimize=False)
        k=np.searchsorted(ys,hi)
        if k<len(ys) and ys[k]==hi and inside[k]:
            val=_fill(x,ap,app,appp,gamma,Q,_force(np.array([hi]),a,t,bs)[:,0,:])
            where=np.flatnonzero(reverse==k)
            for z,v in zip(out,val):z[:,where,:]=v[:,None,:]
    return out


def _array(x):
    x=np.atleast_1d(np.asarray(x,float))
    if x.ndim!=1 or not np.isfinite(x).all():raise ValueError("expected a finite one-dimensional array")
    return x


def iter_phases(x,y,phases,order=12,held=False):
    """Yield (P,Px,Py,Pxx,Pxy,Pyy), each shaped (nx,ny,3), for individual phases."""
    x,y,phases=map(_array,(x,y,phases))
    for t in phases:
        out=_one(x,y,t,order)
        if held:
            center=_one(np.array([0.]),np.array([H_CENTER]),t,order)[0][0,0]
            out[0][:]-=center
            angle=-THETA*np.cos(t);c,s=np.cos(angle),np.sin(angle)
            for u in out:
                yp=u[...,1].copy();zp=u[...,2].copy()
                u[...,1]=c*yp-s*zp;u[...,2]=s*yp+c*zp
            out[0][...,1]+=H_CENTER
        yield out


def evaluate(x,y,phases,order=12,held=False):
    """Return six arrays, each (nphases,nx,ny,3), in the requested rigid pose."""
    result=list(iter_phases(x,y,phases,order,held))
    if not result:raise ValueError("at least one phase is needed")
    return tuple(np.stack(v,axis=0) for v in zip(*result))


def first_form(jets):
    V,U=jets[1:3]
    dot=lambda a,b:np.einsum('...i,...i->...',a,b)
    return np.stack((dot(V,V),dot(V,U),dot(U,U)),axis=-1)


def frozen_metric(x,y,order=12):
    """The single specified arithmetic mean of 48 exact native forms at t=j*pi/48."""
    ans=None
    for jets in iter_phases(x,y,FROZEN_PHASES,order):
        g=first_form(jets)
        if ans is None:ans=g.copy()
        else:ans+=g
    return ans/48


def fixture():
    x=np.array([.058,-.1643,.2355,.3277]);y=np.array([-.028314,-.01423,.00671,.01585,.02314])
    h=2e-7;phases=[.23,1.13]
    out=evaluate(x,y,phases,12)
    fine=evaluate(x,y,phases,16)
    quadr=max(float(abs(a-b).max()) for a,b in zip(out,fine))
    vals=[]
    for dx,dy,idx in ((h,0.,(1,3,4)),(0.,h,(2,4,5))):
        a=evaluate(x+dx,y+dy,phases,12);b=evaluate(x-dx,y-dy,phases,12)
        vals.extend(float(abs((a[j]-b[j])/(2*h)-out[k]).max()) for j,k in enumerate(idx))
    grip=evaluate([-.107,.067],[.0048,.005,.0052],phases,held=True)[0]
    grip_err=float(abs(grip[0]-grip[1]).max())
    g=frozen_metric(x,y,12)
    if quadr>1e-10 or max(vals)>2e-6 or grip_err>1e-12 or not np.all(g[:,:,0]*g[:,:,2]>g[:,:,1]**2):
        raise ArithmeticError((quadr,vals,grip_err))
    return dict(orders_12_16=quadr,centered_six_jets=vals,held_strip_difference=grip_err,
                fixed_48_center=g[2,1,:].tolist())


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--fixture',action='store_true');o=ap.parse_args()
    if o.fixture:print(json.dumps(fixture()))

