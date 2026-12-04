"""Match the actual three radial traces by a Fermi metric and two compactly supported changes of material coordinates."""
import numpy as np
from math import factorial
from numpy.polynomial import Polynomial
from scipy.optimize import brentq
import r938_develop_the_actual_wide_negative_shoulder_into_its_frozen_rotational_metric_from_the_whole_registered_left_rim as base
import r938_enclose_the_complete_two_rim_green_position_and_its_two_angular_graph_determinants as bound


def cutoff(width,t):
    # Flat tail and a degree-13 cumulative with six vanishing derivatives.
    a=Polynomial([0.,1.]);primitive=(a**6*(1-a)**6).integ();primitive/=primitive(1.)
    x=np.asarray(t);w=2/width;v=np.maximum(0.,np.minimum(1.,w*x-1))
    active=(x>width/2)&(x<width)
    return [np.where(x<=width/2,1.,np.where(x>=width,0.,1-primitive(v))),np.where(active,-w*primitive.deriv()(v),0.),
            np.where(active,-w*w*primitive.deriv(2)(v),0.)]


def cards(width,t):
    x=np.asarray(t);h,dh,dd=cutoff(width,x)
    return [[h,x*h,.5*x*x*h],[dh,h+x*dh,x*h+.5*x*x*dh],
            [dd,2*dh+x*dd,h+2*x*dh+.5*x*x*dd]]


