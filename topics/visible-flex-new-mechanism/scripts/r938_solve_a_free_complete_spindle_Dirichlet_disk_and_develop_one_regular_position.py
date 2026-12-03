"""A positive gnomonic Dirichlet disk with a single regular Cartesian position field."""
from math import comb
import numpy as np
from scipy.interpolate import BPoly
from scipy.special import roots_legendre
from numpy.polynomial import Polynomial as Poly


def dot(a, b):
    return np.sum(a*b, axis=-1)


def polynomial_columns(degree, boundary_modes):
    columns = []
    for m in boundary_modes:
        p = {(m-j, j): float(np.real((1j)**j))*comb(m,j) for j in range(0,m+1,2)}
        columns.append(p)
    for i in range(0,degree+1,2):
        for j in range(0,degree+1-i,2):
            columns.append({(i,j):1.,(i+2,j):-1.,(i,j+2):-1.})
    return columns


def hessians(x,y,columns,rim):
    # Polynomial variables are the two Cartesian gnomonic coordinates divided by rim.
    xx,yy=np.broadcast_arrays(x/rim,y/rim)
    out=np.zeros(xx.shape+(len(columns),3))
    for k,p in enumerate(columns):
        for (i,j),v in p.items():
            if i>=2:out[...,k,0]+=v*i*(i-1)*xx**(i-2)*yy**j
            if i*j:out[...,k,1]+=v*i*j*xx**(i-1)*yy**(j-1)
            if j>=2:out[...,k,2]+=v*j*(j-1)*xx**i*yy**(j-2)
    return out/rim**2


def terms(x,y,h,columns,rim):
    c=1/np.sqrt(1+x*x+y*y)
    z=y*c
    d=np.sqrt(1-z*z);b=np.sqrt(1-h*h*z*z)
    # F-z F'=b/(hd), F''=(h²-1)/(h b d³). B in unit material sphere.
    A=b/(h*d)
    F2=(h*h-1)/(h*b*d**3)
    # gnomonic dx inverse: d xi/dx=c(e_x-xi_x xi).
    # D²U = c^{-1} B(dxi/dx,dxi/dx).
    xx=c*x;yy=c*y
    form=np.stack((1-xx*xx,-xx*yy,1-yy*yy),axis=-1)
    zy=np.stack((-xx*yy,1-yy*yy),axis=-1)
    h0=c[...,None]*(A[...,None]*form+F2[...,None]*
        np.stack((zy[...,0]**2,zy[...,0]*zy[...,1],zy[...,1]**2),axis=-1))
    return h0,hessians(x,y,columns,rim),c**4


def evaluate_form(t,coef):
    h0,b,target=t
    H=h0+np.einsum('...kj,k->...j',b,coef,optimize=True)
    det=H[...,0]*H[...,2]-H[...,1]**2
    lam=(H[...,0]+H[...,2]-np.hypot(H[...,0]-H[...,2],2*H[...,1]))/2
    return H,det-target,lam


