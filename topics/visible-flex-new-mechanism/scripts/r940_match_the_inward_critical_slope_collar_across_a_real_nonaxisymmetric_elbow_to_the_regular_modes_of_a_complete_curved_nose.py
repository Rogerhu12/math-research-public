"""Two-ended infinitesimal metric equations on a single closed, eccentric, fully specified sphere."""
import json
import math
import sys
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import eig, expm, qr, solve_triangular


def smooth(t):
    return t**3*(10-15*t+6*t*t)


class Turn:
    def __init__(self,alpha,beta):
        self.alpha=alpha;self.beta=beta;self.delta=beta-alpha
        self.eps=.024;self.length=self.delta/(1-self.eps)
        self.curve=solve_ivp(lambda t,y:self.length*np.array([self.at(t)[0],self.at(t)[1]]),
                            (0.,1.),[0.,0.],rtol=4e-13,atol=8e-15,max_step=.005,
                            method='DOP853',dense_output=True).sol

    def at(self,t):
        e=self.eps
        def A(v):return v**3*(1-v/2)
        def dA(v):return v*v*(3-2*v)
        if t<e:g=e*A(t/e);rate=dA(t/e)
        elif t>1-e:g=1-e-e*A((1-t)/e);rate=dA((1-t)/e)
        else:g=t-e/2;rate=1.
        th=self.alpha+self.length*g
        if t>.9 and self.beta==math.pi/2:
            # Preserve the true small cosine at the quartic-graph pole.
            rest=self.length*e*A((1-t)/e) if t>=1-e else self.length*(1-e-g)
            return math.sin(rest),math.cos(rest),self.length*rate
        return math.cos(th),math.sin(th),self.length*rate


def slope_value(ell,v,balanced,contrast):
    eta=.125;plateau=.375;low=ell*ell/contrast
    if v<=plateau:return 1.,ell*ell
    if v<plateau+eta:high=1.;w=smooth(1-(v-plateau)/eta)
    elif v<=2*plateau+eta:return low,contrast
    else:high=4.;w=smooth(max(0.,min(1.,(v-2*plateau-eta)/eta)))
    if balanced:
        d=(2*w-1)*(high-low);h=math.hypot(d,2*math.sqrt(high*low))
        Q=(d+h)/2 if d>=0 else 2*high*low/(h-d)
    else:Q=high*w+(1-w)*low
    return Q,ell*ell/Q


def natural(modes,balanced,depth,contrast=128.):
    n=len(modes);k=modes*modes-1;z=np.zeros(n)
    gamma=.125 if balanced else .25
    height_integral=0.
    for j in range(depth,-1,-1):
        ell=.125/2**j
        y=np.r_[z,np.ones(n),0.]
        def coeff(v,y):
            Q,R=slope_value(ell,v,balanced,contrast);z=y[:n];h=y[n:2*n]
            # r=r0 exp(-s), f_r<0. Off-diagonal signs agree with the
            # outward positive-slope problem; both diagonal signs reverse.
            return np.r_[k*ell*z-modes*modes*Q*h,
                        k*R*z-modes*modes*ell*h,
                        gamma*ell**3*math.exp(-ell*(1+v))*Q]
        for a,b in zip((0,.375,.5,.875),(.375,.5,.875,1.)):
            s=solve_ivp(coeff,(a,b),y,rtol=4e-11,atol=6e-13,method='DOP853')
            if not s.success:raise ArithmeticError(s.message)
            y=s.y[:,-1]
        z=y[:n]/(8*y[n:2*n]);height_integral+=y[-1]
    return gamma*.25**3*z,gamma/16,height_integral


def entrance(modes,U,qend,rad,Rf):
    m=modes;k=m*m-1
    alpha=math.atan(qend);flare=Turn(alpha,math.pi/2)
    r1=rad+Rf*flare.curve(1.)[0];r0=math.exp(.25)*r1
    A=(k*U*np.sin(alpha)/m+m*np.cos(alpha))/r1
    C=(k*U*np.cos(alpha)/m-m*np.sin(alpha))/r1
    n=len(m)
    def deriv(t,P):
        c,s,dth=flare.at(t);r=r1-Rf*flare.curve(t)[0];L=Rf*flare.length
        A,C=np.split(P,2)
        return np.r_[L*c*A/r+(dth+(m*m/s-s)*L/r)*C,-dth*A]
    sol=solve_ivp(deriv,(0.,1.),np.r_[A,C],rtol=3e-11,atol=6e-13,method='DOP853',
                  dense_output=True,max_step=.03)
    if not sol.success:raise ArithmeticError(sol.message)
    Af,Cf=np.split(sol.y[:,-1],2)
    return r0,r1,Rf*flare.curve(1.)[1],Af,Cf,sol


