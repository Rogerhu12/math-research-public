"""Continue the single actual quarter-swapped equator through its registered ruled ends.
No previous fits, complete-sphere developments, or numerical pole solves are replayed.
"""
import hashlib
import json
import math
import sys
import time
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import BPoly
from scipy.special import expit, ellipe

import r938_read_one_quarter_turned_rolled_sphere_in_one_registered_material_chart as old

TAU = 2*np.pi
P0_TIME = 2.0**-11
STEP_END = P0_TIME + 2.0**-22
RULING_END = STEP_END + .119
A0, H0 = 1.22, .08


def step5(x):
    z = np.clip(x, 0., 1.)
    return z**3*(10. + z*(-15.+6.*z))


def named(out, name, **fields):
    path = out/(name+'.npz')
    np.savez_compressed(path, **fields)
    data = path.read_bytes()
    return dict(name=path.name, bytes=len(data), sha256=hashlib.sha256(data).hexdigest())


class Fourier:
    def __init__(self, values, cutoff=None):
        size = len(values)
        z = np.fft.rfft(values, axis=0)/size
        z[1:] *= 2.
        if size % 2 == 0:
            z[-1] /= 2.
        self.c = z if cutoff is None else z[:cutoff+1]
        self.k = np.arange(len(self.c))

    def at(self, u, derivative=0):
        phase = np.exp(1j*np.outer(np.ravel(u), self.k))*(1j*self.k)**derivative
        return np.tensordot(phase, self.c, axes=(1,0)).real


def norm(x):
    return np.linalg.norm(x, axis=-1)


def swap(x):
    return x[..., [1,0,2]]*np.array([1.,1.,-1.])


