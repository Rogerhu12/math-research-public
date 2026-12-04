"""Optimize two material coordinates by their physical Dirichlet energies on one fixed annular position."""
from fractions import Fraction as F
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import minimize
from flint import arb
import r938_solve_for_one_spatial_support_between_the_two_wide_gauss_rims_in_homogeneous_longitude_coordinates as S
import r938_construct_the_full_wide_annulus_from_its_vertical_or_horizontal_spatial_support_and_check_the_actual_offset_tube as old
import r938_restore_the_actual_two_transverse_jets_on_a_thick_wide_support_using_a_positive_boundary_register_and_two_moments as J

class Coordinate:
    def __init__(self,knots,modes,angle):
        self.knots=np.r_[[0.]*6,knots,[1.]*6];self.degree=5;self.modes=np.array(modes);self.angle=angle
        size=len(self.knots)-6
        self.radial=BSpline(self.knots,np.eye(size)[:,3:-3],5,extrapolate=False)
        self.c=np.zeros((size-6,len(modes)))
        if angle:
            self.diff=np.eye(size)[:,3:-3]
        else:
            ds=self.knots[6:-1]-self.knots[1:-6]
            self.diff=5*np.diff(np.eye(size)[:,3:-3],axis=0)/ds[:,None]
    def rows(self,x,u,i,j):
        m=self.modes
        trig=(m**j)*np.cos(u[:,None]*m+(j-int(self.angle))*np.pi/2)
        return (self.radial(x,nu=i)[:,:,None]*trig[:,None,:]).reshape(len(x),-1)
    def value(self,x,u,i,j):
        base=(u if self.angle else x) if i+j==0 else float((i,j)==((0,1) if self.angle else (1,0)))
        trig=self.modes**j*np.cos(u[:,None]*self.modes+(j-int(self.angle))*np.pi/2)
        return base+((self.radial(x,nu=i)@self.c)*trig).sum(1)
    def control_rows(self,theta):
        w=self.modes if self.angle else np.ones(len(self.modes))
        trig=np.cos(theta[:,None]*self.modes)*w
        return (self.diff[:,None,:,None]*trig[None,:,None,:]).reshape(len(self.diff),len(theta),-1)
    def numeric_floor(self,count):
        m=self.modes;co=(self.diff@self.c)*(m if self.angle else 1)
        theta=S.tau*np.arange(count)/count
        foot=1+co@np.cos(m[:,None]*theta)
        return float(np.min(foot-(np.abs(co)@(m*m))[:,None]*(S.tau/count)**2/8))
    def certificate(self,count=256):
        def ar(z):return arb(z.numerator)/z.denominator
        C=[[F.from_float(float(v)) for v in row] for row in np.pad(self.c,((3,3),(0,0)))]
        modes=self.modes.tolist()
        if self.angle:C=[[a*m for a,m in zip(row,modes)] for row in C]
        else:
            knots=[F.from_float(float(k)) for k in self.knots]
            C=[[(b-a)*5/(knots[i+6]-knots[i+1]) for a,b in zip(row,C[i+1])] for i,row in enumerate(C[:-1])]
        cs=[[(arb.pi()*(2*j*m)/count).cos() for m in modes] for j in range(count)]
        worst=None
        for row in C:
            q=[ar(v) for v in row];M=ar(sum(abs(a)*m*m for a,m in zip(row,modes)))
            rem=M*(arb.pi()*2/count)**2/8
            for trig in cs:
                lb=1+sum(a*b for a,b in zip(q,trig))-rem
                if not lb>arb('0.015'):raise ValueError('The dyadic coordinate has an unresolved derivative lower bound')
                l=float(lb.lower());worst=l if worst is None else min(worst,l)
        return dict(strictly_above_015=True,lower_rounded_for_display=worst,angular_intervals=count,radial_control_rows=len(C))
    def inverse(self,target,other):
        if self.angle:
            lo=np.floor(target/(np.pi/2))*(np.pi/2);hi=lo+np.pi/2
        else:lo=np.zeros_like(target);hi=np.ones_like(target)
        q=np.clip(target,lo,hi)
        for _ in range(26):
            x,u=(other,q) if self.angle else (q,other)
            f=self.value(x,u,0,0)-target
            if np.max(abs(f))<3e-13:break
            g=self.value(x,u,0,1) if self.angle else self.value(x,u,1,0)
            lo=np.where(f<0,q,lo);hi=np.where(f>0,q,hi)
            proposal=q-f/g
            q=np.where(abs(f)<3e-14,q,np.where((proposal>=lo)&(proposal<=hi),proposal,(lo+hi)/2))
        if self.angle:f=self.value(other,q,0,0)-target
        else:f=self.value(q,other,0,0)-target
        err=float(np.max(abs(f)))
        if err>3e-8:raise ValueError('Coordinate inverse failed by '+str(err))
        return q,err