def regular_cap(modes,tube_radius,nose_scale,quarter,cut):
    out=[]
    for m in modes:
        k=m*m-1;power=2+math.sqrt(1+3*m*m);t=1-cut
        ct,st,_=quarter.at(t);r=tube_radius-nose_scale*quarter.curve(t)[1]
        q=-ct/st
        U=-m*m*q/(power+k)
        A=(k*U*ct/m+m*st)/r
        C=(k*U*st/m-m*ct)/r
        def deriv(t,P):
            c,s,d=quarter.at(t);r=tube_radius-nose_scale*quarter.curve(t)[1]
            L=nose_scale*quarter.length
            return [L*s*P[0]/r+(-d+(m*m/c-c)*L/r)*P[1],d*P[0]]
        ends=sorted(set([t,.976,.90,.67,.35,.1,0.]),reverse=True)
        v=np.array([A,C]);v/=np.linalg.norm(v)
        for a,b in zip(ends,ends[1:]):
            sol=solve_ivp(deriv,(a,b),v,rtol=4e-11,atol=4e-13,method='DOP853')
            if not sol.success:raise ArithmeticError(('pole',m,sol.message))
            v=sol.y[:,-1];v/=np.linalg.norm(v)
        out.append(v)
    return np.asarray(out).T


def bend_matrix(modes,rad,Rc,quarter,t):
    # State A,C are sine Fourier coefficients. B is dC/du and is
    # supplied by the cosine coefficients m C_m. The m=1 rigid tilt
    # is integrated separately; it never feeds m>=2.
    n=len(modes);m=modes;k=m*m-1
    _,_,rate=quarter.at(t);L=quarter.length*Rc
    P=np.zeros((2*n,2*n));i=np.arange(n)
    P[i,n+i]=L*k/rad
    P[i[1:],n+i[:-1]]=.5*rate*(2+m[1:]-m[1:]**2)
    P[i[:-1],n+i[1:]]=.5*rate*(2-m[:-1]-m[:-1]**2)
    P[n+i[1:],i[:-1]]=-.5*rate;P[n+i[:-1],i[1:]]=-.5*rate
    return P


def turn_back(modes,rad,Rc,quarter,spans):
    # On each slab the square transition is kept. QR stabilization of
    # the actual admissible boundary subspace follows when the nose changes.
    n=2*len(modes);edges=np.unique(np.r_[np.linspace(0,1,spans+1),.024,.976])
    back=[]
    for a,b in zip(edges[:-1],edges[1:]):
        def dr(t,v):
            return (bend_matrix(modes,rad,Rc,quarter,t)@v.reshape(n,n)).ravel()
        sol=solve_ivp(dr,(b,a),np.eye(n).ravel(),method='DOP853',rtol=4e-11,atol=5e-13,
                     dense_output=True)
        if not sol.success:raise ArithmeticError(sol.message)
        back.append((sol.y[:,-1].reshape(n,n),sol.sol((a+b)/2).reshape(n,n)))
    return edges,back


def upper_space(m,rad,Rc,quarter,edges,back,cap,Lh):
    n=len(m);K=(m*m-1)/rad
    A,C=cap.copy();A=A-Lh*K*C
    basis=np.vstack([np.diag(A),np.diag(C)])
    Q=qr(basis,mode='economic')[0]
    stations=[None]*len(edges);stations[-1]=Q
    scale=[None]*len(back)
    for j in range(len(back)-1,-1,-1):
        Q,R=qr(back[j][0]@Q,mode='economic')
        stations[j]=Q;scale[j]=R
    left=qr(Q,mode='full')[0][:,n:].T
    return left,stations,scale


