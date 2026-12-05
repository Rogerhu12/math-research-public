"""Differentiate the three measured unshifted angle periods, eikonal modes and material metric in one radius design."""
import numpy as np
from scipy.linalg import cho_factor,cho_solve
import r939_construct_the_three_moving_ruled_cap_bridges_by_two_weighted_harmonic_fields_on_one_designed_cylindrical_metric as fld

def gradients(C):
    return np.stack(C.data[1:3],axis=1)


def contract(a,M,b):
    return np.einsum('ni,nij,nj->n',a,M,b)


class Trial:
    def __init__(self,s,u,L,W,G,settings):
        self.s=s;self.u=u;self.L=L;self.diam=settings['radius'];self.old=W
        self.G=G.reshape(-1,2,2);self.native=[fld.cylindrical(w) for w in W]
        self.basis=[fld.Basis(s,u,L,settings['controls'],settings['modes'],c) for c in (False,True)]
        self.grad=[gradients(c) for c in self.basis];self.w=self.basis[0].w
        J=fld.g.Jet;U=J(u,0.,1.);x=J(s/L,1/L)
        gate=fld.original.preceding.bump(s,L)
        def cap(center,width):
            y=(x-center)/width;b=(1-y*y).power(4);b.a[:,abs(y.a[0])>=1]=0.;return b
        mode=(2*U).cos()
        self.rb=[gate,gate*(2*x-1),gate*mode,gate*(2*U).sin(),cap(.64,.26),
                 cap(.64,.26)*mode,cap(.25,.22),cap(.25,.22)*mode]
        self.nrad=len(self.rb)
        self.cm=np.stack((gate.a[0],(gate*(2*x-1)).a[0],(gate*mode).a[0]),axis=-1).reshape(s.size,-1)
        self.count=3*self.nrad+7
        self.budget=np.r_[np.full(3*self.nrad,.23),[.4,.35,.22,.38,.32,.20,.20]]
        self.mom=np.stack((np.ones(s.shape),np.cos(2*u),np.sin(2*u),2*s/L-1),axis=-1).reshape(s.size,4)
        self.D=np.stack([b.a for b in self.rb],axis=-1)

    def radii(self,c):
        out=[]
        for j,(r,_,_) in enumerate(self.native):
            a=c[j*self.nrad:(j+1)*self.nrad]
            out.append(r*fld.g.Jet.array(self.D@a).exp())
        return out

    def reference(self,c,want):
        o=3*self.nrad;p=self.cm
        a=np.exp(p@c[o:o+3]);b=np.exp(p@c[o+3:o+6]);h=p[:,0]*c[-1]
        C=np.zeros_like(self.G);C[:,0,0]=a;C[:,1,1]=b;C[:,0,1]=h
        I=np.swapaxes(C,1,2)@self.G@C
        dd=[]
        if want:
            for i in range(7):
                d=np.zeros_like(C)
                if i<3:d[:,0,0]=a*p[:,i]
                elif i<6:d[:,1,1]=b*p[:,i-3]
                else:d[:,0,1]=p[:,0]
                w=np.swapaxes(d,1,2)@self.G@C;dd.append(w+np.swapaxes(w,1,2))
        return I,dd

    def solve(self,j,R,G,dG,want):
        n=self.s.size;Ktot=self.count;cols=list(range(j*self.nrad,(j+1)*self.nrad))+list(range(3*self.nrad,Ktot))
        r=R.a[0].ravel();dr=R.a[1:3].reshape(2,n).T
        k=G-dr[:,:,None]*dr[:,None,:];lmin=np.linalg.eigvalsh(k)[:,0].min()
        if lmin<=1e-7:raise ValueError('The physical radius exhausts the proposed common metric')
        inv=np.linalg.inv(k);A=inv*(np.sqrt(np.linalg.det(k))/r)[:,None,None]
        z=self.native[j][2].a[1:3].reshape(2,n).T
        b=self.grad[0];nc=b.shape[-1]
        def stiffness(A,b):
            B=np.einsum('nij,njk->nik',A,b)
            gram=b.reshape(-1,b.shape[-1]).T@(B*self.w[:,None,None]).reshape(-1,b.shape[-1])
            return cho_factor((gram+gram.T)/2),B
        cK,ab=stiffness(A,b)
        def source(V):
            return np.einsum('nid,ni,n->d',ab,V,self.w,optimize=True)
        v=np.zeros_like(z);v[:,0]=1/self.L
        coeff=cho_solve(cK,-np.stack((source(z),source(v)),axis=1))
        z=z+(b@coeff[:,0]);v=v+(b@coeff[:,1])
        P=float(self.w@contract(z,A,v));cap=float(self.w@contract(v,A,v))
        ez=contract(z,inv,z);wt=self.w/self.w.sum()
        moments=np.einsum('nm,n,n->m',self.mom,np.log(ez+1e-12),wt)
        rows=np.r_[(P-2*np.pi)/(2*np.pi),.16*moments];jac=np.zeros((len(rows),Ktot))
        if want:
            dA=[];dinv=[]
            for i in range(len(cols)):
                if i<self.nrad:
                    f=self.D[0,:,:,i].ravel();dw=dr*f[:,None]+r[:,None]*self.D[1:3,:,:,i].reshape(2,n).T
                    dk=-(dw[:,:,None]*dr[:,None,:]+dr[:,:,None]*dw[:,None,:])
                else:dk=dG[i-self.nrad];f=0.
                h=inv@dk;di=-(h@inv)
                dA.append((.5*np.trace(h,axis1=1,axis2=2)-f)[:,None,None]*A)
                dA[-1]-=h@A;dinv.append(di)
            dA=np.stack(dA,axis=-1);di=np.stack(dinv,axis=-1)
            az=np.einsum('nijd,nj->nid',dA,z)
            # The fixed-boundary Galerkin stationarity annihilates both state derivatives in dP.
            dp=np.einsum('n,ni,nid->d',self.w,v,az)
            rhs=-b.reshape(-1,nc).T@(az*self.w[:,None,None]).reshape(-1,len(cols))
            dz=np.einsum('nik,kd->nid',b,cho_solve(cK,rhs))
            de=np.einsum('ni,nijd,nj->nd',z,di,z)+2*np.einsum('ni,nid->nd',(inv@z[:,:,None])[:,:,0],dz)
            jac[0,cols]=dp/(2*np.pi)
            jac[1:,cols]=.16*((wt[:,None]*self.mom).T@(de/(ez+1e-12)[:,None]))
        stat=dict(period=P,capacity=cap,required_shift=float((2*np.pi-P)/cap),
                  min_k=float(lmin),eikonal=[float(ez.min()),float(ez.max())],log_moments=moments.tolist())
        return rows,jac,stat

    def evaluate(self,c,want):
        G,dG=self.reference(c,want);rad=self.radii(c);tr=[];ja=[];out=[]
        for j in range(3):
            q,d,b=self.solve(j,rad[j],G,dG,want);tr.extend(q);ja.extend(d);out.append(b)
        return np.asarray(tr),np.asarray(ja),out

    def physical(self,c,amp,coeff=None):
        rad=self.radii(c);G,_=self.reference(c,False);s,u=self.s,self.u;Y=[];out=[]
        if coeff is None:coeff=[];fit=True
        else:fit=False
        for j,(r,th,zz) in enumerate(self.native):
            R=rad[j];dr=np.moveaxis(R.a[1:3],0,-1)
            k=G.reshape(s.shape+(2,2))-dr[...,None]*dr[...,None,:]
            if np.linalg.eigvalsh(k)[...,0].min()<1e-7:raise ValueError('Held remainder fails')
            A=np.linalg.inv(k)*(np.sqrt(np.linalg.det(k))/R.a[0])[...,None,None]
            if fit:
                zc,_=self.basis[1].solve(A,zz,None)
                tc,_=self.basis[1].solve(A*R.a[0,...,None,None]**2,th,None)
                coeff.append((zc,tc))
            zc,tc=coeff[j]
            Z=zz+amp*self.basis[1].field(zc);T=th+amp*self.basis[1].field(tc)
            W=fld.cart(R,T,Z)
            if j==0:W,_=fld.original.join.radial_image(W,np.zeros(3),1.488,.0105)
            mask=(s/self.L<=.021)|(s/self.L>=.979)
            err=float(abs(W[:,mask]-self.old[j][:,mask]).max())
            if err>5e-8:raise ValueError('Physical correction changed an original collar')
            W[:,mask]=self.old[j][:,mask];Y.append(W)
            out.append(dict(**fld.harmonic_diagnostics(R,T,Z,k,A,W,G.reshape(s.shape+(2,2))),collar_error=err))
        return Y,out,coeff
