"""Evaluate a compactly supported positive change of both actual material labels."""
from fractions import Fraction as F
import numpy as np
from scipy.interpolate import BSpline,make_interp_spline
import r938_enclose_the_complete_two_rim_green_position_and_its_two_angular_graph_determinants as bound
import r938_fit_the_physical_height_of_the_complete_wide_annulus_and_solve_its_two_harmonic_material_coordinates as core


class Density:
    def __init__(self,knots,c):
        self.spline=BSpline(knots,c,3);self.primitive=self.spline.antiderivative();self.k=2*np.arange(c.shape[1])
    def value(self,x,u,rad=0,ang=0):
        x,u=np.broadcast_arrays(x,u);m=self.k;sh=x.shape
        a=self.primitive(x.ravel()) if rad==-1 else self.spline(x.ravel(),nu=rad)
        if ang==-1:
            f=np.empty_like(a);f[:,0]=u.ravel()
            f[:,1:]=np.sin(u.ravel()[:,None]*m[1:])/m[1:]
        else:f=m**ang*np.cos(u.ravel()[:,None]*m+ang*np.pi/2)
        return np.einsum('ij,ij->i',a,f).reshape(sh)


def smooth(z):
    z=np.clip(z,0,1)
    return z**3*(10+z*(-15+6*z))


class Family:
    def __init__(self,Y,reg,c,metric,o):
        self.L=float(Y.L);x=np.linspace(0,1,o['radial_points']);n=o['angular_points']
        u=2*np.pi*np.arange(n)/n;xx,uu=np.meshgrid(x,u,indexing='ij')
        X=Y.field(x,u);density=np.linalg.norm(np.cross(X[2],X[1]),axis=-1)
        t,v=reg.jets(xx,uu,c);A,Q,_,_=metric.read(t[0]/self.L)
        target=np.sqrt(A*Q)*(t[1]*v[2]-t[2]*v[1])
        if min(density.min(),target.min())<=0:raise ValueError('Input registration has nonpositive density')
        a,b,c1,d=o['compact_support'];w=smooth((x-a)/(b-a))*smooth((d-x)/(d-c1))
        k=2*np.arange(o['modes']+1)
        if max(k)>=n/2:raise ValueError('Unresolved stored cosine mode')
        def spectrum(vals):
            q=np.fft.rfft(vals,axis=1);q=q[:,k].real*2/n;q[:,0]*=.5
            return make_interp_spline(x,q,k=3)
        O=spectrum(target);D=spectrum((density-target)*w[:,None]);self.knots=O.t
        if not np.array_equal(self.knots,D.t):raise ValueError('The positive cubics need a shared partition')
        j=np.arange(len(O.c));free=(O.t[j]>=a)&(O.t[j+4]<=d)
        D.c[~free]=0
        self.background=O.c;self.difference=D.c
        t=list(map(F,self.knots));self.mass=[(t[i+4]-t[i])/4 for i in j]
        centers=np.array([np.mean(O.t[i+1:i+4]) for i in j])
        h=smooth((centers-a)/(b-a))*smooth((d-centers)/(d-c1));h[~free]=0
        den=sum(f*F(float(v)) for f,v in zip(self.mass,h,strict=True))
        self.h=[F(float(v))/den for v in h]
        self.window=(a,d);self.guard_table=bound.TrigTable(o['guard_angles'],2*o['modes']+1)

    def make(self,rate):
        # The mathematical coefficients are exact rationals. The working
        # approximation below is within 'roundoff' of every coefficient.
        D=[[F(float(h))*F(float(rate)) for h in row] for row in self.difference]
        M=[sum(self.mass[j]*row[k] for j,row in enumerate(D)) for k in range(len(D[0]))]
        O=self.background;f=[];s=[];err=F(0)
        for j,row in enumerate(O):
            F0=[];S0=[]
            for k,val in enumerate(row):
                base=F(float(val));ff=base+D[j][k]-(self.h[j]*M[0] if k==0 else 0)
                ss=base+(self.h[j]*M[k] if k else 0)
                F0.append(float(ff));S0.append(float(ss))
                err=max(err,abs(F(F0[-1])-ff),abs(F(S0[-1])-ss))
            f.append(F0);s.append(S0)
        coeff=[O,np.array(f),np.array(s)];ev=float(np.nextafter(float(err),np.inf));lo=[]
        for arr in coeff:
            K=np.zeros((1,len(arr),2*(arr.shape[1]-1)+1,3),dtype=complex)
            K[0,:,::2,0]=arr
            v=self.guard_table.hull(K,0,ev);lo.append(float(v[0][0].min()))
        report=dict(fraction=rate,positive_control_lower=lo,roundoff=ev,
                    removed_normalized_total_density=float(M[0]),compact_support=list(self.window))
        if min(lo)<=0:return None,report
        return Map(*[Density(self.knots,v) for v in coeff],self.L),report


