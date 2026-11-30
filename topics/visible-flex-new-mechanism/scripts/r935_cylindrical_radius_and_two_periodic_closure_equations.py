"""One physical cylindrical radius, two closed forms and one spatial two-jet table on a complete annulus."""
from fractions import Fraction as Q

import numpy as np
from scipy.interpolate import BPoly

from r885_complete_named_scientific_operands import aid
from r935_long_shoulder_and_shallow_cap_material_for_reach_one_tenth import A,CV,V0
from r935_actual_broad_shoulder_and_shared_closed_material import WAIST


def controls(v,h):
    # Shared nodal position, first derivative and second derivative define the exact quintic.
    l,ld,ldd,r,rd,rdd=v
    return [l,l+h*ld/5,l+2*h*ld/5+h*h*ldd/20,r-2*h*rd/5+h*h*rdd/20,r-h*rd/5,r]


class Table:
    def __init__(self,knots,coefficients):
        self.y=np.asarray(knots,float);self.c=np.asarray(coefficients,complex)
        if self.c.shape[:2]!=(len(self.y),3) or np.any(np.diff(self.y)<=0) or not np.isfinite(self.c).all():
            raise ValueError('invalid common Fourier and Hermite nodal jets')
        if np.any(self.c[:,:,0].imag!=0):raise ValueError('nonreal Fourier mean')
        cp=[]
        for i,h in enumerate(np.diff(self.y)):
            cp.append(controls([*self.c[i],*self.c[i+1]],h))
        self.poly=BPoly(np.swapaxes(np.asarray(cp),0,1),self.y,extrapolate=False)
        self.modes=np.arange(self.c.shape[2]);self.mult=np.where(self.modes>0,2.,1.)
    @classmethod
    def from_grid(cls,y,v):
        # v has layout radial knot, radial derivative 0..2, odd number of equally spaced angles, components.
        v=np.asarray(v,float);n=v.shape[2]
        if n%2!=1:raise ValueError('use an odd angular interpolation grid')
        return cls(y,np.fft.rfft(v,axis=2)/n)
    def values(self,y,p,dy=0,dp=0):
        y,p=np.broadcast_arrays(np.asarray(y,float),np.asarray(p,float))
        co=self.poly(y,nu=dy)
        w=self.mult*(1j*self.modes)**dp*np.exp(1j*p[...,None]*self.modes)
        if self.c.ndim==3:return np.einsum('...j,...j->...',co,w).real
        return np.einsum('...jd,...j->...d',co,w).real
    def certificate(self):
        # Fraction arithmetic covers exactly the primary dyadic shared jet representation at every true angle.
        if self.c.ndim!=3:raise ValueError('only a scalar radius has this regularity test')
        def q(v):return Q.from_float(float(v))
        mmin=min(q(V0),q(CV));dmin=q(WAIST);margin=[];radii=[]
        for i in range(len(self.y)-1):
            h=q(self.y[i+1])-q(self.y[i])
            C=list(self.c[i])+list(self.c[i+1])
            def parts(k,imag):
                return controls([q(t[k].imag if imag else t[k].real) for t in C],h)
            cc=parts(0,False);ry=max(abs(5*(b-a)/h) for a,b in zip(cc[:-1],cc[1:],strict=True));rp=Q(0);rmin=min(cc)
            for k in range(1,len(self.modes)):
                u=parts(k,False);v=parts(k,True)
                amp=2*max(abs(x)+abs(z) for x,z in zip(u,v,strict=True))
                drv=2*max(5*(abs(u[j+1]-u[j])+abs(v[j+1]-v[j]))/h for j in range(5))
                ry+=drv;rp+=k*amp;rmin-=amp
            margin.append(1-(ry/mmin)**2-(rp/dmin)**2);radii.append(rmin)
        margin0=min(margin);rad0=min(radii)
        return dict(positive=bool(margin0>0 and rad0>0),min_radius_lower=str(rad0),
               normalized_determinant_lower=str(margin0),cell_lower=[float(a) for a in margin],
               covers_entire_true_interval=[float(self.y[0]),float(self.y[-1])],
               exact_for='dyadic Hermite-Fourier radius; numerical evaluation separately rounded')


