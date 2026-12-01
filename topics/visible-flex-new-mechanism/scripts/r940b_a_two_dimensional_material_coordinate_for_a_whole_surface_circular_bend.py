"""Spread the observed B0 labelled contraction across a true two-dimensional material bending field."""
import numpy as np
from scipy.optimize import brentq
from r940b_large_material_sphere_rotations_and_native_physical_two_jet_pullbacks import sphere_rows
from r940b_three_physical_fibre_translations_of_true_material_constellations import label_positions,clock
from r940c_bipolar_green_fields_and_single_pole_regular_cartesian_positions import chain,times
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def rotate(a,theta,Y):
    # Y has shape (N,3) or (N,K,3), and theta contains one angle per material label.
    v=np.asarray(theta).reshape((-1,)+(1,)*(Y.ndim-1))
    c=np.cos(v);s=np.sin(v);proj=np.sum(Y*a,axis=-1,keepdims=True)
    return c*Y+s*np.cross(a,Y)+(1.-c)*proj*a


def native_cut(x):
    def f(a):return clock(np.clip(a,0.,1.))
    def df(a):
        r=np.clip(a,0.,1.);return 30.*r*r*(1.-r)**2
    def ddf(a):
        r=np.clip(a,0.,1.);return 60.*r*(1.-r)*(1.-2*r)
    return chain(x,f,df,ddf)


class MaterialBend:
    def __init__(self,surface,path,labels,requested_length,side,spin,rim,ratio):
        self.labels=labels;self.rim=rim
        if not 0.<rim<.5 or not 0.<ratio<=1.:raise ValueError('invalid true material end band or controlled contraction')
        k=np.array([v[0] for v in labels]);r=np.array([v[1:] for v in labels])
        p=sphere_rows(k,*r.T)[:,0];v=p[1]-p[0];self.ell=v/np.linalg.norm(v)
        self.u0=p[0]@self.ell;self.span=v@self.ell
        h=np.eye(3)[np.argmin(abs(self.ell))];self.e2=h-self.ell*(self.ell@h);self.e2/=np.linalg.norm(self.e2)
        self.e3=np.cross(self.ell,self.e2)
        self.x0=label_positions(surface,labels,path,0.);self.x1=label_positions(surface,labels,path,1.)
        v=self.x1[1]-self.x1[0];self.d=np.linalg.norm(v);self.e=v/self.d
        b=np.eye(3)[np.argmin(abs(self.e))];b-=self.e*(b@self.e);b/=np.linalg.norm(b)
        self.n=np.cos(side)*b+np.sin(side)*np.cross(self.e,b);self.g=np.cross(self.n,self.e)
        self.center=self.x1.mean(axis=0);self.goal=self.d+ratio*(requested_length-self.d)
        if self.span<=0. or not 0.<self.goal<self.d:raise ValueError('the two true labelled end data require another bending chart')
        self.alpha=brentq(lambda a:np.sinc(a/np.pi)-self.goal/self.d,0.,np.pi)
        self.spin=float(spin);self.side=side
    def coordinate(self,S,coeff):
        z=S@self.ell;z[:,0]-=self.u0;z/=self.span
        z[:,0]-=self.rim;z/=1.-2*self.rim
        a=native_cut(z)
        h=coeff[0]*(S@self.e2)+coeff[1]*(S@self.e3)+coeff[2]*times(S@self.ell,S@self.e2)
        kh=chain(h,np.exp,np.exp,np.exp);num=times(a,kh)
        den=num-a;den[:,0]+=1.
        return times(num,chain(den,lambda x:1./x,lambda x:-1./x**2,lambda x:2./x**3))
    def apply(self,Y,S,t,coeff):
        if t==0.:return Y
        U=self.coordinate(S,coeff);u=U[:,0];v=2*u-1.
        amp=self.alpha*clock(t);psi0=self.spin*clock(t)
        theta=amp*v;psi=psi0*np.sin(np.pi*u)
        q=self.center+.5*self.d*v[:,None]*self.e
        c1=.5*self.d*v*np.sinc(theta/np.pi)
        c2=-.25*self.d*amp*(1.-v*v)*np.sinc(amp*(1.+v)/(2*np.pi))*np.sinc(amp*(1.-v)/(2*np.pi))
        center=self.center+c1[:,None]*self.e+c2[:,None]*self.g
        qp=self.d*self.e
        rot=lambda arr:rotate(self.n,theta,rotate(self.e,psi,arr))
        pprime=psi0*np.pi*np.cos(np.pi*u);psec=-psi0*np.pi**2*np.sin(np.pi*u)
        rn=rotate(self.e,-psi,np.broadcast_to(self.n,Y[:,0].shape))
        omega=2.*amp*rn+pprime[:,None]*self.e
        domega=-2.*amp*pprime[:,None]*np.cross(self.e,rn)+psec[:,None]*self.e
        x=Y[:,0]-q;B=np.cross(omega,x)
        grad=Y[:,1:3]+U[:,1:3,None]*B[:,None]
        common=np.cross(domega,x)+np.cross(omega,B)-np.cross(omega,qp)
        second=[]
        for k,(i,j) in enumerate(((1,1),(1,2),(2,2)),3):
            h=(Y[:,k]+U[:,i,None]*np.cross(omega,Y[:,j])+U[:,j,None]*np.cross(omega,Y[:,i])
               +U[:,k,None]*B+(U[:,i]*U[:,j])[:,None]*common)
            second.append(h)
        out=np.empty_like(Y);out[:,0]=center+rot(x);out[:,1:3]=rot(grad);out[:,3:]=rot(np.stack(second,axis=1))
        return out
    def description(self):
        return dict(material_labels=self.labels,fixed_terminal_frame_source=self.x1,axis=self.e,bend_normal=self.n,
            total_local_turn=2.*self.alpha,spin=self.spin,side=self.side,rim=self.rim,
            initial_chord=float(np.linalg.norm(self.x0[1]-self.x0[0])),requested_terminal_length=float(self.goal),
            terminal_analytic_length=self.d*np.sinc(self.alpha/np.pi),
            fixed_initial_position_and_both_material_derivatives=True,full_embedding_and_reach_verified=False)


