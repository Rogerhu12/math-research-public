"""Fit one new common radial metric directly to the two physical axis traces.

The complete non-round spindle end is restored. Only its height and radial
origin may shift. At every axis station the meridional and angular shape
curvatures obey the *same* K=-p_tt/p. This program does not extend the two
meridians to a closed isometric surface or certify their reach.
"""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import time
import traceback

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.interpolate import BSpline, CubicSpline
from scipy.optimize import least_squares, linprog


R = .31
LOW = .21
CURVE = np.array([1/R, LOW])
SMOOTH = .04
HIGH_HALF = (1-LOW)*np.pi/(2*(1/R-LOW))
H0 = .01
DIAM = 3.08
LIMIT = 10/DIAM
P_END_GRAD = -np.cos(.18)
BREAK = np.array([0., .43, .68, 1.])
END_BETA = -np.pi/2+.18
L_BASIS = 13
G_BASIS = 9


def step(x):
    x = np.clip(x,0,1)
    return x**4*(35+x*(-84+x*(70-20*x)))


def step_d(x):
    return 140*np.clip(x,0,1)**3*(1-np.clip(x,0,1))**3


def norm_rows(a):
    return np.linalg.norm(a,axis=-1)


class Grid:
    """Gauss integrals with a separate primitive ending at every station."""
    def __init__(self, ends, order):
        self.ends = np.unique(ends)
        z,w = leggauss(order)
        self.weights = np.diff(self.ends)[:,None]*w[None,:]/2
        points = (self.ends[:-1,None]+self.ends[1:,None])/2+np.diff(self.ends)[:,None]*z/2
        self.values = np.r_[self.ends,points.ravel()]
        self.nn = len(self.ends)
        active = self.values[self.nn:].reshape(-1,order)
        # Partial primitive from the cell's left edge to each interior Gauss node.
        from numpy.polynomial import Legendre
        polys = np.column_stack([Legendre.basis(k)(z) for k in range(order)])
        integ = np.column_stack([Legendre.basis(k).integ(lbnd=-1)(z) for k in range(order)])
        self.partial = np.linalg.solve(polys.T,integ.T).T
        self.half = np.diff(self.ends)/2
        if np.any(np.diff(active,axis=1)<=0): raise ValueError("Degenerate quadrature")

    def int(self, array):
        vector = array.ndim==1
        a = array[:,None] if vector else array
        val = a[self.nn:].reshape(len(self.half),len(self.partial),-1)
        increments = np.einsum("ij,ijk->ik",self.weights,val)
        full = np.vstack([np.zeros((1,a.shape[1])),np.cumsum(increments,axis=0)])
        inner = full[:-1,None,:]+self.half[:,None,None]*np.einsum("ij,hjk->hik",self.partial,val)
        result = np.vstack([full,inner.reshape(-1,a.shape[1])])
        return result[:,0] if vector else result


def spline_count(x, count):
    knots = np.r_[[0.]*4,np.linspace(0,1,count-2)[1:-1],[1.]*4]
    return BSpline.design_matrix(x,knots,3).toarray()


def waist(order):
    q,w = leggauss(order)
    scale = w@np.exp(-1/(1-q*q))
    bounds = [0,HIGH_HALF-SMOOTH,HIGH_HALF+SMOOTH,np.pi/2]
    total = np.zeros(2)
    for lo,hi in zip(bounds,bounds[1:]):
        stations = (lo+hi+(hi-lo)*q)/2
        angle = []
        for u in stations:
            split = np.unique(np.clip([-1,(u-HIGH_HALF)/SMOOTH,1],-1,1))
            value = 0.
            for a,b in zip(split,split[1:]):
                v = (a+b+(b-a)*q)/2
                z = u-SMOOTH*v
                turn = LOW*z+(CURVE[0]-LOW)*np.clip(z,-HIGH_HALF,HIGH_HALF)
                value += (b-a)/2*(w@(np.exp(-1/(1-v*v))*turn))
            angle.append(value/scale)
        total += (hi-lo)/2*(w@np.column_stack([np.sin(angle),np.cos(angle)]))
    return total


