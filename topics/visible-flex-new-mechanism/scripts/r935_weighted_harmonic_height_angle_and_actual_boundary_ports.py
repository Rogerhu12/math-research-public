"""The two weighted harmonic fields on one actual cylindrical band, including their physical end constants."""
import numpy as np
from fractions import Fraction as Q
from scipy.interpolate import BSpline,BPoly

from r935_cylindrical_radius_and_two_periodic_closure_equations import Cylinder,Table,controls,parent_radii
from r935_long_shoulder_and_shallow_cap_material_for_reach_one_tenth import A,CV,V0
from r935_six_fifths_arclength_radius_and_the_shallow_hard_ports import LENGTH
from r935_actual_broad_shoulder_and_shared_closed_material import WAIST


def trig(p,m,k):
    p=np.asarray(p,float);j=np.arange(1,m+1)
    w=j**k;v=p[...,None]*j+k*np.pi/2
    return np.concatenate((np.full(p.shape+(1,),float(k==0)),w*np.cos(v),w*np.sin(v)),axis=-1)


class Fields:
    def __init__(self,C,cells,modes,order,angles,twist):
        self.C=C;self.modes=modes;self.length=float(C.y[-1]);self.twist=twist
        self.breaks=np.linspace(0,self.length,cells+1);knots=np.r_[[0.]*3,self.breaks,[self.length]*3]
        nrad=len(knots)-4
        self.spline=BSpline(knots,np.eye(nrad)[:,1:-1],3,extrapolate=False)
        self.n=(nrad-2)*(2*modes+1)
        self.ports=[]
        for z in C.old[[0,-1]]:
            xy=z[:,0,:2]-C.o;ang=np.arctan2(xy[:,1],xy[:,0])
            diff=np.angle(np.exp(1j*(np.roll(ang,-1)-ang)))
            if abs(diff.sum()-2*np.pi)>1e-8 or abs(diff).max()>2.9:
                raise ValueError('incompatible winding or unresolved lift of a physical rim')
            phase=np.unwrap(ang)-C.p
            if self.ports:
                mean0=self.ports[0][1][0].real
                phase+=2*np.pi*(twist+round((mean0-np.mean(phase))/(2*np.pi)))
            self.ports.append(np.fft.rfft(np.stack((z[:,0,2],phase)),axis=1)/len(C.p))
        xi,w=np.polynomial.legendre.leggauss(order)
        knots0=np.unique(np.r_[self.breaks,C.y])
        yr=((knots0[:-1,None]*(1-xi)+knots0[1:,None]*(1+xi))/2).ravel()
        yw=(np.diff(knots0)[:,None]*w/2).ravel()
        self.angles=angles;ps=2*np.pi*(np.arange(angles)+.381)/angles
        y,p=np.meshgrid(yr,ps,indexing='ij');self.xy=(y.ravel(),p.ravel())
        self.w=np.repeat(yw,angles)*(2*np.pi/angles)
        self.coef=[];self.capacity=[];self.flux=[]
        y,p=self.xy
        self.k,self.inv,self.area,self.rad=self.geometry(y,p)
        by=self.basis(y,p,1,0);bp=self.basis(y,p,0,1)
        for j in range(2):
            A=self.inv*(self.w*self.area*(self.rad if j else 1/self.rad))[:,None,None]
            ay=A[:,0,0,None]*by+A[:,0,1,None]*bp
            ap=A[:,1,0,None]*by+A[:,1,1,None]*bp
            stiff=by.T@ay+bp.T@ap
            base=self.lift(j,y,p,1,0);bt=self.lift(j,y,p,0,1)
            g=np.stack((base,np.full_like(base,1/self.length)),axis=1)
            h=np.stack((bt,np.zeros_like(bt)),axis=1)
            rhs=ay.T@g+ap.T@h
            coeff=self.weighted_solve(j,stiff,rhs,ay,ap);self.coef.append(coeff)
            gy=g+by@coeff;gp=h+bp@coeff
            def energy(i,k):
                return np.sum((gy[:,i]*A[:,0,0]+gp[:,i]*A[:,1,0])*gy[:,k]+
                              (gy[:,i]*A[:,0,1]+gp[:,i]*A[:,1,1])*gp[:,k])
            self.capacity.append(float(energy(1,1)));self.flux.append(float(energy(0,1)))
        if not np.isfinite(self.capacity).all() or min(self.capacity)<=0:raise ArithmeticError('nonpositive discrete capacity')
        self.opt=np.array([(2*np.pi-self.flux[0])/self.capacity[0],-self.flux[1]/self.capacity[1]])
    def weighted_solve(self,j,stiff,rhs,ay,ap):
        return np.linalg.solve((stiff+stiff.T)/2,-rhs)
    def geometry(self,y,p):
        r=self.C.r;R=r.values(y,p);ry=r.values(y,p,1);rp=r.values(y,p,0,1)
        D,_,_,m,_=self.C.F.radial_data(y)
        a=m*m-ry*ry;b=-ry*rp;c=D*D-rp*rp;det=a*c-b*b
        if np.any((R<=0)|(a<=0)|(det<=0)):raise ArithmeticError('nonpositive actual radius tensor')
        k=np.stack((a,b,b,c),axis=-1).reshape(-1,2,2)
        inv=np.stack((c,-b,-b,a),axis=-1).reshape(-1,2,2)/det[:,None,None]
        return k,inv,np.sqrt(det),R
    def basis(self,y,p,dy,dp):
        r=self.spline(y,dy);a=trig(p,self.modes,dp)
        return (r[:,:,None]*a[:,None,:]).reshape(len(y),self.n)
    def lift(self,j,y,p,dy,dp):
        # Height is periodic; theta is represented by its real degree-one lift plus a periodic series.
        def boundary(side):
            c=self.ports[side][j];k=np.arange(len(c));mult=np.where(k==0,1.,2.)
            return np.real(np.exp(1j*p[:,None]*k)@(c*mult*(1j*k)**dp))
        if dy>=2:val=np.zeros_like(y)
        else:
            a=boundary(0);b=boundary(1)
            val=(b-a)/self.length if dy==1 else a+(y/self.length)*(b-a)
        if j==1 and dy==0:
            if dp==0:val+=p
            elif dp==1:val+=1
        return val
    def values(self,j,y,p,dy,dp,shift):
        c=self.coef[j];v=self.basis(y,p,dy,dp)@(c[:,0]+shift*c[:,1])
        v+=self.lift(j,y,p,dy,dp)
        if dp==0:
            if dy==0:v+=shift*y/self.length
            if dy==1:v+=shift/self.length
        return v
    def defects(self,shift):
        y,p=self.xy;v=np.stack([self.values(j,y,p,dy,dp,shift[j]) for j in (0,1)
                                for dy,dp in ((1,0),(0,1))],axis=-1).reshape(-1,2,2)
        dz,dp=v[:,0],v[:,1];u=(self.inv@dz[...,None])[...,0];star=self.area[:,None]*np.stack((-u[:,1],u[:,0]),axis=1)
        delta=self.rad[:,None]*dp-star;lamb=np.sum(u*dz,axis=1)
        dev=np.einsum('ni,nij,nj->n',delta,self.inv,delta)
        weight=self.area*self.w;loss=float(np.sum(weight*dev/self.rad))
        P=(star[:,1]/self.rad).reshape(-1,self.angles).mean(axis=1)*(2*np.pi)
        up=(self.inv@dp[...,None])[...,0]
        Q=(self.rad*self.area*up[:,0]).reshape(-1,self.angles).mean(axis=1)*(2*np.pi)
        residual=np.concatenate([np.sqrt(weight/weight.sum())*(lamb-1),
                                (np.sqrt(weight/weight.sum())[:,None]*np.linalg.solve(np.linalg.cholesky(self.k),delta[...,None])[...,0]).ravel()])
        return residual,dict(weighted_conjugacy_energy=loss,eikonal_peak=float(max(abs(lamb-1))),
            norm_squared_range=[float(lamb.min()),float(lamb.max())],conjugate_height_period_range=[float(-Q.max()),float(-Q.min())],
            angle_period_minus_full_turn_range=[float(P.min()-2*np.pi),float(P.max()-2*np.pi)],
            sampled_unblended_cylindrical_gram_upper=float(np.max(abs(lamb-1)+2*np.sqrt(np.maximum(0,lamb*dev))+dev)),
            actual_root_coefficients=shift.tolist(),free_Dirichlet_constants=self.opt.tolist(),
            discrete_capacities=self.capacity,discrete_fluxes=self.flux,tensor_space=self.n,quadrature_size=len(y))
    def table(self,shift,fade_in,fade_out):
        C=self.C;y,p=np.meshgrid(C.y,C.p,indexing='ij');shape=y.shape;y=y.ravel();p=p.ravel()
        rr=[C.r.values(y,p,i) for i in (0,1,2)]
        zz=[self.values(0,y,p,i,0,shift[0]) for i in (0,1,2)]
        th=[self.values(1,y,p,i,0,shift[1]) for i in (0,1,2)]
        e=np.stack((np.cos(th[0]),np.sin(th[0])),axis=1);t=np.stack((-e[:,1],e[:,0]),axis=1)
        P=np.column_stack((C.o+rr[0][:,None]*e,zz[0]))
        Y=np.column_stack((rr[1][:,None]*e+(rr[0]*th[1])[:,None]*t,zz[1]))
        YY=np.column_stack(((rr[2]-rr[0]*th[1]**2)[:,None]*e+(2*rr[1]*th[1]+rr[0]*th[2])[:,None]*t,zz[2]))
        start=C.y[1];end=C.y[-2]
        if not start<fade_in<fade_out<end:raise ValueError('inconsistent open blending collars')
        def ramp(x,dx):
            v=np.clip(x,0,1);h=v*(1-v)
            return v**3*(10-15*v+6*v*v),30*h*h*dx,60*h*(1-2*v)*dx**2
        a,ay,ayy=ramp((y-start)/(fade_in-start),1/(fade_in-start))
        b,by,byy=ramp((end-y)/(end-fade_out),-1/(end-fade_out))
        gate=a*b;dy=ay*b+a*by;dyy=ayy*b+2*ay*by+a*byy
        old=C.old.reshape(-1,6,3);d=P-old[:,0];v=Y-old[:,1];dd=YY-old[:,3]
        jets=np.stack((gate[:,None]*d,gate[:,None]*v+dy[:,None]*d,gate[:,None]*dd+2*dy[:,None]*v+dyy[:,None]*d),axis=1)
        # One endpoint-shared Cartesian function. The Dirichlet constants have acted on the raw trial
        # band; the collar restores the true current physical caps before evaluating the shell.
        arr=jets.reshape(*shape,3,3).transpose(0,2,1,3)
        return Table.from_grid(C.y,arr),dict(ungated_spatial_boundary_debt=[float(np.max(abs(d.reshape(*shape,3)[i]))) for i in (0,-1)],
               exact_open_zero_return=[float(start),float(end)],maximum_sample_displacement=float(np.max(np.linalg.norm(jets[:,0],axis=1))))


