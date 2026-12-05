"""Read the first three fixed-metric variations of a thick closed sphere on two exact spherical caps."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import BSpline, BPoly
from scipy.linalg import lstsq
from scipy.optimize import brentq


class Sphere:
    def __init__(self, seam, halfwidth):
        self.x=seam
        self.delta=halfwidth
        self.left=seam-halfwidth
        self.right=seam+halfwidth
        self.S=np.sqrt(1+2*seam**2)
        self.top=2*seam+self.S
        self.join=BPoly.from_derivatives([self.left,self.right],
              [self.hyp(self.left),self.cap(self.right)])
        self.join_first=self.join.derivative()
        self.join_second=self.join.derivative(2)

    def hyp(self,z):
        r=np.hypot(1,z)
        return r,z/r,1/r**3

    def cap(self,z):
        r=np.sqrt((self.top-z)*(self.S+z-2*self.x))
        return r,(2*self.x-z)/r,-self.S**2/r**3

    def profile(self,z):
        z=np.asarray(z)
        r=np.empty_like(z);p=r.copy();d=r.copy()
        lower=z<self.left
        upper=z>self.right
        mid=~(lower|upper)
        r[lower],p[lower],d[lower]=self.hyp(z[lower])
        r[upper],p[upper],d[upper]=self.cap(z[upper])
        r[mid],p[mid],d[mid]=self.join(z[mid]),self.join_first(z[mid]),self.join_second(z[mid])
        return r,p,d

    def waist_solution(self,z,n):
        b=np.arctan(z);c=np.cos(n*b);f=np.sin(n*b)
        return np.stack((np.hypot(1,z)*c,-z*c+f/n),axis=-1)

    def collar_for(self,n):
        def ode(z,fields):
            R=self.join(z); p=self.join_first(z)
            du=((1-n*n)*p*fields[0]-n*n*fields[1])/R
            return (du,-p*du)
        return solve_ivp(ode,[self.left,self.right],self.waist_solution(self.left,n),
               method='DOP853',dense_output=True,rtol=4e-13,atol=1e-14,max_step=self.delta/3)

    def normal_cap_solution(self,z,n):
        R=self.cap(z)[0];c=(z-2*self.x)/self.S
        s=R/self.S;q=s/(1+c)
        return np.stack((n*s*q**n,(1+n*c)*q**n),axis=-1)

    def mismatch(self,n):
        y=self.collar_for(n).y[:,-1]
        c=(self.right-2*self.x)/self.S;s=self.cap(self.right)[0]/self.S
        return (1+n*c)*y[0]-n*s*y[1]

    def mode(self,z,n):
        sol=self.collar_for(n); raw=sol.y[:,-1];reg=self.normal_cap_solution(self.right,n)
        amp=np.dot(raw,reg)/np.dot(reg,reg)
        low=z<=self.left;mid=(z>self.left)&(z<self.right);high=z>=self.right
        y=np.zeros((len(z),2));y[low]=self.waist_solution(z[low],n)
        if np.any(mid):y[mid]=sol.sol(z[mid]).T
        y[high]=amp*self.normal_cap_solution(z[high],n)
        return y


def intervals(sphere,counts):
    y=np.array([0,(sphere.left/sphere.top)**2,(sphere.right/sphere.top)**2,1.])
    return np.unique(np.concatenate([np.linspace(y[i],y[i+1],counts[i]+1) for i in range(3)])),y

def samples(breaks,order):
    # Every radial polynomial span gets its own Gauss rule. Use meridian latitude
    # rather than z as the integration variable at the pole and waist.
    nodes,weight=np.polynomial.legendre.leggauss(order)
    q=np.arcsin(np.sqrt(breaks))
    x=(q[:-1]+q[1:])[:,None]/2+np.diff(q)[:,None]*nodes[None,:]/2
    return x.ravel(),(np.diff(q)[:,None]*weight[None,:]/2).ravel()

def grid(sphere,q):
    z=sphere.top*np.sin(q);Zq=sphere.top*np.cos(q)
    R,p,d=sphere.profile(z);Rq=p*Zq
    return z,Zq,R,p,d,Rq,np.hypot(Rq,Zq)

def field(sphere,q):
    z,Zq,R,p,d,Rq,E=grid(sphere,q)
    y=sphere.mode(z,2);u,h=y.T
    uz=(-3*p*u-4*h)/R
    return np.stack((u,-u/2,h,uz*Zq,-uz*Zq/2,-p*uz*Zq),axis=1)

def angular(fields,n,phi):
    u,v,h,uq,vq,hq=np.moveaxis(fields,1,0)
    c=np.cos(n*phi)[None,:];s=np.sin(n*phi)[None,:]
    dq=np.stack((uq[:,None]*c,vq[:,None]*s,hq[:,None]*c),axis=-1)
    da=np.stack(((-n*u-v)[:,None]*s,(u+n*v)[:,None]*c,(-n*h)[:,None]*s),axis=-1)
    return dq,da

def forcing(A,B,phi,n,two):
    x,y=A;X,Y=B
    dot=lambda a,b:np.einsum('...i,...i->...',a,b)
    f=1. if two else .5
    a=-f*dot(x,X);b=-f*dot(y,Y);c=-f*(dot(x,Y)+dot(X,y))
    scale=2. if n else 1.
    return np.stack((scale*np.mean(a*np.cos(n*phi),axis=1),scale*np.mean(b*np.cos(n*phi),axis=1),scale*np.mean(c*np.sin(n*phi),axis=1)),axis=1)


class Basis:
    def __init__(self,breaks,borders,degree):
        self.p=degree
        pts=list(breaks[1:-1])+list(borders[1:-1])*(degree-3)
        self.knots=np.r_[[0.]*(degree+1),np.sort(pts),[1.]*(degree+1)]
        count=len(self.knots)-degree-1
        self.s=BSpline(self.knots,np.eye(count),degree)
        self.ds=self.s.derivative()

    def basis(self,q,n):
        t=np.sin(q);l=np.cos(q);y=t*t;dy=2*t*l
        B=self.s(y);D=self.ds(y)*dy[:,None]
        def mul(f,df):
            return f[:,None]*B,df[:,None]*B+f[:,None]*D
        def power(k):
            return mul(l**k,-k*t*l**(k-1)) if k else (B,D)
        def height(k):
            return mul(t*l**k,l**(k+1)-k*t*t*l**(k-1)) if k else mul(t,l)
        zero=np.zeros_like(B)
        if n:
            a,da=power(n-1);b,db=power(n+1);c,dc=height(n)
            return np.stack([np.concatenate(items,axis=1) for items in (
                 (a,b,zero),(-a,b,zero),(zero,zero,c),(da,db,zero),(-da,db,zero),(zero,zero,dc))],axis=1)
        a,da=power(1);c,dc=height(0)
        return np.stack([np.concatenate(items,axis=1) for items in (
            (a,zero),(zero,zero),(zero,c),(da,zero),(zero,zero),(zero,dc))],axis=1)

def operator(P,n,geom):
    z,Zq,R,p,d,Rq,E=geom
    u,v,h,uq,vq,hq=np.moveaxis(P,1,0)
    F=(Rq[:,None]*uq+Zq[:,None]*hq)/E[:,None]**2
    G=(u+n*v)/R[:,None]
    C=(R[:,None]*vq-Rq[:,None]*(n*u+v)-n*Zq[:,None]*h)/(R*E)[:,None]
    return np.stack((F,G,C),axis=1)

def scaled(force,geom):
    z,Zq,R,p,d,Rq,E=geom
    return force/np.stack((E*E,R*R,R*E),axis=1)

def evaluate(sphere,Basis,sol,q,W,phi):
    geom=grid(sphere,q)
    F=field(sphere,q);first=angular(F,2,phi)
    secs={};res={}
    for n,coef in sol.items():
        P=Basis.basis(q,n);f=P@coef
        secs[n]=f
        wanted=scaled(forcing(first,first,phi,n,False),geom)
        res[str(n)]=float(np.max(abs(operator(P,n,geom)@coef-wanted)))
    fq,fa=angular(secs[0],0,phi);gq,ga=angular(secs[4],4,phi)
    src=forcing(first,(fq+gq,fa+ga),phi,2,True)
    A,B,C=src.T;z,Zq,R,p,d,Rq,E=geom
    u,h=F[:,0],F[:,2]
    parts=np.column_stack((u*A/(R*Zq),u*d*B*Zq/R**2,2*(u*p+h)*C/R**2))
    return np.sum(W[:,None]*parts,axis=0),res,dict(q=q,first=F,mode0=secs[0],mode4=secs[4],
                                     cubic_right=src,weighted_cubic=W[:,None]*parts)


def certified_profile(obj,x,eps,arb,Fraction,N=64):
    # Fifth-order Taylor enclosure of the two actual meridional fields. All
    # polynomials and all signed remainder bounds use the same radius profile.
    from math import comb, factorial
    one=arb(1);step=one/N;length=2*eps;zt=x-eps;S=(1+2*x*x).sqrt()
    zf=x+eps;lo=(1+zt*zt).sqrt();hi=(1+2*x*x-(zf-2*x)**2).sqrt()
    lp=zt/lo;ll=1/lo**3;hp=(2*x-zf)/hi;hh=-(1+2*x*x)/hi**3
    bb=[lo,lo+length*lp/5,lo+2*length*lp/5+length**2*ll/20,
        hi-2*length*hp/5+length**2*hh/20,hi-length*hp/5,hi]
    polys=[bb]
    for d in range(5,0,-1):
        prev=polys[-1];polys.append([d*(b-a) for a,b in zip(prev,prev[1:])])
    def bs(c,t):
        # Stable interval form around a point or a narrow interval.
        rows=list(c)
        while len(rows)>1:rows=[a+t*(b-a) for a,b in zip(rows,rows[1:])]
        return rows[0]
    def jet(t,deg,n):
        q=[bs(polys[j],t)/factorial(j) for j in range(deg+2)]
        inv=[1/q[0]]
        for i in range(1,deg+1):inv.append(-sum(q[j]*inv[i-j] for j in range(1,i+1))/q[0])
        rr=[(j+1)*q[j+1] for j in range(deg+1)]
        def mul(a,b):
            return [sum(a[j]*b[i-j] for j in range(i+1)) for i in range(deg+1)]
        d=mul(rr,inv);u=mul(rr,d)
        return [((1-n*n)*d[i],-n*n*length*inv[i],-(1-n*n)*u[i]/length,n*n*d[i]) for i in range(deg+1)]
    def terms(a,y,N):
        row=[y]
        for k in range(N):
            v=arb(0);h=arb(0)
            for j in range(k+1):
                i0,i1,i2,i3=a[j];p,q=row[k-j];v+=i0*p+i1*q;h+=i2*p+i3*q
            row.append((v/(k+1),h/(k+1)))
        return row
    maxk=arb(1)
    def mode(n):
        nonlocal maxk
        # sin and cos of n*atan(z) from integer powers of a unit complex pair.
        a,b=one,arb(0)
        for _ in range(n):a,b=(a-b*zt)/lo,(b+a*zt)/lo
        y=(lo*a,-zt*a+b/n)
        for j in range(N):
            t=j*step;b0=t.union((j+1)*step)
            q0,q1,q2=(bs(polys[i],b0)/length**i for i in range(3))
            den=(1+q1**2).sqrt()
            maxk=max(maxk,(1/(q0*den)).upper(),(abs(q2)/den**3).upper())
            exact=terms(jet(t,3,n),y,4)
            aj=jet(b0,4,n)
            ma=max(abs(aj[0][0]).upper()+abs(aj[0][1]).upper(),abs(aj[0][2]).upper()+abs(aj[0][3]).upper())
            cap=(step*ma).exp()*max(abs(v).upper() for v in y)
            whole=(-cap).union(cap)
            tail=terms(aj,(whole,whole),5)[5]
            y=tuple(sum(row[k]*step**l for l,row in enumerate(exact))+tail[k]*step**5 for k in range(2))
        return (1+n*(zf-2*x)/S)*y[0]-n*hi/S*y[1]
    m2=mode(2);m4=mode(4)
    return m2,m4,maxk

def exact_receipt(obj,cfg,out):
    from flint import arb,ctx
    from fractions import Fraction
    ctx.prec=150
    def val(text):
        f=Fraction(str(text));return arb(f.numerator)/f.denominator
    e=val(cfg['half_width']);center=val(format(obj.x,'.16g'));s=val(cfg['directed_half_box'])
    xa,xb=center-s,center+s
    a,_,_=certified_profile(obj,xa,e,arb,Fraction)
    b,_,_=certified_profile(obj,xb,e,arb,Fraction)
    if not (a*b<0):raise ValueError('a strict closure bracket was not obtained '+str((a,b)))
    box=xa.union(xb)
    _,m4,K=certified_profile(obj,box,e,arb,Fraction)
    # Outside the splice, the hyperboloid and each round cap have |k|<=1.
    # The central compact region is inside a ball strictly smaller than the
    # radius reached at the two spherical tips; bound the splice by its Bernstein hull.
    left=box-e;right=box+e;L=(1+left**2).sqrt()
    H=(1+2*box**2-(right-2*box)**2).sqrt()
    p=left/L;pp=1/L**3;t=(2*box-right)/H;tt=-(1+2*box**2)/H**3
    h=2*e
    maxR=max(z.upper() for z in (L,L+h*p/5,L+2*h*p/5+h*h*pp/20,H-2*h*t/5+h*h*tt/20,H-h*t/5,H))
    tip=2*box+(1+2*box**2).sqrt()
    D=2*max((maxR**2+right**2).sqrt().upper(),tip.upper())
    if not (abs(m4).lower()>val('.25') and K<val('1.5') and D<val('4.5')):raise ValueError(str((m4,K,D)))
    rec=dict(seam_interval=str(box),left_mode_2=str(a),right_mode_2=str(b),signed_mode_4=str(m4),
             curvature_upper=str(K),diameter_upper=str(D),global_reach_lower=str((1/K).lower()))
    (out/'directed_closed_sphere.json').write_text(json.dumps(rec,indent=2)+'\n')
    print('DIRECTED_REGULAR_CLOSED_MODE',json.dumps(rec),flush=True)

def run(cfg,out):
    out.mkdir(exist_ok=True,parents=True)
    eps=float(cfg['half_width'])
    bracket=[float(x) for x in cfg['root_bracket']]
    vals=[Sphere(x,eps).mismatch(2) for x in bracket]
    seam=brentq(lambda x:Sphere(x,eps).mismatch(2),*bracket,xtol=2e-15)
    obj=Sphere(seam,eps)
    seed=dict(seam=seam,half_width=eps,seam_bracket=bracket,bracket_residual=vals,mode2=obj.mismatch(2),mode4=obj.mismatch(4),sphere_radius=obj.S,top=obj.top)
    (out/'axis_shooting_seed.json').write_text(json.dumps(seed,indent=2)+'\n')
    print('CLOSED_MODE_SHOOTING_SEED',json.dumps(seed),flush=True)
    exact_receipt(obj,cfg,out)
    phi=2*np.pi*np.arange(48)/48
    rec=dict(seed,profiles=[])
    z=np.r_[np.linspace(0,obj.left,2048),np.linspace(obj.left,obj.right,4097),np.linspace(obj.right,obj.top*.999999,2048)]
    R,p,d=obj.profile(z)
    kphi=1/(R*np.hypot(1,p));kp=-d/np.hypot(1,p)**3
    rec['finite_geometry']=dict(max_k=float(max(np.max(abs(kphi)),np.max(abs(kp)))),
                               diameter_upper_from_origin_read=float(2*max(obj.top,np.max(np.hypot(R,z)))))
    def save():(out/'closed_sphere.json').write_text(json.dumps(rec,indent=2)+'\n')
    save()
    print('CLOSED_SPHERICAL_MODE',json.dumps(rec),flush=True)
    for j,counts in enumerate(cfg['grids']):
        breaks,edge=intervals(obj,counts)
        basis=Basis(breaks,edge,int(cfg['degree']))
        q,w=samples(breaks,int(cfg['fit_order']))
        g=grid(obj,q);raw=angular(field(obj,q),2,phi)
        sol={};models={}
        for n in (0,4):
            rhs=scaled(forcing(raw,raw,phi,n,False),g)
            mat=operator(basis.basis(q,n),n,g)
            scale=np.sqrt(w*np.maximum(.001, np.cos(q)))[:,None,None]
            M=(scale*mat).reshape(-1,mat.shape[-1])
            Y=(scale[:,:,0]*rhs).ravel()
            col=np.linalg.norm(M,axis=0);col[col==0]=1
            coef,res,rank,sv=lstsq(M/col,Y,cond=1e-13,lapack_driver='gelsd')
            sol[n]=coef/col
            models[str(n)]=dict(columns=len(coef),rank=int(rank),work_max=float(np.max(abs(mat@sol[n]-rhs))),
                                condition=float(sv[0]/sv[-1]))
        vals={};blobs={}
        for tag,order in [('work',int(cfg['fit_order'])),('held',int(cfg['held_order']))]:
            nodes,weights=samples(breaks,order)
            cube,error,stored=evaluate(obj,basis,sol,nodes,weights,phi)
            vals[tag]=dict(cubic_components=cube.tolist(),cubic=float(cube.sum()),second_error=error)
            for name,data in stored.items():blobs[tag+'_'+name]=data
        name='sphere-variations-'+str(j)+'.npz'
        np.savez_compressed(out/name,coef0=sol[0],coef4=sol[4],knots=basis.knots,**blobs)
        row=dict(spans=counts,linear=models,reads=vals,field=name)
        rec['profiles'].append(row);save();print('FIXED_INITIAL_CUBIC_OBSTRUCTION',json.dumps(row),flush=True)

if __name__=='__main__':run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
