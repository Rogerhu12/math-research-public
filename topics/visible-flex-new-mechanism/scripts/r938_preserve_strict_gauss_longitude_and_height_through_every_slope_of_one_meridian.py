"""An increasing normal longitude and a bounded normal height for one entire frozen meridian."""
import numpy as np
from numpy.polynomial import polynomial as pol
from scipy.special import roots_legendre
import r938_fit_the_full_torsion_and_register_a_single_closed_position_to_each_true_spindle_disk as old


# Coefficients represent the nonconstant parts of 1+j and Y in the actual
# odd primitives A0, AB, sigma, PB. The scalar means 1 and v are separate.
CHI=np.array([1.,0,0,-10.,15.,-6.])
BASE=np.eye(4)
ZERO=np.zeros(4)


class Density:
    def __init__(self,vB,vpB,width0,widthB):
        self.parts=[]
        nodes=[-1.,0.,vB,1.]
        A=[ZERO,BASE[0],BASE[1],ZERO]
        D=[ZERO,ZERO,BASE[2]/vpB,ZERO]
        Q=[ZERO,BASE[3],-BASE[3]]
        widths=[.01,width0,widthB,.01]
        self.centers=[]
        for i,(l,r) in enumerate(zip(nodes[:-1],nodes[1:],strict=True)):
            h,k=widths[i:i+2];wl,wr=A[i:i+2];dl,dr=D[i:i+2]
            C=(Q[i]-(h*wl+k*wr)/2-(h*h*dl-k*k*dr)/7)/(r-l-(h+k)/2)
            self.centers.append(C)
            def edge(w,d,span,reverse):
                delta=np.r_[(w-C)[None,:],(d*span)[None,:]]
                if reverse:delta[1]*=-1
                c=np.zeros((7,4))
                for j in range(4):
                    q=pol.polymul(CHI,delta[:,j]);c[:len(q),j]=q
                c[0]+=C
                return c
            self.parts.extend([(l,l+h,False,edge(wl,dl,h,False)),(l+h,r-k,False,C[None,:]),
                               (r-k,r,True,edge(wr,dr,k,True))])
        self.integrals=[];val=np.zeros(4)
        self.breaks=[t[0] for t in self.parts]+[1.]
        for l,r,right,c in self.parts:
            integ=pol.polyint(c,axis=0)
            degree=len(integ);total=(r-l)*np.sum(integ,axis=0)
            self.integrals.append((val.copy(),integ,total));val+=total
        self.zero=self._read(np.array([0.]))[2][0]

    def _read(self,v):
        v=np.asarray(v)
        if np.any(abs(v)>1):raise ValueError('Slope outside [-1,1]')
        ind=np.clip(np.searchsorted(self.breaks,v,side='right')-1,0,len(self.parts)-1)
        alpha=np.zeros(v.shape+(4,));dv=np.zeros_like(alpha);integ=np.zeros_like(alpha)
        for i,(l,r,rev,c) in enumerate(self.parts):
            take=ind==i
            if not take.any():continue
            z=((r-v[take]) if rev else (v[take]-l))/(r-l)
            start,ic,total=self.integrals[i]
            alpha[take]=pol.polyval(z,c).T
            dv[take]=pol.polyval(z,pol.polyder(c,axis=0)).T*((-1 if rev else 1)/(r-l))
            ds=(r-l)*pol.polyval(z,ic).T
            integ[take]=start+(total-ds if rev else ds)
        return alpha,dv,integ

    def coefficients(self,v):
        a,aw,p=self._read(v)
        return a,aw,p-self.zero