def radius_candidate(S,rule,q):
    C=Cylinder(S,rule['panels'],rule['nangle'],rule['end'],rule['origin_offset'],0)
    source,_,_=parent_radii_from_store(S,C,rule['origin_offset'])
    top=rule['two_rim_fraction'];y=C.y;p=C.p;L=y[-1]
    cp=controls([*source[0],*source[-1]],L)
    b=BPoly(np.asarray(cp)[:,None,:],np.array([0.,L]))
    constant=np.zeros_like(source);constant[:,0]=source[0,0]
    arc=np.stack([b(y,i) for i in range(3)],axis=1)
    raw=constant+top*(arc-constant)
    x=y/L;h=x*(1-x)
    phi=np.stack((np.ones(len(p)),np.cos(p),np.sin(p),np.cos(2*p),np.sin(2*p)))
    win=np.stack((64*h**3,192*h*h*(1-2*x),384*h*(1-2*x)**2-384*h*h),axis=1)/[1.,L,L*L]
    raw+=win[:,:,None]*(np.asarray(q,float)@phi)
    C.r=Table.from_grid(C.y,raw);return C


def parent_radii_from_store(S,C,offset):
    from r885_complete_named_scientific_operands import aid
    return S.book.unit('original Cartesian positions and radius traces in a fixed physical cylindrical frame',
                       [S.tag(),aid(C.y),aid(C.p),offset],lambda:parent_radii(S,C.y,C.p,offset))


