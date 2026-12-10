"""Linear strain at an already displaced two-annulus disk, with free internal cuff.
All amplitudes below belong to the same explicitly defined signed physical cells.
The fixed outer backing and translated inner core are part of this trial class.
"""
import hashlib,json,os
from pathlib import Path
import numpy as np
from numpy.polynomial import Chebyshev
from scipy.integrate import cumulative_simpson,simpson
from scipy.interpolate import CubicSpline
from scipy.linalg import lstsq
from scipy.optimize import brentq

C=.40
M=4
MODE=2
TAU=.11
def primitive_tad(f,x):
    mid=len(x)//2
    v=(f[1:]+f[:-1])*np.diff(x)/2
    return np.r_[-np.cumsum(v[:mid][::-1])[::-1],0.,np.cumsum(v[mid:])]
def parts(x):
    a=np.clip(x,1e-12,1-1e-12);t=a*(1-a)
    b=np.exp(-TAU/t)
    return b,b*TAU*(1-2*a)/t**2
class Cell:
    def __init__(self):
        s=np.linspace(0.,1.,3201);b,_=parts(s)
        cum=cumulative_simpson(b,x=s,initial=0.)
        self.mass=float(cum[-1]);self.cdf=CubicSpline(s,cum/self.mass)
        r=C+(1-C)*s
        _,_,pp,j=self.P(r)
        dlog=np.divide(-pp,j,out=np.zeros_like(r),where=j>1e-180)
        dlog[j<=1e-180]=np.where(r[j<=1e-180]<(1+C)/2,1e180,-1e180)
        log=primitive_tad(dlog,r);log-=np.max(log)
        self.log=CubicSpline(s,np.maximum(log,-740.))
        y,_=self.Y(r);self.Yint=float(simpson(y,x=r))
    def P(self,r):
        x=np.clip((r-C)/(1-C),0.,1.);b,bx=parts(x)
        h=2*self.cdf(x)-1;hp=2*b/(self.mass*(1-C));hpp=2*bx/(self.mass*(1-C)**2)
        p=r**M*h
        pr=M*r**(M-1)*h+r**M*hp
        pp=M*(M-1)*r**(M-2)*h+2*M*r**(M-1)*hp+r**M*hpp
        return p,pr,pp,r**M*hp
    def Y(self,r):
        x=np.clip((r-C)/(1-C),0.,1.);l=self.log(x)
        _,_,pp,j=self.P(r);y=np.where(l> -680.,np.exp(np.minimum(0.,l)),0.)
        yp=np.divide(-pp*y,j,out=np.zeros_like(r),where=(y!=0)&(j>1e-200))
        return y,yp
    def fields(self,r):
        ir=r<C;k=np.where(ir,C,1.);factor=np.where(ir,-C**M,1.)
        p,pr,pp,j=self.P(r/k);y,yp=self.Y(r/k)
        return factor*p,factor/k*pr,factor/k**2*pp,factor/k*j,ir,y,yp/k
