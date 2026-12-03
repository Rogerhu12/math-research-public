"""Design one meridian for registered hairpin axes and a true shallow spherical outlet."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import time
import traceback

import numpy as np
from scipy.integrate import cumulative_simpson
from scipy.interpolate import BSpline
from scipy.optimize import brentq, least_squares
from scipy.special import roots_legendre


def load_module(path):
    spec = importlib.util.spec_from_file_location("broad_inlet", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def primitive(f, x):
    # scipy.integrate builds real work arrays; perform the linear rule on both parts.
    result = cumulative_simpson(f.real, x=x, axis=0, initial=0)
    if np.iscomplexobj(f):
        result = result + 1j*cumulative_simpson(f.imag, x=x, axis=0, initial=0)
    return result


def step(z):
    z = np.clip(z, 0, 1)
    return z**3*(10-15*z+6*z*z)


def dstep(z):
    z = np.clip(z, 0, 1)
    return 30*z*z*(1-z)**2


def ddstep(z):
    q=np.clip(z,0.,1.)
    return 60*q*(1-q)*(1-2*q)


def basis(x, count, derivative=0):
    # Quintic radial splines. Omission of the first and last three functions
    # gives zero value, first derivative, and second derivative at both ends.
    total = count+6
    breaks = np.linspace(0, 1, total-4)
    knots = np.r_[np.zeros(5), breaks, np.ones(5)]
    return BSpline(knots, np.eye(total), 5)(x, nu=derivative)[:,3:-3]


def hinge(v):
    return np.where(v.real>0, v, 0*v)


def ab(v):
    return np.where(v.real>=0, v, -v)


def high(v, floor):
    return np.where(v.real>=floor, v, 0*v+floor)


def identity(path):
    return dict(file=path.name, bytes=path.stat().st_size,
                sha256=hashlib.sha256(path.read_bytes()).hexdigest())


class Inlet:
    def __init__(self, original, phases, widths):
        self.R = original.R
        self.phases = phases
        self.radii, self.k, self.area, self.arc_means = [], [], [], []
        self.widths = np.asarray(widths)
        for phase in phases:
            w = original.Waist(phase)
            axes = np.array([0., np.pi/2])
            _, xy, curv = w.material(axes)
            self.radii.extend([xy[0,0],xy[1,1]])
            self.k.extend(curv)
            self.area.append(w.area)
            def turn(u):
                quadrant = np.floor(u/(np.pi/2)).astype(int)
                delta = u - quadrant*np.pi/2
                reflected = np.where(quadrant%2==0,delta,np.pi/2-delta)
                part = w.sol.sol(original.R*reflected)[0]
                return quadrant*np.pi/2+np.where(quadrant%2==0,part,np.pi/2-part)
            starts=np.unique(np.r_[np.arange(512)*np.pi/512,np.array(w.cuts)/original.R])
            self.arc_means.append([np.min((turn(starts+h)-turn(starts))/h)
                                   for h in self.widths])
        self.radii=np.array(self.radii)
        self.k=np.array(self.k)
        self.area=np.array(self.area)
        self.arc_means=np.array(self.arc_means)


class Clock:
    def __init__(self, inlet, opt, n):
        self.opt,self.inlet=opt,inlet
        self.x=np.linspace(0.,1.,n)
        self.phase_count=len(inlet.phases)
        self.na=2*self.phase_count
        self.nb,self.ng,self.ny=opt["beta_controls"],opt["axis_controls"],opt["normal_controls"]
        self.B,self.Bx=basis(self.x,self.nb),basis(self.x,self.nb,1)
        self.G=basis(self.x,self.ng)
        self.Y,self.Yx=basis(self.x,self.ny),basis(self.x,self.ny,1)
        self.R=inlet.R
        self.cap_radius=opt["cap_sphere_radius"]
        self.rim=opt["cap_rim_radius"]
        self.beta_end=np.arccos(self.rim/self.cap_radius)
        self.vend=np.sin(self.beta_end)
        self.rise=self.cap_radius*(1-self.vend)
        self.stem=opt["cylinder_half_length"]
        self.bound=opt["curvature_budget"]
        self.logg0=-np.log(inlet.R*inlet.k)
        self.labels=1+self.nb+self.na*self.ng+self.phase_count*self.ny
        # One and the same integration rule defines all numerical values of
        # the implicit scalar coefficients on the work and held grids.
        self.ql=opt["moment_order"]
        gl,gw=roots_legendre(self.ql)
        edges=np.unique(np.r_[0.,1.,.10,.84,.86,.98,.42,
                     *[np.linspace(0.,1.,c+2) for c in (self.nb,self.ng,self.ny)]])
        self.edges=edges
        lengths=np.diff(edges)
        self.qx=(edges[:-1,None]+lengths[:,None]*(1+gl[None,:])/2).ravel()
        self.qw=(lengths[:,None]*gw[None,:]/2).ravel()
        pol=np.polynomial.legendre
        integ=np.stack([pol.Legendre.basis(i).integ()(gl)-pol.Legendre.basis(i).integ()(-1)
                        for i in range(self.ql)],axis=1)
        self.partial=integ@np.linalg.inv(pol.legvander(gl,self.ql-1))
        self.qtables=self.tables(self.qx)
        self.xtables=self.tables(self.x)
        self.last_real=None

    def tables(self,x):
        endpoint=(x-.86)/.12;s=(x-.10)/.74
        rb=(x-1)*step(endpoint)/self.rim
        rbx=(step(endpoint)+(x-1)*dstep(endpoint)/.12)/self.rim
        rbxx=(2*dstep(endpoint)/.12+(x-1)*ddstep(endpoint)/.12**2)/self.rim
        S=np.arctanh(self.vend)*np.stack((step(s),dstep(s)/.74,ddstep(s)/.74**2))
        E=np.stack((rb,rbx,rbxx))
        win=64*x**3*(1-x)**3
        wx=192*x**2*(1-x)**2*(1-2*x)
        wxx=384*x*(1-x)*(1-2*x)**2-384*x**2*(1-x)**2
        return dict(x=x,S=S,E=E,B=np.stack([basis(x,self.nb,i) for i in range(3)]),
                    win=np.stack((win,wx,wxx)),G=basis(x,self.ng),g0=(1-step(x/.42))[:,None],
                    Y=basis(x,self.ny),Yx=basis(x,self.ny,1))

    def qprim(self,values):
        vals=values.reshape(-1,self.ql)
        increments=np.sum(self.qw.reshape(-1,self.ql)*vals,axis=1)
        before=np.r_[0,np.cumsum(increments)[:-1]]
        return (before[:,None]+.5*np.diff(self.edges)[:,None]*(vals@self.partial.T)).ravel()

    def meridian(self,tab,L,bc,zeta):
        b,bx,bxx=tab["S"]+L*tab["E"]+tab["B"]@bc+zeta*tab["win"]
        v=np.tanh(b)
        cb=1/np.cosh(b)
        beta=np.arcsin(v)
        bx1=cb*bx
        vx=cb**2*bx
        vxx=cb**2*(bxx-2*v*bx**2)
        return v,cb,beta,bx1,vx,vxx

    @staticmethod
    def root(function):
        lo,hi=-1.,1.
        for _ in range(24):
            if function(lo)<=0:break
            lo*=2
        for _ in range(24):
            if function(hi)>=0:break
            hi*=2
        return brentq(function,lo,hi,xtol=4e-14,rtol=4e-15)

    def lifts(self,z,L,bc,gc,yc):
        tab=self.qtables;w=self.qw;win=tab["win"][0]
        raw=tab["S"][0]+L*tab["E"][0]+tab["B"][0]@bc
        lg=tab["g0"]*self.logg0[None,:]+tab["G"]@gc
        if self.last_real is None or not np.array_equal(self.last_real,z.real):
            target=(self.R-self.rim)/L.real
            root=self.root(lambda q:w@np.tanh(raw.real+q*win)-target)
            _,_,_,bx,_,_=self.meridian(tab,L.real,bc.real,root)
            rates=[]
            for j in range(self.na):
                def eq(v):
                    return w@(bx*np.exp(np.clip(lg[:,j].real+v*bx*win,-700,650)))-self.beta_end
                rates.append(self.root(eq))
            self.last_real=z.real.copy();self.root_height=root;self.root_rates=np.array(rates)
        zeta=self.root_height
        if np.iscomplexobj(z):
            v=np.tanh(raw.real+zeta*win)
            zeta+=1j*(-(self.R-self.rim)*L.imag/L.real**2
                       -w@((1-v*v)*raw.imag))/(w@((1-v*v)*win))
        v,cb,beta,bx,vx,vxx=self.meridian(tab,L,bc,zeta)
        tilt=self.root_rates
        if np.iscomplexobj(z):
            gg=np.exp(lg.real+win[:,None]*bx[:,None].real*tilt)
            dden=w@((win*bx.real**2)[:,None]*gg)
            dnum=w@(gg*(bx.imag[:,None]+bx.real[:,None]*(lg.imag+
                            (win*bx.imag)[:,None]*tilt)))
            tilt=tilt-1j*dnum/dden
        p=self.R-L*self.qprim(v)
        vp=vx/L
        p_measured=p
        # Trials violating the separate p-positive gate only use a bounded
        # surrogate here. The original moment identities are checked again
        # with the measured p (without clipping) on both physical grids.
        p=high(p_measured,.08)
        K=vp/p
        # The two smooth corrections have independent moments: their
        # determinant is a positive weighted variance of K.
        t1=w@(p*win);t2=w@(vp*win);t3=w@(vp*K*win)
        mat=np.array([[t1,t2],[t2,t3]])*L
        given=tab["Y"]@yc
        desired=(self.inlet.area-np.pi*self.R**2)/(2*np.pi)
        rhs=np.stack((desired-L*(w@(p[:,None]*given)),-L*(w@(vp[:,None]*given))))
        coeff=np.linalg.solve(mat,rhs)
        return zeta,tilt,coeff,mat

    def seed(self):
        z=np.zeros(self.labels)
        z[0]=self.opt["initial_length"]
        x=self.x
        # Two distinct turn signs are available to every phase on the same clock.
        beta_bump=-.06*np.exp(-((x-.36)/.085)**2)+.20*np.exp(-((x-.59)/.16)**2)
        z[1:1+self.nb]=np.linalg.lstsq(self.B,beta_bump,rcond=None)[0]
        return z

    def controls(self,z):
        i=1+self.nb;j=i+self.na*self.ng
        return z[0], z[1:i],z[i:j].reshape(self.na,self.ng).T,z[j:].reshape(self.phase_count,self.ny).T

    def fields(self,z):
        L,bc,gc,yc=self.controls(z)
        x=self.x;I=lambda a:primitive(a,x)
        zeta,tilt,coeff,moment_matrix=self.lifts(z,L,bc,gc,yc)
        tab=self.xtables;win,wx,_=tab["win"]
        v,cb,beta,beta_x,vx,vxx=self.meridian(tab,L,bc,zeta)
        vp=vx/L
        p=self.R-L*I(v)
        safe_p=high(p,.08)
        K=vp/safe_p
        gain=np.exp(tab["g0"]*self.logg0[None,:]+tab["G"]@gc+
                    (win*beta_x)[:,None]*tilt)
        theta=I(beta_x[:,None]*gain)
        radial=self.inlet.radii[None,:]-L*I(np.sin(theta))
        height=self.stem+L*I(np.cos(theta))
        ell=cb[:,None]/(safe_p[:,None]*gain)
        normal=gain*beta_x[:,None]/L
        radius=np.sqrt(radial**2+height**2+1e-30)
        support=radial*np.cos(theta)+height*np.sin(theta)
        hpair=np.mean(height[-1].reshape(self.phase_count,2),axis=1)
        # Angle-dependent mean vertical normal and mean (trace S)*N_z.
        # Both equal their true end values. Three projected moments are tested
        # below. Only these scalar averages are represented, not a Gauss map.
        mean_y=v[:,None]+self.Y@yc+win[:,None]*(coeff[0]+K[:,None]*coeff[1])
        Kx=vxx/(L*safe_p)+vp*L*v/safe_p**2
        mean_y_x=vx[:,None]+self.Yx@yc+wx[:,None]*(coeff[0]+K[:,None]*coeff[1])+(win*Kx)[:,None]*coeff[1]
        mean_z=(cb/safe_p+beta_x/L)*v
        variance=2*I((cb*beta_x)[:,None]*(mean_y-v[:,None]))
        area_pay=2*np.pi*L*I(p[:,None]*mean_y)[-1]+np.pi*self.rim**2
        kn_pay=2*np.pi*I((cb*beta_x)[:,None]*mean_y)[-1]+np.pi*(1-self.vend**2)
        h_pay=2*np.pi*L*I(p*mean_z)[-1]+2*np.pi*self.rim**2/self.cap_radius
        tv=L*I(ab(v))
        # Absolute angular momentum flux from either genuine end.
        mmax=(self.bound-K/self.bound)/2
        m_int=L*I(high(mmax,0))
        forward_weak=[]
        for arc in self.inlet.arc_means:
            cand=(arc[None,:]+self.bound*tv[:,None]
                         +2*m_int[:,None]/self.inlet.widths[None,:])
            ix=np.argmin(cand.real,axis=1)
            forward_weak.append(cand[np.arange(len(x)),ix])
        forward_weak=np.array(forward_weak).T
        Jleft=1+self.bound*tv
        Jright=(self.rim/self.cap_radius)+self.bound*(tv[-1]-tv)
        # The modal trace estimate uses the same curved meridian from both ends.
        trace_envelope=L*I(safe_p*ab(v)*high(self.bound+K/self.bound,0))
        rt=(self.rim**2/self.cap_radius+trace_envelope[-1]-trace_envelope)/safe_p
        lt=(self.R+trace_envelope)/safe_p
        area_half=2*np.pi*(self.R*self.stem+L*I(p)[-1]+self.cap_radius*self.rise)
        return locals()

    def errors(self,z,details=False):
        f=self.fields(z); rows=[]; sections={}
        def add(key,val,scale):
            a=np.atleast_1d(val).ravel()
            rows.append(a*scale)
            sections[key]=a
        vp,K,p=f["vp"],f["K"],f["p"]
        B=self.bound;L=f["L"];x=self.x
        dims=self.na;H=f["height"][-1].reshape(self.phase_count,2)
        add("rim_p",p[-1]-self.rim,45)
        add("rim_heading",f["theta"][-1]-self.beta_end,16)
        add("rim_radii",f["radial"][-1]-self.rim,30)
        add("common_height",H[:,0]-H[:,1],30)
        add("projected_area",f["area_pay"]-self.inlet.area,10)
        add("projected_gauss",f["kn_pay"]-np.pi,12)
        add("projected_trace",f["h_pay"]-2*np.pi*self.R,8)
        # Physical constraints use one upper bound for the true reach target,
        # working strictly inside the limiting products.
        add("p_positive",hinge(.115-p),5)
        add("graph_heading",hinge(ab(f["beta"])-1.48),1)
        add("axis_heading",hinge(ab(f["theta"])-1.52),1)
        add("axis_ell",hinge(ab(f["ell"])-B),1/B)
        add("axis_n",hinge(ab(f["normal"])-B),1/B)
        add("axis_ball",hinge(f["radius"]-self.opt["origin_ball"]),5)
        add("axis_support",hinge(self.opt["support_min"]-f["support"]),3)
        add("axis_above_waist",hinge(self.stem*.75-f["height"]),2)
        add("axis_above_center",hinge(.12-f["radial"]),2)
        add("true_pole_ball",hinge(f["hpair"]+self.rise-self.opt["origin_ball"]),12)
        add("full_half_area",hinge(f["area_half"]-self.opt["half_area_budget"]),1)
        # Quarter-latitude data already constrain a whole material arc before
        # a two-dimensional Gauss field is chosen. Its endpoint tangents
        # are +ey and -ex in the two fixed meridian planes.
        rs=f["radial"].reshape(len(x),self.phase_count,2)
        zs=f["height"].reshape(len(x),self.phase_count,2)
        ts=f["theta"].reshape(len(x),self.phase_count,2)
        chord=np.sqrt(rs[:,:,0]**2+rs[:,:,1]**2+(zs[:,:,0]-zs[:,:,1])**2)
        length=(np.pi/2)*p[:,None]
        curve_k=np.sqrt(B*B+(f["v"]/f["safe_p"])**2)[:,None]
        def arc_cos(a):
            a=np.where(a.real>1-1e-14,0*a+1-1e-14,a)
            return np.arccos(np.where(a.real< -1+1e-14,0*a-1+1e-14,a))
        excess=0*chord
        for cosine in (rs[:,:,0]/chord,rs[:,:,1]/chord):
            angle=arc_cos(cosine)
            rem=hinge(angle-curve_k*length/2)
            excess+=(angle-rem-np.sin(angle)+np.sin(rem))/curve_k
        add("quarter_arc_with_both_true_tangents",hinge(chord+excess-length),8)
        lower_chord=2*np.sin(curve_k*length/2)/curve_k
        add("quarter_arc_lower_chord",hinge(np.where((curve_k*length).real<=2*np.pi,lower_chord,0*length)-chord),8)
        cos_sep=np.sin(ts[:,:,0])*np.sin(ts[:,:,1])
        normal_gap=np.where((B*length).real<np.pi,np.cos(B*length)-cos_sep,0*cos_sep)
        add("quarter_normal_gauss_cosine",hinge(normal_gap),3)
        # The actual collar, including its rim, is protected: measure from
        # the end of the cylinder, not from its centre.
        seam_distance=L*x/self.R
        bound=np.where(seam_distance.real<np.pi/2,self.R*np.cos(seam_distance),0*seam_distance)
        add("no_cylinder_shortcut",hinge(bound-p),4)
        sphere_arc=np.linspace(0,self.cap_radius*np.arccos(self.vend),33)
        cap_distance=(L+sphere_arc)/self.R
        cap_p=self.cap_radius*np.cos(self.beta_end+sphere_arc/self.cap_radius)
        cap_floor=np.where(cap_distance.real<np.pi/2,self.R*np.cos(cap_distance),0*cap_distance)
        add("no_cylinder_shortcut_on_cap",hinge(cap_floor-cap_p),4)
        add("total_cut_distance",hinge(np.pi*self.R/2-L-self.cap_radius*np.arccos(self.vend)),6)
        add("positiveK_mean_left",hinge(vp/B-f["Jleft"]),2)
        add("positiveK_mean_right",hinge(vp/B-f["Jright"]),2)
        add("positiveK_trace_left",hinge(vp/B-f["lt"]),2)
        add("positiveK_trace_right",hinge(vp/B-f["rt"]),2)
        add("positiveK_true_arc",hinge(vp[:,None]/B-f["forward_weak"]),2)
        add("gauss_shape_bound",hinge(ab(K)-B**2),.5)
        y=f["mean_y"];mu=f["mean_z"][:,None]
        add("normal_latitude",hinge(ab(y)-1),3)
        add("gauss_longitude_variance_nonnegative",hinge(-f["variance"]),3)
        add("gauss_longitude_variance_upper",hinge(f["variance"]+f["v"][:,None]**2-1),3)
        ymax=(B+K/B)[:,None]
        ymin=np.where(K.real>0,2*np.sqrt(high(K,1e-30)),-ymax[:,0])[:,None]
        add("trace_normal_convex_hull",hinge(ab(mu-.5*(ymax+ymin)*y)-.5*(ymax-ymin)),1)
        dy=f["mean_y_x"]
        add("normal_vertical_speed",hinge((dy/L)**2+B**2*y*y-B**2),.2)
        if details:return f,sections
        return np.concatenate(rows)

    def derivative(self,z):
        h=1.e-28;out=[]
        for i in range(len(z)):
            v=z.astype(complex);v[i]+=1j*h
            out.append(self.errors(v).imag/h)
        return np.array(out).T


def w_energy_gate(clock,f):
    # Only positive-K, contracting intervals have this monotonicity direction.
    # This read follows consecutive positive sampled rows, not a proof that a
    # derivative keeps one sign in the intervening cells.
    rhs=f["vp"]/clock.bound;v=f["v"]
    upper=np.minimum.reduce([f["Jleft"],f["Jright"],f["lt"],f["rt"]])**2+v*v
    lower=np.maximum(rhs,0)**2+v*v
    if abs(v[-1]-clock.vend)<1e-10:
        lower[-1]=max(lower[-1],1.)
    carried=np.inf;bad=-np.inf;where=None
    for i in range(len(v)):
        if f["vp"][i]>0 and v[i]>=0:
            carried=min(carried,upper[i])
            if lower[i]-carried>bad:
                bad=float(lower[i]-carried);where=i
        else:
            carried=upper[i]
    return dict(max_sampled_lower_minus_carried_upper=bad,index=where)


def physical_sites(clock,f,j):
    """Two exact reference pieces and both trial mirror meridians in one pose."""
    pts=[];normals=[];tags=[]
    H=f["hpair"][j]
    for a in range(2):
        i=2*j+a
        # The true inlet cylinder and sphere use their own actual end angles.
        th=f["theta"][::3,i]
        r=f["radial"][::3,i]
        h=f["height"][::3,i]
        if (len(f["theta"])-1)%3:
            th=np.r_[th,f["theta"][-1,i]]
            r=np.r_[r,f["radial"][-1,i]]
            h=np.r_[h,f["height"][-1,i]]
        ang=np.linspace(clock.beta_end,np.pi/2,24)
        for sign_xy in (-1.,1.):
            for sign_z in (-1.,1.):
                def append(rad,vert,nr,nz,tag):
                    X=np.zeros((len(rad),3));N=X.copy()
                    X[:,a]=sign_xy*rad;X[:,2]=sign_z*vert
                    N[:,a]=sign_xy*nr;N[:,2]=sign_z*nz
                    pts.append(X);normals.append(N)
                    tags.extend([tag+'-axis'+str(a)]*len(X))
                z=np.linspace(0,clock.stem,5)
                append(np.full_like(z,clock.inlet.radii[i]),z,
                       np.ones_like(z),np.zeros_like(z),"cylinder")
                append(r,h,np.cos(th),np.sin(th),"meridian")
                append(clock.cap_radius*np.cos(ang),H+clock.cap_radius*(np.sin(ang)-clock.vend),
                       np.cos(ang),np.sin(ang),"sphere")
    return np.concatenate(pts),np.concatenate(normals),tags


def pair_report(clock,fields,phase,r):
    X,N,tags=physical_sites(clock,fields,phase)
    peak=-1.;worst=10.;pair=None;diam=None;near=0;near_min=np.inf
    for start in range(0,len(X),32):
        delta=X[None,:,:]-X[start:start+32,None,:]
        sq=np.einsum("ijk,ijk->ij",delta,delta)
        dotn=np.abs(np.einsum("ijk,ik->ij",delta,N[start:start+32]))
        ij=np.unravel_index(np.argmax(sq),sq.shape)
        if sq[ij]>peak:
            peak=float(sq[ij]);diam=[int(start+ij[0]),int(ij[1])]
        # Distinct pieces at a mismatched seam remain separate. Ignore only
        # exact/roundoff-identical coordinates to avoid an artificial 0/0.
        off=(sq>0)&(sq<=1e-20)
        near+=int(np.count_nonzero(off))
        if np.any(off):near_min=min(near_min,float(np.min(sq[off])))
        ratio=np.where(sq>1e-20,1-2*r*dotn/np.maximum(1e-30,sq),np.inf)
        ij=np.unravel_index(np.argmin(ratio),ratio.shape)
        if ratio[ij]<worst:
            worst=float(ratio[ij]);pair=[int(start+ij[0]),int(ij[1])]
    return dict(count=len(X),diameter_lower=peak**.5,diameter_pair=diam,
                positive_near_duplicate_pairs=near,smallest_excluded_chord=(near_min**.5 if near else None),
                normalized_ordered_ball_slack_min=worst,ball_pair=pair,
                ball_piece=[tags[k] for k in pair],ball_X=X[pair].tolist(),ball_N=N[pair].tolist())


def summary(clock,z,destination,pair):
    f,sections=clock.errors(z,True)
    maxima={key:float(np.max(abs(q))) for key,q in sections.items()}
    path=destination.with_suffix(".npz")
    np.savez_compressed(path,x=clock.x,controls=z,
        **{k:f[k] for k in ("p","v","vp","K","beta","beta_x","gain","theta","ell","normal",
             "radial","height","radius","support","mean_y","mean_z","variance","forward_weak",
             "zeta","tilt","coeff","moment_matrix","Jleft","Jright","lt","rt","tv","hpair","area_pay","kn_pay","h_pay")})
    result=dict(file=identity(path),maxima=maxima,sites=len(clock.x),max_height=float(f["height"].max()),
        min_support=float(f["support"].min()),peak_abs_principal_axis=float(max(np.max(abs(f["normal"])),np.max(abs(f["ell"])))),
        max_axis_radius=float(f["radius"].max()),hpair=f["hpair"].tolist(),projected_trace=float(f["h_pay"]),
        true_pole_heights=(f["hpair"]+clock.rise).tolist(),half_area=float(f["area_half"]),
        inlet_true_radii=clock.inlet.radii.tolist(),inlet_true_k=clock.inlet.k.tolist(),
        beta_terminal=float(f["beta"][-1]),meridian_length=float(f["L"]),moment_condition_number=float(np.linalg.cond(f["moment_matrix"])),
        meridian_root=float(f["zeta"]),axis_roots=f["tilt"].tolist(),
        contracting_positive_station_gate=w_energy_gate(clock,f))
    if pair:
        result["physical_axis_pairs"]=[pair_report(clock,f,j,clock.opt["normal_radius"])
                                       for j in range(clock.phase_count)]
    return result


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--config",required=True,type=Path)
    parser.add_argument("--out",required=True,type=Path)
    args=parser.parse_args();cfg=json.loads(args.config.read_text());o=cfg["design"]
    out=args.out;out.mkdir(exist_ok=True,parents=True);tic=time.perf_counter_ns()
    result=dict(status="entered",old_PDE=0,old_broad_fits=0,new_whole_surface_fits=0,levels=[])
    def save():
        result["inner_ns"]=time.perf_counter_ns()-tic
        path=out/"summary.tmp"
        path.write_text(json.dumps(result,allow_nan=False)+"\n");path.replace(out/"summary.json")
    save()
    try:
        old=load_module(args.config.parent.parent/cfg["inlet_source"])
        inlet=Inlet(old,cfg["physical_phases"],cfg["angular_arc_widths"])
        z=None
        for idx,level in enumerate(cfg["levels"]):
            model=Clock(inlet,o,level["sites"])
            if z is None:z=model.seed()
            name="level-"+str(idx)
            row=dict(input=summary(model,z,out/(name+"-input"),False))
            result["levels"].append(row);save()
            ids=np.arange(len(z));lb=np.where(ids<=model.nb,-1.2,-5.)
            ub=np.where(ids<=model.nb,1.2,5.)
            lb[0],ub[0]=o["length_range"]
            lb[-model.ny*model.phase_count:]=-2
            ub[-model.ny*model.phase_count:]=2
            jac=model.derivative(z)
            test=np.sin(np.arange(len(z))+0.375);test/=np.linalg.norm(test)
            # A two-sided finite derivative can cross active-set kinks. Record
            # its actual discrepancy with the selected complex one-sided masks.
            fd=(model.errors(z+3e-7*test)-model.errors(z-3e-7*test))/(6e-7)
            row["work_jacobian_max_difference"]=float(np.max(abs(fd-jac@test)))
            calls=0
            def cb(intermediate_result):
                nonlocal calls
                calls+=1
                if calls%10==0:
                    path=out/(name+"-latest.npz")
                    np.savez_compressed(path,controls=intermediate_result.x,cost=intermediate_result.cost)
                    row["accepted_iterations"]=calls;row["latest"]=identity(path);save()
            sol=least_squares(model.errors,z,jac=model.derivative,bounds=(lb,ub),method="trf",
                     x_scale="jac",max_nfev=level["max_evaluations"],
                     ftol=1e-12,gtol=1e-11,xtol=1e-11,callback=cb)
            z=sol.x
            row.update(status=int(sol.status),message=str(sol.message),function_evaluations=int(sol.nfev),
                       jacobian_evaluations=int(sol.njev),cost=float(sol.cost))
            row["trained"]=summary(model,z,out/(name+"-trained"),False);save()
            held=Clock(inlet,o,level["held_sites"])
            row["independent"]=summary(held,z,out/(name+"-independent"),True);save()
        final=result["levels"][-1]["independent"]
        zpath=out/"candidate-definition.json"
        zpath.write_text(json.dumps(dict(controls_hex=[float(v).hex() for v in z],design=o,
               physical_phases=cfg["physical_phases"],inlet=cfg["sources"][0],
               meaning="one simultaneous six-axis proposal on a single fixed candidate meridian"),allow_nan=False)+"\n")
        result["candidate_definition"]=identity(zpath)
        exact_keys=("rim_p","rim_heading","rim_radii","common_height","projected_area","projected_gauss","projected_trace")
        eq=max(final["maxima"][k] for k in exact_keys)
        inequality=max(v for k,v in final["maxima"].items() if k not in exact_keys)
        seam=max(final["maxima"][k] for k in ("rim_p","rim_heading","rim_radii","common_height"))
        result["gate"]=dict(max_end_or_moment=eq,max_axis_seam=seam,max_inequality_violation=inequality,
               min_axis_pair_ball_slack=min(t["normalized_ordered_ball_slack_min"] for t in final["physical_axis_pairs"]),
               scope="sampled candidate restrictions and two mirror axes per actual phase only")
        result["status"]="complete"
        result["scope"]=("The shared meridian, six mirror-axis Gauss fields and their two-dimensional spatial paths "
            "are defined by one saved control vector and quadratures. The mean normal and mean projected trace "
            "only test necessary scalar moments. A common registered full-angle normal, torsion, actual closed "
            "position, all-angle shape and reach remain separate. The two finite grids refine this one search.")
        save();print("SHALLOW_HAIRPIN_CLOCK_RETURN",json.dumps(result["gate"],allow_nan=False))
    except Exception as e:
        result.update(status="partial",exception=repr(e),traceback=traceback.format_exc());save();raise


if __name__=="__main__":
    main()
