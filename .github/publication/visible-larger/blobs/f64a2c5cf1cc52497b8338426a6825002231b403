"""Real periodic Cartesian Cauchy propagation on both R873 rims and a C2 unit-speed matching interval."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from numpy.polynomial.legendre import leggauss

TAU=2*np.pi
X,W=leggauss(8);X=(X+1)/2;W=W/2

def unit(x):
    length=np.linalg.norm(x,axis=-1,keepdims=True)
    if np.min(length)<1.e-12:raise ArithmeticError("physical Cauchy tangent collapsed")
    return x/length

def vectors(d):
    t,tq,tqq,b,bq,bqq=d[:6]
    zero=np.zeros_like(t);p=np.cos(b);z=np.sin(b)
    er=np.stack((np.cos(t),np.sin(t),zero),axis=-1)
    et=np.stack((-np.sin(t),np.cos(t),zero),axis=-1)
    up=np.zeros_like(er);up[...,2]=1.
    u=p[...,None]*er+z[...,None]*up;w=-z[...,None]*er+p[...,None]*up
    uq=(p*tq)[...,None]*et+bq[...,None]*w
    uqq=((p*tqq-2*z*bq*tq)[...,None]*et+bqq[...,None]*w-
          (bq*bq)[...,None]*u-(p*tq*tq)[...,None]*er)
    return u,uq,uqq

class Collar:
    def __init__(self,donor,side,phase,height,width,pad,gamma,n,panels):
        self.a=a=(2.,1.)[side];self.e=e=(1.,-1.)[side]
        self.height=height;self.donor=donor;self.phase=phase
        self.width=width;self.pad=pad;self.edge=width+pad
        self.knots=k=np.linspace(0.,width,panels+1)
        q=np.arange(n)*TAU/n;self.q=q
        core=donor.values(q,phase);u,uq,uqq=vectors(core)
        t0,tq,tqq=e*u,e*uq,e*uqq
        aq=core[7]+a*uq;aqq=core[8]+a*uqq
        self.minimum_C=np.inf;self.minimum_area=np.inf
        self.maximum_accel=0.;self.maximum_mixed=0.;self.maximum_angular=0.;self.maximum_unit=0.
        self.maximum_tilt=0.
        lam=donor.lam;d=donor.d;h=donor.h_longitude(core[0])[0]
        freq=np.fft.rfftfreq(n)*n
        ik=1j*freq
        if n%2==0:ik[-1]=0.
        def angular(x,order):
            return np.fft.irfft(np.fft.rfft(x,axis=0)*(ik if order==1 else -freq**2)[:,None],n=n,axis=0)
        def rhs(l,state):
            B,V=state.reshape(2,n,3);T=t0+V
            Fq=aq+l*tq+angular(B,1);Fqq=aqq+l*tqq+angular(B,2)
            Tq=tq+angular(V,1);area=np.linalg.norm(np.cross(T,Fq),axis=-1)
            if np.min(area)<1.e-8:raise ArithmeticError("GC physical area vanished at l=%g psi=%g area=%g"%(l,q[np.argmin(area)],np.min(area)))
            normal=e*np.cross(T,Fq)/area[:,None]
            C=np.sum(normal*Fqq,axis=-1);M=np.sum(normal*Tq,axis=-1)
            self.minimum_C=min(self.minimum_C,float(np.min(C)))
            self.minimum_area=min(self.minimum_area,float(np.min(area)))
            if np.min(C)<=1.e-7:raise ArithmeticError("GC real angular normal curvature lost positivity at l=%g psi=%g C=%g"%(l,q[np.argmin(C)],np.min(C)))
            r=a+e*l;S=np.hypot(lam*r,d);D=S+gamma*l**3
            delta=D*(lam**2*d**2/S**3+6*gamma*l)
            A=(M*M-delta)/C
            if l==0.:A=np.zeros_like(C)
            self.maximum_accel=max(self.maximum_accel,float(np.max(abs(A))))
            self.maximum_mixed=max(self.maximum_mixed,float(np.max(abs(np.sum(T*Fq,axis=-1)-e*h))))
            self.maximum_angular=max(self.maximum_angular,float(np.max(abs(np.sum(Fq*Fq,axis=-1)-h*h-D*D))))
            self.maximum_unit=max(self.maximum_unit,float(np.max(abs(np.sum(T*T,axis=-1)-1))))
            self.maximum_tilt=max(self.maximum_tilt,float(np.max(np.linalg.norm(V,axis=-1))))
            return np.stack((V,A[:,None]*normal)).ravel()
        sol=solve_ivp(rhs,(0.,width),np.zeros(6*n),method="DOP853",t_eval=k,
                rtol=2.e-9/n*112,atol=2.e-12/n*112,max_step=width/panels)
        if not sol.success:raise ArithmeticError("public radial Cauchy integration failed: "+sol.message)
        fields=sol.y.T.reshape(len(k),2,n,3)
        accelerations=np.array([rhs(l,y).reshape(2,n,3)[1] for l,y in zip(k,sol.y.T)])

        self.nfev=sol.nfev
        # B, B_l and B_ll are the Cartesian residual position, its first
        # derivative and its second derivative at the ORIGINAL CK stations.
        # One common quintic joins them in physical l. Angular reconstruction
        # is periodic C2 simultaneously for every coefficient.
        Y=fields[:,0];V=fields[:,1];A=accelerations
        H=(k[1]-k[0])
        c0=Y[:-1];c1=H*V[:-1];c2=.5*H**2*A[:-1]
        y=Y[1:]-c0-c1-c2;v=H*V[1:]-c1-2*c2;a=H**2*A[1:]-2*c2
        coef=np.stack((c0,c1,c2,10*y-4*v+.5*a,-15*y+7*v-a,6*y-3*v+.5*a),axis=1)
        self.elements=[CubicSpline(np.r_[q,TAU],np.concatenate((v,v[:,:1,:]),axis=1),axis=1,bc_type="periodic") for v in coef]

    @staticmethod
    def pack(base,l,radial):
        return np.stack((base[0]+l[...,None]*radial[0],radial[0],
                  base[1]+l[...,None]*radial[1],np.zeros_like(radial[0]),
                  radial[1],base[2]+l[...,None]*radial[2]),axis=-2)

    def native_pairs(self,l,q):
        l,q=np.broadcast_arrays(l,q);shape=l.shape;l=l.ravel();q=np.mod(q.ravel(),TAU)
        d=self.donor.values(q,self.phase)
        u,uq,uqq=vectors(d)
        base=(d[6]+self.a*u,d[7]+self.a*uq,d[8]+self.a*uqq)
        base[0][...,2]+=self.height
        packet=self.pack(base,l,(self.e*u,self.e*uq,self.e*uqq))
        h=self.knots[1];idx=np.clip(np.searchsorted(self.knots,l,side="right")-1,0,len(self.knots)-2)
        f=(l-self.knots[idx])/h
        # Evaluate the sparse pair (element,query angle), not every angular
        # query against every radial element at once.
        for ele in np.unique(idx):
            mask=idx==ele;y=f[mask];w=q[mask]
            co=[self.elements[ele](w,nu=d) for d in range(3)]
            for j,(rad,ang) in enumerate(((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))):
                accum=np.zeros((len(y),3))
                for degree in range(5,rad-1,-1):
                    c=co[ang][degree]*(1 if rad==0 else degree if rad==1 else degree*(degree-1))
                    accum=accum*y[:,None]+c
                packet[mask,j]+=accum/h**rad
        return packet.reshape(shape+(6,3))

    def sample_pairs(self,l,q):
        l,q=np.broadcast_arrays(np.asarray(l),np.asarray(q));shape=l.shape
        l=l.ravel();q=q.ravel()
        result=self.native_pairs(np.minimum(l,self.width),q)
        mask=l>self.width
        if np.any(mask):
            s=(l[mask]-self.width)/self.pad;qq=q[mask];end=result[mask].copy()
            # At the outer station, all three angular derivatives of each
            # radial endpoint jet come from the SAME polynomial. The base
            # donor has affine radial dependence.
            t=self.knots[-1];h=self.knots[1];d=self.donor.values(qq,self.phase)
            _,uq,uqq=vectors(d)
            cj=[self.elements[-1](np.mod(qq,TAU),nu=j) for j in (0,1,2)]
            V=[end[:,1],end[:,4],self.e*uqq+sum(i*cj[2][i] for i in range(1,6))/h]
            A=[sum(i*(i-1)*coef[i] for i in range(2,6))/h**2 for coef in cj]
            speed=np.linalg.norm(V[0],axis=-1,keepdims=True)
            T=V[0]/speed;sp=np.sum(T*V[1],axis=-1,keepdims=True)
            Tq=(V[1]-sp*T)/speed
            spp=np.sum(Tq*V[1]+T*V[2],axis=-1,keepdims=True)
            Tqq=(V[2]-spp*T-2*sp*Tq)/speed
            start=(end[:,0],end[:,2],end[:,5]);target=(T,Tq,Tqq)
            arrays=[]
            for v,a,w in zip(V,A,target):
                da=self.pad*a
                arrays.append((v,da,-3*v-2*da+3*w,2*v+da-2*w))
            def integral(deg):
                return start[deg]+self.pad*sum(c*s[:,None]**(j+1)/(j+1) for j,c in enumerate(arrays[deg]))
            def vel(deg):
                return sum(c*s[:,None]**j for j,c in enumerate(arrays[deg]))
            ac=sum(j*c*s[:,None]**(j-1) for j,c in enumerate(arrays[0]) if j)/self.pad
            result[mask]=np.stack((integral(0),vel(0),integral(1),ac,vel(1),integral(2)),axis=-2)
        return result.reshape(shape+(6,3))

    def edge_data(self,q):
        q=np.asarray(q)
        end=self.sample_pairs(np.full_like(q,self.edge),q)
        data=self.donor.values(q,self.phase)
        _,uq,uqq=vectors(data)
        vals=[self.elements[-1](np.mod(q,TAU),nu=j) for j in range(3)]
        h=self.knots[1];V=[self.e*v+sum(i*c[i] for i in range(1,6))/h
                            for v,c in zip((vectors(data)[0],uq,uqq),vals)]
        speed=np.linalg.norm(V[0],axis=-1,keepdims=True);T=V[0]/speed
        sp=np.sum(V[1]*T,axis=-1,keepdims=True);Tq=(V[1]-sp*T)/speed
        spp=np.sum(Tq*V[1]+T*V[2],axis=-1,keepdims=True)
        Tqq=(V[2]-spp*T-2*sp*Tq)/speed
        return (end[...,0,:],end[...,2,:],end[...,5,:]),(T,Tq,Tqq)

    def sample(self,l,q):
        l=np.asarray(l);q=np.asarray(q)
        address,inverse=np.unique(q,return_inverse=True)
        data=self.sample_pairs(l[:,None],address[None,:])[:,inverse]
        return data[...,0,:],data[...,1,:],data[...,3,:]
    def report(self):
        return dict(real_cauchy_width=self.width,matching_width=self.pad,angular_nodes=len(self.q),
              radial_steps=len(self.knots)-1,rhs_evaluations=self.nfev,minimum_real_C=self.minimum_C,
              minimum_area=self.minimum_area,maximum_acceleration=self.maximum_accel,
              physical_unit_residual=self.maximum_unit,physical_mixed_residual=self.maximum_mixed,
              physical_angular_residual=self.maximum_angular,spatial_tangent_change=self.maximum_tilt)
