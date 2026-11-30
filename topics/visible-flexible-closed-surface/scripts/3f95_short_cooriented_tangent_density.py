"""Distribute transverse arclength along the original spatial tangent curve of each wing."""
import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
from types import SimpleNamespace

import numpy as np
from scipy.optimize import brentq

HERE=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location('cooriented',HERE/'3f95_short_cooriented_exact_transverse.py')
C=importlib.util.module_from_spec(sp);sp.loader.exec_module(C)


class Jet:
    """Value, first longitudinal derivative and second longitudinal derivative."""
    def __init__(self,v,d=0.,dd=0.):
        self.v=v;self.d=d;self.dd=dd
    @staticmethod
    def lift(v):return v if isinstance(v,Jet) else Jet(v)
    def __add__(self,other):
        b=self.lift(other);return Jet(self.v+b.v,self.d+b.d,self.dd+b.dd)
    __radd__=__add__
    def __neg__(self):return Jet(-self.v,-self.d,-self.dd)
    def __sub__(self,o):return self+-self.lift(o)
    def __rsub__(self,o):return -self+o
    def __mul__(self,o):
        b=self.lift(o)
        return Jet(self.v*b.v,self.d*b.v+self.v*b.d,self.dd*b.v+2*self.d*b.d+self.v*b.dd)
    __rmul__=__mul__
    def inv(self):
        q=1/self.v;dq=-self.d*q*q
        return Jet(q,dq,-(self.dd*q+2*self.d*dq)*q)
    def __truediv__(self,o):return self*self.lift(o).inv()
    def sqrt(self):
        s=np.sqrt(self.v);d=self.d/(2*s)
        return Jet(s,d,(self.dd-2*d*d)/(2*s))
    def item(self,k):
        def get(v):return v[k] if np.ndim(v) else v
        return Jet(get(self.v),get(self.d),get(self.dd))
    def values(self,n):
        return np.column_stack([np.broadcast_to(v,(n,)) for v in (self.v,self.d,self.dd)])


def coef(y,t):
    key='density8-'+hashlib.sha256(np.ascontiguousarray(y).tobytes()+np.float64(t).tobytes()).hexdigest()
    recipe,out=C.WORK/(key+'.json'),C.WORK/(key+'.bin')
    if not out.exists():
        recipe.write_text(json.dumps(dict(y=np.asarray(y).tolist(),t=float(t))))
        subprocess.run(['node',C.ACCESS,recipe,out,'--floor-eight'],check=True)
    return np.memmap(out,mode='r',dtype='<f8',shape=(len(y),63))


class Material(C.X.B.Rule):
    def __init__(self,s,x,y,order):
        data=SimpleNamespace(**vars(s));w=s.WIDTH;h=s.H_CENTER
        data.Y_KNOTS=np.unique(np.r_[s.Y_KNOTS,C.joins(),h,h+np.array([-.0012,-.0002,.0002,.0012]),
                                     -4*w+.001,4*w-.001])
        super().__init__(data,x,y,order)
        self.w0=self.mass.ravel()
        self.leg=np.linalg.inv(np.polynomial.legendre.legvander(self.nodes,order-1))

    def integrate_rows(self,rows):
        n=len(self.nodes);cells=rows[:self.ordered].reshape(len(self.half),n,-1)
        c=np.einsum('ij,kjm->kim',self.leg,cells,optimize=False)
        ic=np.polynomial.legendre.legint(c,axis=1)
        start=np.einsum('j,kjm->km',(-1.)**np.arange(n+1),ic)
        inc=(ic.sum(axis=1)-start)*self.half[:,None]
        knot=np.vstack((np.zeros((1,inc.shape[1])),np.cumsum(inc,axis=0)))
        ic[:,0,:]+=knot[:-1]/self.half[:,None]-start
        ic*=self.half[:,None,None]
        return knot,ic

    def at(self,ic,k,x):
        z=(x-self.off[k])/self.half[k]
        return np.polynomial.legendre.legval(z,ic[k])


def poly(c,a):
    r=Jet(0.)
    for j in reversed(range(c.shape[1])):r=r*a+c[:,j]
    return r