def pencil(m,rad,loA,loC,left):
    n=len(m);norm=np.hypot(loA,loC)
    D0=np.vstack([np.diag(loA/norm),np.diag(loC/norm)])
    D1=np.vstack([np.diag((m*m-1)*loC/(rad*norm)),np.zeros((n,n))])
    R0=left@D0;R1=left@D1
    ev,vec=eig(R0,-R1);cand=[]
    for v,x in zip(ev,vec.T):
        if np.isfinite(v) and abs(v.imag)<2e-7*(1+abs(v.real)) and .002<v.real<5.:
            L=float(v.real);x=x.real
            x/=np.linalg.norm(x)
            residual=np.linalg.norm((R0+L*R1)@x)
            cand.append((L,x,norm,D0+L*D1,residual))
    return sorted(cand,key=lambda z:z[0]),ev,R0,R1


def velocity_field(m,rad,Rc,quarter,t,z,C1,center):
    """Recover actual V,V_s,V_u by periodic integration, including the discarded mode."""
    phi=2*np.pi*np.arange(6*int(m[-1])+19)/(6*int(m[-1])+19)
    co=np.cos(phi);si=np.sin(phi);mc=m[:,None]*phi
    A,C=np.split(z,2);Aphi=A@np.sin(mc);Cphi=C@np.sin(mc)+C1*si
    C_u=(m*C)@np.cos(mc)+C1*co
    c,s,rate=quarter.at(t);L=Rc*quarter.length;kap=rate/L
    T=np.array([s,0.,c]);nc=np.array([c,0.,-s]);ey=np.array([0.,1.,0.])
    N=co[:,None]*nc+si[:,None]*ey;f=-si[:,None]*nc+co[:,None]*ey
    Y_s=(1-rad*kap*co)[:,None]*T;Y_u=rad*f
    Y0=Rc*np.array([quarter.curve(t)[1],0.,quarter.curve(t)[0]])+rad*N
    Ap,Cp=np.split(bend_matrix(m,rad,Rc,quarter,t)@z/L,2)
    A_s=Ap@np.sin(mc);C_s=Cp@np.sin(mc)-.5*kap*A[0]*si
    U=rad*(Cphi[:,None]*T-Aphi[:,None]*N)
    U_s=rad*(C_s[:,None]*T+kap*Cphi[:,None]*nc-A_s[:,None]*N
             +(kap*Aphi*co)[:,None]*T)
    def primitive(X):
        h=np.fft.rfft(X,axis=0);h[0]=0;h[1:]/=(1j*np.arange(1,len(h)))[:,None]
        return np.fft.irfft(h,n=len(phi),axis=0)
    V=center+primitive(U)
    V_s=(C1-.75*rad*kap*C[0])*nc+primitive(U_s)
    expected=(1-rad*kap*co)[:,None]*(C_u[:,None]*N-Cphi[:,None]*f)
    h=1-rad*kap*co
    d0=2*np.sum(Y_s*V_s,axis=1)/h**2
    d1=(np.sum(Y_s*U,axis=1)+np.sum(Y_u*V_s,axis=1))/(rad*h)
    d2=2*np.sum(Y_u*U,axis=1)/rad**2
    gram=(np.abs(d0+d2)+np.hypot(d0-d2,2*d1))/2
    return np.stack([Y0,V,Y_s,Y_u,V_s,U]),float(np.max(gram)),float(np.max(np.linalg.norm(V_s-expected,axis=1)))


