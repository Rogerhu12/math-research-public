"""Pull a holomorphic null curve through disjoint disks on the initial physical torus."""
from collections import OrderedDict
import numpy as np
from joint_period_physical_torus_step import points
from tetrahedral_hull_ball_fields import tetrahedron


def frames(T,n):
    a=T[:,0,:]
    a=a/np.linalg.norm(a,axis=1)[:,None]
    return np.stack((a,np.cross(n,a),n),axis=1)


def physical_connection(A,t,q,step):
    # The true second normal form is already in frame(). Only the intrinsic
    # connection difference enters the addition of a material world field.
    _,T,_,_=A.frame(t,q,True)
    G=T@T.swapaxes(1,2)
    dg=[]
    for axis in np.eye(2):
        h=step*axis
        M=[A.frame(t,(q+a*h)%1.,True)[1] for a in (-2.,-1.,1.,2.)]
        K=[V@V.swapaxes(1,2) for V in M]
        dg.append((K[0]-8*K[1]+8*K[2]-K[3])/(12*step))
    dg=np.stack(dg,axis=1)
    gamma=.5*(dg+dg.swapaxes(1,2)-dg.transpose(0,2,3,1))
    return np.einsum('nijl,nlk->nijk',gamma,np.linalg.inv(G))


def complex_curve(z,sigma,a):
    # a[k] multiplies z^k times the same isotropic Weierstrass triple.
    W=np.zeros((len(z),3),complex)
    D=np.zeros_like(W)
    H=np.zeros_like(W)
    terms=(np.array([1.,1j,0.]),np.array([0.,0.,2*sigma]),np.array([-1.,1j,0.])*sigma**2)
    for k,ck in enumerate(a):
        if not ck:continue
        for j,vector in enumerate(terms):
            m=j+k
            W+=(ck*z**(m+1)/(m+1))[:,None]*vector
            D+=(ck*z**m)[:,None]*vector
            if m:H+=(ck*m*z**(m-1))[:,None]*vector
    return W,D,H


