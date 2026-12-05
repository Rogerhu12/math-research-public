"""Construct whole moving spheres with identical complete rigid round-ended caps and true contracting corridors."""
import json
import sys
from pathlib import Path
from functools import lru_cache
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import brentq, minimize_scalar
from scipy.integrate import solve_ivp
from scipy.spatial import cKDTree
import r938_deform_bent_spheres_with_a_fixed_polar_metric_area_and_distance_and_a_balanced_positive_gauss_measure as parent

E=.001
D=.035
GX,GW=leggauss(20)
GLX=(1+GX)/2
GW=GW/2
CU,AU,DU,IU,unused=parent.cap(1.)
Q=parent.Q
NROLL=4

@lru_cache(maxsize=32768)
def rate_params(th,th1,keep,limit):
    V=(th1-th+keep)/(2*np.pi)
    alpha=np.arcsin(V)
    ell=alpha/((1-D)*limit)
    ang=parent.cdf(GLX,D)*alpha
    # Partition at every profile break for the baseline finite evaluation.
    def piece(fun):
        val=0.
        for x,y in [(0,D),(D,1-D),(1-D,1)]:
            val+=(y-x)*np.dot(GW,fun(parent.cdf(x+(y-x)*GLX,D)*alpha))
        return val
    j=piece(np.sin);k=piece(np.cos)
    return V,alpha,ell,j,k

def parts(A,b,v):
    V,alpha,ell,j,k=v
    plat=(A-b-2*ell*j)/V
    return 2*ell+plat,plat,2*ell*k+plat*np.sqrt(1-V**2)

class Family:
    def __init__(self,cfg):
        b,th0,th1,keep,rate,terminal=cfg
        self.args=list(cfg);self.b=b;self.th0=th0;self.th1=th1;self.keep=keep;self.rate=rate
        self.ca=b*CU/AU;self.da=b*DU/AU
        p0=rate_params(th0,th1,keep,rate);p1=rate_params(th1,th1,keep,rate)
        V,_,el,j,_=p1
        a1=self.a1=b+2*el*j+V*terminal
        w0,plate,_=parts(1.,b,p0);w1,_,_=parts(a1,b,p1)
        if plate<.015 or a1>=1:raise ValueError('initial corridor')
        self.l=(a1*a1*th1-th0+(1-b)*w0-(a1-b)*w1)/(1-a1)
        if not 2<self.l<8:raise ValueError('core length')
        self.mass=self.l+th0-(1-b)*w0
        self.C=self.mass+2*b*b*IU/AU**2
        self.S=self.l+2*self.ca
    def at(self,t):
        th=self.th0+(self.th1-self.th0)*t
        v=rate_params(th,self.th1,self.keep,self.rate)
        V,alpha,ell,j,k=v;b=self.b
        if t==0:a=1.
        elif t==1:a=self.a1
        else:
            # Signed area constraint, including the two monotone-radial contracting corridors.
            def ff(A):
                W,_,_=parts(A,b,v)
                return A*self.l+A*A*th-(A-b)*W-self.mass
            lo=b+2*ell*j
            # First increasing root of the exact quadratic, certified by its actual derivative on this branch.
            aa=th-1/V
            bb=self.l+2*b/V-2*ell*(1-j/V)
            hi=1.2 if aa>=0 else min(1.2,-bb/(2*aa))
            if lo>=hi or ff(lo)>1e-11 or ff(hi)<-1e-11:raise ValueError('mass branch')
            a=brentq(ff,lo,hi,xtol=2e-14)
        w,plate,advance=parts(a,b,v)
        L=self.l-2*w
        if plate<.0001 or L<.12:raise ValueError('dwell or bend')
        rho=a+L*(1-E)/th
        cent=rho if th<=np.pi else rho*np.sin(th/2)+(advance+E*L/2)*np.cos(th/2)
        curvature=max(1/self.b*AU,self.rate,th/((1-E)*L),1/a)
        rr=min(cent-max(a,b*(1+.0012)),1/curvature)
        par=dict(t=t,th=th,A=a,W=w,plate=plate,advance=advance,L=L,v=v,reach_proxy=rr,kcap=curvature)
        # Complete physical pole chord, including both spherical caps.
        pos=2*a*np.sin(th/2)+L*np.dot(GW,np.cos(th*(parent.cdf(GLX,E)-.5)))+2*(advance+self.da)*np.cos(th/2)
        par['pole']=pos
        return par

