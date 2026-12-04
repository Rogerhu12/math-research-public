"""Use real curve length on every entire latitude and determine one transverse lapse for the whole circle."""
from math import comb
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.integrate import cumulative_simpson
from r938_build_a_quarter_symmetric_radial_annulus_from_both_archived_negative_smyth_rims import dot


def bernstein5(y):
    return np.stack([comb(5,j)*y**j*(1-y)**(5-j) for j in range(6)],axis=-1)


def density4(y):
    return np.stack([comb(4,j)*y**j*(1-y)**(4-j) for j in range(5)],axis=-1)


class Registration:
    def __init__(self,world,L):
        self.L=L;self.w=world
        # This width is a chart parameter shared by the entire circumference.
        phi=np.arange(4096)*2*np.pi/4096
        d=.13
        for j in range(30):
            a=L*world.i0(phi);ap=L*L*world.i1(phi)
            b=L*world.i0(phi+np.pi/2);bp=-L*L*world.i1(phi+np.pi/2)
            c=(1-d*(2*(a+b)+d*(ap-bp)/4)/5)/(1-4*d/5)
            if min(np.min(a+d*ap/4),np.min(b-d*bp/4),np.min(c))>.025:break
            d*=.72
        else:raise ValueError('The prescribed true radial metric jets do not give a positive collar chart')
        self.width=d

    def transport(self,x,u):
        d=self.width;w=self.w;L=self.L
        y=np.minimum(x,1-x)/d;y=np.clip(y,0,1)
        B=density4(y);I=bernstein5(y)
        # Integral from 0 to y of B_i^4 is the sum of the last 5-i Bernstein-5 terms /5.
        I=np.flip(np.cumsum(np.flip(I,axis=1),axis=1),axis=1)[:,1:]/5
        ones=np.ones((len(x),1));left=x<d;right=x>1-d
        outputs=[]
        for j in range(3):
            a=L*w.i0(u,j);ap=L*L*w.i1(u,j)
            b=L*w.i0(u+np.pi/2,j);bp=-L*L*w.i1(u+np.pi/2,j)
            c=((1 if j==0 else 0)-d*(2*(a+b)+d*(ap-bp)/4)/5)/(1-4*d/5)
            src=np.stack((a,a+d*ap/4,c,c,c));end=np.stack((b,b-d*bp/4,c,c,c))
            t=(x[:,None]-d)*c[None,:]+d*src.sum(axis=0)/5
            tx=ones*c
            t[left]=d*I[left]@src;tx[left]=B[left]@src
            t[right]=(1. if j==0 else 0.)-d*I[right]@end;tx[right]=B[right]@end
            outputs.append((t,tx))
        return outputs

    def evaluate(self,x,n,par,keep=False):
        phi=2*np.pi*np.arange(n+1)/n
        (t,tx),(tu,txu),(tuu,_)=self.transport(x,phi)
        X,T,U,TT,TU,UU=self.w.cartesian(t,phi[None,:],par)
        uvec=U+T*tu[:,:,None];a=T*tx[:,:,None]
        ux=(TU+TT*tu[:,:,None])*tx[:,:,None]+T*txu[:,:,None]
        l=np.linalg.norm(uvec,axis=-1)
        lx=dot(ux,uvec)/l;dphi=2*np.pi/n
        cum=cumulative_simpson(l,dx=dphi,axis=1,initial=0.)
        cumx=cumulative_simpson(lx,dx=dphi,axis=1,initial=0.)
        p=cum[:,-1]/(2*np.pi);px=cumx[:,-1]/(2*np.pi)
        mat=cum/p[:,None]
        pret=(px[:,None]*mat-cumx)/l
        axis=a+uvec*pret[:,:,None]
        F=dot(axis,uvec)/l;E=dot(axis,axis)
        E=E[:,:-1];F=F[:,:-1]
        # Choose a single positive lapse per complete ring. The two
        # Loewner inequalities give an interval for each trial error.
        def interval(e):
            e=e[:,None]
            lo=np.max((E+F*F/e)/(1+e),axis=1)
            hi=np.min((E-F*F/e)/np.maximum(1-e,1.e-15),axis=1)
            return lo,hi
        low=np.zeros(len(x));high=np.ones(len(x))
        for it in range(32):
            mid=(low+high)/2;lo,hi=interval(mid);ok=lo<=hi
            high=np.where(ok,mid,high);low=np.where(ok,low,mid)
        lo,hi=interval(high);good=(lo<=hi)&(high<1-1e-9)
        lapse=np.where(good,np.sqrt(np.maximum((lo+hi)/2,1.e-10)),np.sqrt(np.maximum(np.mean(E,axis=1),1.e-10)))
        eu=E/lapse[:,None]**2;f=F/lapse[:,None]
        signed=eu-1;gram=(np.abs(signed)+np.sqrt(signed*signed+4*f*f))/2
        pos=np.unravel_index(np.argmax(gram),gram.shape)
        # Equal-arclength labels map a fixed material quarter on the same physical latitude.
        ar=mat[:,:-1];q=(ar+np.pi/2)%(2*np.pi)
        Xshift=np.asarray([np.column_stack([np.interp(qj,m,xj[:,i]) for i in range(3)])
                  for qj,m,xj in zip(q,mat,X)])
        eps=dict(worst_gram=float(gram[pos]),at=[float(x[pos[0]]),float(ar[pos])],
             interval_error_floor_peak=float(max(high)),all_stations_below_one=bool(all(good)),
             minimum_chart_density=float(tx.min()),minimum_lapse=float(lapse.min()),maximum_lapse=float(lapse.max()),
             P_range=[float(p.min()),float(p.max())],partial_six_rim=dict(P=p[[0,-1]].tolist(),
             P_x=px[[0,-1]].tolist(),lapse=lapse[[0,-1]].tolist()),end_registration_error=float(
             max(np.max(abs((self.w.r.angles(self.w.r.source['u'])-np.interp(self.w.r.source['u'],mat[0],phi)+np.pi)%(2*np.pi)-np.pi)),
             np.max(abs(((self.w.r.angles(self.w.r.source['u'])-np.pi/2)%(2*np.pi)-
             np.interp((self.w.r.source['u']-np.pi/2)%(2*np.pi),mat[-1],phi)+np.pi)%(2*np.pi)-np.pi)))))
        if keep:return eps,dict(t=t,phi=phi,u=mat,X=X,P=p,Px=px,lapse=lapse,F_over_P=F,E=E,Xphase=Xshift)
        return eps, (signed,f,p,lapse,X[:,:-1],Xshift)


def frozen_read(x,E,F,radius,lapse,at):
    P=radius(x)[:,None];L=lapse(x)[:,None]
    gp=at[:,None]/P;c=gp*gp
    e=E/L**2;b=F*gp/L
    return float(np.max((np.abs(e+c-2)+np.sqrt((e-c)**2+4*b*b))/2))
