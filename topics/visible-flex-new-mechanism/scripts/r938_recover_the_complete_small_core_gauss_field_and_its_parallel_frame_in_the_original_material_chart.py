"""A restorable Gauss direction and parallel tangent frame on one complete marked polar annulus."""
import json
import math
from functools import lru_cache
import numpy as np
from scipy.interpolate import BPoly,PchipInterpolator
from r938_build_complete_cartesian_poisson_fields_between_both_rims_of_a_fixed_reciprocal_metric import Conformal,FixedReciprocalClock
from r938_fit_positive_inverse_longitude_densities_to_both_registered_small_core_gauss_rims import Height,TAU,dot,norm


class RadialCoordinate(Conformal):
    """Use the same Gauss rule and material breakpoints as Conformal, caching full cells."""
    def coordinate(self,r):
        r=np.clip(np.atleast_1d(r),self.r0,1.)
        def cell(a,b):
            half=(b-a)/2
            x=(a+b)[:,None]/2+half[:,None]*self.nodes
            return half*np.sum(self.weights/(x*np.sqrt(self.g.jjet(x*x)[0])),axis=1)
        if not hasattr(self,'tail'):
            mass=cell(self.knots[:-1],self.knots[1:])
            self.tail=np.r_[np.cumsum(mass[::-1])[::-1],0.]
        i=np.clip(np.searchsorted(self.knots,r,side='right')-1,0,len(self.knots)-2)
        return cell(r,self.knots[i+1])+self.tail[i+1]


