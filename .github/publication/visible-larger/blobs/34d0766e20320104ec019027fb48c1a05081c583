"""R1005. Cartesian six-jets of a fixed closed initial guide and its actual moving arms."""
import numpy as np
from r945_true_cartesian_island_and_free_shoulders import Finite as PreviousFinite,scalar,samplejet
from r945_signed_hyperbolic_wave_and_frame import Wave
import r945_signed_return_and_moving_island_geometry as src
from r1005_fixed_analytic_tangents_and_cartesian_primitives import moving_angle
from r1005_vectorized_section_clocks import original_angles,turn_angles


class Radial:
    def __init__(self,g):self.primitive=g.fixed_radial
    def __call__(self,u,order=0):
        z=self.primitive(u)[...,order]
        return np.stack((z.real,z.imag),axis=-1)


class Section:
    def __init__(self,finite,difference):
        self.finite=finite;self.difference=difference
        self.cache={}
    def __call__(self,s,order=0):
        s=np.asarray(s)
        unique,ix=np.unique(s.ravel()%self.finite.period,return_inverse=True)
        key=unique.tobytes()
        if key not in self.cache:
            ref=self.finite.section_jet(unique,False)
            if self.difference:
                data=self.finite.section_jet(unique,True)-ref if self.finite.t else 0.*ref
            else:data=ref
            if len(self.cache)>8:self.cache.clear()
            self.cache[key]=data
        return self.cache[key][ix,order,:].reshape((*s.shape,4))