class Mesh:
    def __init__(self, n, k):
        self.n, self.k = n, k
        self.phi = self.u = TAU*np.arange(n)/n
        self.wave = np.fft.fftfreq(n, 1/n)
        self.mask = np.abs(self.wave) <= k
        u = self.phi
        self.Q = A0*A0+(2*H0*np.sin(2*u))**2
        self.pc = 2*A0*ellipe(-4*H0**2/A0**2)/np.pi
        speed = np.sqrt(self.Q)/self.pc
        modes = np.fft.fft(speed-1.)/n
        prim = modes.copy()
        prim[0] = 0.
        nz = self.wave != 0
        prim[nz] /= 1j*self.wave[nz]
        corr = np.fft.ifft(prim*n).real
        self.ushift = Fourier(corr-corr[0])

    def derivative(self,y):
        return np.fft.ifft((1j*self.wave*self.mask)[:,None]*np.fft.fft(y,axis=0),axis=0).real

    def projected(self,y):
        return np.fft.ifft(self.mask.reshape((-1,)+(1,)*(y.ndim-1))*np.fft.fft(y,axis=0),axis=0).real

    def start(self):
        v = self.phi
        X = np.stack([A0*np.cos(v), A0*np.sin(v), H0*np.cos(2*v)],1)
        D = np.stack([-A0*np.sin(v), A0*np.cos(v), -2*H0*np.sin(2*v)],1)
        DD = np.stack([-A0*np.cos(v),-A0*np.sin(v),-4*H0*np.cos(2*v)],1)
        e = D/np.sqrt(self.Q[:,None])
        cross = np.cross(D, DD)
        T = -cross/norm(cross)[:,None]
        N = np.cross(T,e)
        kappa = norm(cross)/self.Q**1.5
        torsion = 6*A0*A0*H0*np.sin(2*v)/norm(cross)**2
        return np.column_stack([self.projected(-1/kappa), self.projected(torsion/kappa), X,T,e,N])

    def evolve(self, y, p, v, K, b):
        A,B = y[:,0], y[:,1]
        da,db = self.derivative(y[:,:2]).T
        form = K*A*A+B*B
        ab = self.projected(np.column_stack([b*(B*da-A*db)-(v/p)*A*(form-1.),
                    b*(K*A*da+B*db)-(v/p)*B*(1.+form)]))
        m = B/A
        n = K*A+B*B/A
        T,e,N = y[:,5:8],y[:,8:11],y[:,11:14]
        return np.column_stack([ab, T, n[:,None]*N, m[:,None]*N,
                    -n[:,None]*T-m[:,None]*e])

    def central(self, radial):
        state=self.start().ravel()
        rows=[]
        def rhs(t,z):
            p,v,K=radial.at(t)
            return self.evolve(z.reshape(self.n,14),p,v,K,self.pc/(p*np.sqrt(self.Q))).ravel()
        for left,right,sub in ((0.,P0_TIME,4),(P0_TIME,STEP_END,7)):
            tt=-np.linspace(left,right,sub+1)
            sol=solve_ivp(rhs,(tt[0],tt[-1]),state,t_eval=tt,method='DOP853',
                          rtol=1e-12,atol=1e-14,max_step=(right-left)/sub)
            if not sol.success: raise ArithmeticError(sol.message)
            for t,z in zip(sol.t,sol.y.T,strict=True):
                if rows and -t==rows[-1][0]: continue
                rows.append((-t,*radial.at(t),z.reshape(self.n,14).copy()))
            state=sol.y[:,-1]
        return rows

    def registered(self, row, dist):
        # dist is signed in the original southward orientation, zero or negative here.
        time,p,v,K,table = row
        fs=Fourier(table)
        fb=Fourier(table[:,1])
        def pull(phi, finish):
            beta=fb.at(phi)
            z=2*p*dist+v*dist**2
            sig=z/(p+np.sqrt(p*p+v*(1+beta**2)*z))
            angle=np.arctan2(-v*beta*sig,p+v*sig)
            lab=phi+self.ushift.at(phi)+(-beta*sig/(p+v*sig) if v==0 else angle/v)
            if not finish:return lab
            a=fs.at(phi)
            if dist==0:return a,lab
            slope=fb.at(phi,1)/(p/self.pc*np.sqrt(A0*A0+(2*H0*np.sin(2*phi))**2))
            J=1+sig*((v/p)*(1+beta**2)-slope)
            X,T,e,N = (a[:,i:i+3] for i in (2,5,8,11))
            c,s=np.cos(angle),np.sin(angle)
            E=c-beta*s
            ell=E**2/(a[:,0]*J)
            bnew=(beta*c+s)/E
            new=np.column_stack([1/ell,bnew,X+sig[:,None]*(T-beta[:,None]*e),
                       c[:,None]*T+s[:,None]*e,-s[:,None]*T+c[:,None]*e,N])
            return new,lab
        lo=self.u-1.; hi=self.u+1.
        for it in range(43):
            mid=(hi+lo)*.5
            low=pull(mid,False)<self.u
            lo=np.where(low,mid,lo);hi=np.where(low,hi,mid)
        out,lab=pull((hi+lo)/2,True)
        if np.max(abs(lab-self.u))>2e-10:raise ArithmeticError('Angular inverse residual')
        return (time-dist,p+v*dist,v,K if dist==0 else 0.,out)

    def hard(self,radial):
        raw=self.central(radial)
        rows=[self.registered(row,0.) for row in raw]
        for d in np.linspace(0,.119,19)[1:]:
            rows.append(self.registered(raw[-1],-d))
        return rows


class SharedRadial:
    def __init__(self):
        self.pc=2*A0*ellipe(-4*H0**2/A0**2)/np.pi
        p=self.pc*np.cos(P0_TIME)
        v=self.pc*np.sin(P0_TIME)
        fun=lambda t,y: [y[1],-self.curvature(t)*y[0]]
        sol=solve_ivp(fun,(-P0_TIME,-STEP_END),(p,v),method='DOP853',
                      atol=1e-15,rtol=3e-14,dense_output=True,max_step=2**-25)
        if not sol.success:raise ArithmeticError(sol.message)
        self.tail=sol.sol

    @staticmethod
    def curvature(t):
        x=(abs(t)-P0_TIME)/(STEP_END-P0_TIME)
        if x<=0:return 1.
        if x>=1:return 0.
        return expit(1/x-1/(1-x))

    def at(self,t):
        if abs(t)<=P0_TIME:
            return self.pc*np.cos(t),-self.pc*np.sin(t),1.
        p,v=self.tail(t)
        return p,v,self.curvature(t)

    def radii(self,s):
        out=[]
        for x in s:
            if x<=STEP_END:out.append(self.at(-x)[0])
            else:
                p,v,k=self.at(-STEP_END);out.append(p-v*(x-STEP_END))
        return np.asarray(out)


