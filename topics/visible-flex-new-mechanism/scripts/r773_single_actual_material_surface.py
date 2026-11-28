"""R773. The single horizontal C2 surface used for every physical five-derivative readout.

Knots are chosen once for one surface. Evaluating the same instance between
knots is distinct from constructing an independently refined development.
"""
import numpy as np
from r748_single_height_development import (
    add,neg,mul,inv,sqrt_jet,scalar,vector,rotate_vec,phase,times,cmul,
    conjugate,constant_scale,smooth_join
)


def _weights(x):
    x2=x*x; x3=x2*x; x4=x2*x2
    return ((2*x3-3*x2+1,x3-2*x2+x,-2*x3+3*x2,x3-x2),
            (6*x2-6*x,3*x2-4*x+1,-6*x2+6*x,3*x2-2*x),
            (x4/2-x3+x,x4/4-2*x3/3+x2/2,-x4/2+x3,x4/4-x3/3))


def _primitive(values, slopes, radii, boundary):
    h=np.diff(radii)[:,None,None]
    total=h*((values[:-1]+values[1:])/2+h*(slopes[:-1]-slopes[1:])/12)
    out=np.empty_like(values);out[-1]=boundary
    out[:-1]=boundary-np.cumsum(total[::-1],axis=0)[::-1]
    return out


def _analytic_velocity(r,phi,jet,E,Ep):
    r=np.asarray(r)[:,None];E=np.asarray(E)[:,None];Ep=np.asarray(Ep)[:,None]
    ur=tuple(jet[1,k] for k in range(3));urr=tuple(jet[2,k] for k in range(3))
    up=tuple(jet[0,k+1] for k in range(3))
    rr=scalar(r);er=scalar(E);half_log=scalar(Ep/(2*E))
    a2=add(er,neg(mul(ur,ur)));a=sqrt_jet(a2)
    normal2=add(scalar(np.ones_like(E)),neg(add(mul(mul(ur,ur),inv(er)),mul(mul(up,up),inv(mul(rr,rr))))))
    normal=sqrt_jet(normal2)
    hrr=add(urr,neg(mul(half_log,ur)))
    B=neg(mul(mul(mul(scalar(np.sqrt(E)),up),hrr),inv(mul(mul(a2,rr),normal))))
    ar=mul(add(scalar(Ep/2),neg(mul(ur,urr))),inv(a))
    return a,ar,B,normal[0]


