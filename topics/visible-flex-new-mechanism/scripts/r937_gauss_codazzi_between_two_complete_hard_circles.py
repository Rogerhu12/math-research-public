"""Two-ended R937 Gauss--Codazzi/frame equations with no division by a principal curvature."""
import numpy as np
from scipy.sparse import coo_matrix
from scipy.optimize import least_squares
from scipy.interpolate import BPoly
from r937_periodic_two_route_cauchy_shooting import LEFT,RIGHT,hard,norm
from r937_actual_fixed_target_and_whole_shell_principal_steps import read,PORTS


def split(z):
    return z[...,:3],z[...,3:6],z[...,6:9],z[...,9:12],z[...,12],z[...,13],z[...,14]


def dot(u,v):return np.sum(u*v,axis=-1)


def multiply(a,X):return a[...,None]*X


def angular(Z,h):
    return (np.roll(Z,2,axis=1)-8*np.roll(Z,1,axis=1)+8*np.roll(Z,-1,axis=1)-np.roll(Z,-2,axis=1))/(12*h)


class System:
    def __init__(self,material,n,warm=None):
        self.material=material;self.t=material.nodes;self.n=n;self.h=2*np.pi/n
        self.p=np.arange(n)*self.h;self.shape=(len(self.t),n,15)
        self.c,self.m,self.D,self.U,self.dd=np.array([material.at(t) for t in self.t]).T
        c,m,D,U,dd=np.array([material.at((a+b)/2) for a,b in zip(self.t[:-1],self.t[1:],strict=True)]).T
        self.mid=(D[:,None],U[:,None],dd[:,None])
        ints=np.asarray([material.integrals(a,b) for a,b in zip(self.t[:-1],self.t[1:],strict=True)])
        self.ds=ints[:,1,None];w=np.r_[0.,np.cumsum(ints[:,0])]
        E,B,C=material.spline(self.t).T;Et,Bt,Ct=material.spline(self.t,1).T
        self.ct=(Bt-self.c*Ct)/C
        self.mt=(Et-2*self.c*Bt+self.c**2*Ct)/(2*self.m)
        self.omega=BPoly.from_derivatives(self.t,list(zip(w,self.c,self.ct,strict=True)))
        tr,alpha=np.meshgrid(self.t,self.p,indexing='ij');p=alpha-w[:,None]
        self.seed=read(list(PORTS),np.zeros(3),np.zeros(3),tr,p)[0]
        field=self.seed if warm is None else warm.field(tr,p)
        self.initial=self.from_six(field)
        # Both end poses and second forms come directly from the same physical hard rims.
        true_six=hard(LEFT,self.p,material,False),hard(RIGHT,self.p-w[-1],material,True)
        for idx,ss in zip((0,-1),true_six,strict=True):
            Y,V,A,ss2,sa,aa=np.moveaxis(ss,1,0);P=A/self.D[idx];N=np.cross(V,P)
            self.initial[idx]=np.concatenate([Y,V,P,N,(dot(aa,N)/self.D[idx])[:,None],
                (self.D[idx]*dot(sa,N))[:,None],dot(ss2,N)[:,None]],axis=1)
        self.variables=self.initial[1:-1].shape
        self.wu=np.sqrt(np.r_[self.ds[0,0]/2,(self.ds[:-1,0]+self.ds[1:,0])/2,self.ds[-1,0]/2])[:,None,None]
        self.wr=np.sqrt(self.ds)[...,None]
    def from_six(self,Y):
        xx,xt,xa,xtt,xta,xaa=np.moveaxis(Y,-2,0)
        P=xa/norm(xa)[...,None];z=xt-multiply(dot(xt,P),P);V=z/norm(z)[...,None]
        N=np.cross(V,P);c=self.c[:,None];m=self.m[:,None];D=self.D[:,None]
        a=dot(xaa,N)/D;e=D*(dot(xta,N)-c*dot(xaa,N))/m
        b=(dot(xtt,N)-2*c*dot(xta,N)+c*c*dot(xaa,N))/(m*m)
        return np.concatenate([xx,V,P,N,a[...,None],e[...,None],b[...,None]],axis=-1)
    def state(self,x):
        z=np.empty(self.shape,dtype=x.dtype);z[0]=self.initial[0];z[-1]=self.initial[-1]
        z[1:-1]=x.reshape(self.variables);return z
    def equations(self,x):
        z=self.state(x);Y,V,P,N,a,e,b=split(z)
        D=self.D[:,None];U=self.U[:,None];dss=self.dd[:,None]
        gauss=(a*b-e*e/D**3+dss)/(1+abs(dss))
        frame=np.stack([dot(V,V)-1,dot(P,P)-1,dot(V,P)],axis=-1)
        frame=np.concatenate([frame,np.cross(V,P)-N],axis=-1)
        vertex=np.concatenate([angular(Y,self.h)-multiply(D,P),
            angular(V,self.h)-multiply(U,P)-multiply(e/D,N),
            angular(P,self.h)+multiply(U,V)-multiply(a,N),
            angular(N,self.h)+multiply(e/D,V)+multiply(a,P),gauss[...,None],frame],axis=-1)
        mid=(z[1:]+z[:-1])/2;dy=(z[1:]-z[:-1])/self.ds[...,None]
        Y,V,P,N,a,e,b=split(mid);dY,dV,dP,dN,da,de,db=split(dy)
        D,U,dss=self.mid
        radial=np.concatenate([dY-V,dV-multiply(b,N),dP-multiply(e/D**2,N),
            dN+multiply(b,V)+multiply(e/D**2,P),
            (da-angular(e,self.h)/D**2-U*b)[...,None],
            (de-D*angular(b,self.h))[...,None],
            ((a*b-e*e/D**3+dss)/(1+abs(dss)))[...,None]],axis=-1)
        return vertex,radial
    def residual(self,x):
        v,r=self.equations(x)
        return np.r_[(self.wu*v).ravel(),(self.wr*r).ravel()]
    def pattern(self):
        # A vertex uses its row and the four adjacent angular nodes. A radial cell uses those nodes
        # on each of the two bordering circles. All 15 fields on a hard rim are constants.
        J,K,F=self.shape
        vr,rr=self.equations(self.initial[1:-1].ravel());nv,nr=vr.shape[-1],rr.shape[-1]
        rows=[];cols=[]
        for cell in (False,True):
            off=vr.size if cell else 0
            count=nr if cell else nv
            for j in range(J-int(cell)):
                for k in range(K):
                    a=off+count*(K*j+k);row=np.arange(a,a+count,dtype=np.int32)
                    js=(j,j+1) if cell else (j,)
                    col=np.concatenate([np.arange(F*((jj-1)*K+((k+d)%K)),F*((jj-1)*K+((k+d)%K)+1),dtype=np.int32)
                         for jj in js if 0<jj<J-1 for d in (-2,-1,0,1,2)]) if any(0<jj<J-1 for jj in js) else []
                    if len(col):
                        rows.append(np.repeat(row,len(col)));cols.append(np.tile(col,len(row)))
        R=np.concatenate(rows);C=np.concatenate(cols)
        return coo_matrix((np.ones(len(R),dtype=bool),(R,C)),shape=(vr.size+rr.size,self.initial[1:-1].size)).tocsr()
    def solve(self,rule):
        x=self.initial[1:-1].ravel();r=self.residual(x)
        tests=[]
        for seed in rule['seeds']:
            v=np.random.default_rng(seed).normal(size=x.shape);v/=np.linalg.norm(v)
            true=self.residual(x+1.e-25j*v).imag/1.e-25
            h=rule['signed_step'];fd=(self.residual(x+h*v)-self.residual(x-h*v))/(2*h)
            tests.append(float(np.linalg.norm(true-fd)/max(1.e-14,np.linalg.norm(true))))
        if max(tests)>rule['direction_tolerance']:raise ArithmeticError('full signed analytic row derivative failed')
        # These are quadratic real polynomials also evaluated at complex arguments without conjugation.
        # SciPy colors the explicit local sparsity pattern and computes the exact directional linear term.
        L=least_squares(self.residual,x,jac='cs',jac_sparsity=self.pattern(),method='trf',tr_solver='lsmr',
            x_scale='jac',max_nfev=rule['max_evaluations'],ftol=rule['tolerance'],xtol=rule['tolerance'],
            gtol=rule['tolerance'],tr_options={'maxiter':rule['linear_iterations']},verbose=0)
        rv,rr=self.equations(L.x)
        return self.state(L.x),dict(signed_relative_errors=tests,nfev=L.nfev,njev=L.njev,status=L.status,
            message=L.message,objective_before=float(dot(r,r)/2),objective_after=float(L.cost),
            first_order=float(L.optimality),vertex_peak_by_equation=np.max(abs(rv),axis=(0,1)).tolist(),
            radial_peak_by_equation=np.max(abs(rr),axis=(0,1)).tolist())