class Clock:
    def __init__(self, start, length, margin, negative):
        self.p,self.v=start[1:3]
        self.L,self.m,self.negative=length,margin,negative
        self.c=1-self.v

    @staticmethod
    def density(x,left,right):
        # One nonnegative smooth-edged unit-mass trapezoid and its first two
        # primitives. The translated differences are exact outside the shoulders.
        w=.05*(right-left)
        scale=right-left-w
        def primitives(t):
            z=np.clip(t,0,1)
            h=np.maximum(t-1,0.)
            first=2.5*z**4-3*z**5+z**6+h
            second=.5*z**5-.5*z**6+z**7/7+.5*h+.5*h**2
            return step5(z), first, second
        a=primitives((x-left)/w);b=primitives((x-right+w)/w)
        den=(a[0]-b[0])/scale
        mass=w*(a[1]-b[1])/scale
        M=w*w*(a[2]-b[2])/scale
        mass=np.where(x>=right,1.,mass)
        M=np.where(x>=right,x-(left+right)/2.,M)
        return den,mass,M

    def at(self,x):
        # x points north. Stored v is p_t in the original southward coordinate.
        L=self.L
        z=np.asarray(x)/L
        first=self.density(z,self.m,.19)
        last=self.density(z,.19,1-self.m)
        n=self.negative
        den,mass,M=(-n*a+(1+n)*b for a,b in zip(first,last,strict=True))
        p=self.p-self.v*np.asarray(x)-self.c*L*M
        v=self.v+self.c*mass
        K=self.c*den/(L*p)
        return p,v,K

    def spherical_crossing(self):
        from scipy.optimize import brentq
        def residual(x):
            p,v,K=self.at(x)
            return p*p*K+v*v-1
        l=.19*self.L
        h=(.19+.025*(1-self.m-.19))*self.L
        if not residual(l)<0<residual(h):raise ArithmeticError('Unavailable receiving interval')
        return brentq(residual,l,h,xtol=3e-15,rtol=1e-15)

def state_jets(row):
    # X, outward-north X_s, X_ss as full sampled angular functions.
    t,p,v,K,y=row
    A,B=y[:,0],y[:,1]
    return np.stack([y[:,2:5],-y[:,5:8],(K*A+B**2/A)[:,None]*y[:,11:14]],0)


def projected_shape(mesh,row):
    t,p,v,K,y=row
    X,T,e,N=(y[:,i:i+3] for i in (2,5,8,11))
    xp=Fourier(X).at(mesh.u,1); tp=Fourier(T).at(mesh.u,1)
    ep=Fourier(e).at(mesh.u,1)
    A,B=y[:,0],y[:,1]; ell=1/A;m=B/A;n=K*A+B*B/A
    mean=(ell+n)/2;rad=np.hypot((ell-n)/2,m)
    return dict(k=float(np.max(np.abs(mean)+rad)),angular_position=float(np.max(norm(xp-p*e))),
                angular_mixed=float(np.max(norm(tp-v*e-(p*m)[:,None]*N))),
                angular_frame=float(np.max(norm(ep+v*T-(p*ell)[:,None]*N))),
                skew=float(np.max(norm(np.cross(T,e)-N))),min_abs_A=float(np.min(abs(A))),
                spectral_edge=float(np.max(abs(np.fft.rfft(y[:,:2],axis=0)[max(2,mesh.k-3):mesh.k+1]))/mesh.n))


