"""Solve the three undivided Gauss and Codazzi components across the full lower meridian of R395."""
import argparse
import importlib.util
import json
from pathlib import Path
import numpy as np
from scipy.sparse import bmat,block_diag,csr_matrix,eye,vstack
from scipy.sparse.linalg import spsolve

spec=importlib.util.spec_from_file_location('boundary',Path(__file__).with_name('3f95_short_waist_equator_codazzi_boundary.py'))
B=importlib.util.module_from_spec(spec);spec.loader.exec_module(B)
C=B.C


def metric(body,chart,t):
    raw=body.ref._data(chart,np.atleast_1d(t))
    r,z,b,c=[np.array(raw[j::4]) for j in range(4)]
    eps=body.eps**2/2
    E=r[1]**2+z[1]**2+eps*(10*b[1]**2+c[1]**2)
    Ev=2*(r[1]*r[2]+z[1]*z[2]+eps*(10*b[1]*b[2]+c[1]*c[2]))
    G=r[0]**2+eps*(64*b[0]**2+9*c[0]**2)
    Gv=2*(r[0]*r[1]+eps*(64*b[0]*b[1]+9*c[0]*c[1]))
    Gvv=2*(r[1]**2+r[0]*r[2]+eps*(64*(b[1]**2+b[0]*b[2])+9*(c[1]**2+c[0]*c[2])))
    f=np.sqrt(G);fv=Gv/(2*f);fvv=(Gvv-2*fv**2)/(2*f)
    kg=-(fvv-fv*Ev/(2*E))/(E*f)
    return np.sqrt(E),f,fv/f,kg,Ev