class MaterialNullMovie:
    def __init__(self,A,labels,width=.057,degree=2,apex_choices=None,axis_choices=None):
        self.A=A
        self.labels=labels
        self.group=1+4*(degree+1)
        self.degree=degree
        self.grid_cache={}
        self.raw_cache=OrderedDict()
        self.connection_cache=OrderedDict()
        self.frame_cache={}
        self.center_jets={}
        q=points((9,11),.326)
        F,T,n,_=A.frame(0.,np.vstack((labels,A.protected,q)),True)
        N=len(labels)
        self.center=F[:N]
        self.ori=frames(T[:N],n[:N])
        marks=F[N:N+len(A.protected)]
        cloud=F[N+len(A.protected):]
        O=cloud.mean(0)
        Z=cloud-O
        diameter=2*np.linalg.norm(Z,axis=1).max()
        rho=np.linalg.eigvalsh(Z.T@Z/len(Z))[0]/diameter
        self.disks=[]
        self.apex_choices=[]
        self.axis_choices=[]
        self.radii=[]
        self.world_amplitude=[]
        phi=np.arange(3)*2*np.pi/3
        triangle=np.stack((np.cos(phi),np.sin(phi)),axis=1)
        for j,c in enumerate(self.center):
            sep=np.linalg.norm(self.center-c,axis=1)
            sep[j]=np.inf
            nom=min(width*float(A.D),.36*sep.min(),.36*np.linalg.norm(marks-c,axis=1).min())
            pull=triangle@self.ori[j,:2]@np.linalg.pinv(T[j])
            surf=A.frame(0.,(labels[j]+3.6*nom*pull)%1.,True)[0]
            balls=[tetrahedron(np.vstack((surf,O+side*rho*n[j]))) for side in (-1.,1.)]
            def quality(pair):
                C,r=pair
                return r/max(np.linalg.norm(C-c),1e-30)
            chosen=int(np.argmax([quality(v) for v in balls])) if apex_choices is None else int(apex_choices[j])
            self.apex_choices.append(chosen)
            C,r=balls[chosen]
            R=min(nom,.4*r)
            d=np.linalg.norm(C-c)
            if min(R,d)<=0:raise ArithmeticError('degenerate initial supporting tangent disk or apex')
            a=(C-c)/d
            axis=int(np.argmin(np.abs(a))) if axis_choices is None else int(axis_choices[j])
            self.axis_choices.append(axis)
            u=np.eye(3)[axis]
            b=np.cross(a,u)
            b/=np.linalg.norm(b)
            directions=np.stack((a,b,np.cross(a,b)))
            eps=min(.18,(r-R)/(24*d))
            if eps<=0:raise ArithmeticError('no signed null-curve margin in the initial hull')
            # For |z| <= chi(1+eps), every column is within chi(r-R)
            # of chi(C-c) initially. The same modulus also bounds its motion.
            zmax=1+eps
            err=d*(eps+eps*zmax**2+eps**2*zmax**3/3+
                eps*zmax**(degree+1)*(1+2*eps*zmax+eps**2*zmax**2))
            if err>=r-R:raise ArithmeticError('finite null disk does not fit the true hull ball')
            polynomials=[np.array([1.],complex)]
            for k in range(degree+1):
                for v in (eps,-eps,1j*eps,-1j*eps):
                    poly=np.zeros(k+1,complex)
                    poly[0]=1.
                    poly[k]+=v
                    polynomials.append(poly)
            self.disks.append((c,R,d,directions,eps,polynomials))
            self.radii.append([R,r,d,eps,err])
            self.world_amplitude.append(d+err)
        self.m=N*self.group

    def raw(self,t,q):
        key=(float(t),q.tobytes())
        if key not in self.raw_cache:
            self.raw_cache[key]=self.A.frame(t,q,True)
            if len(self.raw_cache)>9:self.raw_cache.popitem(last=False)
        return self.raw_cache[key]

    def connection(self,t,q,step):
        key=(float(t),q.tobytes(),step)
        if key not in self.connection_cache:
            self.connection_cache[key]=physical_connection(self.A,t,q,step)
            if len(self.connection_cache)>9:self.connection_cache.popitem(last=False)
        return self.connection_cache[key]

    def rotations(self,t,mode):
        key=(float(t),mode)
        if key not in self.frame_cache:
            if mode in (3,4):
                from joint_null_phase_and_rotation import at
                self.frame_cache[key]=at(*self.pressure[mode-3][:3],t)
                return self.frame_cache[key]
            if t==0.:matrix=np.broadcast_to(np.eye(3),(len(self.labels),3,3))
            else:
                if float(t) not in self.center_jets:
                    _,T,n,_=self.A.frame(t,self.labels,True)
                    self.center_jets[float(t)]=frames(T,n)
                matrix=self.ori.swapaxes(1,2)@self.center_jets[float(t)] if mode else np.broadcast_to(np.eye(3),(len(self.labels),3,3))
            s=t*t*(3-2*t)
            phase=np.exp(1j*s*np.pi*(1 if mode!=2 else -.5)*(1+.25*(np.arange(len(matrix))%3)))
            self.frame_cache[key]=(matrix,phase)
        return self.frame_cache[key]

    def prepare(self,q,step):
        key=(q.tobytes(),float(step))
        if key in self.grid_cache:return self.grid_cache[key]
        X,T,n,N=self.raw(0.,q)
        b=-(T@N.swapaxes(1,2)+N@T.swapaxes(1,2))/2
        groups=[]
        allsites=[]
        for j,(c,R,d,basis,eps,poly) in enumerate(self.disks):
            y=X-c
            ix=np.flatnonzero(np.sum(y*y,axis=1)<R*R)
            allsites.append(ix)
            if not len(ix):
                groups.append(None)
                continue
            x=y[ix]
            u=np.sum(x*x,axis=1)/R**2
            v=np.clip((1-u)/.75,0.,1.)
            chi=v**3*(10-15*v+6*v*v)
            h1=np.where(u<.25,0.,-30*v*v*(1-v)**2/.75)
            h2=np.where(u<.25,0.,60*v*(1-v)*(1-2*v)/.75**2)
            du=2*x/R**2
            grad=h1[:,None]*du
            jac=h2[:,None,None]*du[:,:,None]*du[:,None,:]+(2*h1/R**2)[:,None,None]*np.eye(3)
            vdir=eps*(self.ori[j,0]+1j*self.ori[j,1])/R
            factor=1.+x@vdir
            z=chi*factor
            dz=grad*factor[:,None]+chi[:,None]*vdir
            hess=jac*factor[:,None,None]+grad[:,:,None]*vdir+grad[:,None,:]*vdir[:,None]
            dzmat=np.einsum('nix,nx->ni',T[ix],dz)
            Hz=np.einsum('nix,nxy,njy->nij',T[ix],hess,T[ix])+b[ix]*np.einsum('nx,nx->n',dz,n[ix])[:,None,None]
            data=[]
            for p in poly:
                val,df,d2=complex_curve(z,eps,p)
                data.append((d*(val@basis),d*(df@basis),d*(d2@basis)))
            groups.append((ix,dzmat,Hz,data))
        active=np.concatenate(allsites)
        if len(np.unique(active))!=len(active):raise ArithmeticError('two initial material disks overlap')
        conn=self.connection(0.,q[active],step) if len(active) else np.empty((0,2,2,2))
        val=(groups,active,conn)
        self.grid_cache[key]=val
        return val

    def field(self,t,q,mode=1,step=2**-14):
        return NullSection(self,t,q,mode,step)