def solve(fun,slope,y,guess,l,r):
    p=np.clip(guess,l,r);lo=np.broadcast_to(l,p.shape).copy();hi=np.broadcast_to(r,p.shape).copy()
    for i in range(32):
        res=fun(p)-y;use=np.abs(res)>2e-13
        if not np.any(use):break
        lo=np.where(use&(res<0),p,lo);hi=np.where(use&(res>=0),p,hi)
        q=p-res/slope(p);ok=(q>lo)&(q<hi)
        p=np.where(use,np.where(ok,q,(lo+hi)/2),p)
    error=float(np.max(abs(fun(p)-y)))
    if error>5e-10:raise ArithmeticError('Cumulative inverse failed: '+str(error))
    return p,error


class Map:
    def __init__(self,omega,f,s,L):
        self.o=omega.value;self.f=f.value;self.s=s.value;self.L=L
    def inverse(self,v,w):
        # S first at fixed v, then T at the recovered angular label.
        period=2*np.pi;turn=np.floor(w/period);wr=w-turn*period
        u,e1=solve(lambda a:self.s(v,a,ang=-1),lambda a:self.s(v,a),
                   self.o(v,wr,ang=-1),wr,0.,period)
        u=u+turn*period
        x,e2=solve(lambda z:self.f(z,u,rad=-1),lambda z:self.f(z,u),
                   self.s(v,u,rad=-1),v,0.,1.)
        return x,u,max(e1,e2)
    def direct_jets(self,x,u,v,w):
        o,f,s=self.o,self.f,self.s
        # T(x,u)=(v,u).
        den=s(v,u);vx=f(x,u)/den
        vu=(f(x,u,-1,1)-s(v,u,-1,1))/den
        sx=s(v,u,1);su=s(v,u,0,1)
        vxx=(f(x,u,1)-sx*vx**2)/den
        vxu=(f(x,u,0,1)-vx*(sx*vu+su))/den
        vuu=(f(x,u,-1,2)-s(v,u,-1,2)-2*su*vu-sx*vu**2)/den
        # S(v,u)=(v,w). Its radial derivatives are taken at fixed u.
        den=o(v,w);wu=s(v,u)/den
        wv=(s(v,u,1,-1)-o(v,w,1,-1))/den
        ox=o(v,w,1);ou=o(v,w,0,1)
        wvv=(s(v,u,2,-1)-o(v,w,2,-1)-2*ox*wv-ou*wv**2)/den
        wvu=(sx-(ox+ou*wv)*wu)/den;wuu=(su-ou*wu**2)/den
        L=self.L
        t=np.stack((v*L,vx,L*vu,vxx/L,vxu,L*vuu))
        a=np.stack((w,wv*vx/L,wu+wv*vu,(wvv*vx**2+wv*vxx)/L**2,
                (wvv*vu*vx+wvu*vx+wv*vxu)/L,wvv*vu**2+2*wvu*vu+wuu+wv*vuu))
        return t,a
    def field(self,Y,old):
        x,u,err=self.inverse(old.tx,old.v);t,a=self.direct_jets(x,u,old.tx,old.v)
        X=core.flatten_derivatives(core.paired(Y,x,u),t,a)
        det=t[1]*a[2]-t[2]*a[1]
        return core.flatten_derivatives(X,old.t,old.a),x,u,dict(inverse_error=err,
            determinant_range=[float(det.min()),float(det.max())],maximum_s_displacement=float(np.max(abs(x-old.tx))*self.L),
            maximum_angle_displacement=float(np.max(abs(u-old.v))))