class Frame:
    def __init__(self,g,x,coeff,ends,order):
        self.g=g;self.height=Height(x,coeff,ends);self.ends=ends;self.order=int(order)
        self.C=RadialCoordinate(g,self.order);self.T=self.C.T
        k=self.C.knots;self.r=np.unique(np.r_[k,np.linspace(k[0],k[-1],97)])
        yy=self.C.coordinate(self.r);self.inverse_r=PchipInterpolator(yy[::-1],self.r[::-1])
        self.gauss=np.polynomial.legendre.leggauss(self.order)
        # Only c_R modulo 2pi represents its hard material label; choose a continuous lift.
        a,ap,angle,_=ends[0];b,bp,right_angle,_=ends[1]
        b=a+np.angle(np.exp(1j*(b-a)))
        self.base=BPoly.from_derivatives([0.,self.T],[[a,ap,0.],[b,bp,0.]])
        self.left_phase=angle;self.amplitudes=np.zeros(4)
        self.prefix=np.zeros((len(self.r),5))
        seg=self.integrals(self.r[:-1],self.r[1:])
        self.prefix[:-1]=np.cumsum(seg[::-1],axis=0)[::-1]
        total=self.prefix[0];mis=np.angle(np.exp(1j*(right_angle-angle-total[0])))
        grid=np.linspace(0,1,1001);peaks=np.max([grid**(i+2)*(1-grid)**2 for i in range(4)],axis=1)
        ii=np.argmax(abs(total[1:])/peaks)
        if abs(total[1+ii])<1e-9 and abs(mis)>1e-10:raise ArithmeticError('No resolved internal phase adjustment')
        if abs(total[1+ii])>=1e-9:self.amplitudes[ii]=mis/total[1+ii]
        self.phase_report=dict(raw_phase=float(angle+total[0]),desired_phase=float(right_angle),change=float(mis),
            moments=total.tolist(),weights=self.amplitudes.tolist(),right_error=float(abs(np.angle(np.exp(1j*(angle+total[0]+total[1:]@self.amplitudes-right_angle))))))
    def components(self,y,k):
        z=np.asarray(y)/self.T;v=[self.base(y,nu=k)]
        for i in range(4):
            n=i+2
            q=(z**n*(1-z)**2 if k==0 else (n*z**(n-1)*(1-z)**2-2*z**n*(1-z))/self.T)
            v.append(q)
        return np.stack(v,axis=-1)
    def integrals(self,left,right):
        """Integral from right r to left r; conformal y increases towards the pole."""
        z,w=self.gauss;left=np.asarray(left);right=np.asarray(right);m=(right-left)/2
        rr=(right+left)[:,None]/2+m[:,None]*z
        r=rr.ravel();j=self.g.jjet(r*r)[0];v=self.g.geometry(r)[1]
        y=self.C.coordinate(r);D=self.components(y,1)*(v/(r*np.sqrt(j)))[:,None]
        return m[:,None]*np.einsum('ijk,j->ik',D.reshape(len(m),len(w),5),w)
    def r_of_y(self,y):
        y=np.asarray(y)
        if np.min(y)<-1e-12 or np.max(y)>self.T+1e-12:raise ValueError('Outside conformal annulus')
        y=np.clip(y,0,self.T);r=np.clip(self.inverse_r(y),self.r[0],1)
        for _ in range(4):r=np.clip(r+(self.C.coordinate(r)-y)*r*np.sqrt(self.g.jjet(r*r)[0]),self.r[0],1)
        if np.max(abs(self.C.coordinate(r)-y),initial=0)>3e-12:raise ArithmeticError('Inverse radial coordinate failed')
        return r
    def radial(self,y):
        y=np.atleast_1d(y);r=self.r_of_y(y);idx=np.clip(np.searchsorted(self.r,r,side='right')-1,0,len(self.r)-2)
        weights=np.r_[1.,self.amplitudes];intv=self.prefix[idx+1]+self.integrals(r,self.r[idx+1])
        return r,*self.g.geometry(r),self.components(y,0)@weights,self.components(y,1)@weights,self.left_phase+intv@weights
    def evaluate(self,y,u):
        """Return pairwise N, e, T, material columns, first derivatives, curl and divergence."""
        y,u=np.broadcast_arrays(y,u);shape=y.shape;v=u.ravel()
        uy,inv=np.unique(y,return_inverse=True);inv=inv.reshape(-1)
        _,p,t,K,phase,cp,phi0=self.radial(uy);out={}
        order=np.argsort(inv,kind='stable');groups=np.split(order,np.cumsum(np.bincount(inv))[:-1])
        for i,ids in enumerate(groups):
            P=p[i];clock=t[i];ty=K[i]*P*P
            th,z,zt,j,Jt,J,W=self.height.row(clock,phase[i],v[ids])
            if min(j)<=0 or max(abs(z))>=1:raise ValueError('Gauss chart lost its positive angular density or spherical latitude')
            r=np.sqrt(1-z*z);cs=np.cos(th);sn=np.sin(th);zero=np.zeros(len(ids))
            n=np.stack((r*cs,r*sn,z),axis=1);az=np.stack((-sn,cs,zero),axis=1);b=np.cross(n,az)
            phi=clock*J-W+phi0[i];ea=np.cos(phi)[:,None]*az+np.sin(phi)[:,None]*b;T=np.cross(n,ea)
            raw=r[:,None]*az+(zt/r)[:,None]*b
            Nu=raw/j[:,None];vy=cp[i]+ty*Jt
            Ny=(ty*j/r)[:,None]*b-vy[:,None]*Nu
            Nuy_e=dot(Nu,ea);Nuy_t=dot(Nu,T);Nyy_e=dot(Ny,ea);Nyy_t=dot(Ny,T)
            eu=clock*T-Nuy_e[:,None]*n;ey=-Nyy_e[:,None]*n
            Tu=-clock*ea-Nuy_t[:,None]*n;Ty=-Nyy_t[:,None]*n
            # Uu=P e and Uy=P T, with dP/dy=-P*t. All vectors belong to the same world frame.
            cov=dict(N=n,e=ea,T=T,N_u=Nu,N_y=Ny,e_u=eu,e_y=ey,T_u=Tu,T_y=Ty,Uu=P*ea,Uy=P*T,
                Uu_u=P*eu,Uu_y=P*(ey-clock*ea),Uy_u=P*Tu,Uy_y=P*(Ty-clock*T),
                curl=P*((Nuy_t-Nyy_e)[:,None]*n),div=P*(eu+Ty-clock*T),
                gauss_area=dot(n,np.cross(Nu,Ny)),target_area=np.full(len(ids),ty),
                longitude=th,height=z,j=j,phi=phi,flow=vy)
            for k,val in cov.items():
                if k not in out:out[k]=np.empty((len(v),*val.shape[1:]))
                out[k][ids]=val
        return {k:q.reshape((*shape,*q.shape[1:])) for k,q in out.items()}

    @classmethod
    def load(cls,path):
        with np.load(path,allow_pickle=False) as f:
            meta=json.loads(str(f['metadata']));state={k[7:]:f[k] for k in f.files if k.startswith('metric_')}
            g=FixedReciprocalClock(meta['metric_row'],state,meta['clock_config'])
            obj=cls(g,f['angular_breaks'],f['angular_powers'],f['rim_phases'],meta['order'])
            if np.max(abs(obj.amplitudes-f['phase_amplitudes']))>1e-10:raise ValueError('The stored common frame differs')
        return obj

    def archive(self,path,row,state,cfg):
        info=dict(order=self.order,metric_row=row,clock_config={k:cfg[k] for k in ('lapse_interior_knots','lapse_squared_coefficient_bound',
            'inverse_lapse_interior_knots','clock_quadrature')},selected_state=cfg['selected_state'])
        np.savez_compressed(path,angular_breaks=self.height.x,angular_powers=self.height.coeff,rim_phases=self.ends,
            phase_amplitudes=self.amplitudes,metadata=json.dumps(info),**{'metric_'+k:v for k,v in state.items()})