class Boundary:
    def __init__(self,wa,cap,angular_count,mode_count):
        self.waist=wa;self.cap=cap
        n=angular_count;a=np.arange(n)*2*np.pi/n
        u=a.copy()
        for _ in range(10):
            angle,du,dr,b=cap.normal_jet(u)
            if np.min(du)<=.05:raise ValueError('Polar azimuth lost strict monotonicity')
            u-=np.arctan2(np.sin(angle-a),np.cos(angle-a))/du
        ang,du,dr,b=cap.normal_jet(u)
        self.inverse_error=float(np.max(abs(np.sin(ang-a))))
        self.mean_defect=float(np.mean(b)-cap.v)
        b=b-self.mean_defect
        k=np.fft.rfftfreq(n,1/n);pb=np.fft.rfft(b-cap.v)/n
        pb[1:]/=1j*k[1:];pb[0]=0;pb[-1]=0
        cf=np.column_stack((np.fft.rfft(u-a)/n,np.fft.rfft(dr/(cap.S*du))/n,pb))
        cf[1:-1]*=2
        self.k=np.arange(2,min(n//2,2*mode_count+1),2)
        self.c=-cf[self.k].imag
        if np.any(~np.isfinite(self.c)):raise ValueError('Nonfinite boundary shapes')
        self.min_actual_j=float(1/du.max())
        self.normal_height_actual_range=[float(b.min()+self.mean_defect),float(b.max()+self.mean_defect)]
        self.variance_source=float(np.mean((b-cap.v)**2))
        self.cap_reg_residual=float(np.max(abs(np.cos(ang-a)-1)))
        self.cf=self.c

    def sample(self,a,k):
        orig=self.waist.inverse(a);base=[];dyn=[]
        for d in range(3):
            cf=np.sin(a[:,None]*self.k+d*np.pi/2)*self.k**d
            seed=(cf@self.c).T
            base.append(np.vstack((orig[d],seed)))
            dyn.append((np.sin(a[:,None]*k+d*np.pi/2)*k**(d-1)).T)
        return base,dyn,orig[3]

    def bound_amplitudes(self):
        # True waist ranges, finite cap Fourier ranges. The extra derivative
        # bounds the loss from the nearest angular grid point.
        w=self.waist;phase=w.phase
        kmin=min((1-phase)*.5+phase*.002,w.outer)
        kmax=max((1-phase)*.5+phase*3.9,w.outer)
        R=old.design_radius(w)
        a=np.arange(4096)*2*np.pi/4096
        cf=self.c
        pairs=[]
        for j in range(3):
            val=np.cos(a[:,None]*self.k)@(self.k*cf[:,j])
            allowance=np.pi/4096*np.sum(self.k**2*abs(cf[:,j]))+2e-12
            pairs.append([val.min()-allowance,val.max()+allowance])
        # a0-1, aB-1, sigma', b-vB.
        return np.array([[1/(R*kmax)-1,1/(R*kmin)-1],*pairs])


def min_scalar(c,interval):
    return float(np.sum(np.where(c>=0,c*interval[:,0],c*interval[:,1])))


def prepare(C,A,opt):
    vB=float(A.cap.v);vpB=float(C.vjet(np.array([1.]))[1][0]/C.L)
    bounds=A.bound_amplitudes()
    minQ=min(1.,vB+bounds[3,0],1-vB-bounds[3,1])
    if minQ<=0 or bounds[1,0]<=-1:raise ValueError('Projected terminal density is not positive')
    w0=min(.035,.24*minQ/max(1.,1+bounds[0,1]))
    wB=min(.025,.24*minQ/max(1.,1+bounds[1,1]),
           .2*(1+bounds[1,0])*vpB/max(1e-12,np.max(abs(bounds[2]))))
    if 'fixed_widths' in opt:w0,wB=opt['fixed_widths']
    density=Density(vB,vpB,w0,wB)
    lower=min(1.,1+bounds[0,0],1+bounds[1,0]-wB*np.max(abs(bounds[2]))/vpB,
              *[1+min_scalar(c,bounds) for c in density.centers])
    if lower<=0:raise ValueError('Analytic base density lower failed')
    return density,lower,dict(waist_width=w0,far_width=wB,global_density_lower=float(lower),
                 min_integral_target=float(minQ),endpoint_vprime=vpB)


def free_rows(C,x,local,v,vx):
    # H=16*z³*(1-z)³, |H'|<=48/(25*sqrt(5))<.86.
    # W and D vanish at both ends. Since |H'|<.86, |(v1-v0)H|<=.86*(1-|v|).
    x=np.asarray(x);vB=float(C.vjet(np.ones(1))[0][0])
    edges=np.linspace(0.,1.,local+1)
    ve=C.vjet(edges)[0]
    bands=[(0.,1.,-1.,0.),(0.,1.,0.,vB),(0.,1.,vB,1.)]
    bands+=list(zip(edges[:-1],edges[1:],ve[:-1],ve[1:],strict=True))
    row=[];rowx=[];integ=[]
    for l,r,v0,v1 in bands:
        d=v1-v0
        if abs(d)<1e-7:
            row.append(0*x);rowx.append(0*x);integ.append(0*x);continue
        z=(v-v0)/d;active=(x>=l)&(x<=r)&(z>0)&(z<1)
        zz=np.clip(z,0,1);h=zz*(1-zz);g=1-2*zz
        row.append(np.where(active,48*h**2*g,0.))
        rowx.append(np.where(active,96*h*(g*g-h)*vx/d,0.))
        integ.append(np.where(active,16*d*h**3,0.))
    return np.column_stack(row),np.column_stack(rowx),np.column_stack(integ)


def radial_landmarks(C,density,local):
    # On every original meridian span atanh(v) is a polynomial of degree <=6.
    # Isolate every level crossed by the v density and independent angular modes.
    from numpy.polynomial import Chebyshev as Ch
    ve=C.vjet(np.linspace(0,1,local+1))[0]
    values=np.unique(np.r_[density.breaks,ve,0.,C.vjet(np.ones(1))[0]])
    values=values[(values>-1)&(values<1)]
    levels=np.arctanh(values)
    result=list(C.clock.edges)+list(np.linspace(0,1,local+1))
    for l,r in zip(C.clock.edges[:-1],C.clock.edges[1:],strict=True):
        z=np.cos(np.arange(7)*np.pi/6);x=l+(r-l)*(1+z)/2
        tab=C.clock.tables(x)
        b=tab['S'][0]+C.L*tab['E'][0]+tab['B'][0]@C.bc+C.zeta*tab['win'][0]
        f=Ch.fit(z,b,6,domain=[-1,1])
        for p in [f.deriv(),*[f-c for c in levels]]:
            for root in p.roots():
                if abs(root.imag)<3e-7 and -1<root.real<1:
                    result.append(l+(r-l)*(1+root.real)/2)
    result=np.sort(np.clip(result,0,1))
    keep=result[np.r_[True,np.diff(result)>2e-9]]
    keep[0]=0.;keep[-1]=1.
    return keep


class RegisteredField:
    def __init__(self,C,alpha,x,wx,boundary,cap,density,lower,order,opt,stem,waist_area):
        self.C,self.x,self.a,self.wx=C,np.asarray(x),np.asarray(alpha),np.asarray(wx)
        self.cap,self.boundary,self.stem,self.area=cap,boundary,stem,waist_area
        self.k=2*np.arange(1,opt['modes']+1,dtype=float)
        self.ax,self.freq,self.xy=boundary.sample(self.a,self.k)
        self.wa=old.angle_weight(self.a);self.local=opt['local']
        self.p,self.v,self.vp=C.value(self.x)[3:]
        a,av,prim=density.coefficients(self.v)
        R,Rx,I=free_rows(C,self.x,self.local,self.v,self.vp*C.L)
        self.base=(a@self.ax[0],(av*self.vp[:,None])@self.ax[0],1+a@self.ax[1],prim@self.ax[0],
                   self.v[:,None]+prim@self.ax[1],prim@self.ax[2])
        self.R,self.Rs,self.I=R,Rx/C.L,I
        self.lower=lower
        self.er=np.stack((np.cos(alpha),np.sin(alpha),0*alpha),axis=-1)
        self.et=np.stack((-np.sin(alpha),np.cos(alpha),0*alpha),axis=-1)
        self.ez=np.array([0.,0.,1.])
        self.x0=np.column_stack((self.xy,0*alpha+stem))
        self.uB=alpha+self.ax[0][1]
        rim=cap.jets(self.uB,0.)
        self.end=rim[0,0]
        cap_e,cap_f=rim[0,1]/cap.P,rim[1,0]
        cap_n=np.cross(cap_e,cap_f)
        cap_n/=np.linalg.norm(cap_n,axis=-1)[:,None]
        y=cap.v+self.ax[1][3]
        if np.any(abs(y)>=1):raise ValueError('Terminal normal height left its open chart')
        r=np.sqrt((1-y)*(1+y))
        phi=cap.v*self.ax[0][1]-self.ax[0][3]
        cs,sn=np.cos(phi)[:,None],np.sin(phi)[:,None]
        b=-y[:,None]*self.er+r[:,None]*self.ez
        self.frame_gap=np.stack((cs*self.et+sn*b-cap_e,-sn*self.et+cs*b-cap_f,
                                 r[:,None]*self.er+y[:,None]*self.ez-cap_n))
        self.shape_budget=opt['shape_budget']
        self.shape_weight=opt['shape_weight']
        self.frame_weight=opt['frame_weight']
        self.slope_breaks=np.asarray(density.breaks)
        self.hbounds=opt['height_range']
        self.Hopt=opt['torsion_scale']

    def state(self,z):
        c=z.reshape(self.R.shape[1],len(self.k))
        # Worst correction to j, and to Y/(1-|v|), are both bounded by
        # .86*sum|c|. Stay inside a proven open cone using a homogeneous map.
        scale=1/(1+.86*np.sum(abs(c))/(.96*self.lower))
        c=scale*c
        S,S1,S2=self.freq
        A,As,j,P,Y,ya=self.base
        A=A+self.R@c@S;As=As+self.Rs@c@S
        j=j+self.R@c@S1;P=P+self.I@c@S
        Y=Y+self.I@c@S1;ya=ya+self.I@c@S2
        if np.any(j<=0) or np.any(abs(Y)>=1):raise ValueError('Physical Gauss chart failed')
        r=np.sqrt((1-Y)*(1+Y));phi=self.v[:,None]*A-P
        cs,sn=np.cos(phi),np.sin(phi)
        L=r*cs+ya/r*sn;M=-r*sn+ya/r*cs
        T=self.p[:,None]*L*As-self.p[:,None]*j*j*self.vp[:,None]*sn/r+M
        N=r[...,None]*self.er+Y[...,None]*self.ez
        b=-Y[...,None]*self.er+r[...,None]*self.ez
        e=cs[...,None]*self.et+sn[...,None]*b
        f=-sn[...,None]*self.et+cs[...,None]*b
        V=f+(self.p[:,None]*As)[...,None]*e
        D0=self.x0+self.C.L*np.einsum('i,iaj->aj',self.wx,V)-self.end
        optimal_H=float(np.clip(self.wa@D0[:,2]/self.wa.sum(),*self.hbounds))
        H=getattr(self,'fixed_height',optimal_H)
        gap=D0.copy();gap[:,2]-=H
        return dict(A=A,As=As,j=j,P=P,Y=Y,ya=ya,T=T,N=N,e=e,f=f,V=V,H=H,gap=gap,
                    actual_controls=c,scale=float(scale),optimal_H_on_this_rule=optimal_H)

    def normal_rate(self,w):
        # dN columns in the orthonormal metric frame at fixed material u.
        j=w['j'];y=w['Y'];ya=w['ya'];r=np.sqrt((1-y)*(1+y))
        e1=r/(self.p[:,None]*j);e2=ya/(r*self.p[:,None]*j)
        f1=-w['As']*r/j;f2=self.vp[:,None]*j/r-w['As']*ya/(r*j)
        aa=e1**2+e2**2;bb=e1*f1+e2*f2;cc=f1**2+f2**2
        return np.sqrt(.5*(aa+cc+np.hypot(aa-cc,2*bb)))

    def peak(self,values,w):
        i,k=np.unravel_index(np.argmax(abs(values)),values.shape)
        v=float(self.v[i])
        span=np.clip(np.searchsorted(self.slope_breaks,v,side='right')-1,0,len(self.slope_breaks)-2)
        return dict(value=float(values[i,k]),x=float(self.x[i]),s_from_stem=float(self.C.L*self.x[i]),
                    alpha=float(self.a[k]),u=float(self.a[k]+w['A'][i,k]),slope=v,
                    density_span=self.slope_breaks[span:span+2].tolist(),p=float(self.p[i]),
                    j=float(w['j'][i,k]),Y=float(w['Y'][i,k]),A_s=float(w['As'][i,k]))

    def residual(self,z):
        w=self.state(z);measure=np.sqrt(self.wx[:,None]*self.wa[None,:]*2/np.pi)
        proj=self.cap.area+4*self.C.L*np.einsum('i,ia,a',self.wx,self.p[:,None]*w['j']*w['Y'],self.wa)
        return np.r_[(self.Hopt*measure*w['T']).ravel(),
                     (self.shape_weight*measure*np.log(np.maximum(1,self.normal_rate(w)/self.shape_budget))).ravel(),
                     (self.frame_weight*np.sqrt(self.wa[None,:,None])*self.frame_gap).ravel(),
                     (4*np.sqrt(self.wa[:,None])*w['gap']).ravel(),2*(proj-self.area)]

    def report(self,z):
        w=self.state(z);j,Y,T=w['j'],w['Y'],w['T'];V=w['V']
        p=self.p[:,None];vp=self.vp[:,None];r=np.sqrt(1-Y*Y)
        g=self.v[:,None]*w['A']-w['P']
        L=r*np.cos(g)+(w['ya']/r)*np.sin(g)
        M=-r*np.sin(g)+(w['ya']/r)*np.cos(g)
        ee=L/(p*j);te=M/(p*j);et=(vp*j/r)*np.sin(g)-w['As']*L/j
        tt=(vp*j/r)*np.cos(g)-w['As']*M/j
        integ=lambda b:float(4*self.C.L*np.einsum('i,ia,a',self.wx,b,self.wa))
        return dict(sites=[len(self.x),len(self.a)],min_j=float(j.min()),max_absY=float(abs(Y).max()),
          max_torsion=float(abs(T).max()),rms_torsion=float(np.sqrt(2/np.pi*np.einsum('i,ia,a',self.wx,T*T,self.wa))),
          rim_position_max=float(np.max(np.linalg.norm(w['gap'],axis=-1))),fitted_pole=w['H'],optimal_H_on_this_rule=w['optimal_H_on_this_rule'],step_scale=w['scale'],
          signed_torsion_peak=self.peak(T,w),prescribed_normal_operator_peak=self.peak(self.normal_rate(w),w),
          target_shape_threshold=self.shape_budget,Cartesian_terminal_frame_error_e_f_N=
                    np.linalg.norm(self.frame_gap,axis=-1).max(axis=1).tolist(),
          shear_skew_max=float(abs(et-te).max()),normal_shape_norm_max=float(np.sqrt(ee*ee+te*te+et*et+tt*tt).max()),
          three_full_projected_vertical_integrals=[self.cap.area+integ(p*j*Y),
                self.cap.area/self.cap.S**2+integ(vp*j*Y),self.cap.trace+integ(p*j*Y*(ee+tt))])