class Physical:
    def __init__(self,system,z):
        self.S=system;t=system.t;Y,V,P,N,a,e,b=split(z);seed=system.seed
        c=system.c[:,None,None];m=system.m[:,None,None];mt=system.mt[:,None,None];ct=system.ct[:,None,None]
        base=seed[...,0,:];bt=seed[...,1,:]-c*seed[...,2,:]
        btt=seed[...,3,:]-2*c*seed[...,4,:]+c*c*seed[...,5,:]-ct*seed[...,2,:]
        correction=np.stack([Y-base,m*V-bt,mt*V+m*m*multiply(b,N)-btt],axis=1)
        correction[[0,-1]]=0.
        self.k=np.rint(np.fft.fftfreq(system.n)*system.n).astype(np.int64)
        self.poly=BPoly.from_derivatives(t,np.fft.fft(correction,axis=2)/system.n)
    def field(self,t,p):
        tt,pp=np.broadcast_arrays(t,p)
        base=read(list(PORTS),np.zeros(3),np.zeros(3),tt,pp)[0]
        for row in np.unique(tt[(tt>LEFT)&(tt<RIGHT)]):
            use=(tt==row);c=self.S.omega(row,1);ct=self.S.omega(row,2)
            alpha=pp[use]+self.S.omega(row);q=np.exp(1j*np.outer(alpha,self.k))
            A,B,C=(self.poly(row,i) for i in (0,1,2))
            def value(f,j):return (q@((1j*self.k[:,None])**j*f)).real
            v=value(A,0);va=value(A,1);vaa=value(A,2);vt=value(B,0);vta=value(B,1);vtt=value(C,0)
            base[use]+=np.stack((v,vt+c*va,va,vtt+2*c*vta+c*c*vaa+ct*va,vta+c*vaa,vaa),axis=-2)
        return base
