"""R860 full Cartesian trial space, exact material target, and physical form rows."""
import math
import numpy as np
from numpy.polynomial import Polynomial,Chebyshev
from r860_actual_cap_clocks_and_full_Cartesian_tensor import MaterialSurface,T0,RATE,RATE_OUT
from r860_all_angle_plane_meridians import T,RE,RB,SIM,CUT,ZTOP
from r860_whole_positive_outer_collar import frac,pack_interval,unpack,SIM as SIM_Q,CUT as CUT_Q
from r860_shared_exact_hard_seam import RIM,OUT,increment
from r860_enclosed_material_metric_and_hard_traces import material_table,exact_directions

# World changes vanish with two radial traces at the disk and the hard rim.
BASE=.05
DESIGN=.3
LENGTH=1.52
ORD=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2),(2,1))


def labels(degree,design):
    nrad,nang,nwave=degree
    if min(degree)<0 or design<0:
        raise ValueError('nonnegative complete spatial degree required')
    radial=[('cheb',j) for j in range(nrad+1)]
    radial += [(tag,j) for j in range(1,nwave+1) for tag in ('log_cos','log_sin')]
    angular=[(0,'c')]+[(j,tag) for j in range(1,nang+1) for tag in ('c','s')]
    return [('world',a,k,j,l,c) for a,k in radial for j,l in angular for c in range(3)]+[
        ('design',tag,i) for tag in range(2) for i in range(design+1)]


def prolong(q,from_degree,from_design,to_degree,to_design):
    old=labels(from_degree,from_design);new=labels(to_degree,to_design)
    if len(q)!=len(old) or not set(old)<=set(new):
        raise ValueError('non-nested actual finite geometry')
    data=dict(zip(old,q,strict=True))
    return np.asarray([data.get(k,0.) for k in new])


def mul(a,b):
    x,dx,ddx=a;y,dy,ddy=b
    return x*y,dx*y+x*dy,ddx*y+2*dx*dy+x*ddy


def poly_jet(p,t):
    return np.asarray([p.deriv(i)(t) for i in range(3)])


def radial_table(t,degree):
    # Factored values at the true rim, without clipping a positive distance.
    u=1-t
    env=(BASE*64)*np.asarray(mul((t**3,3*t*t,6*t),(u**5,-5*u**4,20*u**3)))
    ans={}
    for i in range(degree[0]+1):
        P=Chebyshev.basis(i,domain=[0,1])
        ans['cheb',i]=np.asarray(mul(env,poly_jet(P,t)))
    # Evaluate the product t^3*u^(5+i omega) before differentiating, including
    # the (real) endpoint limits. No quotient by a tiny u is evaluated.
    for j in range(1,degree[2]+1):
        omega=j*2*np.pi/np.log(2.)
        k=5.+1j*omega
        w=np.zeros(len(t),complex)
        active=u>0.
        w[active]=np.exp(1j*omega*np.log(u[active]))
        f=(u**5*w,-k*u**4*w,k*(k-1)*u**3*w)
        z=(64.*BASE)*np.asarray(mul((t**3,3*t*t,6*t),f))
        ans['log_cos',j]=z.real;ans['log_sin',j]=z.imag
    return ans


def angular(s,j,kind):
    e=np.exp((1j*j)*s)
    return np.asarray([(e*(1j*j)**k).real if kind=='c' else (e*(1j*j)**k).imag for k in range(3)])


def quintic(v,d,dd,y,dy,ddy,h):
    return np.array([v,v+h*d/5,v+2*h*d/5+h*h*dd/20,
                     y-2*h*dy/5+h*h*ddy/20,y-h*dy/5,y])


def evaluate_bernstein(c,u):
    z=np.broadcast_to(c[:,None],(len(c),len(u))).copy()
    for k in range(len(c)-1,0,-1):
        z[:k]=(1-u)*z[:k]+u*z[1:k+1]
    return z[0]


def midpoint(pair):
    lo,hi=map(frac,pair)
    v=float((lo+hi)/2);q=frac(v)
    return v,float(np.nextafter(float(max(abs(q-lo),abs(q-hi))),np.inf))


def target(t,tail,ddv):
    v,v1,unused=tail
    h=np.hypot(1.,v)
    ref=quintic(RATE*(1+T*T),2*T*RATE**2,2*RATE**3,RATE_OUT*h,
                -RATE_OUT**2*v*v1/(SIM*h),RATE_OUT**3/SIM**2*(v1**2/h**3+v*ddv/h),T0)
    if np.min(ref)<=0:raise ValueError('nonpositive designed meridian Bernstein controls')
    amp=140*(LENGTH/T0-np.mean(ref))
    if amp<=0:raise ValueError('nonpositive correcting central length coefficient')
    u=np.clip(t/T0,0,1);m=evaluate_bernstein(ref,u)+amp*(u*(1-u))**3
    anti=np.r_[0.,np.cumsum(ref)*T0/6]
    ell=evaluate_bernstein(anti,u)+amp*T0*u**4*(.25+u*(-.6+u*(.5-u/7)))
    D=quintic(T*(1+T*T),(1+3*T*T)/(1+T*T),4*T/(1+T*T)**3,
              RE,1/h,v*v1/(SIM*h**4),LENGTH)
    if np.min(D)<=0:raise ValueError('nonpositive design radius controls')
    return m,evaluate_bernstein(D,ell/LENGTH)