def samples(surface,knots,nrad,nang,turn):
    z,w=np.polynomial.legendre.leggauss(nrad);edges=np.r_[0.,knots,1.]
    x=((edges[:-1]+edges[1:])[:,None]/2+np.diff(edges)[:,None]*z/2).ravel()
    wx=(np.diff(edges)[:,None]*w/2).ravel()
    u=S.tau*(np.arange(nang)+turn)/nang
    s,v=np.meshgrid(x,u,indexing='ij');s=s.ravel();v=v.ravel()
    _,_,f=surface.geometry(s,v,None)
    T,U=f[1:3];E=S.dot(T,T);F0=S.dot(T,U);G=S.dot(U,U);area=np.linalg.norm(np.cross(U,T),axis=1)
    if min(area)<1e-11:raise ValueError('Singular harmonic coordinate sample')
    weight=np.repeat(wx,nang)*S.tau/nang/area
    return s,v,weight[:,None]*np.column_stack((G,-F0,E))

def fit(field,data,config):
    s,u,W=data;V=field.rows(s,u,1,0);T=field.rows(s,u,0,1)
    a,b,d=W.T;H=V.T@(a[:,None]*V+b[:,None]*T)+T.T@(b[:,None]*V+d[:,None]*T)
    rhs=V.T@(b if field.angle else a)+T.T@(d if field.angle else b)
    base=float(sum(d if field.angle else a))
    scale=1/np.sqrt(np.maximum(np.diag(H),1e-12));H=H*scale[:,None]*scale[None,:];rhs=rhs*scale
    H=(H+H.T)/2+config['ridge']*np.eye(len(rhs));chol=np.linalg.cholesky(H)
    def solve(v):return np.linalg.solve(chol.T,np.linalg.solve(chol,v))
    orig=-solve(rhs);coeff=orig.copy()
    grid=config['separation_angles'];theta=S.tau*np.arange(grid)/grid
    sep=field.control_rows(theta)*scale
    active={};iterations=[]
    for j in range(config['separation_rounds']):
        val=1+sep@coeff;small=np.argmin(val,axis=1);low=val[np.arange(len(val)),small]
        iterations.append(float(low.min()))
        for i in np.flatnonzero(low<config['floor']):active[i,int(small[i])]=sep[i,small[i]]
        if not active or low.min()>=config['floor']-1e-6:break
        B=np.stack(list(active.values()));r=1-config['floor']+B@orig;U=solve(B.T);block=B@U
        fun=lambda v:(.5*float(v@block@v)+float(r@v),block@v+r)
        res=minimize(fun,np.zeros(len(B)),jac=True,bounds=[(0,None)]*len(B),method='L-BFGS-B',options=dict(maxiter=650,ftol=2e-13,gtol=3e-8))
        coeff=orig+U@res.x
    field.c=(coeff*scale).reshape(field.c.shape)
    lb=field.numeric_floor(config['certificate_angles'])
    factor=min(1.,(1-config['safety_floor'])/max(1-lb,1e-20));field.c*=factor
    out=dict(sampled_initial_derivative_minima=iterations,selected_cuts=len(active),uniform_scale=factor,
        primal_energy_before=base,primal_energy_after=float(base+2*factor*rhs@coeff+factor*factor*coeff@H@coeff),
        positivity=field.certificate(config['certificate_angles']))
    return out

class Map:
    def __init__(self,world,r,theta):
        self.world=world;self.r=world.r;self.rims=J.IDENT;self.radial=r;self.theta=theta;self.error=0.
    def inverse_locations(self,y,v):
        if self.theta:
            u,e=self.theta.inverse(v,y);self.error=max(self.error,e)
        else:u=v
        x,e=self.radial.inverse(y,u);self.error=max(self.error,e)
        return x,u
    def block(self,y,v):
        x,u=self.inverse_locations(y,v)
        A=self.radial;D=self.theta
        rx,ru,rxx,rxu,ruu=[A.value(x,u,i,j) for i,j in ((1,0),(0,1),(2,0),(1,1),(0,2))]
        if D:
            wy,wu,wyy,wyu,wuu=[D.value(y,u,i,j) for i,j in ((1,0),(0,1),(2,0),(1,1),(0,2))]
        else:
            wy=wyy=wyu=wuu=np.zeros_like(y);wu=np.ones_like(y)
        K=np.stack((rx,ru,wy*rx,wy*ru+wu),axis=-1).reshape(-1,2,2)
        C=np.linalg.inv(K)
        R2=np.stack((rxx,rxu,rxu,ruu),axis=-1).reshape(-1,2,2)
        z0=wyy*rx**2+wy*rxx;z1=wyy*rx*ru+wyu*rx+wy*rxu
        z2=wyy*ru**2+2*wyu*ru+wy*ruu+wuu
        W2=np.stack((z0,z1,z1,z2),axis=-1).reshape(-1,2,2)
        Q,P,f=self.world.geometry(x,u,None)
        grad=np.einsum('nji,njk->nik',C,f[1:3].transpose(1,0,2))
        hess=f[[3,4,4,5]].transpose(1,0,2).reshape(-1,2,2,3)-R2[:,:,:,None]*grad[:,0,None,None,:]-W2[:,:,:,None]*grad[:,1,None,None,:]
        HH=np.einsum('nia,nijq,njb->nabq',C,hess,C)
        return Q,P,np.stack((f[0],grad[:,0],grad[:,1],HH[:,0,0],HH[:,0,1],HH[:,1,1]))
    def geometry(self,y,v,c=None,full=True):
        blocks=[self.block(y[i:i+256],v[i:i+256]) for i in range(0,len(y),256)]
        return tuple(np.concatenate(z,axis=1 if i==2 else 0) for i,z in enumerate(zip(*blocks)))