def recover(candidate,m,rad,Rc,quarter,edges,back,stations,scale,Lh,nose_length):
    L,x,norm,low,res=candidate;n=len(m)
    v=stations[0].T@(low@x);states=[stations[0]@v];mids=[]
    for j,R in enumerate(scale):
        v=solve_triangular(R,v)
        z=stations[j+1]@v
        mids.append(back[j][1]@z);states.append(z)
    Y=np.asarray(states);M=np.asarray(mids)
    C1=0.;center=np.zeros(3);raw=[];peak=0.;leak=0.;grams=[];diff=[]
    def rates(t,z,c1):
        c,s,turn=quarter.at(t);kap=turn/(Rc*quarter.length)
        nc=np.array([c,0.,-s]);A,C=np.split(z,2)
        return -.5*turn*A[0],Rc*quarter.length*(c1-.75*rad*kap*C[0])*nc
    for j,(a,b) in enumerate(zip(edges[:-1],edges[1:])):
        h=b-a;mid=(a+b)/2
        d0,_=rates(a,Y[j],C1);dm,_=rates(mid,M[j],C1);d1,_=rates(b,Y[j+1],C1)
        # Quadratic moment from the same true Cauchy field. Re-evaluate
        # on a doubled mesh for the selected candidate rather than treating
        # this Simpson quadrature as a directed enclosure.
        half=C1+h*(5*d0+8*dm-d1)/24
        last=C1+h*(d0+4*dm+d1)/6
        _,p0=rates(a,Y[j],C1);_,pm=rates(mid,M[j],half);_,p1=rates(b,Y[j+1],last)
        data,g,dd=velocity_field(m,rad,Rc,quarter,a,Y[j],C1,center)
        raw.append(data);grams.append(g);diff.append(dd)
        center+=h*(p0+4*pm+p1)/6
        C1=last
        for t,z in [(a,Y[j]),(mid,M[j]),(b,Y[j+1])]:
            kap=quarter.at(t)[2]/(Rc*quarter.length);A,C=np.split(z,2)
            leak=max(leak,abs(kap)*max(abs(A[-1]),abs((2+(m[-1]+1)-(m[-1]+1)**2)*C[-1]))/2)
            peak=max(peak,float(np.max(abs(z))))
    data,g,dd=velocity_field(m,rad,Rc,quarter,1.,Y[-1],C1,center)
    raw.append(data);grams.append(g);diff.append(dd)
    tip=center+np.array([0.,0.,-1.])*(Lh+nose_length)*C1
    coeff=x/norm;mag=np.linalg.norm(coeff);coeff=coeff/mag
    data=np.asarray(raw);data[:,[1,4,5]]/=mag
    return dict(actual_bend_jets=data,normalized_bend_gram_rate=max(grams)/mag,
                normalized_rotation_integrability=max(diff)/mag,length=L,pencil_residual=float(res),lower_match=float(np.linalg.norm(states[0]-low@x)),
                outer_normalized_coefficients=coeff.tolist(),turn_rigid_tilt=float(C1/mag),
                actual_pole_velocity=(tip/mag).tolist(),last_mode_leak=float(leak/max(peak,1e-50)),
                edge_states=Y/mag,mid_states=M/mag)




def group_bound(fa,pa,pb,t):
    x=np.vstack([fa,pa]);y=np.vstack([fa,pb])
    weights=np.r_[np.full(len(fa),(1-t)/len(fa)),np.full(len(pa),t/len(pa))]
    x=x-weights@x;y=y-weights@y
    cross=(weights[:,None]*x).T@y
    return math.sqrt(max(0.,float(np.sum(weights[:,None]*(x*x+y*y))
                                -2*np.linalg.svd(cross,compute_uv=False).sum())))


def axis_groups(f,h0,h1):
    # Optimize no rigid pose in the screen. Each chosen probability
    # measure gives an exact second-moment lower bound modulo all O(3).
    direction=h1[-1]-h0[-1];direction[2]=0.
    idx=np.array([np.argmin(f@direction),np.argmax(f@direction)])
    e=np.array([-direction[1],direction[0],0.]);idx2=np.r_[idx,np.argmin(f@e),np.argmax(f@e)]
    take=np.unique(np.r_[np.arange(len(h0)-12,len(h0),3),np.arange(12),np.arange(36,48,3)])
    return max(group_bound(f[ii],h0[kk],h1[kk],t) for ii in (idx,idx2)
               for kk in (take,[len(h0)-1]) for t in (.35,.5,.65))