def native(c,a,p):
    aa=a*a
    uy=poly(c[:,41:52],aa);uyy=poly(c[:,52:63],aa)
    cp=poly(c[:,10:15],aa);bp=poly(c[:,15:20],aa)
    xx=-p*uy;yy=1+aa*cp
    # x velocity = a*xx and vertical velocity = a*bp.
    s2=xx*xx+bp*bp+2*cp+aa*cp*cp
    speed=(1+aa*s2).sqrt()
    bx=-uy/speed;bz=bp/speed
    by=-(p*p*bx*bx+bz*bz)/(1+yy/speed)
    unit=[a*p*bx,yy/speed,a*bz]
    uy_raw=np.column_stack(((-p*a*uyy).v,(aa*poly(c[:,20:25],aa)).v,(a*poly(c[:,25:30],aa)).v))
    Tu=np.column_stack([z.v for z in unit])
    sy=(Tu*uy_raw).sum(axis=-1)
    tangent_y=(uy_raw-sy[:,None]*Tu)/speed.v[:,None]
    return [Jet(np.ones(len(c))),bx,bz,by],unit,tangent_y,speed


def step(u):
    q=np.clip(u,0,1);return q**3*(10+q*(-15+6*q))


def window(y,w,h):
    return step((abs(y-h)-.0002)/.001)*step((4*w-abs(y))/.001)


def contract(weights,variable):
    return Jet(*(np.sum(weights*z) for z in (variable.v,variable.d,variable.dd)))


def index_map(v,indices):
    return Jet(*(z[indices] if np.ndim(z) else z for z in (v.v,v.d,v.dd)))


def density_addition(amp,y,w,h,t,a,side):
    if callable(amp):
        return amp(y,w,h,t,a,side)
    return amp*window(y,w,h)*np.sin(2*np.pi*y/(8*w))*(1+.2*np.cos(t))


def fit_wing(R,c,a,p,g,t,side,amp):
    h=R.seed.H_CENTER;w=R.seed.WIDTH;yy=R.all_y;k=R.ordered
    inside=(R.yn<h) if side==0 else (R.yn>h)
    weights=np.r_[R.w0*inside,np.zeros(len(yy)-k)]
    selected_window=getattr(amp,"quadrature_window",window)
    win=selected_window(yy,w,h)
    basis,tan,ty,speed=native(c,a,p);ac=a*a
    mh=R.ordered+np.searchsorted(R.knots,h)
    lo,hi=(R.ordered,mh) if side==0 else (mh,len(yy)-1)
    def jump(z):return z.item(hi)-z.item(lo)
    gx=poly(c[:,30:41],ac);gy=poly(c[:,0:5],ac);gz=poly(c[:,5:10],ac)
    sqrtg=(1+g).sqrt()
    mo=contract(weights,g/(sqrtg+1))
    # The normalized moments have finite limits as a_x or a tend to zero.
    target=[mo+np.sum(weights),-jump(gx),jump(gz),jump(gy)-mo/ac]
    if hasattr(amp,'pose'):
        # A raw H translation is tapered by a^2 to both static x rims.
        # The normalized end coordinates are Z/a, (Y-y)/a^2.
        dy,dz=amp.pose(t)
        sg=1 if side==0 else -1
        target[2]=target[2]+sg*a*dz
        target[3]=target[3]+sg*dy
    ref=speed+density_addition(amp,yy,w,h,t,a,side)
    scales=[np.sqrt(np.sum(weights*win*z.v*z.v)/np.sum(weights*win)) for z in basis]
    if min(scales)<=1e-20:raise ArithmeticError(('zero row',scales))
    bn=[z/s for z,s in zip(basis,scales)]
    moments=[v/scale-contract(weights,b*ref) for v,scale,b in zip(target,scales,bn)]
    gram=[[contract(weights*win,bi*bj) for bj in bn] for bi in bn]
    def block(key):
        return np.array([[getattr(v,key) for v in row] for row in gram])
    def rhs(key):return np.array([getattr(v,key) for v in moments])
    G,Gx,Gxx=[block(k) for k in ('v','d','dd')]
    z=np.linalg.solve(G,rhs('v'))
    dz=np.linalg.solve(G,rhs('d')-Gx@z)
    ddz=np.linalg.solve(G,rhs('dd')-Gxx@z-2*Gx@dz)
    co=[Jet(*row) for row in zip(z,dz,ddz)]
    def density(y,b,speed):
        d=speed+density_addition(amp,y,w,h,t,a,side)
        return d+sum((v*z/scale for v,z,scale in zip(b,co,scales)),Jet(0.))*selected_window(y,w,h)
    f=density(yy,basis,speed)
    err=max(abs((contract(weights,f*b)-goal).v) for b,goal in zip(basis,target))
    minf=float(f.v[:k][inside].min());cond=np.linalg.cond(G)
    if minf<=.2 or err>3e-13:
        raise ArithmeticError(('positive four-moment source',minf,err,cond,side))
    return f,density,dict(minimum=minf,condition=float(cond),residual=float(err),
                          mass_change=float((target[0]-contract(weights,speed)).v)),(bn,weights,win,G,Gx)