class Meridian:
    def __init__(self,body,panels,modes,warm,end=1.):
        self.body=body;self.d=modes;self.ns=panels
        self.ks=3*np.arange(1,modes+1)
        self.w=3*modes+2
        self.t=np.linspace(0,1,panels+1)
        self.x=np.r_[np.linspace(0,2,2*panels+1),2+np.linspace(0,end,panels+1)[1:]]
        self.angles=np.arange(4*modes+3)*2*np.pi/(3*(4*modes+3))
        cos=np.column_stack((np.ones_like(self.angles),np.cos(np.outer(self.angles,self.ks))))
        sin=np.sin(np.outer(self.angles,self.ks))
        self.n=np.pad(cos,((0,0),(0,2*modes+1)))
        self.m=np.pad(sin,((0,0),(modes+1,modes+1)))
        self.l=np.pad(cos,((0,0),(2*modes+1,0)))
        self.N,self.M,self.L=np.split(np.eye(self.w),[modes+1,2*modes+1])
        self.pc=cos.T*2/len(cos);self.pc[0]/=2;self.ps=sin.T*2/len(sin)
        self.arc=[];self.forms=[];self.kg=[];blocks=[]
        for j in (3,4,5):
            u=self.t*(end if j==5 else 1.)
            h=u[1]-u[0]
            a,f,p,k,_=metric(body,j,u)
            ma,mf,mp,mk,_=metric(body,j,(u[1:]+u[:-1])/2)
            self.arc.extend(ma*h)
            # Each source chart has its own native speed at its ends. Curvature is intrinsic.
            self.kg.extend(k if j==3 else k[1:])
            _,v,u,A,H,D=body.six(j,u,self.angles,mark=False)
            normal=np.cross(v,u);normal/=np.linalg.norm(normal,axis=-1,keepdims=True)
            dot=lambda q:np.sum(q*normal,axis=-1)
            form=np.hstack((dot(D)/f[:,None]**2@self.pc.T,
                            dot(H)/(a*f)[:,None]@self.ps.T,
                            dot(A)/a[:,None]**2@self.pc.T))
            self.forms.extend(form if j==3 else form[1:])
            for i in range(panels):
                s=ma[i]/mf[i];p=mp[i]
                rhs_n=s*np.vstack((np.zeros((1,self.w)),self.ks[:,None]*self.M))+p*(self.L-self.N)
                rhs_m=-s*self.ks[:,None]*self.L[1:]-2*p*self.M
                D0=np.vstack((self.N,self.M))/h
                H0=np.vstack((rhs_n,rhs_m))/2
                blocks.append((csr_matrix(-D0-H0),csr_matrix(D0-H0)))
        self.X0=np.array(self.forms)
        self.arc=np.asarray(self.arc);self.kg=np.asarray(self.kg)
        self.fi=metric(body,3,[0])[1][0];self.fo=metric(body,5,[1])[1][0]
        nk=self.w
        self.codazzi=csr_matrix((len(blocks)*(2*modes+1),len(self.x)*nk))
        from scipy.sparse import hstack
        z=csr_matrix((self.codazzi.shape[0],nk))
        self.codazzi=hstack((block_diag([q[0] for q in blocks]),z))+hstack((z,block_diag([q[1] for q in blocks])))
        self.codazzi=self.codazzi.tocsr()
        if warm:
            with np.load(warm,allow_pickle=False) as g:
                if str(g['field'])!=C.F.R.sha(body.coeff):raise ValueError('warm fixed metric')
                shape=g['shape'];v=g['v'];degree=(shape.shape[1]-1)//2
            for i,x in enumerate(self.x):
                if x<2+v[-1] or x<2:continue
                n=np.array([np.interp(x-2,v[::-1],shape[::-1,k]) for k in range(degree+1)])
                m=np.array([np.interp(x-2,v[::-1],shape[::-1,degree+1+k]) for k in range(degree)])
                N=n[0]+np.cos(np.outer(self.angles,3*np.arange(1,degree+1)))@n[1:]
                M=np.sin(np.outer(self.angles,3*np.arange(1,degree+1)))@m
                nn=np.zeros(modes+1);mm=np.zeros(modes);q=min(modes,degree)
                nn[:q+1]=n[:q+1];mm[:q]=m[:q]
                new=np.r_[nn,mm,self.pc@((self.kg[i]+M*M)/N)]
                w=np.clip((x-2-v[-1])/.08,0,1)
                self.X0[i]+=w*(new-self.X0[i])
        t,w=np.polynomial.legendre.leggauss(48)
        self.t=(t+1)*np.pi/3;self.tw=w*np.pi/3
        self.ph=np.sin(np.outer(self.t,self.ks))/self.ks
        self.mark_t=(t+1)*np.pi/6;self.mark_w=w*np.pi/6
        self.mark_h=np.sin(np.outer(self.mark_t,self.ks))/self.ks
        W=np.zeros((len(self.arc),len(self.x)))
        for i,d in enumerate(self.arc):
            W[i,i]=W[i,i+1]=d/2
        # Negative arclength integral from the outer equator to each cell midpoint.
        self.map_angle=-np.flip(np.cumsum(np.flip(W,axis=0),axis=0),axis=0)+W/2
        self.turn=W.sum(axis=0)

    def radius(self,x,f,sign):
        a=self.t+sign*f*self.ph@x[1:self.d+1]
        return 2*f/3*self.tw@np.sin(a),(2*sign*f*f/3)*((self.tw*np.cos(a))@self.ph)

    def closure(self,X):
        d=self.d
        J=np.zeros((2*d+6,*X.shape));y=np.zeros(len(J))
        for i,idx in enumerate((0,-1)):
            sign=2*i-1
            f=self.fi if i==0 else self.fo
            y[i*(d+1)]=X[idx,0]-sign/f;J[i*(d+1),idx]=self.N[0]
            y[i*(d+1)+1:(i+1)*(d+1)]=self.M@X[idx];J[i*(d+1)+1:(i+1)*(d+1),idx]=self.M
        j=2*d+2
        end=X[-1];th=self.mark_t+self.fo*self.mark_h@end[1:d+1]
        gain=np.sin(th)-np.cos(th)/np.sqrt(3)
        y[j]=self.fo*self.mark_w@gain-.1905
        J[j,-1,1:d+1]=self.fo**2*(self.mark_w*(np.cos(th)+np.sin(th)/np.sqrt(3)))@self.mark_h
        at_axis=self.L.sum(axis=0);l=X@at_axis;psi=self.map_angle@l
        y[j+1]=self.turn@l-np.pi;J[j+1]=self.turn[:,None]*at_axis
        y[j+2]=self.arc@np.cos(psi)
        J[j+2]=(-(self.arc*np.sin(psi))@self.map_angle)[:,None]*at_axis
        ri,di=self.radius(X[0],self.fi,-1);ro,do=self.radius(end,self.fo,1)
        y[j+3]=-self.arc@np.sin(psi)-ro+ri
        J[j+3]=(-(self.arc*np.cos(psi))@self.map_angle)[:,None]*at_axis
        J[j+3,0,1:d+1]+=di;J[j+3,-1,1:d+1]-=do
        return y,J.reshape(len(y),-1)

    def eq(self,X,cap=2.68):
        n,m,l=[X@z.T for z in (self.n,self.m,self.l)]
        gauss=l*n-m*m-self.kg[:,None]
        disc=np.hypot(l-n,2*m);tr=l+n
        k=(abs(tr)+disc)/2
        JK=(np.sign(tr)[:,:,None]*(self.l+self.n)+
            ((l-n)[:,:,None]*(self.l-self.n)+4*m[:,:,None]*self.m)/np.maximum(1e-12,disc[:,:,None]))/2
        G=[csr_matrix(lj[:,None]*self.n+nj[:,None]*self.l-2*mj[:,None]*self.m) for lj,nj,mj in zip(l,n,m)]
        W=[csr_matrix(j*(ki>cap)[:,None]) for j,ki in zip(JK,k)]
        cl,jc=self.contacts.equations(X) if hasattr(self,'contacts') else self.closure(X)
        self.boundary_rows=len(cl)
        weight=np.sqrt(2/len(self.angles))
        y=np.r_[self.codazzi@X.ravel(),weight*gauss.ravel(),weight*2*np.maximum(0,k-cap).ravel(),10*cl]
        jac=vstack((self.codazzi,weight*block_diag(G),weight*2*block_diag(W),10*csr_matrix(jc)),format='csr')
        diag=dict(gauss=np.max(abs(gauss)),codazzi=np.max(abs(self.codazzi@X.ravel())),
                  curvature=k.max(),closure=cl[-4:].tolist(),max_boundary=np.max(abs(cl)),nrange=[n.min(),n.max()])
        return y,jac,diag

    def solve(self,X,o):
        y,j,D=self.eq(X);print('initial',json.dumps(D),flush=True);damp=.01
        for step in range(o.steps):
            nbc=self.boundary_rows;local=j[:-nbc];Q=j[-nbc:].toarray()
            from scipy.sparse.linalg import splu
            normal=(local.T@local).tocsc()
            factor=splu(normal+damp*eye(normal.shape[0],format='csc'))
            Z=factor.solve(np.column_stack((-j.T@y,Q.T)))
            small=np.eye(nbc)+Q@Z[:,1:]
            dx=(Z[:,0]-Z[:,1:]@np.linalg.solve(small,Q@Z[:,0])).reshape(X.shape)
            if step==0:
                k=1e-6/max(1.,np.max(abs(dx)))
                fd=(self.eq(X+k*dx)[0]-self.eq(X-k*dx)[0])/(2*k)
                print('Jacobian check',np.linalg.norm(fd-j@dx.ravel())/max(1,np.linalg.norm(fd)),flush=True)
            for w in (1.,.5,.25,.125,.0625,.015625,.00390625):
                z,A,T=self.eq(X+w*dx)
                if z@z<y@y:
                    X+=w*dx;y,j,D=z,A,T;damp=max(1e-9,damp*(.35 if w>=.5 else 2))
                    print('accepted',step+1,w,np.linalg.norm(y),json.dumps(D),flush=True)
                    np.savez(o.out,x=self.x,shape=X,field=o.expected,modes=self.d,panels=self.ns,
                             charts=np.array([3,4,5]),opening=str(getattr(o,'opening',None)),target='R395-bare-angular-mean',fit=D.__str__())
                    break
            else:damp*=8
        return X


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('parent',type=Path);p.add_argument('out',type=Path)
    p.add_argument('--expected',required=True);p.add_argument('--panels',type=int,default=18)
    p.add_argument('--modes',type=int,default=4);p.add_argument('--steps',type=int,default=24)
    p.add_argument('--opening',type=Path);p.add_argument('--spokes',type=int,default=13)
    p.add_argument('--warm',type=Path);p.add_argument('--restart',type=Path)
    o=p.parse_args()
    with np.load(o.parent,allow_pickle=False) as f:
        co=f['c'].copy()
        if C.F.R.sha(co)!=o.expected or str(f['basis'])!=C.F.LAYOUT:raise ValueError('original coefficient digest')
        body=C.F.Outer(int(f['spans']),co)
    end=1.
    if o.opening:
        with np.load(o.opening,allow_pickle=False) as f:end=float(f['v'][0])
    model=Meridian(body,o.panels,o.modes,o.warm,end);X=model.X0
    if o.opening:
        sm=importlib.util.spec_from_file_location('holonomy',Path(__file__).with_name('3f95_short_waist_meridian_holonomy.py'))
        hol=importlib.util.module_from_spec(sm);sm.loader.exec_module(hol)
        model.contacts=hol.Contact(model,o.opening,o.spokes)
    if o.restart:
        with np.load(o.restart,allow_pickle=False) as f:
            if str(f['field'])!=o.expected:raise ValueError('wrong measure')
            old=f['shape'];x=f['x'];d=int(f['modes'])
        sub=min(d,model.d)
        for left,right,length in ((0,0,sub+1),(model.d+1,d+1,sub),(2*model.d+1,2*d+1,sub+1)):
            for j in range(length):X[:,left+j]=np.interp(model.x,x,old[:,right+j])
    model.solve(X,o)