def geometry_point(cfg,r0,r1,tail_height,flare_z,rad,quarter,flare,full,Lh,L):
    # The numerical screening uses actual geometry, including the newly
    # stationary rim. Its selected cases remain subject to directed checks.
    b=cfg['shell_radius'];ecc=cfg['shell_offset'];Ro=cfg['outer_roll']
    Rc=cfg['bend'];Rf=cfg['flare'];rn=cfg['nose']
    c=quarter.curve(1.)[1];xe=Rc*c;zv=tail_height+flare_z;H=zv+L+xe
    t=np.linspace(0.,1.,65);tt=t[:,None];A,B=quarter.curve(t)
    co,si,_=np.array([quarter.at(v) for v in t]).T
    AA,BB=flare.curve(t);U,V=full.curve(t)
    mats=[]
    def rings(x,z,ax,ay,az,err):
        mats.append(np.column_stack(np.broadcast_arrays(x,z,ax,ay,az,err)))
    rings(ecc,-Ro*V,b+Ro*U,b+Ro*U,0.,Ro*full.length/128)
    for z in (0.,tail_height):
        rings(0.,z,r0,r0,0.,0.)
    rings(0.,tail_height+Rf*BB,r1-Rf*AA,r1-Rf*AA,0.,Rf*flare.length/128)
    rings(0.,zv+L,rad,rad,0.,0.)
    rings(Rc*B,zv+L+Rc*A,rad*co,rad,-rad*si,(Rc+rad)*quarter.length/128)
    rings(xe+Lh+rn*A,H,0.,rad-rn*B,-rad+rn*B,rn*quarter.length/128)
    rr=np.concatenate(mats)
    # Symmetry about the x-z plane suffices for the initial diameter.
    ph,th=np.meshgrid(np.linspace(0,np.pi,29),np.linspace(0,np.pi,37))
    dx=(np.sin(th)*np.cos(ph)).ravel();dy=(np.sin(th)*np.sin(ph)).ravel();dz=np.cos(th).ravel()
    dx,dy,dz=(v[None,:] for v in (dx,dy,dz))
    xx,zz,ax,ay,az,err=(v[:,None] for v in rr.T)
    cen=xx*dx+zz*dz;ds=np.hypot(ax*dx+az*dz,ay*dy)
    Dupper=float(np.max(np.max(cen+ds+err,axis=0)+np.max(-cen+ds+err,axis=0))/
                 math.cos(np.pi/56+np.pi/72)+2e-5)
    if Dupper>10.:
        geometry_point.last=dict(length=L,Dupper=Dupper,size_rejected=True);return None
    # Every candidate already has an actual immersion/embedded normal
    # strip at its initial geometry. No PDE is run before this screen.
    phi=2*np.pi*np.arange(48)/48;ec=np.cos(phi);es=np.sin(phi)
    # All positive radii at a real upper mouth, nose and exact tip.
    tc=np.r_[0.,.24,.48,.72,.9,1.];AA,BB=quarter.curve(tc)
    xx=np.r_[xe,xe+Lh+rn*AA];rr=np.r_[rad,rad-rn*BB]
    cx=xx[:,None];cr=rr[:,None]
    hard0=np.stack(np.broadcast_arrays(cx,cr*es,H-cr*ec),axis=-1)
    E=np.array([ecc,0.,0.]);fixed=[]
    for tt in (0.,.20,.40,.50,.65,.80,1.):
        a,v=full.curve(tt)
        fixed.append(E+np.c_[(b+Ro*a)*ec,(b+Ro*a)*es,0.*ec-Ro*v])
    fixed=np.vstack(fixed)
    # True distance from the stationary outer tail rim to its upper ray.
    # The integral tail meridian is bounded using sqrt(1+max|q|^2).
    qmax=math.tan(flare.alpha)
    baseLen=(r0-r1)*math.hypot(1.,qmax)+Rf*flare.length+L+Rc*quarter.length
    single=baseLen-rad*(np.pi/2)*ec
    add=np.r_[0.,Lh+rn*quarter.length*tc]
    capU=single[None,:]+add[:,None]
    # For any entry i and target j an actual path can change bearing at
    # the narrow vertical circle before the bend. This is an upper bound.
    angle=np.abs(np.angle(np.exp(1j*(phi[:,None]-phi[None,:]))))
    U3=capU[None,:,:]+rad*angle[:,None,:]
    entry=np.c_[r0*ec,r0*es,0.*ec]
    small=4
    f=fixed[::small];h0=hard0[:,::small].reshape(-1,3)
    d0=np.linalg.norm(f[:,None,:]-h0[None,:,:],axis=-1)
    best=None;best_raw=None
    for yaw in cfg['yaws']:
        sy,cy=math.sin(yaw),math.cos(yaw)
        for phase in cfg['phases']:
            cs=np.cos(phi+phase);ss=np.sin(phi+phase)
            x=cy*cx+sy*cr*ss;y=-sy*cx+cy*cr*ss
            for dz1 in cfg['terminal_height_changes']:
                if L+dz1<=.01:continue
                zz1=H+dz1-cr*cs
                hard1=np.stack(np.broadcast_arrays(x,y,zz1),axis=-1)
                # First reject the most restrictive pairs without any all-pairs cloud.
                q=np.linalg.norm(hard1-entry[None,:,:],axis=-1)-1.00000101*capU
                if q.max()>.000005:
                    if best_raw is None:best_raw=dict(length=L,Dupper=Dupper,example_path_excess=float(q.max()))
                    continue
                h1=hard1[:,::small].reshape(-1,3)
                d1=np.linalg.norm(f[:,None,:]-h1[None,:,:],axis=-1)
                marked=float(np.max(np.abs(d1-d0))/2)
                haus=float((np.max(d1)-Dupper)/2)
                if haus>.002 and .23*Dupper<marked<.3*Dupper:
                    marked=max(marked,axis_groups(f,h0,h1))
                survival=marked-.3*Dupper
                if best_raw is None or survival>best_raw.get('best_mark_room',-1e6):
                    best_raw=dict(length=L,Dupper=Dupper,best_mark_room=survival,
                        max_initial_path_excess=float(q.max()),haus=haus,yaw=yaw,phase=phase,dz=dz1)
                if marked<=.3*Dupper or haus<=.002:continue
                q3=np.linalg.norm(hard1[None,:,:,:]-entry[:,None,None,:],axis=-1)-1.00000101*U3
                if q3.max()>5e-6:continue
                key=min(marked-.3*Dupper,haus,-float(q3.max()))
                if best is None or key>best[0]:
                    best=(key,dict(length=L,Dupper=Dupper,marked_lower=marked,
                        diameter_Hausdorff_lower=haus,maximum_path_excess=float(q3.max()),
                        yaw=yaw,phase=phase,terminal_height_change=dz1))
    geometry_point.last=best_raw or dict(length=L,Dupper=Dupper)
    return None if best is None else best[1]