def stack(*z):return np.stack(z,axis=-1)
def dot(a,b):return np.sum(a*b,axis=-1)
class Grid:
    def __init__(self,cell,nr,nq,kind='middle'):
        self.cell=cell
        if kind=='middle':s=(np.arange(nr)+.5)/nr
        elif kind=='uniform':s=np.linspace(0,1,nr)
        else:s=(1-np.cos(np.linspace(0,np.pi,nr)))/2
        rs=np.unique(np.r_[C*C+(C-C*C)*s,C+(1-C)*s])
        qs=(np.arange(nq)+(.5 if kind=='middle' else 0))*np.pi/(MODE*(nq if kind=='middle' else nq-1))
        rr,qq=np.meshgrid(rs,qs,indexing='ij');self.r=rr.ravel();self.q=qq.ravel()
        self.p,self.pr,self.pp,self.j,self.inner,self.y,self.yp=cell.fields(self.r)
        self.s=np.sin(MODE*self.q);self.c=np.cos(MODE*self.q)
    def geometry(self,sigma,A,B):
        r=self.r;u=sigma*self.pr*self.c;v=-MODE*sigma*self.p*self.s/r
        alpha=np.where(self.inner,-B,A);y=alpha*self.y;yp=alpha*self.yp
        z=y*sigma*self.pr*self.s/MODE
        one=np.ones_like(r);zero=np.zeros_like(r)
        rt=stack(1-y*u,z,u+y);qt=stack(-y*v-z,one,v)
        gr=dot(rt,rt);gq=dot(qt,qt);gm=dot(rt,qt);gd=gr*gq-gm**2
        L=sigma*self.pp*self.c;mm=-MODE*sigma*(self.pr-self.p/r)*self.s/r
        n=sigma*self.j*self.c/r
        G=1+u*u+v*v;c2=(1+y*y+z*z)/(G+(z+y*v)**2);c=np.sqrt(c2)
        K=(c2*(L*n-mm*mm)+yp*y/(r*c2))/gd
        curvature=zero.copy()
        for sign in (-1,1):
            tr=(c*(L*gq+n*gr-2*mm*gm)+sign*(yp*gq+y*gr/r)/c)/gd
            curvature=np.maximum(curvature,(abs(tr)+np.sqrt(np.maximum(0.,tr*tr-4*K)))/2)
        return dict(rt=rt,qt=qt,gr=gr,gq=gq,gm=gm,gd=gd,u=u,v=v,
                geo=dict(C=float(curvature.max()),opposite=float(np.maximum(0.,np.where(yp*y>0,K,0.)).max()),
                         jac=float((1+y*y*(sigma*self.pr*self.s/MODE)*(sigma*self.pr*self.s/MODE+v)-abs(y*u)).min())))
    def strain(self,g,dr,dq):
        rt=g['rt'];qt=g['qt']
        return np.r_[2*dot(rt,dr)/g['gr'],(dot(rt,dq)+dot(qt,dr))/np.sqrt(g['gr']*g['gq']),2*dot(qt,dq)/g['gq']]
    def seed(self,g,sigma,inner):
        # Both true midpoint infinitesimal fields are normalized to height 1
        # on the entire inner core and zero on the fixed exterior.
        y=-np.where(self.inner==inner,self.y,0.)/(self.cell.Yint*(C if inner else 1.))
        z=y*sigma*self.pr*self.s/MODE;zero=np.zeros_like(y)
        return self.strain(g,stack(-y*g['u'],z,y),stack(-z-y*g['v'],zero,zero))
    def design(self,sigma,A,B,d,kmax,env):
        g=self.geometry(sigma,A,B);r=self.r;q=self.q
        xx=(r-C*C)/(1-C*C);x=np.clip(xx,1e-9,1-1e-9);t=x*(1-x)
        chi=np.exp(-env/t+4*env)
        # Both material boundary circles remain fixed to all correction orders.
        chip=chi*env*(1-2*x)/t**2/(1-C*C)
        z0=np.zeros_like(r);columns=[];names=[]
        ref=self.seed(g,sigma,False)
        columns.append(self.seed(g,sigma,True)-ref);names.append('two independent signed cells')
        for l in range(d+1):
            poly=Chebyshev.basis(l);val=poly(2*xx-1)
            f=chi*val;fp=chip*val+chi*poly.deriv()(2*xx-1)*2/(1-C*C)
            for k in range(kmax+1):
                j=MODE*k;co=np.cos(j*q);si=np.sin(j*q)
                ur=stack(fp*co,z0,z0);uq=stack(-j*f*si,f*co,z0)/r[:,None]
                columns.append(self.strain(g,ur,uq));names.append(('U',l,k))
                if k:
                    vr=stack(z0,fp*si,z0);vq=stack(-f*si,j*f*co,z0)/r[:,None]
                    columns.append(self.strain(g,vr,vq));names.append(('V',l,k))
                wr=stack(z0,z0,fp*co);wq=stack(z0,z0,-j*f*si)/r[:,None]
                columns.append(self.strain(g,wr,wq));names.append(('W',l,k))
        return np.column_stack(columns),ref,g['geo'],names
