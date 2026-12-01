"""Finite R152 q151/M20 shell and exact R153 metric backbone, in model units.

Q151Geometry.from_cache(root) checks the original tensor, cap field, and joined
basis SHA-256. jets(chart,q,u,alpha,side,reference) returns X,Xq,Xu,Xqq,Xqu,
Xuu on the outer product of two 1-D arrays. q increases FROM the equator on
'shoulder' and FROM the pole on 'cap'. side=1/-1 specifies the hemisphere.
marker_height retains the sub-ULP z offset of the original R148 markers.
"""
from __future__ import annotations

import hashlib
from pathlib import Path
import sys
from functools import lru_cache

import numpy as np
from numpy.polynomial import chebyshev as C, polynomial as P
from scipy.special import roots_legendre

TOPIC_SCRIPTS = Path(__file__).resolve().parents[2] / 'scripts'
Q20 = TOPIC_SCRIPTS / 'resume_605683e0/q20'
sys.path[:0] = [str(Q20), str(TOPIC_SCRIPTS), str(TOPIC_SCRIPTS / 'resume_a1252693/geometry')]
from smallcut_c2_representative import SharedJetQuintic
from smallcut_center_lift import H as CENTER_HERMITE
from phase_mesh import SHA, METRIC, RADIUS, SLOPE, INNER, OUTER
from regular_tensor_cap import polynomials
from regular_tensor_certificate import convert

LENGTH = 1.9162102857354486
JET_ORDERS = ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))


def _r(x):
    return np.asarray(x)[:,None,None]


def _rotate(jets, alpha, side):
    c, s = np.cos(alpha), np.sin(alpha)
    for a in jets:
        x, y = a[...,0].copy(), a[...,1].copy()
        a[...,0], a[...,1] = c*x - s*y, s*x + c*y
        a[...,2] *= side
    return jets


def _step(t):
    return (t**3*(10+t*(-15+6*t)), 30*(t*(1-t))**2, 60*t*(1-t)*(1-2*t))


def _cutoff(r):
    t = np.clip(np.log(np.maximum(r,INNER)/INNER)/np.log(OUTER/INNER),0,1)
    v, first, second = _step(t)
    inv = 1/(np.maximum(r,INNER)*np.log(OUTER/INNER))
    return v, first*inv, second*inv**2 - first*inv/np.maximum(r,INNER)


def _background(r):
    x=r/RADIUS
    return (RADIUS*SLOPE*(15*x**2-5*x**4+x**6)/16,
            SLOPE*x*(15-10*x**2+3*x**4)/8,
            SLOPE/RADIUS*(15-30*x**2+15*x**4)/8)


def _circle(r, dr, ddr, z, dz, ddz, u):
    er=np.stack((np.cos(u),np.sin(u),np.zeros_like(u)),axis=-1)[None,:,:]
    et=np.stack((-np.sin(u),np.cos(u),np.zeros_like(u)),axis=-1)[None,:,:]
    jets=[_r(r)*er,_r(dr)*er,_r(r)*et,_r(ddr)*er,_r(dr)*et,-_r(r)*er]
    for index,val in ((0,z),(1,dz),(3,ddz)):
        jets[index][...,2]=val[:,None]
    return jets


class Meridian:
    """R153 analytic turning law, integrated in physical arc length."""
    def __init__(self, saved_rate):
        self.nodes,self.weights=roots_legendre(24)
        self.pieces=[]
        ell,radius,height=0.,1.,0.
        peak=.5571009564979819
        angle_end=-np.arctan2(1.,SLOPE)
        for a0,a1,cap in ((0.,peak,1.95),(peak,angle_end,1.8)):
            sgn=np.sign(a1-a0)
            duration=abs(a1-a0)/(cap*.9)
            angle=a0
            for length,p,j in ((.1*duration,0.,sgn*cap/(.1*duration)),
                               (.8*duration,sgn*cap,0.),
                               (.1*duration,sgn*cap,-sgn*cap/(.1*duration))):
                self.pieces.append((ell,angle,radius,height,p,j))
                a,z=self.integrals(np.array([length]),angle,p,j)
                radius+=a.item()
                height+=z.item()
                ell+=length
                angle+=p*length+.5*j*length**2
        self.pieces.append((ell,angle_end,radius,height,0.,0.))
        end=ell+(RADIUS-radius)/np.sin(angle_end)
        self.zrim=height+(end-ell)*np.cos(angle_end)
        self.scale=end/LENGTH
        self.delta=saved_rate/np.sin(angle_end)-self.scale
        self.starts=np.array([row[0] for row in self.pieces])

    def integrals(self,t,angle,p,j):
        x=.5*t[:,None]*(1+self.nodes)
        a=angle+p*x+.5*j*x**2
        return .5*t*(np.sin(a)@self.weights),.5*t*(np.cos(a)@self.weights)

    def coordinate(self,s):
        t=s/LENGTH
        return (self.scale*s+LENGTH*self.delta*(-4*t**3+7*t**4-3*t**5),
                self.scale+self.delta*(-12*t**2+28*t**3-15*t**4),
                self.delta/LENGTH*(-24*t+84*t**2-60*t**3))

    def values(self,s):
        ell,hp,hpp=self.coordinate(s)
        chunk=np.maximum(0,np.searchsorted(self.starts,ell,side='right')-1)
        values=[np.empty_like(s) for _ in range(6)]
        for k in np.unique(chunk):
            mask=chunk==k
            start,angle,radius,height,p,j=self.pieces[k]
            t=ell[mask]-start
            a,z=self.integrals(t,angle,p,j)
            gamma=angle+p*t+.5*j*t**2
            sn,cs=np.sin(gamma),np.cos(gamma)
            kappa=p+j*t
            v,b=hp[mask],hpp[mask]
            for dest,value in zip(values,(radius+a,sn*v,cs*kappa*v*v+sn*b,
                                          height+z,cs*v,-sn*kappa*v*v+cs*b)):
                dest[mask]=value
        return values