def continue_case(mesh, start, clock, cfg, out, prefix):
    # Save every newly attained radial stage before considering a further one.
    left=start[-1];y=left.copy();y[:,:2]=mesh.projected(left[:,:2])
    old_n=left[:,1]**2/left[:,0]
    new_n=y[:,1]**2/y[:,0]
    old_ss=old_n[:,None]*left[:,11:14];new_ss=new_n[:,None]*y[:,11:14]
    inlet=dict(maximum_A_and_B_change=np.max(abs(left[:,:2]-y[:,:2]),axis=0),
               original_max_norm_Xss=float(np.max(norm(old_ss))),
               projected_max_norm_Xss=float(np.max(norm(new_ss))),
               maximum_Xss_change=float(np.max(norm(new_ss-old_ss))),
               archive=named(out,prefix+'-left-projection',u=mesh.u,AB_before=left[:,:2],
                             AB_after=y[:,:2],Xss_before=old_ss,Xss_after=new_ss))
    rows=[(start[0],start[1],start[2],0.,y)]
    stats=[]; stopped=None
    def rhs(x,w):
        p,v,K=clock.at(x)
        return -mesh.evolve(w.reshape(mesh.n,14),p,v,K,1/p).ravel()
    def guard(x,w):
        a=w.reshape(mesh.n,14)[:,:2]
        return min(np.min(abs(a[:,0]))-.11, 12.-np.max(abs(a)))
    guard.terminal=True;guard.direction=-1
    times=np.unique(np.r_[clock.L*np.linspace(0,1,cfg['radial_steps']+1),clock.L*np.array([clock.m,.19,1-clock.m]),clock.spherical_crossing()])
    for left,right in zip(times[:-1],times[1:],strict=True):
        sol=solve_ivp(rhs,(left,right),y.ravel(),method='DOP853',rtol=2e-11,atol=3e-13,
                      events=guard,max_step=clock.L/80)
        if not sol.success or len(sol.t_events[0]):
            stop_x=float(sol.t[-1]);stop_p,stop_v,stop_K=clock.at(stop_x)
            stop_y=sol.y[:,-1].reshape(mesh.n,14)
            stop_row=(start[0]+stop_x,stop_p,stop_v,stop_K,stop_y)
            stopped=dict(x=stop_x,s=stop_row[0],msg=str(sol.message),
                         event_detected=bool(len(sol.t_events[0])),
                         field=full_archive(out,prefix+'-actual-stop',mesh,[stop_row]))
            break
        y=sol.y[:,-1].reshape(mesh.n,14).copy()
        p,v,K=clock.at(right)
        rr=(start[0]+right,p,v,K,y)
        rows.append(rr);stats.append(projected_shape(mesh,rr))
        if len(rows)%8==0:
            np.savez_compressed(out/(prefix+'-last.npz'),s=rr[0],p=p,v=v,K=K,field=y,u=mesh.u)
    return rows, stats, stopped, inlet


class Position:
    # One radial quintic and one Fourier angular interpolant. All recovered
    # first/second derivatives, including held points, differentiate this same map.
    def __init__(self, rows):
        self.s=np.array([r[0] for r in rows])
        jets=np.stack([state_jets(r) for r in rows])
        n=jets.shape[2]; mirror=(n//4-np.arange(n))%n
        for d in range(3):
            jets[0,d]=(jets[0,d]+(-1)**d*swap(jets[0,d,mirror]))/2
        self.poly=BPoly.from_derivatives(self.s,list(jets))
        self.center_projection_change=float(np.max(np.abs(jets[0]-state_jets(rows[0]))))
        self.jets=jets
        self.rows=rows

    def evaluate(self,s,u):
        args=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]
        a={k:self.poly(s,nu=k) for k in (0,1,2)}
        return np.array([np.stack([Fourier(v).at(u,ku) for v in a[ks]]) for ks,ku in args])


def cap_jets(disk, P, height, s, u, edge):
    raw=disk.surface((edge-s)/P,u,True)
    raw[0,...,2]-=old.H
    raw[0,...,2]+=height/P
    for j,k in enumerate((0,1,0,2,1,0)):
        raw[j]*=P*(-1/P)**k
    return raw


def blend6(raw, donor, w, dw, ddw):
    w=w[:,None,None];dw=dw[:,None,None];ddw=ddw[:,None,None]
    dx=donor-raw
    j=raw+w*dx
    j[1]+=dw*dx[0]
    j[3]+=2*dw*dx[1]+ddw*dx[0]
    j[4]+=dw*dx[2]
    return j