class DirichletDisk:
    """Solve for the zero-boundary controls at each trial Dirichlet datum."""
    def __init__(self,spindle,bm,degree,work):
        self.S,self.r,self.h=spindle.S,spindle.r,spindle.h
        self.rim=np.tan(self.r);self.modes=np.asarray(bm)
        self.cols=polynomial_columns(degree,bm);self.nb=len(bm)
        t,w=roots_legendre(work)
        nu=4*(degree+max(bm)+3)
        v,a=np.meshgrid((t+1)/2,(np.arange(nu)+.217)*2*np.pi/nu,indexing='ij')
        # Equal planar area in radius-squared. All columns are smooth Cartesian polynomials.
        self.grid=terms(self.rim*np.sqrt(v)*np.cos(a),self.rim*np.sqrt(v)*np.sin(a),
                        self.h,self.cols,self.rim)
        self.weights=np.broadcast_to(np.sqrt(w[:,None]/(2*nu)),v.shape).ravel()
        self._cached={}

    def solve(self,bound):
        key=tuple(map(float,bound))
        if key in self._cached:return self._cached[key]
        control=np.r_[bound,np.zeros(len(self.cols)-self.nb)]
        b=self.grid[1][...,self.nb:,:]
        for it in range(14):
            A,e,lower=evaluate_form(self.grid,control)
            if lower.min()<=0:raise ValueError('Dirichlet input left positive Hessian cone')
            J=b[...,0]*A[...,2,None]-2*b[...,1]*A[...,1,None]+b[...,2]*A[...,0,None]
            J=J.reshape(-1,J.shape[-1])*self.weights[:,None]
            res=e.ravel()*self.weights; norm=float(res@res)
            dc=np.linalg.lstsq(J,-res,rcond=2e-12)[0]
            if np.linalg.norm(dc)<2e-14:break
            for n in range(15):
                trial=control.copy();trial[self.nb:]+=dc*(.5**n)
                _,err,lg=evaluate_form(self.grid,trial)
                nr=np.linalg.norm(err.ravel()*self.weights)**2
                if np.min(lg)>0 and nr<norm:control=trial;break
            else:break
        _,e,lower=evaluate_form(self.grid,control)
        row=dict(interior_newton_steps=it+1,positive_Hessian_min=float(lower.min()),
                 strong_Monge_Ampere_max=float(abs(e).max()),Dirichlet_modes=self.modes.tolist(),
                 input=list(key),zero_boundary_coefficients=control[self.nb:].tolist())
        self._cached[key]=control,row
        return control,row

    def shape(self,rad,u,control):
        rad,u=np.broadcast_arrays(rad,u);cs=np.cos(u);sn=np.sin(u);c=np.cos(rad)
        v=np.tan(rad)
        g=terms(v*cs,v*sn,self.h,self.cols,self.rim)
        H,res,lam=evaluate_form(g,control)
        a,b,d=np.moveaxis(H,-1,0)
        rr=(a*cs**2+2*b*cs*sn+d*sn**2)/(self.S*c**3)
        rt=((d-a)*cs*sn+b*(cs**2-sn**2))/(self.S*c**2)
        tt=(d*cs**2-2*b*cs*sn+a*sn**2)/(self.S*c)
        return rr,rt,tt,res,lam