def split_controls(C):
    left=[];right=[]
    while len(C)>1:
        left.append(C[0]);right.append(C[-1]);C=[(a+b)/2 for a,b in zip(C[:-1],C[1:],strict=True)]
    return [*left,*C],[*C,*right[::-1]]


def radial_certificate(t,depth=2):
    def f(x):return Q.from_float(float(x))
    ya=f(A);r0=f(WAIST);left=f(V0);v=f(CV)
    L=min(Q(6,5),f(LENGTH));b=min(L/ya-(left+v)/2,f(LENGTH/A-(V0+CV)/2))
    if b<=0 or f(t.y[-1])>ya:raise ValueError('outside the positive retimed central clock')
    records=[]
    for i in range(len(t.y)-1):
        a,z=f(t.y[i]),f(t.y[i+1]);h=z-a
        data=list(t.c[i])+list(t.c[i+1])
        cols=[controls([f(getattr(v[k],part)) for v in data],h)
              for k in range(len(t.modes)) for part in ('real','imag')]
        cells=[(a,z,cols)]
        for _ in range(depth):
            cut=[]
            for l,r,C in cells:
                m=(l+r)/2;parts=[split_controls(hh) for hh in C]
                cut.extend([(l,m,[p[0] for p in parts]),(m,r,[p[1] for p in parts])])
            cells=cut
        for l,r,C in cells:
            x=l/ya;s=r/ya
            mmin=min(left,v,left+f(CV-V0))+140*b*min(x*(1-x),s*(1-s))**3
            ry=max(abs(5*(j-k)/(r-l)) for k,j in zip(C[0][:-1],C[0][1:],strict=True))
            rp=Q(0);low=min(C[0])
            for k in range(1,len(t.modes)):
                u=C[2*k];v0=C[2*k+1]
                abs0=2*max(abs(j)+abs(h) for j,h in zip(u,v0,strict=True))
                dy=10*max(abs(u[j+1]-u[j])+abs(v0[j+1]-v0[j]) for j in range(5))/(r-l)
                ry+=dy;rp+=k*abs0;low-=abs0
            records.append((1-(ry/mmin)**2-(rp/r0)**2,low,l,r))
    w=min(records)
    return dict(positive=all(a>0 and b>0 for a,b,_,_ in records),worst_determinant_lower=str(w[0]),
                radius_lower=str(min(v[1] for v in records)),radial_interval=[str(w[2]),str(w[3])],
                subdivisions=len(records),minimum_by_original_panel=[float(min(j[0] for j in records[i:i+(1<<depth)]))
                                      for i in range(0,len(records),1<<depth)])