def fuse(position,clock,radial,disk,height,s,u,collar):
    edge=RULING_END+clock.L
    P=clock.at(clock.L)[0]
    j=np.empty((6,len(s),len(u),3))
    mask=s<edge
    if np.any(~mask):j[:,~mask]=cap_jets(disk,P,height,s[~mask],u,edge)
    if np.any(mask):
        z=s[mask]
        raw=position.evaluate(z,u)
        lower=edge-collar*clock.L
        upper=edge-clock.m*clock.L/2.
        q=np.clip((z-lower)/(upper-lower),0.,1.)
        w=step5(q)
        dw=30*q*q*(1-q)**2/(upper-lower)
        ddw=60*q*(1-q)*(1-2*q)/(upper-lower)**2
        j[:,mask]=blend6(raw,cap_jets(disk,P,height,z,u,edge),w,dw,ddw)
    p=np.empty_like(s)
    pre=s<=RULING_END;post=s>=edge
    p[pre]=radial.radii(s[pre])
    p[~(pre|post)]=clock.at(s[~(pre|post)]-RULING_END)[0]
    p[post]=P-(s[post]-edge)
    return j,p


def geometry(j,p,s,u):
    oriented=j.copy()
    oriented[[1,4]]*=-1
    return old.physical(oriented,p,s,u)


def pair_report(j,g,s,u,pole,height):
    X=j[0].reshape(-1,3);N=g['normal'].reshape(-1,3)
    # Half samples occupy s>=0. The swapped equator is the same material ring.
    mid=s>0
    X=np.vstack([X,swap(j[0][mid].reshape(-1,3)),[[0,0,height],[0,0,-height]]])
    N=np.vstack([N,swap(g['normal'][mid].reshape(-1,3)),[[0,0,1],[0,0,-1]]])
    clock=np.r_[np.repeat(s,len(u)),np.repeat(-s[mid],len(u)),pole,-pole]
    labels=np.r_[np.tile(u,len(s)),np.tile(np.remainder(np.pi/2-u,TAU),mid.sum()),0,0]
    min_pair=[float('inf'),None];D=[0,None];dmin=float('inf');dup=0
    def lab(i):
        return [float(clock[i]),float(labels[i])]
    for i in range(0,len(X),96):
        h=slice(i,min(i+96,len(X)))
        C=X[None,:,:]-X[h,None,:]
        sq=np.einsum('ijk,ijk->ij',C,C)
        ix=np.arange(len(X[h]));sq[ix,i+ix]=np.nan
        ip,jp=np.unravel_index(np.nanargmax(sq),sq.shape)
        if sq[ip,jp]>D[0]:
            D=[float(sq[ip,jp]),[lab(i+ip),lab(jp)]]
        valid=sq>1e-26
        dup+=int(np.sum(np.isfinite(sq)&~valid))
        dmin=min(dmin,float(np.nanmin(sq)))
        height_n=np.abs(np.einsum('ijk,ik->ij',C,N[h]))
        val=np.divide(sq,2*height_n,out=np.full_like(sq,np.inf),
                      where=valid&(height_n>0.))
        ip,jp=np.unravel_index(np.argmin(val),val.shape)
        if val[ip,jp]<min_pair[0]:
            min_pair=[float(val[ip,jp]),[lab(i+ip),lab(jp)]]
    diameter=math.sqrt(D[0])
    return dict(points=len(X),ordered_pairs=len(X)*(len(X)-1),
                sampled_diameter_lower=diameter,diameter_labels=D[1],
                min_sampled_ordered_radius=min_pair,near_coincident_distinct_pairs=dup,
                min_chord=math.sqrt(max(0,dmin)),target_radius_from_sampled_diameter=.1*diameter)


def seam_differences(a,b):
    return [float(np.max(norm(x-y))) for x,y in zip(a,b,strict=True)]