def rough_diam(f,p):
    # One enclosing ball centered at a free point of the mirror axis. Constant-turn approximation
    # used only for candidate ranking; a separate complete physical held grid recomputes the true body.
    th=p['th'];A=p['A'];L=p['L'];W=p['W'];b=f.b
    R=A+L/th; v=np.linspace(-th/2,th/2,49); sign=1
    xy=np.column_stack([R*np.sin(v),-R*np.cos(v)])
    B=np.column_stack([-np.sin(v),np.cos(v)])
    pts=list(xy+A*B)+list(xy-A*B)
    T=np.array([np.cos(th/2),np.sin(th/2)]);Br=B[-1];end=xy[-1]
    for g in np.linspace(0,1,31):
        # Exact envelope bound r<=A features both radii at a straight endpoint.
        axis=end+p['advance']*g*T
        rad=A+(b-A)*g
        for k in [-1,1]:pts.append(axis+k*rad*Br)
    axis=end+p['advance']*T
    for g in np.linspace(0,np.pi/2,31):
        for k in [-1,1]: pts.append(axis+f.da*np.sin(g)*T+k*b*np.cos(g)*Br)
    pts=np.array(pts)
    target=lambda z:np.max(pts[:,0]**2+(pts[:,1]-z)**2)
    ret=minimize_scalar(target,method='bounded',bounds=(-4,3))
    return 2*np.sqrt(ret.fun)+.004

def corridor(p,x):
    # Outward meridian parameter x; integrate by quarters including all smoothstep support boundaries.
    V,alpha,ell,j,k=p['v'];pl=p['plate'];W=p['W']
    x=np.asarray(x);side=x>W/2;u=np.where(side,W-x,x);u=np.maximum(u,0.)
    frac=np.clip(u/ell,0,1)
    ang=alpha*parent.cdf(frac,D)
    rate=alpha*parent.density(frac,D)/ell*np.where(side,-1.,1.)
    c=np.zeros_like(x);z=np.zeros_like(x)
    for a,b in [(0,D),(D,1-D),(1-D,1)]:
        hi=np.clip(frac,a,b)
        vals=alpha*parent.cdf(a+(hi[:,None]-a)*GLX,D)
        c+=ell*(hi-a)*(np.sin(vals)@GW);z+=ell*(hi-a)*(np.cos(vals)@GW)
    c+=V*np.maximum(u-ell,0);z+=np.sqrt(1-V**2)*np.maximum(u-ell,0)
    c=np.where(side,p['A']-p['family'].b-c,c);z=np.where(side,p['advance']-z,z)
    return z,p['A']-c,ang,rate

def physical(p,s,u):
    f=p['family']; s,u=np.broadcast_arrays(s,u);s=s.ravel();u=u.ravel()
    mir=np.where(s<f.S/2,-1.,1.);m=np.minimum(s,f.S-s);A=p['A'];th=p['th'];L=p['L']
    core=m>=f.ca+p['W'];cap=m<f.ca;corr=~(core|cap)
    b=mir*th/2;bp=np.zeros_like(s);bpp=np.zeros_like(s)
    rad=np.full_like(s,A);rs=np.zeros_like(s);rss=np.zeros_like(s)
    ax=np.zeros_like(s);cx=np.ones_like(s);cxx=np.zeros_like(s)
    if 'middle' not in p:
        # Split exact C2 heading transition; position uses only a smooth one-dimensional primitive.
        def ode(x,y):
            a=th*(parent.cdf(x,E)-.5)
            return [L*np.cos(a),L*np.sin(a)]
        p['middle_end'],p['middle']=parent.integrate(ode,[0,E,1-E,1],[0.]*2)
    cen=mir[:,None]*p['middle_end'][None,:]/2
    if np.any(core):
        x=(s[core]-f.ca-p['W'])/L
        b[core]=th*(parent.cdf(x,E)-.5);bp[core]=th*parent.density(x,E)/L
        y=np.clip(np.minimum(x,1-x)/E,0,1)
        bpp[core]=th*np.where(x<.5,1,-1)*30*y*y*(1-y)**2/(E*(1-E)*L*L)
        cen[core]=p['middle'](x)-p['middle_end']/2
    def put(j,x,r,g,k):
        ax[j]=x;rad[j]=r;rs[j]=-mir[j]*np.sin(g);rss[j]=-k*np.cos(g)
        cx[j]=np.cos(g);cxx[j]=-mir[j]*k*np.sin(g)
    if np.any(corr):
        xx=f.ca+p['W']-m[corr]
        put(corr,*corridor(p,xx))
    if np.any(cap):
        q=(f.ca-m[cap])*AU/f.b
        val=p['cap'](q);ang,h,om=parent.cap_data(q,1.)
        put(cap,p['advance']+f.b/AU*val[:,2],f.b*(1-val[:,1]/AU),ang,om*AU/f.b)
    cen+=A*np.column_stack([np.sin(b),1-np.cos(b)])
    cen+=mir[:,None]*ax[:,None]*np.column_stack([np.cos(b),np.sin(b)])
    z=np.zeros_like(s);T=np.column_stack([np.cos(b),z,np.sin(b)]);B=np.column_stack([-np.sin(b),z,np.cos(b)])
    Y=np.array([0.,1.,0.]);co=np.cos(u);si=np.sin(u)
    U=co[:,None]*B+si[:,None]*Y;V=-si[:,None]*B+co[:,None]*Y
    j=lambda a:a[:,None]
    d=cx+A*(1-co)*bp
    return [np.column_stack([cen[:,0],z,cen[:,1]])+j(rad)*U,j(d)*T+j(rs)*U,j(rad)*V,
        j(cxx+A*(1-co)*bpp)*T+j(d*bp)*B+j(rss)*U,j(A*si*bp)*T+j(rs)*V,-j(rad)*U]