class Finite(PreviousFinite):
    def __init__(self,g,density):
        self.g,self.t,self.nz=g,g.t,density
        self.end=src.END.length
        self.sideheight=g.edge[1]+g.endarc(self.end)[1]
        self.cuts=np.cumsum(np.r_[0.,2*src.SE,self.end,2*self.sideheight,self.end,
                                 2*src.SE,self.end,2*self.sideheight,self.end])
        self.period=self.cuts[-1]
        self.sec=Section(self,False);self.move=Section(self,True);self.rad=Radial(g)
        # Route quadrature has the same physical panels and GL orders as Run118.
        self.rad.x=self.radial_grid(density)
        if self.t:self.cap_poly,self.cap_knots=self.cap_table(density)
        self.waves={(j,i):Wave(g,i,j,density) for j,indices in ((1,(1,)),(-1,(0,2))) for i in indices}

    def section_jet(self,s,moving):
        g=self.g;piece,k=self.addr(s)
        P=np.empty((len(s),3),complex);N=np.empty_like(P)
        for a in range(8):
            group=piece==a
            if not np.any(group):continue
            h=k[group]
            if a in (0,4):
                arm=1 if a==0 else -1
                signed=arm*(h-src.SE)
                sign=np.where(signed<0.,-1.,1.)
                t=abs(signed)
                if moving:
                    M=complex(g.delta/2,arm*src.Z0+g.bz)
                    vel=g.material_arms[arm](t)
                    theta=np.array([moving_angle(g,arm,float(z)) for z in t])
                else:
                    M=complex(0.,arm*src.Z0)
                    vel=g.fixed_arms[arm](t)
                    if arm<0:vel=vel.conj()
                    theta=arm*original_angles(t,arm)
                pos,first,second=vel.T
                P[group,0]=M+sign*pos.real+1j*pos.imag
                P[group,1]=arm*(first.real+1j*sign*first.imag)
                P[group,2]=sign*second.real+1j*second.imag
                angle=sign*theta[:,0];rate=arm*theta[:,1];acc=sign*theta[:,2]
                n=-1j*arm*np.exp(1j*angle)
                N[group,0]=n;N[group,1]=1j*rate*n;N[group,2]=(1j*acc-rate*rate)*n
            elif a in (2,6):
                side=1 if a==2 else -1
                X,Z=g.edge+g.endarc(self.end)
                P[group,0]=side*(X+1j*(Z-h))+(g.delta if moving and side<0 else 0.)
                P[group,1]=-1j*side;P[group,2]=0.
                N[group,0]=-side;N[group,1:]=0.
            else:
                side=1 if a in (1,3) else -1
                arm=1 if a in (1,7) else -1
                direction=1 if a in (1,5) else -1
                t=h if direction==1 else self.end-h
                v=g.fixed_end(t).copy()
                v[:,0]+=complex(*g.edge);v[:,1]*=direction
                P[group]=side*v.real+1j*arm*v.imag
                if moving and side<0:P[group,0]+=g.delta
                ang,rate,acc=turn_angles(src.END,t).T
                si,co=np.sin(ang),np.cos(ang)
                n=side*si-1j*arm*co
                na=side*co+1j*arm*si
                N[group,0]=n;N[group,1]=na*(direction*rate);N[group,2]=na*acc-n*rate**2
        return np.stack((P.real,P.imag,N.real,N.imag),axis=-1)

    def material(self,S,U):
        # Search/evaluate each distinct longitude and radius once, including the
        # three actual directional derivatives in the Cartesian chart.
        s,u=np.broadcast_arrays(S,U)
        si,sidx=np.unique(s.ravel()%self.period,return_inverse=True)
        ui,uidx=np.unique(u.ravel(),return_inverse=True)
        q=[]
        for f in (self.sec,self.move):
            val,ds,dss=(f(si,k)[sidx].reshape((*s.shape,4)) for k in range(3))
            for j in range(4):
                z=scalar(val[...,j]);z[...,1]=ds[...,j];z[...,3]=dss[...,j];q.append(z)
        radial=self.g.fixed_radial(ui)[uidx].reshape((*u.shape,3))
        value=[]
        for v in (radial.real,radial.imag):
            r=scalar(v[...,0]);r[...,2]=v[...,1];r[...,5]=v[...,2];value.append(r)
        return scalar(s%self.period,1),scalar(u,2),q,*value

    def cap(self,x,z,sg):
        # The same 42 monotone bisections and the same finite Cartesian cap;
        # during the inverse only eta is needed. Other derivatives are batched.
        if not self.t:
            # Direct phase-zero cap is the exact fixed flat disk; the independent
            # lens.surface probes and the original analytic metric still run.
            height=scalar(np.full_like(x[...,0],sg*(src.B+self.g.pL)))
            return np.stack((x,height,z),axis=-1)
        if not hasattr(self,"eta_poly"):
            from scipy.interpolate import BPoly
            self.eta_poly=BPoly(self.cap_poly.c[...,6],self.cap_poly.x,extrapolate=self.cap_poly.extrapolate)
        original_z=z
        z=z-scalar(np.full_like(z[...,0],src.ZC));xc,zc=x[...,0],z[...,0]
        lo=xc-(.201*np.abs(zc)+1e-5);hi=xc+(.201*np.abs(zc)+1e-5)
        for _ in range(42):
            m=(lo+hi)/2;flag=m+zc*self.eta_poly(m)<xc
            lo=np.where(flag,m,lo);hi=np.where(flag,hi,m)
        foot=(lo+hi)/2
        vals,ds,dss=(self.cap_poly(foot,i) for i in range(3))
        eta=vals[...,6];v=ds[...,6];w=dss[...,6];den=1+zc*v
        f=scalar(foot)
        for i in (1,2):f[...,i]=(x[...,i]-z[...,i]*eta)/den
        for i,j,k in ((1,1,3),(1,2,4),(2,2,5)):
            f[...,k]=(x[...,k]-z[...,k]*eta-v*(z[...,i]*f[...,j]+z[...,j]*f[...,i])
                      -zc*w*f[...,i]*f[...,j])/den
        from r945_true_cartesian_island_and_free_shoulders import prod,lift
        jets=[lift(f,vals[...,i],ds[...,i],dss[...,i]) for i in range(6)]
        xyz=[jets[i]+prod(z,jets[i+3]) for i in range(3)]
        xyz[0]+=x;xyz[1]=(xyz[1]+scalar(np.zeros_like(xc)+src.B+self.g.pL))*sg;xyz[2]+=original_z
        return np.stack(xyz,axis=-1)
