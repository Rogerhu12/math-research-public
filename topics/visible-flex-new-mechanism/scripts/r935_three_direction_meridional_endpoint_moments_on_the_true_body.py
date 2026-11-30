"""One registered finite surface from positive meridional weights, three hard endpoint moments and shared jets."""
import numpy as np

from r885_complete_named_scientific_operands import aid
from r932_common_closed_phase_flow_and_visible_stationary_caps import rotate
from r935_actual_broad_shoulder_and_shared_closed_material import B,step
from r935_actual_long_shoulder_cartesian_curvature_contacts_and_image import dot


def normalized(x):
    l=np.linalg.norm(x,axis=-1)
    if not np.all(l>1e-10):raise ArithmeticError('vanishing proposed meridional tangent')
    return x/l[...,None]


def moment(U,w,mass,target,eps):
    lam=np.zeros(3);eye=np.eye(3)
    def read(q):
        v=U+w[:,None]*q;n=np.linalg.norm(v,axis=1)
        if np.min(n)<1e-5:return None
        T=v/n[:,None];P=eye-T[:,:,None]*T[:,None,:]
        H=np.einsum('n,nij->ij',mass*w/n,P)
        g=mass@T-target
        # Stable difference quotient (|U+wq|-|U|)/w, including the limit at w=0.
        value=mass@((2*(U@q)+w*(q@q))/(n+np.linalg.norm(U,axis=1)))-target@q
        return T,H,g,float(value),float(np.min(n))
    for it in range(45):
        state=read(lam)
        if state is None:raise ArithmeticError('singular normalized moment root')
        T,H,g,old,minimum=state;eigen=np.linalg.eigvalsh(H)
        if eigen[0]<=1e-9:raise ArithmeticError('degenerate true three-direction moment matrix')
        if np.linalg.norm(g)<=eps:
            return T,lam,dict(iterations=it,residual=float(np.linalg.norm(g)),
                minimum_tangent_numerator=minimum,minimum_hessian=float(eigen[0]))
        d=np.linalg.solve(H,-g)
        for j in range(28):
            h=2.**(-j);candidate=read(lam+h*d)
            if candidate is None:continue
            if candidate[3]<=old+1e-4*h*(g@d) or np.linalg.norm(candidate[2])<(1.-.2*h)*np.linalg.norm(g):
                lam+=h*d;break
        else:raise ArithmeticError('no nonsingular three-moment descent')
    raise ArithmeticError('three-moment root did not close')