class Trial:
    """All retained physical directions on one material mesh, including both end collars."""
    def __init__(self,world,collar,t,phi,degree,design):
        t=np.asarray(t,float);phi=np.asarray(phi,float)
        if (t.ndim!=1 or phi.ndim!=1 or np.any(t<0) or np.any(t>1)
                or not np.isfinite(t).all() or not np.isfinite(phi).all()):
            raise ValueError('invalid complete material grid')
        self.t,self.phi=t,phi
        self.degree,self.design=tuple(degree),design
        self.labels=labels(self.degree,design)
        self.rad=radial_table(t,self.degree)
        self.ang={(j,k):angular(phi,j,k) for j in range(degree[1]+1)
                  for k in (('c',) if j==0 else ('c','s'))}
        self.source=np.empty((7,len(t),len(phi),3));self.cap_errors={}
        self.coefficient_interval=[str(collar.coeff[0]),str(collar.coeff[1])]
        amid=float(sum(collar.coeff)/2)
        delta=float(collar.d0)
        ddv=2*amid/(CUT-delta)**2
        v=float(collar.v)
        self.m,self.D=target(t,(v,float(collar.v1),float(collar.M)),ddv)
        # Only the fourth central Bernstein ordinate depends on the mass
        # coefficient. The length-correcting bump adds at most 140/(6*64)
        # times its change. Integration multiplies this bound by at most T0.
        coefficient_width=float(collar.coeff[1]-collar.coeff[0])
        sensitivity=abs(T0**2/20*RATE_OUT**3/SIM**2*v/np.hypot(1.,v)*2/(CUT-delta)**2)
        m_error=(1+140/(6*64))*sensitivity*coefficient_width
        self.material_width=np.zeros((2,len(t)))
        self.material_width[0]=m_error
        # Under the hard cut bounds in edge(), all six radius ordinates
        # have magnitude below 5. Bernstein differentiation gives 50/L.
        self.material_width[1]=50/LENGTH*T0*m_error
        core=t<=T0
        if core.any():
            self.source[:,core]=MaterialSurface(world).evaluate(t[core],phi)+increment(world['shared_exact'],t[core],phi)
        for i in np.flatnonzero(~core):
            # Exact rational mother distance of this material parameter.
            from fractions import Fraction as Q
            raw=(1-Q.from_float(float(t[i])))*CUT_Q/(1-Q.from_float(T0))
            read=collar.field(raw)
            vals=[midpoint(read[k]) for k in ('z','z_R','z_RR')]
            (z,dz,ddz)=[v[0] for v in vals]
            self.cap_errors[float(t[i]).hex()]={'source_enclosure':read,'width':[v[1] for v in vals]}
            # The same ideal collar is evaluated to the recorded bounds. The
            # middle is only the numerical observation, with its own jet errors.
            old_radius=RB-RATE_OUT*(1-t[i]);Rr=float(RIM-SIM_Q*raw);Vr=float(OUT)
            self.cap_errors[float(t[i]).hex()]['old_radius_minus_true']=[str((Q.from_float(old_radius)-(RIM-SIM_Q*raw)).numerator),str((Q.from_float(old_radius)-(RIM-SIM_Q*raw)).denominator)]
            self.cap_errors[float(t[i]).hex()]['old_clock_minus_true']=str(Q.from_float(RATE_OUT)-OUT)
            c,s=np.cos(phi),np.sin(phi)
            zz=np.zeros_like(phi);w=zz+1
            fields=((Rr*c,Rr*s,w*z),(Vr*c,Vr*s,w*Vr*dz),
                    (-Rr*s,Rr*c,zz),(zz,zz,w*Vr**2*ddz),
                    (-Vr*s,Vr*c,zz),(-Rr*c,-Rr*s,zz),(zz,zz,zz))
            self.source[:,i]=np.stack([np.stack(z,axis=-1) for z in fields])
            self.m[i]=RATE_OUT*np.hypot(1.,dz);self.D[i]=old_radius
            self.material_width[:,i]=[RATE_OUT*vals[1][1],0.]
        # Exact central angular/radial design corrections, matching all three
        # traces. The fixed target has the exact mass-normalized collar A; the
        # recorded interval accounts for its near-seam second derivative.
        u=np.clip(t/T0,0.,1.)
        win=DESIGN*64*(t*(1-t))**3*(1-u**3*(10-15*u+6*u*u))
        self.material=material_table(collar,t,self.cap_errors)
        # The old displayed target did not save its boundary derivatives.
        # Record the literal endpoint data induced by its six float controls.
        v=float(collar.v);v1=float(collar.v1);h=np.hypot(1.,v)
        ref=quintic(RATE*(1+T*T),2*T*RATE**2,2*RATE**3,RATE_OUT*h,-RATE_OUT**2*v*v1/(SIM*h),
                    RATE_OUT**3/SIM**2*(v1**2/h**3+v*ddv/h),T0)
        radius=quintic(T*(1+T*T),(1+3*T*T)/(1+T*T),4*T/(1+T*T)**3,
                       RE,1/h,v*v1/(SIM*h**4),LENGTH)
        reported=[]
        def oldjet(c,h,j):
            return [c[j],5*np.diff(c)[j]/h,20*np.diff(c,2)[j]/h**2]
        # The old length-correcting bump has zero value and first two
        # derivatives at each end. The intended old hard ell values are 0,L.
        for j,hard in zip((0,-1),self.material['true_hard_target_traces'],strict=True):
            oldm=oldjet(ref,T0,j);v0,vL,vLL=oldjet(radius,LENGTH,j)
            oldr=[v0,vL*oldm[0],vLL*oldm[0]**2+vL*oldm[1]]
            for lab,old in [('m',oldm),('D',oldr)]:
                for i,z in enumerate(old):
                    lo,hi=unpack(hard[lab][i]);q=frac(float(z))
                    reported.append(dict(end=j,field=lab,radial_order=i,old_value_hex=float(z).hex(),
                                         old_minus_true=pack_interval((q-hi,q-lo))))
        self.material['old_control_hard_trace_debit']=reported
        self.old_m_D=np.stack((self.m,self.D))
        self.m,self.D=self.material['m'],self.material['D']
        self.old_minus_true_midpoint=self.old_m_D-np.stack((self.m,self.D))
        self.dt=exact_directions(t,design)

    def basis(self,k):
        label=self.labels[k]
        if label[0]=='design':return None
        _,a,i,j,tag,c=label
        r=self.rad[a,i];s=self.ang[j,tag]
        return c,np.asarray([r[m,:,None]*s[n,None,:] for m,n in ORD])

    def read(self,q):
        q=np.asarray(q,float)
        if len(q)!=len(self.labels) or not np.isfinite(q).all():
            raise ValueError('need all actual finite world and design parameters')
        F=self.source.copy()
        for k in np.flatnonzero(q[:-2*(self.design+1)]):
            c,d=self.basis(k);F[...,c]+=q[k]*d
        qr=q[-2*(self.design+1):].reshape(2,-1)
        m=self.m*np.exp(self.dt@qr[0]);D=self.D*np.exp(self.dt@qr[1])
        if np.any(m<=0) or np.any(D<=0) or not np.isfinite(F).all():raise ValueError('invalid physical field')
        return F,m,D

    def directions(self,ids,orders=(0,1,2,3,4,5)):
        out=np.zeros((len(orders),len(self.t),len(self.phi),3,len(ids)))
        m=np.zeros((len(self.t),len(ids)));D=m.copy()
        for j,k in enumerate(ids):
            label=self.labels[k];z=self.basis(k)
            if z is None:
                (m if label[1]==0 else D)[:,j]=self.dt[:,label[2]]
            else:
                c,f=z;out[...,c,j]=f[list(orders)]
        return out,m,D