def imbalance(cell,sigma,A,B,n):
    x=np.linspace(0,1,n);q=np.linspace(0,np.pi/MODE,55)
    si=np.sin(MODE*q)[None,:];co=np.cos(MODE*q)[None,:];total=0.
    for k,alpha,p_scale in ((C,-B,-C**M),(1.,A,1.)):
        rb=C+(1-C)*x;r=k*rb[:,None];p,pr,pp,j=cell.P(rb);yv,ypv=cell.Y(rb)
        u=sigma*p_scale*pr[:,None]*co/k;v=-MODE*sigma*p_scale*p[:,None]*si/r
        y=alpha*yv[:,None];yp=alpha*ypv[:,None]/k
        z=y*sigma*p_scale*pr[:,None]*si/(k*MODE)
        val=-r*(yp*(-y+z*v)**2+y/r*(z*u)**2)/(1+y*y+z*z)
        total+=float(2*MODE*simpson(simpson(val,x=q,axis=1),x=k*rb))
    return total
def balance(cell,sigma,A):
    if A==0:return 0.,[]
    a=imbalance(cell,sigma,A,0.,801)
    ratios=np.geomspace(.02,48.,35)
    old=0.;before=a;audit=[[0.,a]]
    for ratio in ratios:
        now=imbalance(cell,sigma,A,A*ratio,801);audit.append([float(ratio),now])
        if before*now<=0 and before!=now:
            return float(brentq(lambda t:imbalance(cell,sigma,A,t,801),A*old,A*ratio,xtol=5e-15,rtol=1e-14)),audit
        old=float(ratio);before=now
    return None,audit
def run():
    name=os.environ['SCIENCE_INPUT'];sigma,A={'small':(.035,.015625),'middle':(.12,.1875),'broad':(.24,1.25)}[name]
    cell=Cell();B,bracket=balance(cell,sigma,A)
    if B is None:
        result=dict(name=name,c=C,sigma=sigma,A=A,gamma=TAU*(1-C)**2,guard='no bracketed positive balancing root',bracket=bracket)
        Path('linear-return.json').write_text(json.dumps(result,separators=(',',':'),allow_nan=False)+'\n')
        print('PHYSICAL_GUARD',name,sigma,A,bracket,flush=True);return
    info=dict(name=name,c=C,gamma=TAU*(1-C)**2,sigma=sigma,A=A,B=B,I0=imbalance(cell,sigma,A,B,1281),
            bracket=bracket,source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),stroke=(A-C*B)*cell.Yint,
            y_integral=cell.Yint,calibration=[],rows=[])
    for d,k,env,nr,nq in [(6,2,.045,30,15),(10,4,.045,45,20),(13,6,.045,61,27),(13,6,.016,61,27)]:
        train=Grid(cell,nr,nq);test=Grid(cell,2*nr+1,2*nq+1,'cosine');test2=Grid(cell,2*nr+1,2*nq+1,'uniform')
        if not info['calibration']:
            for probe in (train,test,test2):
                g=probe.geometry(sigma,0.,0.)
                info['calibration'].append([float(np.max(abs(probe.seed(g,sigma,side)))) for side in (False,True)])
        X,v,geo,names=train.design(sigma,A,B,d,k,env)
        norms=np.sqrt(np.mean(X*X,axis=0));norms=np.maximum(norms,1e-14)
        coef,_,rank,svals=lstsq(X/norms,-v,cond=2e-11,lapack_driver='gelsd');coef/=norms
        row=dict(d=d,kmax=k,env=env,rank=int(rank),cols=len(coef),weights=coef.tolist(),
                 min_singular=float(svals[-1]),max_singular=float(svals[0]),training=float(np.max(abs(v+X@coef))),
                 seed_fraction=float(coef[0]),held=[])
        for probe in (test,test2):
            # Each held grid is evaluated separately before its dense array is released.
            xx,ref,geom,_=probe.design(sigma,A,B,d,k,env);err=np.abs(ref+xx@coef).reshape(3,-1)
            row['held'].append(dict(components=err.max(axis=1).tolist(),rms=float(np.sqrt(np.mean(err**2))),
                           seed=float(np.max(abs(ref))),geometry=geom))
            del xx
        info['rows'].append(row)
        print('FIRST_AT_DISPLACED',name,d,k,env,rank,row['training'],[obj['components'] for obj in row['held']],flush=True)
    Path('linear-return.json').write_text(json.dumps(info,separators=(',',':'),allow_nan=False)+'\n')
    print('PHYSICAL',name,sigma,A,B,info['I0'],info['stroke'],info['calibration'],info['rows'][-1]['held'][0]['geometry'],flush=True)
if __name__=='__main__':run()