def true_outer(root,spec):
    path = root/spec["name"]
    if len(path.read_bytes())!=spec["bytes"] or sha256(path.read_bytes()).hexdigest()!=spec["sha256"]:
        raise ValueError("The physical spindle end does not match the saved input")
    with np.load(path,allow_pickle=False) as f:
        out = {k:f[k].copy() for k in ("u","t","p","sigma","pole","X","e","Xt","N","shape","Xu","Xtt","Xtu","Xuu")}
    u=out["u"];j=np.array([0,len(u)//4])
    if len(u)%4 or abs(u[j[1]]-np.pi/2)>1e-14 or abs(float(out["sigma"])-.19)>5e-12:
        raise ValueError("Real axes, azimuth sampling or spindle input changed")
    e=out["e"][j];t=out["Xt"][j];X=out["X"][j];sh=out["shape"][j];unit=np.array([[0.,1.,0.],[-1.,0.,0.]])
    plane=np.array([1,0]);d=np.array([0,1])
    if max(abs(X[d,plane]).max(),abs(t[d,plane]).max(),abs(e-unit).max(),abs(sh[:,1:]).max())>3e-8:
        raise ValueError("Restored true flat axes do not have their asserted alignment and two zeros")
    modes=np.fft.fftfreq(len(u))*len(u)
    modes[len(u)//2]=0
    mu=np.fft.ifft(1j*modes*np.fft.fft(out["shape"][:,1])).real[j]
    p=float(out["p"]);a0=p*sh[:,0];c0=np.sqrt(1-P_END_GRAD**2)
    gain_t=-c0*mu/a0**2
    gain_tt=-2*P_END_GRAD*gain_t/p
    qq,ww=leggauss(32);sp=1/np.sqrt(1+.19)
    disk_high=float(.05*(ww@np.sqrt(1-sp*sp*np.sin(.05*(qq+1))**2)))
    return out,dict(gain_t=gain_t,gain_tt=gain_tt,disk_high=disk_high,radius=X[d,d],z=X[:,2],angle=np.arctan2(t[d,d],t[:,2]),ell=sh[:,0],p=float(out["p"]),oldH=float(out["pole"]),old_t=float(out["t"]))


def negative_base(grid):
    x=grid.values;e=.09
    h=np.clip((x-e/2)/(e/2),0,1)
    law=np.where(x<e,(1-step(h))*(x/e)**2+step(h),np.where(x<1-e,1.,1-step((x-1+e)/e)))
    prim=grid.int(law);norm=prim[grid.nn-1]
    gate=step((x-e/2)/(e/2))
    return prim/norm,law/norm,gate,step_d((x-e/2)/(e/2))/(e/2)


def negative(grid,base,T,peak,widths):
    f,fx,gate,gx=base;u=peak*f;ux=peak*fx
    v=LOW*(u+gate*(np.sin(u)-u))
    vx=LOW*((1+gate*(np.cos(u)-1))*ux+gx*(np.sin(u)-u))
    if min(vx)<-1e-9:raise ValueError("Negative inlet lost its sign")
    p=1+T*grid.int(v)
    den=np.sqrt(CURVE[None,:]**2-v[:,None]**2)
    angle=np.arcsin(v[:,None]/CURVE)
    rad=widths[None,:]+(p[:,None]-1)/CURVE
    z=H0+T*grid.int(np.cos(angle))
    n=-vx[:,None]/(T*den)
    ell=den/p[:,None]
    front=grid.int(np.sqrt(np.maximum(0,T*vx/p))[:,None]/den)
    fronts=np.array([HIGH_HALF-SMOOTH,np.pi/2-HIGH_HALF-SMOOTH])-front[grid.nn-1]
    return dict(p=p,v=v,angle=angle,rad=rad,z=z,n=n,ell=ell,front=front,front_margin=fronts,
                t=T*grid.values,refz=H0+T*grid.int(np.sqrt(1-v*v)),refn=-vx/(T*np.sqrt(1-v*v)))


def directions(n):
    i=np.arange(n);z=(i+.5)*2/n-1
    a=2*np.pi*i/((1+np.sqrt(5))/2)
    hor=np.sqrt(1-z*z)
    dirs=np.vstack([np.column_stack((hor*np.cos(a),hor*np.sin(a),z)),np.eye(3),-np.eye(3),
                    np.array([[-1,1,0],[-1,1,1],[-1,1,-1],[-1,0,1],[0,1,-1]])])
    return dirs/norm_rows(dirs)[:,None]


def latitude(rad,z,p,v,dirs):
    """Upper support from both physical end tangents of the quarter latitude."""
    d=np.column_stack((-rad[:,0],rad[:,1],z[:,1]-z[:,0]))
    L=np.pi*p/2
    k=np.sqrt(LIMIT**2+(v/p)**2)
    all_dirs=np.broadcast_to(dirs,(len(p),len(dirs),3))
    unit=d/np.maximum(norm_rows(d),1e-12)[:,None]
    full=np.concatenate([all_dirs,unit[:,None,:]],axis=1)
    a=np.arccos(np.clip(full[:,:,1],-1,1));b=np.arccos(np.clip(-full[:,:,0],-1,1))
    ell=L[:,None];curv=k[:,None]
    reach=ell-(a+b-np.sin(a)-np.sin(b))/curv
    clipped=(np.sin(a)+np.sin(b)-2*np.sin((a+b-curv*ell)/2))/curv
    # |a-b|<=π/2 from the quarter-circle pair of end tangents.
    # Curvature cost kL is >=π/2 in a feasible latitude.
    bound=np.where(a+b<=curv*ell,reach,clipped)
    return np.min(bound-np.einsum("ij,ikj->ik",d,full),axis=1),L-norm_rows(d),k*L-np.pi/2


def signed_to_disk(neg,inside,T,peak,H,target,old_outer_time):
    # The signed direction that ruled out the old material and the whole
    # angular support from both known tangents of each physical meridian.
    oldB=1.93
    s=1/np.sqrt(1+.19);r=.10;wq,w=leggauss(36)
    true_rad=np.array([r/2*(w@np.sqrt(1-s*s*np.sin((wq+1)*r/2)**2)),s*np.sin(r/s)])
    true_z=H-s*(1-np.cos(np.array([r,r/s])))
    true_a=np.array([-np.arccos(s*np.sin(r)),r/s-np.pi/2])
    rr=np.vstack([neg["rad"],inside["rad"]]);zz=np.vstack([neg["z"],inside["z"]])
    aa=np.vstack([neg["angle"],inside["angle"]])
    times=np.r_[neg["t"],inside["t"]]
    L=(inside["t"][-1]+oldB-old_outer_time)-times
    angles=np.unique(np.r_[np.linspace(-np.pi,np.pi,145),-np.pi/3,-np.pi/2])
    dx=true_rad-rr;dz=true_z-zz
    results=[]
    for i in range(2):
        a=np.arccos(np.clip(np.cos(aa[:,i,None]-angles[None,:]),-1,1))
        b=np.arccos(np.clip(np.cos(true_a[i]-angles),-1,1))[None,:]
        bell=L[:,None];k=LIMIT
        separated=bell-(a+b-np.sin(a)-np.sin(b))/k
        touching=(np.sin(a)+np.sin(b)-2*np.sin((a+b-k*bell)/2))/k
        # If kL<|a-b| the two end tangents themselves already fail a
        # necessary turn test. Integrate just the dominant endpoint cone.
        lone=np.maximum(a,b)
        one=(np.sin(lone)-np.sin(np.maximum(0,lone-k*bell)))/k+np.maximum(0,bell-lone/k)
        upper=np.where(k*bell<abs(a-b),one,np.where(k*bell>=a+b,separated,touching))
        slack=upper-dx[:,i,None]*np.sin(angles)-dz[:,i,None]*np.cos(angles)
        ij=np.unravel_index(np.argmin(slack),slack.shape);jneg=len(neg["t"])-1
        results.append(dict(worst=float(slack[ij]),at_t=float(times[ij[0]]),direction=float(angles[ij[1]]),
            negative_turn_outlet_in_old_diagonal=float(slack[jneg,np.argmin(abs(angles+np.pi/3))]),
            negative_turn_outlet_inward_horizontal=float(slack[jneg,np.argmin(abs(angles+np.pi/2))]),
            minimum_endpoint_turn_margin=float(np.min(k*L-np.arccos(np.clip(np.cos(aa[:,i]-true_a[i]),-1,1))))))
    return results


class Axes:
    def __init__(self,target,panels,order,ndirs):
        self.target=target;self.ndirs=ndirs;self.dirs=directions(ndirs)
        fixed=np.r_[BREAK,.055,.945,np.linspace(0,1,L_BASIS-2),np.linspace(0,1,G_BASIS-2)]
        self.grid=Grid(np.r_[np.linspace(0,1,panels+1),fixed],order)
        self.neg=Grid(np.r_[[0,.045,.09,.91,1],np.linspace(0,1,max(12,panels//2)+1)],order)
        self.nb=negative_base(self.neg)
        self.widths=waist(max(36,min(112,6*order)))
        x=self.grid.values
        w0=1-step(x/.055);w1=step((x-.945)/.055)
        self.BL=(1-w1)[:,None]*spline_count(x,L_BASIS)
        self.B0=1.25*w1
        self.BG=(1-w0-w1)[:,None]*spline_count(x,G_BASIS)
        self.BG[:,0]+=w0;self.BG[:,-1]+=w1
        dt=1.25*(x-1)
        self.gain_add=w1[:,None]*(dt[:,None]*target["gain_t"]+.5*dt[:,None]**2*target["gain_tt"])
        x=self.grid.values;piece=np.minimum(np.searchsorted(BREAK[1:],x,side="right"),2)
        local=(x-BREAK[piece])/(BREAK[piece+1]-BREAK[piece])
        self.piece=piece;self.s=step(local);self.sx=step_d(local)/(BREAK[piece+1]-BREAK[piece])

    def material(self,par,all_reads=False):
        T,peak,wiggle,H=par[:4];ng=self.neg;gr=self.grid;E=gr.nn-1;nn=ng.nn-1
        neg=negative(ng,self.nb,T,peak,self.widths);a=neg["angle"][nn]
        beta0=np.arcsin(neg["v"][nn]);bc=np.array([beta0,-.62,-.62+wiggle,END_BETA])
        beta=bc[self.piece]+self.s*np.diff(bc)[self.piece];bx=self.sx*np.diff(bc)[self.piece]
        v=np.sin(beta);cv=np.cos(beta);tar=self.target
        G=np.vstack([np.cos(beta0)/np.sqrt(CURVE**2-neg["v"][nn]**2),
                     par[4:4+2*(G_BASIS-2)].reshape(2,-1).T,
                     np.cos(END_BETA)/(tar["p"]*tar["ell"])])
        g=self.BG@G+self.gain_add
        speed=self.BL@par[-L_BASIS:]+self.B0
        angle=a+gr.int(g*bx[:,None])
        sn=np.sin(angle);cs=np.cos(angle)
        p=neg["p"][nn]+gr.int(speed*v)
        rad=neg["rad"][nn]+gr.int(speed[:,None]*sn)
        z=neg["z"][nn]+gr.int(speed[:,None]*cs)
        refz=neg["refz"][nn]+gr.int(speed*cv)
        safe=np.maximum(p,.07)
        g_safe=np.where(abs(g)<1e-7,np.where(g<0,-1e-7,1e-7),g)
        ell=cv[:,None]/(safe[:,None]*g_safe)
        n=-g*bx[:,None]/speed[:,None]
        refn=-bx/speed;refell=cv/safe
        targetZ=tar["z"]+H-tar["oldH"]
        eq=np.r_[angle[E]-tar["angle"],p[E]-tar["p"],rad[E]-tar["radius"],z[E]-targetZ]
        ngid=np.arange(ng.nn);gid=np.arange(gr.nn)
        def shared(radius,height,P,V,I):
            lat,gap,turn=latitude(radius[I],height[I],P[I],V[I],self.dirs)
            return dict(latitude=lat,quarter_gap=gap,quarter_turn=turn,
                enclosing=.5*DIAM-np.sqrt(radius[I]**2+height[I]**2).max(axis=1),
                positive_radius=np.min(radius[I],axis=1))
        margins=shared(rad,z,safe,v,gid);negm=shared(neg["rad"],neg["z"],neg["p"],neg["v"],ngid)
        margins.update(p=p[gid]-.07,gain=np.min(g[gid],axis=1)-.04,shape=LIMIT-np.maximum(np.max(abs(n[gid]),axis=1),np.max(abs(ell[gid]),axis=1)),
            reference_shape=LIMIT-np.maximum(abs(refn[gid]),refell[gid]),reference_ball=.5*DIAM-np.hypot(p[gid],refz[gid]))
        negm.update(shape=LIMIT-np.maximum(np.max(abs(neg["n"][ngid]),axis=1),np.max(neg["ell"][ngid],axis=1)),
                    reference_ball=.5*DIAM-np.hypot(neg["p"][ngid],neg["refz"][ngid]),
                    fronts=neg["front_margin"],reference_shape=LIMIT-np.maximum(abs(neg["refn"][ngid]),
                       np.sqrt(1-neg["v"][ngid]**2)/neg["p"][ngid]))
        # Consume the physical long-axis exclusion directly while selecting a material.
        diskZ=H-(1-np.cos(.10))/np.sqrt(1+.19)
        remaining=gr.int(speed)[E]+1.93-tar["old_t"]
        d0=tar["disk_high"]-neg["rad"][nn,0];d1=diskZ-neg["z"][nn,0]
        wa=np.array([-np.pi/3,-np.pi/2]);alpha=np.arccos(np.clip(np.cos(a[0]-wa),-1,1))
        signed_max=remaining-(alpha-np.sin(alpha))/LIMIT
        short=remaining<alpha/LIMIT
        signed_max[short]=(np.sin(alpha[short])-np.sin(alpha[short]-LIMIT*remaining))/LIMIT
        negm["signed_long_axis_to_disk"]=signed_max-np.sin(wa)*d0-np.cos(wa)*d1
        residual=[50*eq]
        for m in (margins,negm):
            for name,vals in m.items():
                pad={"latitude":.001,"quarter_gap":.002,"p":.005,"shape":.004,"enclosing":.002,"fronts":.002}.get(name,0.)
                residual.append(7*np.minimum(vals-pad,0.)/np.sqrt(max(1,len(vals)/5)))
        if not all_reads:return np.concatenate(residual)
        x=gr.values[gid];t=T+gr.int(speed)[gid]
        wanted=dict(angle=tar["angle"],radius=tar["radius"],height=targetZ)
        cross=np.array([0,1])
        def E3(A,vertical):
            data=np.zeros((len(A),2,3))
            data[:,cross,cross]=A;data[:,:,2]=vertical
            return data
        pos=E3(rad[gid],z[gid]);tangent=E3(sn[gid],cs[gid]);normal=E3(-cs[gid],sn[gid])
        e=np.broadcast_to(np.array([[0.,1.,0.],[-1.,0.,0.]]),pos.shape)
        Xtu=v[gid,None,None]*e
        Xuu=-(p[gid]*v[gid])[:,None,None]*tangent+p[gid,None,None]**2*ell[gid,:,None]*normal
        curv=n[gid,:,None]*normal
        axes=dict(x=x,t=t,p=p[gid],v=v[gid],beta=beta[gid],beta_x=bx[gid],lambda_xclock=speed[gid],
            theta=angle[gid],g=g[gid],outer_transported_gain_t=tar["gain_t"],outer_transported_gain_tt=tar["gain_tt"],ell=ell[gid],n=n[gid],X=pos,Xt=tangent,N=normal,e=e,
            Xu=p[gid,None,None]*e,Xtt=curv,Xtu=Xtu,Xuu=Xuu,
            negative_t=neg["t"][ngid],negative_rad=neg["rad"][ngid],negative_z=neg["z"][ngid],
            negative_angle=neg["angle"][ngid],negative_ell=neg["ell"][ngid],negative_n=neg["n"][ngid],
            negative_p=neg["p"][ngid],negative_v=neg["v"][ngid],negative_front=neg["front"][ngid],
            reference_z=refz[gid])
        report=dict(eq=eq.tolist(),endpoint_angle_radial_radius_height_max=float(np.max(abs(eq))),
            positive_margins={k:float(np.min(a)) for k,a in margins.items()},
            negative_margins={k:float(np.min(a)) for k,a in negm.items()},
            changed_t_of_true_positive_end=float(t[-1]),waist_halfwidths=self.widths.tolist(),
            high_low_trace_end=[angle[E].tolist(),rad[E].tolist(),z[E].tolist()],
            actual_targets={k:np.asarray(vv).tolist() for k,vv in wanted.items()},
            active_reference_section_sampled_diameter_ball=float(2*max(np.max(np.hypot(p[gid],refz[gid])),np.max(np.hypot(neg["p"],neg["refz"])))),
            retained_interval_gauss_error=float(np.max(abs(ell[gid]*n[gid]+(cv*bx/(safe*speed))[gid,None]))),
            meridian_n_peak=float(max(np.max(abs(n[gid])),np.max(abs(neg["n"][ngid])))),
            quarter_witness_directions=self.ndirs+12,minimum_lifted_clock=float(min(speed)),
            sampled_axis_constraints_pass=bool(np.max(abs(eq))<2e-7 and all(np.min(aa)>=-5e-8 for group in (margins,negm) for aa in group.values())))
        deriv=CubicSpline(x,pos,axis=0)
        vel=deriv(x,1)/speed[gid,None,None]
        ax=(deriv(x,2)-CubicSpline(x,speed[gid])(x,1)[:,None,None]*vel)/speed[gid,None,None]**2
        report["independent_position_meridian_derivatives"]=[float(np.max(norm_rows(vel-tangent))),float(np.max(norm_rows(ax-curv)))]
        report["directed_curvature_support_to_single_disk"]=signed_to_disk(
            {k:neg[k][ngid] for k in ("rad","z","angle","t")},dict(rad=rad[gid],z=z[gid],angle=angle[gid],t=t),
            T,peak,H,tar,tar["old_t"])
        report["negative_peak_angle"]=float(peak);report["actual_first_turn_time"]=float(T)
        report["negative_biregular_fan_estimate"]=neg["front_margin"].tolist()
        report["sampled_axis_constraints_pass"] = bool(report["sampled_axis_constraints_pass"] and all(
            row["worst"]>=-5e-8 and row["minimum_endpoint_turn_margin"]>=-5e-8 for row in report["directed_curvature_support_to_single_disk"]))
        return np.concatenate(residual),axes,report


def settings():
    mid=G_BASIS-2
    initial=np.r_[.29,.63,-.16,1.09,np.linspace(2.8,.47,mid),np.linspace(.55,2.9,mid),np.full(L_BASIS,1.27)]
    lower=np.r_[.16,.33,-.54,1.00,np.full(2*mid,.13),np.full(L_BASIS,.08)]
    upper=np.r_[.405,.98,.52,1.23,np.full(2*mid,5.0),np.full(L_BASIS,3.8)]
    return initial,lower,upper


def polish_clock(model,par):
    """One held-gain LP, positioning both axes and the radial metric on a single clock.
    Enclosing-ball polygons and latitude gates are independently checked after this LP.
    """
    T,peak,wiggle,H=par[:4];ng=model.neg;gr=model.grid;end=gr.nn-1
    neg=negative(ng,model.nb,T,peak,model.widths);j=ng.nn-1;tar=model.target
    b0=np.arcsin(neg["v"][j]);bs=np.array([b0,-.62,-.62+wiggle,END_BETA])
    beta=bs[model.piece]+model.s*np.diff(bs)[model.piece];v=np.sin(beta);bx=model.sx*np.diff(bs)[model.piece]
    g0=np.cos(b0)/np.sqrt(CURVE**2-neg["v"][j]**2)
    gs=np.vstack([g0,par[4:-L_BASIS].reshape(2,-1).T,np.cos(END_BETA)/(tar["p"]*tar["ell"])])
    # Each terminal tangent is one exactly linear moment in its *own* gain.
    # Correct the true clamped angle before the independent position clock.
    GI=G_BASIS-2;mom=gr.int(model.BG*bx[:,None])[end];addmom=gr.int(model.gain_add*bx[:,None])[end]
    changes=[];updated=par.copy()
    for i in range(2):
        old=gs[1:-1,i].copy();want=tar["angle"][i]-neg["angle"][j,i]-mom@gs[:,i]-addmom[i]
        eye=np.eye(GI);ones=np.ones((GI,1))
        fix=linprog(np.r_[np.zeros(GI),1.],A_ub=np.vstack([np.c_[eye,-ones],np.c_[-eye,-ones]]),
                    b_ub=np.zeros(2*GI),A_eq=[np.r_[mom[1:-1],0.]],b_eq=[want],
                    bounds=[(.13-q,5.-q) for q in old]+[(0,None)],method="highs")
        if not fix.success:return par,dict(status="uncorrected tangent: "+fix.message)
        gs[1:-1,i]+=fix.x[:GI];updated[4+i*GI:4+(i+1)*GI]=gs[1:-1,i];changes.append(float(fix.fun))
    G=model.BG@gs+model.gain_add
    if np.min(G)<=.04:return par,dict(status="corrected axis gain reaches the prescribed positive floor",tangent_proposed=changes)
    theta=neg["angle"][j]+gr.int(G*bx[:,None])
    BL=model.BL
    factors=(v,np.sin(theta[:,0]),np.sin(theta[:,1]),np.cos(theta[:,0]),np.cos(theta[:,1]))
    mats=[gr.int(BL*f[:,None]) for f in factors]
    offsets=[gr.int(model.B0*f) for f in factors]
    A=np.column_stack([m[end] for m in mats]).T
    # variables: spline densities, H, absolute max clock move. The two tangent
    # moments are unchanged by this correction. Include exact rim height coupling.
    eq=np.c_[A,[0,0,0,-1,-1],np.zeros(5)]
    rhs=np.r_[tar["p"]-neg["p"][j],tar["radius"]-neg["rad"][j],tar["z"]-tar["oldH"]-neg["z"][j]]-np.array([x[end] for x in offsets])
    N=L_BASIS;rows=[];bounds=[]
    def upper(M,b,h=0,q=0):
        rows.append(np.c_[M,np.broadcast_to(h,len(M)),np.broadcast_to(q,len(M))]);bounds.append(np.broadcast_to(b,len(M)))
    I=np.eye(N);coef=par[-N:]
    upper(I,coef,q=-1);upper(-I,-coef,q=-1)
    step=np.linspace(0,gr.nn-1,min(75,gr.nn),dtype=int)
    cap=LIMIT-.003
    lower_speed=np.abs(bx)*np.maximum(np.max(G,axis=1),1.)/cap
    lower_p=np.cos(beta)/cap*np.maximum(np.max(1/G,axis=1),1.)
    upper(-BL[step],model.B0[step]-lower_speed[step]);upper(-mats[0][step],neg["p"][j]+offsets[0][step]-lower_p[step])
    for k in range(2):
        for alpha in np.arange(13)*np.pi/24:
            cs,sn=np.cos(alpha),np.sin(alpha)
            upper(cs*mats[1+k][step]+sn*mats[3+k][step],.5*DIAM-.001-cs*(neg["rad"][j,k]+offsets[1+k][step])-sn*(neg["z"][j,k]+offsets[3+k][step]))
    ans=linprog(np.r_[np.zeros(N+1),1],A_ub=np.vstack(rows),b_ub=np.concatenate(bounds),A_eq=eq,b_eq=rhs,
        bounds=[(.08,3.8)]*N+[(1.,1.23),(0,None)],method="highs")
    if not ans.success:return par,dict(status=ans.message,tangent_proposed=changes)
    q=updated;q[-N:]=ans.x[:N];q[3]=ans.x[N]
    return q,dict(status=ans.message,maximum_clock_coefficient_change=float(ans.fun),tangent_coefficient_changes=changes,
                  matrix_rank=int(np.linalg.matrix_rank(A)),equality_residual=float(np.max(abs(eq@ans.x-rhs))))


def save_npz(out,name,**data):
    file=out/name;tmp=out/(file.stem+".partial.npz")
    np.savez_compressed(tmp,**data);tmp.replace(file)
    return dict(name=name,bytes=file.stat().st_size,sha256=sha256(file.read_bytes()).hexdigest())


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for k in ("config","data","out"):parser.add_argument("--"+k,type=Path,required=True)
    args=parser.parse_args();cfg=json.loads(args.config.read_bytes());out=args.out;out.mkdir(exist_ok=True,parents=True)
    tic=time.perf_counter_ns();doc=dict(status="entered",levels=[],source_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
        closed_surface_verified=False,repeated_positive_end_integrations=0,old_BVP_refits=0)
    def save():
        doc["elapsed_ns"]=time.perf_counter_ns()-tic
        f=out/"partial.json";f.write_text(json.dumps(doc,allow_nan=False)+"\n");f.replace(out/"summary.json")
    save()
    try:
        spec=cfg["parents"]["positive"];root=args.data/"positive"
        if sha256((root/"summary.json").read_bytes()).hexdigest()!=spec["summary_sha256"]:raise ValueError("Positive parent identity changed")
        outer,tar=true_outer(root,spec["files"][0]);par,lower,upper=settings()
        rp=spec["files"][1];rp_file=root/rp["name"]
        if rp_file.stat().st_size!=rp["bytes"] or sha256(rp_file.read_bytes()).hexdigest()!=rp["sha256"]:raise ValueError("Frozen positive ramp changed")
        with np.load(rp_file,allow_pickle=False) as src:
            fixed_ramp_X=src["X"].copy()
        doc["target_parent"]=spec;doc["actual_end"]={k:np.asarray(v).tolist() for k,v in tar.items()}
        doc["material_parameters"]={"waist_R":R,"waist_b":LOW,"waist_smoothing":SMOOTH,"waist_halfheight":H0,
             "positive_beta_knots":BREAK.tolist(),"single_intermediate_beta":-.62,"final_slope":P_END_GRAD,
             "curvature_design":LIMIT,"diameter_design":DIAM,"control_layout":"T, peak(low negative angle), beta excursion, pole height, two 7-interior gains, 13 clock B-splines"}
        save()
        for ix,level in enumerate(cfg["levels"]):
            model=Axes(tar,level["panels"],level["quadrature"],level["directions"]);read=dict(settings=level)
            doc["levels"].append(read);save()
            calls=level["evaluations"]
            if calls:
                def fun(q):return model.material(q)
                fit=least_squares(fun,par,bounds=(lower,upper),max_nfev=calls,x_scale="jac",ftol=5e-12,xtol=5e-12,gtol=3e-11)
                par=fit.x
                read["fit"]=dict(nfev=int(fit.nfev),cost=float(fit.cost),status=fit.message)
                # Preserve the actually accepted nonlinear search even if the independent clock solve fails.
                read["accepted_fit_checkpoint"]=save_npz(out,f"nonlinear-state-{ix}.npz",controls=par);save()
                trial,read["clock_LP"]=polish_clock(model,par)
                if np.max(abs(trial-par))>0:
                    old=model.material(par,True)[2];new=model.material(trial,True)[2]
                    def key(r):
                        def lack(m):return max(0,-min(m.values()))
                        return max(r["endpoint_angle_radial_radius_height_max"],lack(r["positive_margins"]),lack(r["negative_margins"]),max(-z["worst"] for z in r["directed_curvature_support_to_single_disk"]))
                    read["clock_LP"].update(previous_physical_maximum=key(old),proposed_physical_maximum=key(new))
                    if key(new)<=key(old)+5e-10:par=trial;read["clock_LP"]["accepted"]=True
                    else:read["clock_LP"]["accepted"]=False
            res,axes,physical=model.material(par,True)
            shift=par[3]-tar["oldH"];shiftvec=np.array([0.,0.,shift])
            physical["known_positive_end_sampled_ball_radius"]=float(max(np.max(norm_rows(fixed_ramp_X+shiftvec)),
                np.max(norm_rows(outer["X"]+shiftvec)),np.hypot(.16*np.sqrt(2),par[3])))
            # The unintegrated flat is ruled by straight segments between these
            # two saved boundary rings. The analytic disk estimate here uses
            # horizontal component magnitudes <=.16 and z<=H on radius <=.16.
            physical["sampled_axis_constraints_pass"]=bool(physical["sampled_axis_constraints_pass"] and
                physical["known_positive_end_sampled_ball_radius"]<DIAM/2+5e-8)
            read["physical"]=physical;read["controls"]=par.tolist()
            shift=par[3]-tar["oldH"]
            outer_mat={("preserved_outer_"+k):v for k,v in outer.items()}
            newX=outer["X"].copy();newX[:,2]+=shift
            outer_mat["new_outer_X"]=newX
            outer_mat["new_outer_t"]=np.array(axes["t"][-1])
            read["checkpoint"]=save_npz(out,f"one-shared-axis-material-{ix}.npz",controls=par,**axes,**outer_mat)
            save();print("TRUE_MIRROR_MATERIAL",json.dumps(read),flush=True)
        doc["status"]="completed one shared axial material experiment with fixed final coefficients";save()
    except Exception as exc:
        doc.update(status="partial",error=repr(exc),traceback=traceback.format_exc());save();raise


if __name__=="__main__":
    main()