def forms(F,m,D,tau):
    a,b,aa,ab,bb=F[1:6]
    n=np.cross(a,b);area=np.linalg.norm(n,axis=2)
    if np.min(area)<=1e-12:raise ValueError('degenerate actual immersed material')
    n=n/area[...,None];dot=lambda a,b:np.einsum('rsc,rsc->rs',a,b)
    e,f,g=dot(a,a),dot(a,b),dot(b,b);L,M,N=dot(n,aa),dot(n,ab),dot(n,bb)
    tr=(L*g+N*e-2*M*f)/area**2
    det=(L*N-M*M)/area**2
    root=np.sqrt(np.maximum(0,tr**2/4-det))
    m=m[:,None];D=D[:,None]
    gram=np.stack((e/m**2-1,np.sqrt(2)*f/(m*D),g/D**2-1),-1)
    mid=(gram[...,0]+gram[...,2])/2
    eta=abs(mid)+np.hypot((gram[...,0]-gram[...,2])/2,gram[...,1]/np.sqrt(2))
    h=np.stack((e/m**2,f/(m*D),g/D**2),-1)
    k=np.stack((L/m**2,M/(m*D),N/D**2),-1)
    sides=[]
    for p in (h-tau*k,h+tau*k):
        sides.append(np.stack((p[...,0],p[...,2],p[...,0]*p[...,2]-p[...,1]**2),-1))
    return dict(gram=gram,h=h,k=k,n=n,area=area,eta=eta,klo=tr/2-root,khi=tr/2+root,
                signed_form_minors=np.stack(sides))