def geometry_windows(cfg,r0,r1,tail_height,flare_z,rad,quarter,flare,full):
    good={};raw={}
    for Lh in cfg['horizontal_lengths']:
        good[Lh]=[];raw[Lh]=[]
        for L in cfg['length_probes']:
            v=geometry_point(cfg,r0,r1,tail_height,flare_z,rad,quarter,flare,full,Lh,L)
            raw[Lh].append(geometry_point.last)
            if v is not None:good[Lh].append(v)
    geometry_windows.raw=raw
    return good


def run(cfg,out):
    out.mkdir(exist_ok=True,parents=True);whole=[];quarter=Turn(0.,math.pi/2)
    diam_round=Turn(0.,math.pi)
    c=float(quarter.curve(1.)[1]);nose=cfg['nose'];rad=nose*c;Rc=cfg['bend'];Rf=cfg['flare']
    allm=np.arange(2,max(cfg['orders'])+1);back_cache={};dbl=None;pole_err=None
    for balanced in (True,False):
        allU,qend,ht=natural(allm,balanced,cfg['tail_layers'])
        allU2,_,ht2=natural(allm,balanced,cfg['tail_layers']+2)
        r0,r1,flare_z,allA,allC,flow=entrance(allm,allU2,qend,rad,Rf)
        tail_height=r0*ht2
        b=cfg['shell_radius'];ecc=cfg['shell_offset'];outer=cfg['outer_roll']
        if b-ecc-r0<=0 or Rc*c<=rad+1 or Rf<=1 or rad<=1 or Rc<=rad+1 or outer<=1:
            raise ValueError(('invalid shell/turn/flare',r0,b-ecc,rad,Rc))
        flare=Turn(math.atan(qend),math.pi/2)
        windows=geometry_windows(cfg,r0,r1,tail_height,flare_z,rad,quarter,flare,diam_round)
        (out/f'geometry-{int(balanced)}.json').write_text(json.dumps(dict(accepted=windows,screens=geometry_windows.raw),indent=1)+'\n')
        print('GEOMETRY_FIRST',int(balanced),[(lh,len(v)) for lh,v in windows.items()],flush=True)
        if not any(windows.values()):continue
        if dbl is None:
            allcap=regular_cap(allm,rad,nose,quarter,cfg['pole_cut'])
            dbl=regular_cap(allm,rad,nose,quarter,cfg['pole_cut']/2)
            pole_err=np.max(np.abs(allcap[0]*dbl[1]-allcap[1]*dbl[0]))
        print('NEW_INWARD_WHOLE_REFERENCE',json.dumps(dict(balanced=balanced,outer_tail_radius=r0,
            exit_radius=r1,tail_height=tail_height,flare_height=flare_z,pole_line_repeat=float(pole_err),
            tail_line_repeat=float(abs(allU-allU2).max()),tail_uncomputed_height_upper=4*high_or_low(balanced)*r0*(.125/2**(cfg['tail_layers']+2))**3)),flush=True)
        for order in cfg['orders']:
            m=allm[allm<=order];n=len(m)
            if order not in back_cache:back_cache[order]=turn_back(m,rad,Rc,quarter,cfg['slabs'])
            edges,back=back_cache[order]
            cap=dbl[:,:n]
            for Lh in cfg['horizontal_lengths']:
                if not windows[Lh]:continue
                left,stations,scale=upper_space(m,rad,Rc,quarter,edges,back,cap,Lh)
                candidates,ev,R0,R1=pencil(m,rad,allA[:n],allC[:n],left)
                np.savez_compressed(out/f'mode-pencil-{int(balanced)}-{order}-{Lh}.npz',
                    R0=R0,R1=R1,ev=ev,modes=m,edges=edges,lower_A=allA[:n],lower_C=allC[:n],
                    initial_natural=allU2[:n],cap=cap,upper_subspace=stations[0])
                rows=[]
                for i,x in enumerate(candidates):
                    exact_gate=geometry_point(cfg,r0,r1,tail_height,flare_z,rad,quarter,flare,diam_round,Lh,x[0])
                    if exact_gate is None:
                        rows.append(dict(length=x[0],geometry_rejected=True));continue
                    z=recover(x,m,rad,Rc,quarter,edges,back,stations,scale,Lh,nose*c)
                    states=z.pop('edge_states');mids=z.pop('mid_states');actual=z.pop('actual_bend_jets')
                    height=tail_height+flare_z+Rc*c+z['length']
                    z.update(height=float(height),horizontal_tip=float(Rc*c+Lh+nose*c),hard_geometry=exact_gate)
                    np.savez_compressed(out/f'closed-field-{int(balanced)}-{order}-{Lh}-{i}.npz',
                        modes=m,radial=edges,bend_actual_jets=actual,rotation_states=states,mid_rotation_states=mids,
                        lower_coefficients=z['outer_normalized_coefficients'],initial_natural=allU2[:n],
                        lower_flare=flow.sol(np.linspace(0,1,101)),regular_cap=cap,
                        shape=[r0,r1,tail_height,flare_z,z['length'],Rc,Lh,nose,rad,high_or_low(balanced)])
                    rows.append(z)
                row=dict(balanced=balanced,order=order,horizontal=Lh,roots=rows,
                         finite_eigenvalues=[[float(z.real),float(z.imag)] for z in ev if np.isfinite(z)],
                         other_real=[float(z.real) for z in ev if np.isfinite(z) and abs(z.imag)<1e-8 and not .002<z.real<5])
                whole.append(row);(out/'continuation.json').write_text(json.dumps(whole,indent=1)+'\n')
                print('CLOSED_ECCENTRIC_MODE_PENCIL',json.dumps(dict(balanced=balanced,order=order,
                    horizontal=Lh,roots=[{k:y for k,y in z.items() if k not in ['outer_normalized_coefficients','actual_pole_velocity']} for z in rows],
                    omitted_real=row['other_real'])),flush=True)


def high_or_low(balanced):
    return .125 if balanced else .25


if __name__=='__main__':run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