def _core(u,frequencies,coefficients):
    phi=u.copy()
    weight=(1-frequencies**2)*coefficients
    for _ in range(14):
        a=phi[...,None]*frequencies
        phi-=(phi+np.sin(a)@(weight/frequencies)-u)/(1+np.cos(a)@weight)
    a=phi[...,None]*frequencies
    h=1+np.cos(a)@coefficients
    dm=-np.sin(a)@(frequencies*coefficients)
    er=np.stack((np.cos(phi),np.sin(phi),np.zeros_like(phi)),axis=-1)
    et=np.stack((-np.sin(phi),np.cos(phi),np.zeros_like(phi)),axis=-1)
    return h[...,None]*er+dm[...,None]*et,et,-er/(1+np.cos(a)@weight)[...,None]


def _fourier(coeff,psi,odd,even,angular):
    n=len(odd)
    def per_axis(rows,modes,sine):
        if angular==0:
            trig=np.sin if sine else np.cos
            factors=1
        elif angular==1:
            trig=np.cos if sine else np.sin
            factors=modes if sine else -modes
        else:
            trig=np.sin if sine else np.cos
            factors=-modes**2
        rows=rows.T*factors
        if psi.shape[0]==1:
            return rows@trig(psi[0,:,None]*modes).T
        return np.einsum('qm,qum->qu',rows,trig(psi[:,:,None]*modes),optimize=False)
    x=per_axis(coeff[:n],odd,False)
    y=per_axis(coeff[n:2*n],odd,True)
    z=per_axis(coeff[2*n+1:],even,False)
    if angular==0:
        z+=coeff[2*n,:,None]
    return np.stack((x,y,z),axis=-1)


def _inverse_phi(u,e):
    p=u+.5*e*np.sin(2*u)
    for _ in range(8):
        p-=(p-.5*e*np.sin(2*p)-u)/(1-e*np.cos(2*p))
    return p


def _flat_marker(r,u,side):
    radius,d=INNER/16,INNER/3
    X=r[:,None]*np.cos(u)
    Y=r[:,None]*np.sin(u)
    ret=[np.zeros_like(X) for _ in JET_ORDERS]
    circles=[(1,d,0.),(2,0.,d),(3,-d,0.)] if side==1 else [(4,0.,0.)]
    for j,cx,cy in circles:
        xx=(X-cx)/radius
        yy=(Y-cy)/radius
        t=np.hypot(xx,yy)
        ii,jj=np.where((t>0)&(t<1))
        v=t[ii,jj]
        if not v.size:
            continue
        p=2+j/5
        a,ap,app=v**p,p*v**(p-1),p*(p-1)*v**(p-2)
        g=1-v*v
        b=g**4
        bp=-8*v*g**3
        bpp=-8*g**3+48*v*v*g*g
        f=a*b
        fp=ap*b+a*bp
        fpp=app*b+2*ap*bp+a*bpp
        pref=side*2.**-17
        ex,ey=xx[ii,jj]/v,yy[ii,jj]/v
        proj_r=ex*np.cos(u[jj])+ey*np.sin(u[jj])
        proj_t=-ex*np.sin(u[jj])+ey*np.cos(u[jj])
        rr=r[ii]
        h=fpp-fp/v
        for dst,val in zip(ret,(radius**2*f,radius*fp*proj_r,radius*fp*rr*proj_t,
                               h*proj_r**2+fp/v,h*rr*proj_r*proj_t+radius*fp*proj_t,
                               rr**2*(h*proj_t**2+fp/v)-radius*fp*rr*proj_r)):
            dst[ii,jj]+=pref*val
    return ret