class MaterialSurface:
    def __init__(self,r,phi,jet,E,Ep,theta,center,band):
        self.r=np.asarray(r);self.phi=np.asarray(phi);self.band=tuple(band)
        self.center=np.asarray(center);self.theta=theta
        if (self.r.ndim!=1 or self.phi.ndim!=1 or self.center.shape!=(3,)
                or np.any(np.diff(self.r)<=0) or self.r.size<3
                or not self.r[0]<band[0]<band[1]<self.r[-1]):
            raise ValueError('Expected increasing material knots, all three center components and an interior splice.')
        a,ar,B,self.chart=_analytic_velocity(r,phi,jet,E,Ep)
        # beta_h integrates the linear interpolant of the actual B at the knots.
        h=np.diff(self.r)[:,None];zero=np.zeros_like(self.phi);one=np.ones_like(self.phi)
        bs=[]
        for values,end in zip(B,(self.phi,one,zero)):
            inc=h*(values[1:]+values[:-1])/2
            beta=np.empty_like(values);beta[-1]=end
            beta[:-1]=end-np.cumsum(inc[::-1],axis=0)[::-1];bs.append(beta)
        p=phase(tuple(bs))
        self.v=times(a,p)
        self.vr=add(times(ar,p),times(mul(a,B),tuple(rotate_vec(x) for x in p)))
        outer=phase((self.phi,one,zero))
        self.U=tuple(_primitive(v,vr,self.r,self.r[-1]*z) for v,vr,z in zip(self.v,self.vr,outer))
        co,si=np.cos(self.phi),np.sin(self.phi);ct=np.cos(theta)
        er=vector((ct*co,-ct*si,-ct*co),(si,co,-si))
        mag=sqrt_jet(add(mul(tuple(q[...,0] for q in er),tuple(q[...,0] for q in er)),
                         mul(tuple(q[...,1] for q in er),tuple(q[...,1] for q in er))))
        self.rotation=cmul(times(inv(mag),er),conjugate(tuple(q[0] for q in p)))
        self.cap=list(constant_scale(er,self.r[0]));self.cap[0]=self.cap[0]+self.center[:2]
        self.cap=tuple(self.cap)

    def raw(self,rr):
        index=np.searchsorted(self.r,rr,side='right')-1
        index=np.clip(index,0,len(self.r)-2);h=(self.r[index+1]-self.r[index])[:,None,None]
        z=(rr[:,None,None]-self.r[index,None,None])/h
        basis,derivative,integrals=_weights(z)
        u=[];v=[];vr=[]
        for positions,values,slopes in zip(self.U,self.v,self.vr):
            data=(values[index],h*slopes[index],values[index+1],h*slopes[index+1])
            u.append(positions[index]+h*sum(q*t for q,t in zip(integrals,data)))
            v.append(sum(q*t for q,t in zip(basis,data)))
            vr.append(sum(q*t for q,t in zip(derivative,data))/h)
        # Preserve known C2 traces at knots without subtracting close large slopes in floating point.
        for k,rv in enumerate(rr):
            i=np.searchsorted(self.r,rv)
            if i<len(self.r) and self.r[i]==rv:
                for ell in range(3):
                    u[ell][k]=self.U[ell][i];v[ell][k]=self.v[ell][i];vr[ell][k]=self.vr[ell][i]
        return tuple(u),tuple(v),tuple(vr)

    def read(self,rr,jet,E,Ep):
        rr=np.asarray(rr)
        if np.any(rr<self.r[0]) or np.any(rr>self.r[-1]) or np.any(np.diff(rr)<=0):
            raise ValueError('Read increasing radii inside the fixed material surface.')
        U,V,Vr=self.raw(rr);E=np.asarray(E)[:,None];r=rr[:,None,None]
        Ui=add(self.cap,cmul(self.rotation,tuple(z-y[:1] for z,y in zip(U,self.U))))
        Vi=cmul(self.rotation,V);Vri=cmul(self.rotation,Vr)
        # The clipping formula is evaluated against the surface's *full* physical endpoints,
        # even when the consumer asks solely for interior nodes.
        outer=np.r_[self.r[0],rr,self.r[-1]];ch,cp,cpp=(q[1:-1] for q in smooth_join(outer,*self.band))
        du=add(Ui,neg(U));dv=add(Vi,neg(V));da=Vri[0]-Vr[0]
        p=add(U,tuple(ch*z for z in du))
        pr=add(V,tuple(ch*z+cp*d for z,d in zip(dv,du)))
        prr=Vr[0]+ch*da+2*cp*dv[0]+cpp*du[0]
        def three(x,z):
            return np.concatenate((x,z[...,None]),axis=-1)
        six=(three(p[0],jet[0,0]),three(pr[0],jet[1,0]),three(p[1],jet[0,1])/r,
             three(prr,jet[2,0]),three(pr[1],jet[1,1])/r,three(p[2],jet[0,2])/r**2)
        Fr,Fp=six[1:3];dot=lambda a,b:np.sum(a*b,axis=-1)
        grams=(dot(Fr,Fr)/E-1,dot(Fr,Fp)/np.sqrt(E),dot(Fp,Fp)-1)
        a,ar,B,sz=_analytic_velocity(rr,self.phi,jet,np.asarray(E)[:,0],Ep)
        xy_speed=np.sqrt(dot(V[0],V[0]))
        if np.any(xy_speed.real<=0):
            raise FloatingPointError('Declared Cartesian Hermite velocity has lost immersion in the radial chart.')
        beta_r=dot(rotate_vec(V[0]),Vr[0])/xy_speed**2
        return dict(actual_six=six,actual_Gram=grams,raw_inner_outer_position=du[0],
                    raw_inner_outer_velocity=dv[0],raw_inner_outer_acceleration=da,
                    raw_rotation_inner=self.rotation[0]-[1.,0.],
                    real_horizontal_integrator_slopes=(xy_speed-a[0],beta_r-B[0]),
                    true_height_graph_margin=sz,whole_radial_continuous_enclosure=None)