def run_complete(mesh,rows,radial,clock,cfg,out,name,heights):
    disk=old.Disk();pos=Position(rows)
    L=clock.L;edge=RULING_END+L;P=clock.at(L)[0]
    u=mesh.u
    raw=pos.evaluate(np.array([edge]),u)
    h0=1.035*P
    base=cap_jets(disk,P,h0,np.array([edge]),u,edge)
    free_h=h0+np.mean(raw[0,0,:,2]-base[0,0,:,2])
    if name.split('-')[-1] not in heights:heights[name.split('-')[-1]]=float(np.clip(free_h,h0,1.16*P))
    h=heights[name.split('-')[-1]]
    donor=cap_jets(disk,P,h,np.array([edge]),u,edge)
    # At equal radius and angle, the two independent full space developments meet once.
    unclosed=seam_differences(raw,donor)
    stations=np.unique(np.r_[pos.s[:-1],(pos.s[:-1]+pos.s[1:])*.5,
                             edge,edge+P*np.linspace(.005,.999,28),
                             [edge-P*.004,edge-clock.m*L/2]])
    angles=TAU*(np.arange(cfg['held_angles'])+.287)/cfg['held_angles']
    shell,p=fuse(pos,clock,radial,disk,h,stations,angles,cfg['blend'])
    geo=geometry(shell,p,stations,angles)
    audit={}
    for title,mask in (('central_and_proved_rulers',stations<=RULING_END),
                       ('unmodified_outward_Cauchy',(stations>RULING_END)&(stations<edge-cfg['blend']*L)),
                       ('transition_to_the_physical_cap',(stations>=edge-cfg['blend']*L)&(stations<edge)),
                       ('real_polar_disk',stations>=edge)):
        if mask.any():audit[title]=geometry(shell[:,mask],p[mask],stations[mask],angles)['report']
    # Independent coarse cloud includes the pole, both complete halves, the current blend.
    sp=np.unique(np.r_[np.linspace(0,RULING_END,9), RULING_END+L*np.linspace(0,1,31),
                       edge+P*np.linspace(.04,.97,14)])
    up=TAU*np.arange(cfg['pair_angles'])/cfg['pair_angles']
    jo,po=fuse(pos,clock,radial,disk,h,sp,up,cfg['blend'])
    pairs=pair_report(jo,geometry(jo,po,sp,up),sp,up,edge+P,h)
    edgej,_=fuse(pos,clock,radial,disk,h,np.array([edge]),u,cfg['blend'])
    j0,_=fuse(pos,clock,radial,disk,h,np.array([0.]),u,cfg['blend'])
    reverse=swap(j0[:,:, (len(u)//4-np.arange(len(u)))%len(u)])
    # Under t -> -t and u -> pi/2-u, both first derivatives change sign.
    reverse[[1,2]]*=-1
    return dict(height=h,unclipped_optimal_height=float(free_h),P=float(P),
                peak=geo['report'],profiles=audit,pairs=pairs,
                sampled_quarter_phase=old.angular_cost(geo['first'],angles,stations),
                raw_rim_minus_one_registered_disk=unclosed,
                final_cap_six=seam_differences(edgej,donor),signed_equator_six=seam_differences(j0,reverse),
                four_mark_lower_for_this_P=float(P*math.hypot(disk.curve(np.asarray([1.]))[1][0][0],
                                                           1-disk.curve(np.asarray([1.]))[0][0][0])),
                definition=named(out,name+'-position',s=pos.s,jets=pos.jets,center_projection_change=pos.center_projection_change,
                             bernstein=pos.poly.c,u=mesh.u,height=h,P=P,clock_length=L,blend=cfg['blend']),
                held=named(out,name+'-held',s=stations,u=angles,p=p,XYZ=shell[0],first=geo['first'],
                           principal=geo['principal'],normal=geo['normal']))


def raw_map_audit(mesh, start, rows, clock):
    # Use the actual (X, -T, n N) data in an ordinary subinterval. The zero-station
    # symmetry in Position pertains only to the pole-swapped central equator.
    if len(rows)<2:return None
    t=np.array([q[0] for q in rows]);raw=BPoly.from_derivatives(t,[state_jets(q) for q in rows])
    u=TAU*(np.arange(mesh.n)+.359)/mesh.n
    s=np.unique(np.r_[t,(t[:-1]+t[1:])*.5])
    jets=[]
    for ds,du in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)):
        jets.append(np.stack([Fourier(w).at(u,du) for w in raw(s,nu=ds)]))
    p=clock.at(s-start[0])[0]
    check=geometry(np.array(jets),p,s,u)
    return dict(world=check['report'],true_material_phase=old.angular_cost(check['first'],u,s))


def full_archive(out,name,mesh,rows):
    return named(out,name,s=np.array([r[0] for r in rows]),p=np.array([r[1] for r in rows]),
                 slope_south=np.array([r[2] for r in rows]),K=np.array([r[3] for r in rows]),
                 fields_A_B_X_Tsouth_e_N=np.stack([r[-1] for r in rows]),u=mesh.u)


def main():
    cfg=json.loads(Path(sys.argv[1]).read_bytes());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();doc=dict(status='entered',levels=[],old_science_repeated=0)
    radial=SharedRadial(); heights={};firsts={}
    def save():
        doc['elapsed_ns']=time.perf_counter_ns()-start
        old.write_json(out/'summary.tmp',doc);(out/'summary.tmp').replace(out/'summary.json')
    save()
    try:
        for no,(n,k) in enumerate(cfg['levels']):
            mesh=Mesh(n,k);hard=mesh.hard(radial);startrow=hard[-1]
            section=dict(level=[n,k],hard_field=full_archive(out,f'level-{no}-true-band',mesh,hard),
                         true_rim=projected_shape(mesh,startrow),cases=[])
            doc['levels'].append(section);save()
            for j,L in enumerate(cfg['lengths']):
                clock=Clock(startrow,L,cfg['flat_end_fraction'],cfg['negative_turns'][j]);name=f'level-{no}-case-{j}'
                rows,stats,stop,inlet=continue_case(mesh,startrow,clock,cfg,out,name)
                record=dict(length=L,raw_rows=len(rows),last=rows[-1][0],stopped=stop,inlet_projection=inlet,
                            integrability_by_stage=stats,outer=full_archive(out,name+'-developed',mesh,rows))
                section['cases'].append(record);save()
                record['raw_same_position_audit']=raw_map_audit(mesh,startrow,rows,clock)
                save()
                target=clock.spherical_crossing()
                hit=next((rr for rr in rows if abs(rr[0]-RULING_END-target)<2e-14),None)
                p0,v0,K0=clock.at(target)
                sample=clock.at(clock.L*np.linspace(0,1,4097))
                record['signed_clock']=dict(negative_total_per_hemisphere=float(TAU*(1-startrow[2])*clock.negative),
                        sampled_K_extrema=[float(np.min(sample[2])),float(np.max(sample[2]))],
                        transition_to_any_positive_disk=dict(x=target,p=p0,K=K0,
                             v_south=v0,p_derivative_toward_north_pole=-v0,
                             cap_radius=1/math.sqrt(K0),angular_radius=math.acos(v0),
                             acute=bool(v0>0),E_minus_one=p0*p0*K0+v0*v0-1,
                             field_attained=bool(hit is not None)))
                if hit is not None:
                    record['registered_spherical_rim']=full_archive(out,name+'-positive-receiving-rim',mesh,[hit])
                    T=hit[-1][:,5:8];e=hit[-1][:,8:11]
                    Ar,Br=hit[-1][:,0],hit[-1][:,1]
                    record['spherical_rim_independent_read']=dict(shape=projected_shape(mesh,hit),
                        l_extrema=[float(np.min(1/Ar)),float(np.max(1/Ar))],
                        m_extrema=[float(np.min(Br/Ar)),float(np.max(Br/Ar))],
                        n_extrema=[float(np.min(K0*Ar+Br**2/Ar)),float(np.max(K0*Ar+Br**2/Ar))])
                save()
                key=str(j)
                if key in firsts:
                    other,oldmesh=firsts[key]
                    nc=min(len(rows),len(other));d=[]
                    for r,q in zip(rows[:nc],other[:nc],strict=True):
                        if abs(r[0]-q[0])>1e-12:raise ArithmeticError('Unmatched physical stations')
                        ds=Fourier(q[-1]).at(mesh.u)-r[-1]
                        d.append(np.max(abs(ds),axis=0))
                    record['two_levels_max_by_component']=np.max(d,axis=0)
                    record['two_levels_last_by_component']=d[-1]
                else:firsts[key]=(rows,mesh)
                if stop is None:
                    record['whole']=run_complete(mesh,hard+rows[1:],radial,clock,cfg,out,name,heights)
                save()
                print('CAP_RECEIVING_ROW',no,j,record['last'],stop,stats[-1] if stats else None,flush=True)
        doc['status']='complete'
    finally:
        save()
    print('ACTUAL_EQUATOR_TO_CAP',json.dumps(old.plain(doc),allow_nan=False,separators=(',',':')),flush=True)


if __name__=='__main__':main()