def angle_table(S,options):
    nr,na,kind,collar,chirality,skew=options
    if na%2!=1 or nr<8 or not 0<collar<.5:raise ValueError('invalid positive-weight moment mesh')
    y=np.linspace(0.,B,nr+1);p=2*np.pi*np.arange(na)/na
    Y=S.orbit(y[:,None],p[None,:],0.)['six'];Hy=Y[:,:,1,:]
    m=np.sqrt(S.base.reference(y)['M'][:,0,0]);h=B/nr
    arc=np.r_[0.,np.cumsum(h*(m[:-1]+m[1:])/2)]
    path=arc/arc[-1];window=step(np.minimum(path,1-path)/collar)
    mass=h*m[1:-1];weights=window[1:-1]
    end=h*np.sum(Hy[1:-1],axis=0);L=float(np.sum(mass))
    delta=np.linalg.norm(end,axis=1)/L
    if np.min(delta)<=0 or np.max(delta)>=1:
        raise ValueError('an interior mean falls outside the unit directional capacity')
    direction=normalized(end)
    if kind!='source':
        end_tangents=normalized(Hy[-1]);e1=normalized(end_tangents-dot(direction,end_tangents)[:,None]*direction)
        e2=np.cross(direction,e1)
    z=np.zeros_like(Hy);roots=[];debits=[]
    old=normalized(Hy)
    for a in range(na):
        u=old[:,a]
        if kind!='source':
            # At both template endpoints the transverse component points toward the actual upper tangent.
            arg=chirality*2*np.pi*path+skew*np.sin(2*np.pi*path)*np.cos(p[a])
            nh=(delta[a]*direction[a]+np.sqrt(1-delta[a]**2)*
                (np.cos(arg)[:,None]*e1[a]+np.sin(arg)[:,None]*e2[a]))
            mixing=1. if kind=='helix' else .60
            u=normalized((1.-mixing*window[:,None])*u+mixing*window[:,None]*nh)
        t,lam,info=moment(u[1:-1],weights,mass,end[a],5e-12*L)
        z[1:-1,a]=m[1:-1,None]*t-Hy[1:-1,a]
        roots.append(lam.tolist());debits.append(info)
    # The clamped cubic tangent correction has zero endpoint derivative. Its exact full integral is
    # h*sum(interior z) because the slope terms telescope on this uniform material-y partition.
    zp=np.zeros_like(z);zp[1:-1]=(z[2:]-z[:-2])/(2*h)
    inc=h*(z[:-1]+z[1:])/2+h*h*(zp[:-1]-zp[1:])/12
    pos=np.concatenate((np.zeros_like(z[:1]),np.cumsum(inc,axis=0)))
    residual=pos[-1].copy();u=y/B
    f=step(u);f1=30*u*u*(1-u)**2/B;f2=60*u*(1-u)*(1-2*u)/B**2
    pos-=f[:,None,None]*residual;z-=f1[:,None,None]*residual;zp-=f2[:,None,None]*residual
    for v in (pos,z,zp):v[0]=0.;v[-1]=0.
    c=np.fft.rfft(np.stack((pos,z,zp),axis=2),axis=1)/na
    info=dict(option=options,roots=roots,minimum_J=min(v['minimum_hessian'] for v in debits),
              minimum_unnormalized=min(v['minimum_tangent_numerator'] for v in debits),
              maximum_residual=max(v['residual'] for v in debits),endpoint_corrector=float(abs(residual).max()),
              capacity_ratio=[float(np.min(delta)),float(np.max(delta))],angular_count=na,radial_panels=nr)
    return c,info


BASIS=np.array([[1,0,0,-10,15,-6],[0,1,0,-6,8,-3],[0,0,.5,-1.5,1.5,-.5],
                [0,0,0,10,-15,6],[0,0,0,-4,7,-3],[0,0,0,.5,-1,.5]],float)


class MomentSurface:
    def __init__(self,S,option,amplitude):
        self.parent=S;self.base=S.base;self.book=S.book
        self.option=list(option);self.amount=float(amplitude)
        self.c,self.report=self.book.unit('positive three-dimensional endpoint moment on every source angle',
                    [S.tag(),self.option],lambda:angle_table(S,self.option))
    def tag(self):return [self.parent.tag(),'three-dimensional source tangent moment and common C2 position table',self.option,self.amount]
    def original(self,*args):return self.parent.original(*args)
    def added_displacement(self):
        return self.parent.added_displacement()+float(4*(1+abs(self.amount)))
    def orbit(self,y,p,beta):
        y,p=np.broadcast_arrays(np.asarray(y,float),np.asarray(p,float))
        def read():
            out=self.parent.orbit(y,p,beta)['six'].copy();valid=(y>0.)&(y<B)
            if not valid.any():return dict(six=out)
            yy=y[valid];pa=p[valid]+beta;h=B/(len(self.c)-1)
            i=np.clip(np.floor(yy/h).astype(int),0,len(self.c)-2);t=(yy-i*h)/h
            k=np.arange(self.c.shape[1]);E=np.exp(1j*pa[:,None]*k)
            E[:,1:]*=2.;end=np.concatenate((self.c[i],self.c[i+1]),axis=2)
            orders=np.array([0,1,2,0,1,2])
            rows=[]
            for dr,da in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)):
                d=np.polynomial.polynomial.polyder(BASIS.T,m=dr,axis=0)
                b=np.polynomial.polynomial.polyval(t,d).T*h**(orders-dr)
                Z=np.einsum('nk,nkjc,nj->nc',E*(1j*k)**da,end,b,optimize=True).real
                rows.append(Z)
            result=np.stack(rows,axis=-2)
            out[valid]+=self.amount*rotate(result,beta)
            return dict(six=out)
        return self.book.unit('single registered Hermite-Fourier moment surface with all six true derivatives',
                     [self.tag(),aid(y),aid(p),float(beta)],read)