def angular(values,u,j=0):
    n=2*(values.shape[-2]-1);k=np.arange(n//2+1,dtype=float)
    weight=np.full_like(k,2.);weight[[0,-1]]=1.
    phase=np.exp(1j*k[:,None]*u[None,:])*((1j*k)**j*weight)[:,None]
    return np.einsum('...kc,ku->...uc',values,phase,optimize=True).real


class PhysicalDisk:
    """Freeze one radial quintic times real Fourier position, including the true pole jet."""
    def __init__(self,operator,coeff,rings,angles):
        self.op=operator;self.coef=coeff;self.S,self.r=operator.S,operator.r
        self.v=np.cos(self.r);self.P=self.S*np.sin(self.r);self.n=angles
        u=np.arange(angles)*2*np.pi/angles
        cu,su=np.cos(u),np.sin(u);z=0*u
        T=np.stack((cu,su,z),axis=-1)
        E=np.stack((-su,cu,z),axis=-1)
        N=np.stack((z,z,z+1),axis=-1)
        X=np.zeros_like(N)
        state=np.stack((X,T,E,N))
        def rates(s,Y):
            X,T,E,N=Y
            k,m,l,_,_=operator.shape(s,u,coeff)
            return self.S*np.stack((T,-k[:,None]*N,-m[:,None]*N,k[:,None]*T+m[:,None]*E))
        r=np.linspace(0,self.r,rings)
        tab=[];frame_def=0.
        for i,s in enumerate(r):
            X,T,E,N=state
            k,_,_,_,_=operator.shape(s,u,coeff)
            data=np.stack((X,self.S*T,-self.S**2*k[:,None]*N))
            tab.append(np.fft.rfft(data,axis=1)/angles)
            fresh=state[1:].transpose(1,0,2)
            frame_def=max(frame_def,float(abs(fresh@fresh.swapaxes(1,2)-np.eye(3)).max()))
            if i+1==len(r):break
            h=r[i+1]-s
            k1=rates(s,state);k2=rates(s+h/2,state+k1*h/2)
            k3=rates(s+h/2,state+k2*h/2);k4=rates(s+h,state+k3*h)
            state=state+h*(k1+2*k2+2*k3+k4)/6
        tab=np.array(tab)
        # Pole in smooth Cartesian material coordinates:
        # only m=1 in the first derivative and m=0,2 in the second derivative.
        tab[0,0]=0
        tab[0,1]=0;tab[0,1,1]=np.array([self.S/2,-1j*self.S/2,0])
        tab[0,2,1::2]=0;tab[0,2,3:]=0;tab[0,2,:,:2]=0
        self.data=BPoly.from_derivatives(r,list(tab));self.frame_def=frame_def
        self.endpoint_coeff=self.data(self.r)
        self.deriv_coeff=[self.data(self.r,nu=i)*(-1/self.S)**i for i in range(3)]
        rim=self.six(np.array([self.r]),u)
        X,Dr,Du,Drr,Dru,Duu=rim[:,0]
        N=np.cross(Dr,Du);N=N/np.linalg.norm(N,axis=-1)[:,None]
        self.area=float(np.pi*np.mean(X[:,0]*Du[:,1]-X[:,1]*Du[:,0]))
        self.trace=float(2*np.pi*self.P*np.mean(-Dr[:,2]/self.S))

    def six(self,r,u):
        return np.array([angular(self.data(r,nu=i),u,j)
                         for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))])

    def jets(self,u,pole):
        Q=np.array([[angular(c,u,j) for j in range(3)] for c in self.deriv_coeff])
        Q[0,0,:,2]+=pole
        return Q

    def normal_jet(self,u):
        _,Dr,Du,Drr,Dru,Duu=self.six(np.array([self.r]),u)[:,0]
        cross0=np.cross(Dr,Du);den=np.linalg.norm(cross0,axis=-1)
        if np.min(den)<=1e-10:raise ValueError('Free disk rim lost regularity')
        N=cross0/den[:,None]
        Cu=np.cross(Dru,Du)+np.cross(Dr,Duu)
        Cr=np.cross(Drr,Du)+np.cross(Dr,Dru)
        Nu=(Cu-dot(Cu,N)[:,None]*N)/den[:,None]
        Nr=(Cr-dot(Cr,N)[:,None]*N)/den[:,None]
        cross=lambda v:(N[:,0]*v[:,1]-N[:,1]*v[:,0])/(N[:,:2]**2).sum(1)
        return np.arctan2(N[:,1],N[:,0]),cross(Nu),cross(Nr),N[:,2]

    def read(self,r,u):
        W=self.six(r,u);x,t,q,tt,tq,qq=W
        p=self.S*np.sin(r)[:,None]
        T=t/self.S;U=q/p[...,None]
        E=dot(T,T);F=dot(T,U);G=dot(U,U)
        mat=.5*(abs(E+G-2)+np.hypot(E-G,2*F));area=np.linalg.norm(np.cross(T,U),axis=-1)
        n=np.cross(T,U)/np.maximum(area,1e-100)[...,None]
        Hrr=-dot(n,tt)/self.S**2;Hrt=-dot(n,tq)/(self.S*p);Htt=-dot(n,qq)/p**2
        det=area**2;H=(Hrr*G-2*Hrt*F+Htt*E)/(2*det);K=(Hrr*Htt-Hrt**2)/det
        return dict(relative_Gram=float(mat.max()),normalized_area_min=float(area.min()),
            principal_curvature_peak=float((abs(H)+np.sqrt(np.maximum(0,H**2-K))).max()),
            frame_defect=float(self.frame_def),position_radius=float(np.linalg.norm(x,axis=-1).max()),
            position_gauss_error=float(abs(K-1/self.S**2).max()))

    def snapshot(self):
        return dict(disk_radial_breaks=self.data.x,disk_bernstein=self.data.c,
                    disk_gnomonic_coefficients=self.coef,disk_S=self.S,disk_r=self.r)