class Compatible(base.Shoulder):
    def __init__(self,Y,metric,n,options):
        if n%2 or n<2*len(Y.modes)+2:raise ValueError('Even grid resolving all finite rim harmonics required')
        self.width=float(options['compatible_width']);self.metric=metric
        super().__init__(Y,metric,n,options)
    def initial_state(self):
        g=self.clock;lam,p,v,K,lt=g.read(0.)
        h=np.linalg.norm(self.U,axis=1);e=self.U/h[:,None]
        c=base.dot(self.T,e)/h
        raw=self.T-c[:,None]*self.U;a=np.linalg.norm(raw,axis=1);T=raw/a[:,None]
        N=np.cross(e,T);Tu=self.angular(T);dr=base.dot(Tu,e)
        m=base.dot(Tu,N)/h;ell=base.dot(self.UU,N)/h**2
        res=self.TT-2*(a*c)[:,None]*Tu-(c*c)[:,None]*self.UU
        nu=base.dot(res,N)/a**2;K0=nu*ell-m*m
        rr=base.dot(res,T);ww=base.dot(res,e)/h
        self.Pcorr=np.array([h-p,lam*(dr-v),lam*lam*(-h*K0+p*K)+lt*(dr-v)])
        self.tc=np.array([a/lam-1,(rr-lt*(a/lam)**2)/lam])
        self.uc=np.array([c,ww]);self.tc_u=np.array([self.angular(z) for z in self.tc])
        self.uc_u=np.array([self.angular(z) for z in self.uc])
        self.hard=dict(radial_gram=float(max(abs(base.dot(self.T,self.T)/lam**2-1))),
            mixed_gram=float(max(abs(base.dot(self.T,self.U)/(lam*p)))),angular_gram=float(max(abs(h*h/p**2-1))),
            transverse=[float(ell.min()),float(ell.max())],actual_Gauss=[float(K0.min()),float(K0.max())],
            actual_principal=float(np.max(abs((nu+ell)/2)+np.hypot((nu-ell)/2,m))),
            radial_second_conformal_error=float(np.max(np.linalg.norm(res-a[:,None]**2*nu[:,None]*N-rr[:,None]*T-(ww*h)[:,None]*e,axis=1))),
            intrinsic_corrections=np.max(abs(self.Pcorr),axis=1).tolist(),
            radial_label_corrections=np.max(abs(self.tc),axis=1).tolist(),angular_label_corrections=np.max(abs(self.uc),axis=1).tolist())
        return np.column_stack((m,ell,self.X,T,e,N))
    def local(self,x):
        lam,p,v,k,lt=self.clock.read(x);t=x*self.clock.L
        q,g,h=np.array(cards(self.width,t))@self.Pcorr
        val=p+q;dt=lam*v+g;dtt=-lam**2*k*p+lt*v+h
        return lam,val,dt/lam,-(dtt-lt/lam*dt)/(lam**2*val),lt
    def negative_extent(self,limit):
        def slack(x):
            lam,p,v,k,lt=self.local(x)
            return min(p.min(),-self.speed_cut-k.max())
        xx=np.linspace(0,limit,1001);last=0.
        if slack(0)<=0:return 0.
        for x in xx[1:]:
            if slack(x)<=0:return brentq(slack,last,x)
            last=x
        return limit
    def quantities(self,x,state):
        lam,p,v,K,lt=self.local(x);m,ell=state[:,:2].T
        if min(p)<=0 or max(K)>=0 or np.min(abs(ell))<self.floor or ell.min()*ell.max()<=0:raise ArithmeticError('Lost regular negative Cauchy data')
        n=(K+m*m)/ell
        return lam,p,v,K,lt,m,ell,n,state[:,5:8],state[:,8:11],state[:,11:14]
    def rhs(self,x,state):
        lam,p,v,K,lt,m,ell,n,T,e,N=self.quantities(x,state)
        return self.clock.L*lam*np.column_stack(((self.angular(n)-2*v*m)/p,(self.angular(m)+v*(n-ell))/p,
                            T,n[:,None]*N,m[:,None]*N,-n[:,None]*T-m[:,None]*e))
    def diagnostics(self,x,state):
        lam,p,v,K,lt,m,ell,n,T,e,N=self.quantities(x,state)
        return dict(x=float(x),K=[float(K.min()),float(K.max())],ell=[float(ell.min()),float(ell.max())],
            principal=float(np.max(abs((n+ell)/2)+np.hypot((n-ell)/2,m))),
            latitude_position_defect=float(np.max(np.linalg.norm(self.angular(state[:,2:5])-p[:,None]*e,axis=1))),
            angular_T_defect=float(np.max(np.linalg.norm(self.angular(T)-v[:,None]*e-(p*m)[:,None]*N,axis=1))),
            angular_e_defect=float(np.max(np.linalg.norm(self.angular(e)+v[:,None]*T-(p*ell)[:,None]*N,axis=1))))
    def develop(self,nodes,cfl,maximum_step):
        x=0.;state=self.initial.copy();rows=[];jets=[];steps=0;reason=None
        for target in nodes:
            try:
                while target-x>2e-15:
                    lam,p,v,K,lt,m,ell,n,T,e,N=self.quantities(x,state)
                    wave=lam*self.clock.L*np.max((abs(m)+np.sqrt(-K))/(p*abs(ell)))
                    h=min(maximum_step,cfl*2*np.pi/self.n/max(.01,wave),target-x)
                    if h<=1e-12:raise ArithmeticError('Cauchy step fell below the floor')
                    q1=self.rhs(x,state);q2=self.rhs(x+h/2,state+h*q1/2)
                    q3=self.rhs(x+h/2,state+h*q2/2);q4=self.rhs(x+h,state+h*q3)
                    state+=h*(q1+2*q2+2*q3+q4)/6;x+=h;steps+=1
                    if not np.isfinite(state).all() or np.max(abs(state[:,:2]))>self.kcap:raise ArithmeticError('Shape or frame escaped')
                rows.append(self.diagnostics(target,state));jets.append(self.jet(target,state))
            except ArithmeticError as exc:
                reason=str(exc);break
        return np.array(jets),dict(ngrid=self.n,steps=steps,hard=self.hard,stations=rows,first_unresolved=reason)
    def relabel(self,native,x,limit):
        # x is the original normalized meridian. native is a full dummy Position
        # with the developed field on its prefix; every inverse argument stays inside that prefix.
        L=self.clock.L;t=L*x;u=self.u;q=np.array(cards(self.width,t))
        tt=t+q[0,1:]@self.tc;w=u+q[0,1:]@self.uc
        a=1+q[1,1:]@self.tc;c=q[1,1:]@self.uc
        b=q[2,1:]@self.tc;d=q[2,1:]@self.uc
        tu=q[0,1:]@self.tc_u;wu=1+q[0,1:]@self.uc_u
        if min(tt)<-1e-13 or max(tt)>L*limit+1e-13:raise ValueError('Fermi argument outside the paid negative development')
        xloc=np.clip(tt/L,0.,limit);k=native.modes
        phase=np.exp(1j*w[:,None]*k[None,:])
        val=[]
        for i,j in bound.ORD:
            z=(native.re(xloc,nu=i)+1j*native.im(xloc,nu=i))/L**i
            val.append(np.einsum('umd,um->ud',z,phase*(1j*k)**j,optimize=True).real)
        X,T,U,TT,TU,UU=val
        out=[X,a[:,None]*T+c[:,None]*U,a[:,None]**2*TT+2*(a*c)[:,None]*TU+
             c[:,None]**2*UU+b[:,None]*T+d[:,None]*U]
        J=a*wu-tu*c
        # Compute the metric of the same intrinsic Fermi collar at the moving material point.
        A=self.metric.A(xloc);Q=self.metric.Q(xloc);pw=np.sqrt(Q)
        vals=np.fft.rfft(self.Pcorr,axis=1)/self.n;vals[:,1:-1]*=2
        Pcor=np.real(np.einsum('ik,uk->ui',vals,np.exp(1j*np.outer(w,np.arange(vals.shape[1])))))
        P=pw+np.einsum('un,un->u',Pcor,np.array(cards(self.width,tt))[0].T)
        l0,p0,_,_,_=self.clock.read(x)
        E=(A*a*a+P*P*c*c)/l0**2;F=(A*a*tu+P*P*c*wu)/(l0*p0);G=(A*tu*tu+P*P*wu*wu)/p0**2
        er=np.abs((E+G)/2-1)+np.hypot((E-G)/2,F)
        return np.array([base.spectrum(v,len(k)) for v in out]),dict(minimum_material_jacobian=float(J.min()),
            relative_intrinsic_collar_error=float(max(er)),maximum_native_time_change=float(max(abs(tt-t))))