class Q151Geometry:
    L=LENGTH
    R=RADIUS
    def __init__(self,tensor,field,basis):
        inputs=tuple(map(Path,(tensor,field,basis)))
        if tuple(hashlib.sha256(f.read_bytes()).hexdigest() for f in inputs)!=SHA:
            raise ValueError('R152 input SHA-256 mismatch')
        with np.load(inputs[0],allow_pickle=False) as source:
            self.data=dict(source)
        self.rep=SharedJetQuintic(self.data['knots'],self.data['jets'])
        self.rim_rate=self.data['radius_jets'][1,0,-1].item()
        self.meridian=Meridian(self.rim_rate)
        poly,definition=polynomials(*inputs,radius=RADIUS,slope=SLOPE,metric_sha=METRIC)
        assert definition['exact_common_cartesian_twojet']
        self.pole=float(poly[2,0][0])
        self.height=2*self.pole
        self.reference_pole=self.meridian.zrim+_background(np.array([RADIUS]))[0].item()
        self.cap_series=[]
        degree=definition['highest_power']
        for axis in range(3):
            tags=sorted(tag for tag in poly if tag[0]==axis and any(poly[tag]))
            chebs=np.empty((degree+1,len(tags)))
            powers=np.zeros_like(chebs)
            for i,tag in enumerate(tags):
                row=list(poly[tag])
                if tag==(2,0):
                    row[0]=0  # Retain polar height residuals below one ULP.
                powers[:len(row),i]=np.asarray(row,float)
                chebs[:,i],_=convert(row,tag[1],axis,'position',degree,radius=RADIUS)
            self.cap_series.append((np.array([m for _,m in tags]),
                                    [C.chebder(chebs,k,axis=0,scl=2/RADIUS) for k in range(3)],
                                    [P.polyder(powers,k,axis=0,scl=1/RADIUS) for k in range(3)]))

    @classmethod
    def from_cache(cls,path):
        p=Path(path)
        return cls(p/'15391484434/tensor.npz',p/'15391678210/cap-field.npz',
                   p/'joined/cartesian-cap-basis.npz')

    def _shoulder(self,s,u):
        data=self.data
        e0=data['chart_warp'].item()
        t=np.clip(4*s/self.L-3,0,1)
        h,hp,hpp=_step(t)
        e,ep,epp=e0*(1-h),-e0*hp*4/self.L,-e0*hpp*(4/self.L)**2
        odd,even=data['odd'],data['even']
        width=data['lift_width'].item()
        assert data['chart_Epp'].item()==0.
        jets=[np.empty((len(s),len(u),3)) for _ in JET_ORDERS]
        coeff=[self.rep(s,k) for k in range(3)]
        groups=[np.flatnonzero(e==e0),np.flatnonzero(e==0.)]
        moving=np.flatnonzero((e!=e0)&(e!=0.))
        groups.extend(moving[k:k+16] for k in range(0,len(moving),16))
        for idx in groups:
            if not idx.size:
                continue
            common=np.all(e[idx]==e[idx[0]])
            ee=e[idx[:1] if common else idx,None]
            psi=_inverse_phi(u[None,:],ee)
            a=[_fourier(coeff[k][:,idx],psi,odd,even,m) for k,m in JET_ORDERS]
            inlet=s[idx]<=width
            if np.any(inlet):
                theta=psi-.5*e0*np.sin(2*psi)
                val,dt,dtt=_core(theta,data['core_frequencies'],data['core_coefficients'])
                theta1=1-e0*np.cos(2*psi)
                theta2=2*e0*np.sin(2*psi)
                desired0=(val,dt*theta1[...,None],dtt*theta1[...,None]**2+dt*theta2[...,None])
                for j in range(3):
                    differences=[]
                    for m in range(3):
                        want=np.zeros_like(val)
                        if j==0:
                            want=desired0[m]
                        elif j==1 and m==0:
                            want[...,2]=1.
                        orig=_fourier(self.rep.jets[j,:,:1],psi,odd,even,m)
                        differences.append(want-orig)
                    w=[width**(j-k)*P.polyval(s[idx[inlet]]/width,P.polyder(CENTER_HERMITE[j],k))
                       for k in range(3)]
                    for dest,(k,m) in zip(a,JET_ORDERS):
                        dest[inlet]+=_r(w[k])*differences[m]
            sin,cos=np.sin(2*psi),np.cos(2*psi)
            den=1-ee*cos
            ps=.5*ep[idx,None]*sin/den
            pu=1/den
            pss=(.5*epp[idx,None]*sin+2*ep[idx,None]*cos*ps-2*ee*sin*ps**2)/den
            psu=(ep[idx,None]*cos*pu-2*ee*sin*ps*pu)/den
            puu=-2*ee*sin*pu**2/den
            ps,pu,pss,psu,puu=[v[...,None] for v in (ps,pu,pss,psu,puu)]
            X,Xs,Xp,Xss,Xsp,Xpp=a
            for dst,val in zip(jets,(X,Xs+Xp*ps,Xp*pu,
                                    Xss+2*Xsp*ps+Xpp*ps**2+Xp*pss,
                                    Xsp*pu+Xpp*ps*pu+Xp*psu,Xpp*pu**2+Xp*puu)):
                dst[idx]=val
        return jets

    @lru_cache(maxsize=48)
    def _radial(self,encoded):
        r=np.frombuffer(encoded)
        near=r<=OUTER
        result=[]
        for modes,chebs,powers in self.cap_series:
            vals=[]
            for cs,ps in zip(chebs,powers):
                v=np.empty((len(r),len(modes)))
                if np.any(~near):
                    v[~near]=C.chebval(2*r[~near]/RADIUS-1,cs).T
                if np.any(near):
                    v[near]=P.polyval(r[near]/RADIUS,ps).T
                vals.append(v)
            result.append(vals)
        return result

    def _cap(self,r,u,alpha,side):
        angle=u-alpha
        source=[np.zeros((len(r),len(u),3)) for _ in JET_ORDERS]
        for axis,((mode,_,_),vals) in enumerate(zip(self.cap_series,self._radial(r.tobytes()))):
            si,co=np.sin(mode[:,None]*angle),np.cos(mode[:,None]*angle)
            T=si if axis==1 else co
            dt=mode[:,None]*(co if axis==1 else -si)
            dtt=-mode[:,None]**2*T
            for dst,(k,m) in zip(source,JET_ORDERS):
                dst[...,axis]=vals[k]@(T,dt,dtt)[m]
        _rotate(source,alpha,side)
        # All z positions are still relative to the pole here.
        zero=np.zeros_like(r)
        flat=_circle(r,np.ones_like(r),zero,zero,zero,zero,u)
        diff=[a-b for a,b in zip(source,flat)]
        v,d,dd=map(_r,_cutoff(r))
        out=[base+v*delta for base,delta in zip(flat,diff)]
        out[1]+=d*diff[0]
        out[3]+=2*d*diff[1]+dd*diff[0]
        out[4]+=d*diff[2]
        out[0][...,2]+=side*self.pole
        return out

    def marker_height(self,r,u,side=1):
        return _flat_marker(np.asarray(r,float),np.asarray(u,float),side)[0]

    def target(self,chart,q):
        q=np.atleast_1d(np.asarray(q,float))
        if chart=='shoulder':
            hp=self.meridian.coordinate(q)[1]
            return hp**2,self.meridian.values(q)[0]**2
        if chart!='cap':
            raise ValueError("chart must be 'shoulder' or 'cap'")
        c,cp,_=_cutoff(q)
        b,bp,_=_background(q)
        return 1+(cp*b+c*bp)**2,q*q

    def jets(self,chart,q,u,alpha=0.,side=1,reference='q151',markers=True):
        q,u=np.atleast_1d(np.asarray(q,float)),np.atleast_1d(np.asarray(u,float))
        if q.ndim!=1 or u.ndim!=1 or side not in (-1,1):
            raise ValueError('Expected 1-D meridian/angle arrays and side=+1 or -1')
        if chart not in ('cap','shoulder') or np.any((q<0)|(q>(self.R if chart=='cap' else self.L))):
            raise ValueError('Material coordinate outside its chart')
        if reference=='revolution':
            if chart=='shoulder':
                src=_circle(*self.meridian.values(q),u)
            else:
                c,cp,cpp=_cutoff(q)
                b,bp,bpp=_background(q)
                src=_circle(q,np.ones_like(q),np.zeros_like(q),self.reference_pole-c*b,
                            -(cp*b+c*bp),-(cpp*b+2*cp*bp+c*bpp),u)
            _rotate(src,0.,side)
        elif reference=='q151':
            if chart=='shoulder':
                src=_rotate(self._shoulder(q,u-alpha),alpha,side)
            else:
                src=self._cap(q,u,alpha,side)
        else:
            raise ValueError("reference must be 'q151' or 'revolution'")
        flat=q<=INNER
        if chart=='cap' and markers and np.any(flat):
            for dst,v in zip(src,_flat_marker(q[flat],u,side)):
                dst[flat,:,2]+=v
        return tuple(src)