def setup(R,gall,t,amp):
    c=coef(R.all_y,t);k=R.ordered;h=R.seed.H_CENTER;total=[]
    for i,x in enumerate(R.x):
        a=Jet(R.a[i],R.ap[i],R.app[i]);p=Jet(R.ap[i],R.app[i],R.appp[i]);g=Jet(*gall[:3,i])
        if a.v<1e-7:raise ValueError('pilot sampling requires a positive resolved taper value')
        rootg=(1+g).sqrt();basis,T,Ty,speed=native(c,a,p)
        parts=[fit_wing(R,c,a,p,g,t,side,amp) for side in (0,1)]
        left,right=parts;choose=R.all_y<=h
        f=Jet(*(np.where(choose,getattr(left[0],key),getattr(right[0],key)) for key in ('v','d','dd')))
        integ=np.column_stack([z.values(len(c)) for z in (f,rootg,*[f*q for q in T])])
        knots,ic=R.integrate_rows(integ)
        org=R.knot_id;A=knots[org,3]
        # The wing mass fixes the center on the identical original material label.
        z=[]
        for target in A:
            j0=np.searchsorted(knots[:,0],target,side='right')-1;j0=np.clip(j0,0,len(R.knots)-2)
            residual=lambda v:R.at(ic,j0,v)[0]-target
            l,m=R.knots[j0:j0+2]
            if residual(l)>=0:q=l
            elif residual(m)<=0:q=m
            else:q=brentq(residual,l,m,xtol=1.5e-15)
            z.append(q)
        total.append((a,p,g,parts,ic,knots,np.array(z)))
    return total


def field(R,gg,t,amp,differential=None):
    plans=setup(R,gg,t,amp);yy=np.concatenate([plan[-1] for plan in plans])
    allc=coef(yy,t);m=len(R.y);n=len(R.x);six=np.zeros((6,n,m,3));receipts=[]
    for i,(a,p,g,parts,ic,knots,z) in enumerate(plans):
        c=allc[m*i:m*(i+1)]
        ba,T,Ty,speed=native(c,a,p)
        fs=[part[1](z,ba,speed).v for part in parts];f=np.where(z<=R.seed.H_CENTER,fs[0],fs[1])
        zi=np.clip(np.searchsorted(R.knots,z,side='right')-1,0,len(R.knots)-2)
        V=np.array([R.at(ic,k,u) for k,u in zip(zi,z)])
        A=knots[R.knot_id,3:6]
        gpos=(1+g).sqrt().values(len(R.all_y))[R.ordered+R.knot_id]
        T0=np.column_stack([q.v for q in T]);Tx=np.column_stack([np.broadcast_to(q.d,m) for q in T])
        q=A[:,1]-V[:,1];zx=q/f;zy=gpos[:,0]/f
        I=V[:,6:].reshape(m,3,3)
        six[0,i]=I[:,:,0]+[R.x[i],-4*R.seed.WIDTH,0]
        six[1,i]=I[:,:,1]+T0*q[:,None]+[1.,0,0]
        six[2,i]=T0*gpos[:,0,None]
        six[3,i]=I[:,:,2]+T0*(A[:,2]-V[:,2])[:,None]+2*Tx*q[:,None]+Ty*(f*zx*zx)[:,None]
        six[4,i]=T0*gpos[:,1,None]+(Tx+Ty*zx[:,None])*gpos[:,0,None]
        gy=gg[3,i,R.ordered+R.knot_id]/(2*gpos[:,0])
        six[5,i]=T0*gy[:,None]+Ty*(gpos[:,0]*zy)[:,None]
        receipts.extend([v[2] for v in parts])
        if differential is not None:
            differential(i,a,p,parts,z,zi,T0,Ty,f,q,gpos)
    return six,receipts