class NullSection:
    def __init__(self,W,t,q,mode,step):
        self.raw=W.raw(t,q)
        self.m=W.m
        groups,self.active,C0=W.prepare(q,step)
        rot,phase=W.rotations(t,mode)
        Ct=W.connection(t,q[self.active],step) if len(self.active) and t else C0
        self.parts=[]
        k=0
        for j,g in enumerate(groups):
            if g is None:continue
            ix,dz,H0,data=g
            n=len(ix)
            Hz=H0+np.einsum('nabk,nk->nab',C0[k:k+n]-Ct[k:k+n],dz)
            for z,(value,df,d2) in enumerate(data):
                m=phase[j]
                V=np.real(m*value)@rot[j]
                v=np.real(m*dz[:,:,None]*df[:,None,:])@rot[j]
                hh=np.real(m*(Hz[:,:,:,None]*df[:,None,None,:]+dz[:,:,None,None]*dz[:,None,:,None]*d2[:,None,None,:]))@rot[j]
                self.parts.append((j*W.group+z,ix,V,v,hh))
            k+=n

    def selected(self,a):
        if not np.any(a):return self.raw
        X,T,n,N=self.raw
        x=X.copy()
        U=T.copy()
        H=np.zeros((len(x),2,2,3))
        for k,ix,dy,du,dd in self.parts:
            c=a[k]
            if c:
                x[ix]+=c*dy
                U[ix]+=c*du
                H[ix]+=c*dd
        nn=np.cross(U[:,0],U[:,1])
        nn*=np.sign((np.cross(T[:,0],T[:,1])*n).sum(1))[:,None]
        length=np.linalg.norm(nn,axis=1)
        if length.min()<=0:raise ArithmeticError('material world load lost immersion')
        nn/=length[:,None]
        b=-(T@N.swapaxes(1,2)+N@T.swapaxes(1,2))/2
        bnew=b*np.sum(n*nn,axis=1)[:,None,None]+np.einsum('nijc,nc->nij',H,nn)
        dn=-bnew@np.linalg.solve(U@U.swapaxes(1,2),U)
        return x,U,nn,dn