@measured('B0_sampled_material_bending_coordinate_and_full_relative_metric_principal_curvature_model')
def optimize_material(bend,source,sphere,h,D,start):
    from r940b_true_phase_material_correspondence_and_rolling_on_the_B11_sphere import spectra
    from scipy.optimize import linprog
    c=np.asarray(start,dtype=float)
    def values(q):
        rows=[]
        for t,Y in source:
            z=bend.apply(Y,sphere,t,q);e,k,*_=spectra(z,h)
            rows.append(np.column_stack((-e[:,0],e[:,1],-k[:,0]*.1*D-1.,k[:,1]*.1*D-1.)))
        return np.vstack(rows)
    history=[]
    for _ in range(3):
        raw=values(c);ids=np.unique(np.argsort(raw,axis=0)[-55:].ravel());z=raw[ids].ravel()
        dirs=np.eye(3)*.001
        J=np.stack([((values(c+d)-values(c-d))[ids]/.002).ravel() for d in dirs],axis=1)
        sol=linprog([0.,0.,0.,1.],A_ub=np.column_stack((J,-np.ones(len(J)))),b_ub=-z,
                    bounds=[(-.55,.55)]*3+[(0.,None)],method='highs')
        if not sol.success:break
        old=float(np.max(raw));ss=[]
        for f in (1.,.4,.12):
            q=np.clip(c+f*sol.x[:3],-3.,3.);r=values(q);ss.append((float(np.max(r)),f,q))
        best=min(ss,key=lambda a:a[0]);history.append(dict(previous=old,new=best[0],gain=best[1]))
        if best[0]>=old-1e-8:break
        c=best[2]
    return c,history