def assess(R,gg,t,amp):
    s=R.seed;j,r=field(R,gg,t,amp);gt=s.frozen_metric(R.x,R.y,12)
    e,f,g=np.moveaxis(gt,-1,0);r0=f/e;d=g-f*r0
    E,F,G=np.moveaxis(s.first_form(j)-gt,-1,0)
    A=E/e;B=(F-r0*E)/np.sqrt(e*d);D=(G-2*r0*F+r0*r0*E)/d
    score=(abs(A+D)+np.hypot(A-D,2*B))/2
    N=np.cross(j[1],j[2]);area=np.linalg.norm(N,axis=-1);N/=area[:,:,None]
    l,m,k=(np.einsum('xyi,xyi->xy',N,v) for v in (j[3],j[4],j[5]))
    actual=s.first_form(j);Ea,Fa,Ga=np.moveaxis(actual,-1,0);mean=(l*Ga-2*m*Fa+k*Ea)/(2*area**2)
    K=abs(mean)+np.sqrt(np.maximum(0.,mean**2-(l*k-m*m)/area**2))
    return j,dict(peak=float(score.max()),G=float(abs(G).max()),K=float(K.max()),min_density=min(a['minimum'] for a in r),
                  largest_condition=max(a['condition'] for a in r),four_moments=max(a['residual'] for a in r))


def main():
    seed=C.M.N.Surface(8).s
    x=np.array([0.,.1682,.252,.358865]);y=np.unique(np.r_[np.linspace(-.0388,.0388,23),-.00278,.00465,.00485,.00505,.009594,.0096])
    previous={}
    for order in (4,6):
        R=Material(seed,x,y,order);g=R.target()
        for t in (0.,.7,1.7,np.pi):
            ja,ra=assess(R,g,t,0.)
            jb,rb=assess(R,g,t,.0003)
            ids=[np.argmin(abs(y-v)) for v in (-.0388,.00485,.0388)]
            d=np.linalg.norm(jb[0]-ja[0],axis=-1)
            hold=float(np.max(d[:,ids]));change=float(d.max())
            if hold>4e-12 or change<1e-10:
                raise ArithmeticError(('physical closed-wing null moment',hold,change))
            key=float(t)
            diff=None if key not in previous else [float(abs(v-u).max()) for v,u in zip(jb,previous[key])]
            previous[key]=jb
            print(json.dumps(dict(t=t,order=order,baseline=ra,changed=rb,order_change_six=diff,position_difference=change,
                                  fixed_wing_endpoint_difference=hold)),flush=True)

    xx=.252;yy=.009594;t=.7;dx=2e-5;dy=2e-8
    R=Material(seed,[xx-dx,xx,xx+dx],[yy-dy,yy,yy+dy],6)
    j,_=field(R,R.target(),t,.0003)
    samples=[]
    for k,kx,ky in [(0,1,2),(1,3,4),(2,4,5)]:
        samples.append([float(abs((j[k,2,1]-j[k,0,1])/(2*dx)-j[kx,1,1]).max()),
                        float(abs((j[k,1,2]-j[k,1,0])/(2*dy)-j[ky,1,1]).max())])
    print(json.dumps(dict(nonzero_density_physical_sixjet_finite_differences=samples,x=xx,y=yy,t=t)),flush=True)


if __name__=='__main__':main()