def parent_radii(S,y,p,offset):
    yy,pp=np.meshgrid(y,p,indexing='ij');s=S.orbit(yy,pp,0.)['six']
    center=np.mean(s[0,:,0,:2],axis=0)+np.asarray(offset)
    xp=s[:,:,0,:2]-center;xy=s[:,:,1,:2]
    r=np.linalg.norm(xp,axis=-1)
    if np.min(r)<=0:raise ArithmeticError('a sampled radius vanishes at this origin')
    u=xp/r[...,None];ry=np.sum(u*xy,axis=-1)
    ryy=(np.sum(xy*xy,axis=-1)-ry**2)/r+np.sum(u*s[:,:,3,:2],axis=-1)
    orient=xp[0,:,0]*s[0,:,2,1]-xp[0,:,1]*s[0,:,2,0]
    if np.min(orient)<=0:raise ArithmeticError('the actual waist fails the sampled positive polar orientation')
    return np.stack((r,ry,ryy),axis=1),center,s


class Cylinder:
    def __init__(self,S,panels,nangle,end,origin_offset,blend,shape=None):
        if not 0<end<=A or not 0<=blend<=1 or nangle%2!=1:raise ValueError('bad central radius chart')
        self.y=np.linspace(0.,end,panels+1);self.p=np.arange(nangle)*(2*np.pi/nangle)
        knots=self.y;p=self.p;self.F=S.base
        rw,self.o,self.old=S.book.unit('original Cartesian positions and radius traces in a fixed physical cylindrical frame',
                 [S.tag(),aid(knots),aid(p),origin_offset],lambda:parent_radii(S,knots,p,origin_offset))
        constant=np.zeros_like(rw);constant[:,0]=rw[0,0]
        data=constant+blend*(rw-constant);self.shape=np.zeros(5) if shape is None else np.asarray(shape,float)
        if self.shape.shape!=(5,) or not np.isfinite(self.shape).all():raise ValueError('expected five finite radius directions')
        x=knots/end;h=x*(1-x);b=64*h**3;bp=192*h*h*(1-2*x);bpp=384*h*(1-2*x)**2-384*h*h
        F=np.stack((x**3*(10+x*(-15+6*x)),30*h*h,60*h*(1-2*x)),axis=-1)/[1,end,end**2]
        L=np.stack((b,bp,bpp),axis=-1)/[1,end,end**2]
        sines=self.shape
        data+=F[:,:,None]*(sines[0]+sines[1]*np.cos(p)+sines[2]*np.sin(p))
        data+=L[:,:,None]*(sines[3]*np.cos(2*p)+sines[4]*np.sin(2*p))
        self.r=Table.from_grid(knots,data)
    def read(self,y,psi):
        p=self.p;r=self.r
        R=r.values(y,p);Ry=r.values(y,p,1);Ryy=r.values(y,p,2)
        Rp=r.values(y,p,0,1);Rpp=r.values(y,p,0,2);Ryp=r.values(y,p,1,1)
        D,Dy,_,m,my=(v[0] for v in self.F.radial_data(np.array([float(y)])))
        cs=D*D-Rp*Rp
        if not np.all(cs>0) or not np.all(R>0):raise ArithmeticError('nonpositive cylindrical angular minor')
        c=np.sqrt(cs);b=-Ry*Rp/c;asq=m*m-Ry*Ry-b*b
        if not np.all(asq>0):raise ArithmeticError('nonpositive cylindrical determinant')
        a=np.sqrt(asq);cy=(D*Dy-Rp*Ryp)/c;cp=-Rp*Rpp/c
        bp=-(Ryp*Rp+Ry*Rpp+b*cp)/c;by=-(Ryy*Rp+Ry*Ryp+b*cy)/c
        ap=-(Ry*Ryp+b*bp)/a;ay=(m*my-Ry*Ryy-b*by)/a
        C=np.cos(psi);P=np.sin(psi)
        v=a*C-b*P;w=a*P+b*C
        W=(Rp*w-Ry*c*C)/R
        B=(cy-bp+W*C)/a;H=(b*B-ap+W*P)/c
        vy=ay*C-by*P-w*H;wy=ay*P+by*C+v*H
        return dict(rhs=np.stack((H,v,w/R)),r=R,ry=Ry,ryy=Ryy,rp=Rp,
                    zyy=vy,thetayy=(wy-Ry*w/R)/R,
                    prescribed_psi_p=B,prescribed_zp=-c*P,prescribed_tp=c*C/R,
                    metric_m=m,metric_D=D,area_margin=asq*cs/(D*m)**2)
    def solve(self,substeps,fade_in,fade_out):
        y=self.y;p=self.p;n=len(p);old=self.old
        if not (y[1]<fade_in<fade_out<y[-2]):raise ValueError('choose two separate physical blending bands')
        if substeps<1:raise ValueError('empty radial integration')
        x=old[0,:,0,:2]-self.o
        theta=np.unwrap(np.arctan2(x[:,1],x[:,0]))
        state=np.stack((np.zeros(n),old[0,:,0,2],theta-p))
        k=np.arange(n//2+1);out=[];report=[];signed=[]
        def dp(v):return np.fft.irfft(np.fft.rfft(v)*1j*k,n=n)
        def unitstep(t):
            t=np.clip(t,0.,1.)
            return np.array([t**3*(10+t*(-15+6*t)),30*t*t*(1-t)**2,60*t*(1-t)*(1-2*t)])
        def gate(t):
            d=fade_in-y[1]
            l=unitstep((t-y[1])/d)/np.array([1,d,d*d])
            h=y[-2]-fade_out
            r=unitstep((y[-2]-t)/h)/np.array([1,-h,h*h])
            return l[0]*r[0],l[1]*r[0]+l[0]*r[1],l[2]*r[0]+2*l[1]*r[1]+l[0]*r[2]
        for j,t in enumerate(y):
            info=self.read(t,state[0]);psi,z,phase=state;H,zy,ty=info['rhs']
            zz=info['zyy'];tt=info['thetayy'];R=info['r'];Ry=info['ry'];Ryy=info['ryy']
            co=np.cos(p+phase);si=np.sin(p+phase);e=np.stack((co,si),axis=-1);tang=np.stack((-si,co),axis=-1)
            pos=np.column_stack((self.o+R[:,None]*e,z))
            vel=np.column_stack((Ry[:,None]*e+(R*ty)[:,None]*tang,zy))
            acc=np.column_stack(((Ryy-R*ty**2)[:,None]*e+(2*Ry*ty+R*tt)[:,None]*tang,zz))
            up,du,ddu=gate(t);d=pos-old[j,:,0];dy=vel-old[j,:,1];ddy=acc-old[j,:,3]
            out.append(np.stack((up*d,du*d+up*dy,ddu*d+2*du*dy+up*ddy)))
            pz=dp(z);pt=1.+dp(phase);eps=dp(psi)-info['prescribed_psi_p']
            dz=pz-info['prescribed_zp'];dt=R*(pt-info['prescribed_tp'])
            m=info['metric_m'];D=info['metric_D'];Rp=info['rp']
            gram=[(Ry**2+zy**2+(R*ty)**2)/m**2-1,(Ry*Rp+zy*pz+R**2*ty*pt)/(m*D),
                  (Rp**2+pz**2+(R*pt)**2)/D**2-1]
            rec=dict(y=float(t),regular_margin=float(min(info['area_margin'])),raw_angular_psi_defect=float(max(abs(eps))),
                 prescribed_z_period=float(2*np.pi*np.mean(info['prescribed_zp'])),
                 prescribed_angle_period_minus_one_turn=float(2*np.pi*(np.mean(info['prescribed_tp'])-1)),
                 actual_angular_z_error=float(max(abs(dz))),actual_angular_rt_error=float(max(abs(dt))),
                 ungated_radial_ODE_gram=[float(max(abs(x))) for x in gram],
                 actual_integrated_vertical_period=float(2*np.pi*np.mean(pz)),
                 actual_integrated_angle_period_minus_one_turn=float(2*np.pi*(np.mean(pt)-1)),
                 cartesian_gate=float(up))
            report.append(rec)
            signed.extend((eps*min(float(t),.2),dz/D,dt/D))
            if j==len(y)-1:signed.extend((.22*d.T).tolist())
            if j+1==len(y):continue
            h=(y[j+1]-t)/substeps
            for l in range(substeps):
                a=t+l*h;mid=a+h/2;end=y[j+1] if l+1==substeps else a+h
                k1=self.read(a,state[0])['rhs'];k2=self.read(mid,state[0]+h*k1[0]/2)['rhs']
                k3=self.read(mid,state[0]+h*k2[0]/2)['rhs'];k4=self.read(end,state[0]+h*k3[0])['rhs']
                state=state+h*(k1+2*k2+2*k3+k4)/6
                if not np.isfinite(state).all():raise ArithmeticError('nonfinite radial polar state')
        table=Table.from_grid(y,np.stack(out))
        return table,np.concatenate(signed)/np.sqrt(n*len(y)),dict(rings=report,axis=self.o.tolist(),end=float(y[-1]),panels=len(y)-1,
               unchanged_open_collar_end=float(y[1]),unchanged_parent_from=float(y[-2]),
               actual_parent_start_jets_relative_to_table=np.max(abs(np.asarray(out)[0]),axis=(1,2)).tolist(),
               end_join_jets_relative_to_parent=np.max(abs(np.asarray(out)[-1]),axis=(1,2)).tolist(),
               volume_discretization_certified=False)