def pack(f,t):
    p=f.at(t);p['family']=f;p['cap']=unused;return p

def true_read(f,layout):
    ns,nu,nt=layout;allrows=[]
    for t in np.linspace(0,1,nt):
        p=pack(f,t)
        u=np.arange(nu)*2*np.pi/nu+.101
        s=np.r_[(np.arange(ns)+.295)*f.S/ns,f.ca,np.array([.25,.5,.75])*p['v'][2]+f.ca,
                f.ca+p['W']+.00052*p['L']]
        s=np.unique(np.clip(np.r_[s,f.S-s],1e-5,f.S-1e-5))
        x,a,b,aa,ab,bb=physical(p,s[:,None],u[None,:])
        normal=np.cross(a,b);normal/=np.linalg.norm(normal,axis=1)[:,None]
        d=lambda v,w:np.sum(v*w,axis=1)
        I=np.array([d(a,a),d(a,b),d(b,b)]).T
        II=np.array([d(normal,aa),d(normal,ab),d(normal,bb)]).T
        k=parent.eigen(II,I)
        # Exact circular cross sections: the whole farthest distance to any axial center is on a mirror.
        xx=physical(p,s[:,None],np.array([0.,np.pi])[None,:])[0]
        q=minimize_scalar(lambda z:np.max(xx[:,0]**2+(xx[:,2]-z)**2),method='bounded',bounds=(-3,3))
        D=2*np.sqrt(q.fun)
        if t==0: test_radius=.1*D
        balls=[];tree=cKDTree(x)
        for sig in [-1,1]:
            vals,ij=tree.query(x+sig*test_radius*normal,k=2)
            res=np.where(ij[:,0]==np.arange(len(x)),vals[:,1],vals[:,0]);balls.append(float(test_radius-res.min()))
        allrows.append(dict(t=t,A=p['A'],L=p['L'],W=p['W'],dwell=p['plate'],radius_proxy=p['reach_proxy'],
            pole=p['pole'],diameter_centered_estimate=D,curvature=float(max(abs(k[0]).max(),abs(k[1]).max())),
            area_normalized=f.C,positive_mass=4*np.pi+2*(f.th1+f.keep),
            outer_meridian=f.S+2*p['A']*p['th'],balls=balls))
    return allrows

def main():
    cfg=json.load(open(sys.argv[1]));out=Path(sys.argv[2]);good=[];reasons={};tested=0
    from itertools import product
    for args in product(*cfg['axes']):
        tested+=1
        try:
            f=Family(args)
            times=np.linspace(0,1,cfg['screen_times'])
            ps=[f.at(t) for t in times]
            D0=rough_diam(f,ps[0]);macro=abs(ps[0]['pole']-ps[-1]['pole'])/2
            reach=min(p['reach_proxy'] for p in ps)
            D1=rough_diam(f,ps[-1]);h=(ps[0]['pole']-D1)/2
            score=min(reach/(.1*D0)-1,macro/(.3*D0)-1)
            good.append((score,tuple(args),D0,macro,reach,h))
        except ValueError as err:
            reasons[str(err)]=reasons.get(str(err),0)+1
    good.sort(reverse=True)
    print('FIXED_CAP_COMPLETE_SCREEN',tested,len(good),reasons,good[:8],flush=True)
    chosen=[]
    for row in good:
        if all(sum(a!=b for a,b in zip(row[1],old[1]))>=2 for old in chosen):
            chosen.append(row)
        if len(chosen)==cfg['retained']:break
    worlds=[]
    for row in chosen:
        f=Family(row[1]);read=true_read(f,cfg['held']);worlds.append(dict(screen=row,times=read,S=f.S))
        print('COMPLETE_FIXED_CAP',row[1],json.dumps(read),flush=True)
    data=dict(tests=tested,passed=len(good),reasons=reasons,best=good[:20],worlds=worlds,
        statement='All physical capped spheres use one common cap shape at every time; numerical station estimates are separated from the prior rigorous unaltered family.')
    (out/'summary.json').write_text(json.dumps(data,indent=2)+'\n')
    np.savez_compressed(out/'constant_cap_family_parents.npz',six_parameters=np.array([x[1] for x in chosen]),
        times=np.linspace(0,1,cfg['held'][2]),cap_scale=AU,curvature_ramp_edge=D)
if __name__=='__main__':
    main()
