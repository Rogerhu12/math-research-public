"""One closed whole-waist position with exact continuum angular speed and two free mirror axes.

Only the two official saved shoulder archives are read. No old PDE solve or
old fitting procedure is called. All reported finite readings use derivatives
of this new position. The analytic primitive is evaluated by oversampled FFT.
"""
import argparse
import hashlib
import io
import json
import time
import traceback
import zipfile
from pathlib import Path

import numpy as np
from numpy.polynomial import Polynomial
from scipy.interpolate import BPoly, BSpline
from scipy.optimize import least_squares

import r938_complete_negative_cauchy_piece_of_the_returned_shared_axis_material as previous

FLAT = 80
NSEED = 80
TAIL = 1.62
NROW = 12
MODES = 7
SH = Polynomial([0.,0.,0.,10.,-15.,6.])
ONE = Polynomial([1.])
POLY = [ONE-SH, Polynomial([0,1,0,-6,8,-3]), Polynomial([0,0,.5,-1.5,1.5,-.5])]
HASHES = ["40e530ceb52c285d2a2ac81ad18c89077ad8eda23a99de26c7ec98a67e8df814",
          "3ea659c64589935e2f3d0e8f9969297748356672993ebbefca4d337dfd9db768"]
norm=lambda x:np.linalg.norm(x,axis=-1)
dot=lambda x,y:np.sum(x*y,axis=-1)

def sha(path):
    h=hashlib.sha256()
    with open(path,"rb") as f:
        for block in iter(lambda:f.read(1<<20),b""):h.update(block)
    return h.hexdigest()

def as_json(p,d):
    tmp=p.with_suffix(".tmp")
    tmp.write_text(json.dumps(d,allow_nan=False,indent=2)+"\n")
    tmp.replace(p)

def save_npz(p,**data):
    tmp=p.with_suffix(".tmp.npz")
    np.savez_compressed(tmp,**data);tmp.replace(p)
    return dict(name=p.name,bytes=p.stat().st_size,sha256=sha(p))

def periodic(z,order=1):
    n=z.shape[1];h=np.fft.rfftfreq(n)*n
    c=np.fft.rfft(z,axis=1)
    if order<0:
        fac=np.zeros(len(h),complex);fac[1:]=1/(1j*h[1:])
    else:fac=(1j*h)**order
    if order%2:fac[-1]=0.
    return np.fft.irfft(c*fac.reshape((1,-1)+(1,)*(z.ndim-2)),n=n,axis=1)

def sine_coeff(v):
    c=np.fft.rfft(v,axis=0)/len(v)
    return -2*c[2:2*NSEED+1:2].imag

def old_jets_to_angles(j,pv,gamma):
    X,T,Xu,Xtt,Xtu,Xuu=j;p,v,pp=pv
    e=Xu/p
    et=(Xtu-v*e)/p
    ett=(periodic(Xtt[None,:,:])[0]-pp*e-2*v*et)/p
    length=norm(e);w=e/length[:,None];ut=dot(w,et)
    wt=(et-ut[:,None]*w)/length[:,None]
    utt=dot(wt,et)+dot(w,ett)
    wtt=(ett-utt[:,None]*w-2*ut[:,None]*wt)/length[:,None]
    u=np.arange(len(X))*(2*np.pi/len(X))
    z=w[:,0]+1j*w[:,1];zt=wt[:,0]+1j*wt[:,1];ztt=wtt[:,0]+1j*wtt[:,1]
    if np.min(abs(z))<.08:raise ValueError("Return leaves the horizontal tangent angle chart")
    phi=np.unwrap(np.angle(z*np.exp(-1j*(u+np.pi/2))))
    if abs(phi[0])>.05:raise ValueError("Unexpected registered mirror orientation")
    phit=(zt/z).imag;phitt=(ztt/z-(zt/z)**2).imag
    h=w[:,2];den=1-h*h
    eta=np.arctanh(h);et1=wt[:,2]/den;et2=wtt[:,2]/den+2*h*wt[:,2]**2/den**2
    return np.array([[sine_coeff(phi-gamma),sine_coeff(eta)],
                     [sine_coeff(phit),sine_coeff(et1)],
                     [sine_coeff(phitt),sine_coeff(et2)]]),np.array([X[:,2].mean(),T[:,2].mean(),Xtt[:,2].mean()])

class Seed:
    def __init__(self,path,index):
        if sha(path)!=HASHES[index]:raise ValueError("Actual nested source checksum differs")
        rows=[];cs=[];zs=[];self.targets={}
        with zipfile.ZipFile(path) as archive:
            for i in range(FLAT+1):
                with np.load(io.BytesIO(archive.read(f"ring-{i:04d}.npz")),allow_pickle=False) as a:
                    if not np.array_equal(a["waist_parameters"],[.31,.21,.15,.01]):
                        raise ValueError("Wrong waist")
                    if i==0:
                        self.controls=a["controls"].copy()
                        u=a["u"];e=a["true_waist_u"];x=np.cos(u);y=np.sin(u)
                        gamma=np.unwrap(np.arctan2(-(e[:,0]*x+e[:,1]*y),-e[:,0]*y+e[:,1]*x))
                    vals,cent=old_jets_to_angles(a["angular_X_six_jets"],a["p"],gamma)
                    if i==0:
                        vals[:]=0;cent=np.array([.01,1.,0.])
                    rows.append(float(a["t"]));cs.append(vals);zs.append(cent)
                    if i in (0,20,48,68,74,80):
                        self.targets[i]=(float(a["t"]),a["angular_X_six_jets"].copy(),a["radial_X_six_jets"].copy())
                    if i==FLAT:self.end_profile=a["p"].copy()
        self.ts=np.array(rows);self.B=self.ts[-1];self.total=self.B+TAIL
        if abs(self.B-.30912791102249393)>2e-12 or abs(self.end_profile[2])>1.e-13:
            raise ValueError("Actual flat entrance not recovered")
        self.angular=BPoly.from_derivatives(self.ts,cs)
        self.z=BPoly.from_derivatives(self.ts,zs)
        self.last=cs[-1];self.zlast=zs[-1]
        self.old=previous.NegativeMaterial(self.controls,order=52);self.A=.91*self.old.T
        self.cutoff=(ONE-SH)**2
        self.i=self.cutoff.integ(lbnd=0);self.ii=self.i.integ(lbnd=0)
        self.cut_profile=self.old.at(self.A)
        same=np.asarray(self.retained(self.B))
        if np.max(abs(same-self.end_profile))>5e-12:raise ValueError("Archived pB and analytic continuation disagree")
        self.end_profile=same
        self.seed_sha=HASHES[index]

    def retained(self,t):
        if t<=self.A:return self.old.at(t)
        p,v,q=self.cut_profile;d=1/128;x=(t-self.A)/d
        return p+v*d*x+q*d*d*self.ii(x),v+q*d*self.i(x),q*self.cutoff(x)

def lift(t,length,k,order):
    x=np.asarray(t)/length
    return np.where(x<1,POLY[k].deriv(order)(x)*length**(k-order),0.)

def smooth(t,width):
    t=np.asarray(t);r=np.clip(t/width,0.,1.)
    return [SH(r),np.where((t>0)&(t<width),SH.deriv(1)(r)/width,0.),
            np.where((t>0)&(t<width),SH.deriv(2)(r)/width**2,0.)]

def product(a,b):
    return [a[0]*b[0],a[1]*b[0]+a[0]*b[1],a[2]*b[0]+2*a[1]*b[1]+a[0]*b[2]]

def reverse(jets):
    return [jets[0],-jets[1],jets[2]]

def radial_basis(t,lo,hi,n):
    knots=np.r_[np.full(4,lo),np.linspace(lo,hi,n-2)[1:-1],np.full(4,hi)]
    sp=BSpline(knots,np.eye(n),3,extrapolate=False)
    return [sp(np.clip(t,lo,hi),nu=k) for k in range(3)]

def weighted_basis(t,lo,hi,n,left,right):
    a=product(smooth(t-lo,left),reverse(smooth(hi-t,right)))
    return product([x[:,None] for x in a],radial_basis(t,lo,hi,n))

def at_both(t,length,left,right):
    out=[]
    for j in range(3):
        l=sum(lift(t,length,k,j)*left[k] for k in range(3))
        r=sum((-1)**(j+k)*lift(length-t,length,k,j)*right[k] for k in range(3))
        out.append(l+r)
    return out

CACHE={}
def native_turn(n):
    if n not in CACHE:
        u=2*np.pi*np.arange(n)/n;eps=previous.EPS
        try:
            previous.EPS=.15
            with previous.true_waist_constants():
                k,w=previous.old.initial_waist(u,48)
        finally:previous.EPS=eps
        CACHE[n]=(w-u,k-1)
    return CACHE[n]

def dotfield(a,b):return np.sum(a*b,axis=-1)

class View:
    """One fixed physical sample layout, with analytic radial jets of its fields."""
    def __init__(self,seed,t,n):
        self.seed=seed;self.t=np.asarray(t);self.n=n
        self.u=2*np.pi*np.arange(n)/n
        if n<=4*NSEED:raise ValueError("Undersampled the frozen angular input")
        self.r=seed.total-self.t
        self.er=np.array([np.cos(self.u),np.sin(self.u)]).T
        self.et=np.column_stack((-self.er[:,1],self.er[:,0]))
        self.m=2*np.arange(1,MODES+1)
        self.sin=np.sin(self.u[None,:]*self.m[:,None])
        self.cos=self.m[:,None]*np.cos(self.u[None,:]*self.m[:,None])
        modes=2*np.arange(1,NSEED+1)[:,None]
        sin=np.sin(modes*self.u);cos=modes*np.cos(modes*self.u)
        gam,gu=native_turn(n);left=self.t<=seed.B;self.left=left
        self.basis=weighted_basis(self.t,0.,seed.total,NROW,.10,.45)
        self.gbase=weighted_basis(self.t,seed.B,seed.total,5,.26,.34)
        self.ph=[];self.eth=[];self.phiu=None;self.ethu=None
        width=(.76,.24,.055)
        for k in range(3):
            full=np.empty((len(t),2,NSEED));full[left]=seed.angular(self.t[left],nu=k)
            s=self.t[~left]-seed.B
            full[~left]=sum(lift(s,width[j],j,k)[:,None,None]*seed.last[j] for j in range(3))
            g=np.zeros(len(t));g[left]=float(k==0);g[~left]=lift(s,width[0],0,k)
            self.ph.append(g[:,None]*gam+full[:,0]@sin);self.eth.append(full[:,1]@sin)
            if k==0:
                self.phiu=g[:,None]*gu+full[:,0]@cos;self.ethu=full[:,1]@cos
        self.pbase=np.zeros((3,len(t)));self.zbase=np.zeros_like(self.pbase)
        if left.any():
            self.pbase[:,left]=np.array([seed.retained(x) for x in self.t[left]]).T
            self.zbase[:,left]=np.array([seed.z(self.t[left],nu=k) for k in range(3)])
        self.bulk=(~left)
        rise=smooth(self.t-seed.B,.60)
        self.polar=product(rise,[self.r,-np.ones_like(self.r),np.zeros_like(self.r)])
        self.polar_quadratic=product(rise,[self.r**2,-2*self.r,2*np.ones_like(self.r)])

    def profiles(self,c):
        seed=self.seed
        center,H,a=c[-3:]
        material=c[-8:-3]
        zc=c[2*NROW*MODES:2*NROW*MODES+NROW]
        p=self.pbase.copy();z=self.zbase.copy();b=self.bulk
        if b.any():
            ss=self.t[b]-seed.B;rr=self.r[b]
            pB,vB,accB=seed.end_profile
            lk=np.log(pB/TAIL);g1=vB/pB+1/TAIL
            g2=accB/pB-(vB/pB)**2+1/TAIL**2
            logs=at_both(ss,TAIL,[lk,g1,g2],[0.,0.,-(H*H-a*a)/3])
            for j in range(3): logs[j]+=self.gbase[j][b]@material
            scale=np.exp(logs[0])
            p[:,b]=[rr*scale,scale*(-1+rr*logs[1]),scale*(-2*logs[1]+rr*(logs[2]+logs[1]**2))]
            z[:,b]=at_both(ss,TAIL,seed.zlast,[center,0.,-H])
        for j in range(3):z[j]+=self.basis[j]@zc
        return p,z

    def values(self,c,full=True):
        C=c[:2*NROW*MODES].reshape(2,NROW,MODES)
        # Scalar fields and their derivatives are all evaluated before thinning.
        sin=self.sin;co=self.cos;p,z=self.profiles(c)
        pole_H,pole_a=c[-2:]
        phi2=-pole_a*pole_H*sin[0]/2-pole_a**2*sin[1]/4
        phi2u=-pole_a*pole_H*co[0]/2-pole_a**2*co[1]/4
        ph=[];be=[]
        limit=3 if full else 2
        for j in range(limit):
            ph.append(self.ph[j]+(self.basis[j]@C[0])@sin+self.polar_quadratic[j][:,None]*phi2)
            be.append(self.eth[j]+(self.basis[j]@C[1])@sin+c[-1]*self.polar[j][:,None]*sin[:1])
        phi=ph[0];a=be[0];s=np.tanh(a);w=1/np.cosh(a)
        if np.max(abs(a))>25:raise ValueError("Tangent elevation left the numerical chart")
        h=np.cos(phi)[:,:,None]*self.et-np.sin(phi)[:,:,None]*self.er
        k=-np.sin(phi)[:,:,None]*self.et-np.cos(phi)[:,:,None]*self.er
        def vector(A,B,Z):
            return np.dstack((A[:,:,None]*h+B[:,:,None]*k,Z))
        e=vector(w,np.zeros_like(w),s)
        et=vector(-w*s*be[1],w*ph[1],w*w*be[1])
        def prim(field):return periodic(field,-1)
        # The original gamma is evaluated nontruncated in e; the primitive
        # is the oversampled approximation of its continuous periodic primitive.
        E=prim(e);Et=prim(et)
        X=p[0,:,None,None]*E;X[:,:,2]+=z[0,:,None]
        T=p[1,:,None,None]*E+p[0,:,None,None]*Et;T[:,:,2]+=z[1,:,None]
        data=dict(X=X,T=T,e=e,p=p,z=z,et=et,
                  centroid_closure=np.max(abs(e.mean(axis=1)),axis=1),
                  field_range=[float(np.max(abs(a))),float(np.max(abs(phi)))])
        if full:
            dU=1+self.phiu+(self.basis[0]@C[0])@co+self.polar_quadratic[0][:,None]*phi2u
            dV=self.ethu+(self.basis[0]@C[1])@co+c[-1]*self.polar[0][:,None]*co[:1]
            eu=vector(-w*s*dV,w*dU,w*w*dV)
            ett=vector(w*((s*s-w*w)*be[1]**2-s*be[2]-ph[1]**2),
                       w*(ph[2]-2*s*be[1]*ph[1]),w*w*(be[2]-2*s*be[1]**2))
            TT=p[2,:,None,None]*E+2*p[1,:,None,None]*Et+p[0,:,None,None]*prim(ett)
            TT[:,:,2]+=z[2,:,None]
            data.update(TT=TT,eu=eu)
        return data

def geometry(data,ix,ju,times,total):
    i=np.asarray(ix);j=np.asarray(ju);sel=np.ix_(i,j);p=data["p"][:,i];t=times[i]
    X=data["X"][sel];T=data["T"][sel];e=data["e"][sel];TT=data["TT"][sel]
    et=data["et"][sel];eu=data["eu"][sel]
    E=dot(T,T);F=dot(T,e);G=dot(e,e)
    raw=np.cross(e,T);area=norm(raw);N=raw/np.maximum(area,1.e-10)[:,:,None]
    # Components in the orthonormal material input (T,e). These shape readings
    # are for the actual derivative map, with its actual, possibly non-unit Gram.
    btt=dot(N,TT);btu=dot(N,et);buu=dot(N,eu)/np.maximum(p[0,:,None],1e-12)
    disc=np.maximum(area*area,1e-16)
    tr=(G*btt-2*F*btu+E*buu)/disc
    det=(btt*buu-btu*btu)/disc
    rad=np.sqrt(np.maximum(0.,tr*tr/4-det))
    k=np.maximum(abs(tr/2+rad),abs(tr/2-rad))
    return X,T,e,N,area,E,F,G,k,eu

def pick_sites(whole,num):
    if num%4 or whole%num:raise ValueError("Uniform quarter-phase grid must divide the primitive grid")
    return np.arange(0,whole,whole//num,dtype=int)[:num]

def initial():
    c=np.zeros(2*NROW*MODES+NROW+5+3);c[-3:]=[1.08,1.03,.25]
    return c

def bounds():
    c=initial()
    lim=np.r_[np.full(NROW*MODES,1.30),np.full(NROW*MODES,1.80),
              np.full(NROW,.45),np.full(5,.45)]
    return np.r_[-lim,.70,.20,-1.80],np.r_[lim,1.49,2.50,1.80]

def phase_witness(X):
    # Uniform weights over the chosen actual labelled point subset; full O(3).
    A=X.reshape(-1,3);Y=np.roll(X,X.shape[1]//4,axis=1).reshape(-1,3)
    A=A-A.mean(axis=0);Y=Y-Y.mean(axis=0)
    sv=np.linalg.svd(A.T@Y/len(A),compute_uv=False)
    return float(np.sqrt(max(0.,(np.sum(A*A)+np.sum(Y*Y))/len(A)-2*sum(sv))))

def pair_radius(X,N,block=192):
    p=X.reshape(-1,3);n=N.reshape(-1,3)
    ans=np.inf;win=None;collision=False
    for lo in range(0,len(p),block):
        d=p[None,:,:]-p[lo:lo+block,None,:]
        sq=np.einsum("ijk,ijk->ij",d,d)
        with np.errstate(divide="ignore",invalid="ignore"):
            radius=sq/(2*np.abs(np.einsum("ijk,ik->ij",d,n[lo:lo+block])))
        mask=sq<=1.e-25
        rows=np.arange(len(d));mask[rows,lo+rows]=False
        collision=collision or bool(np.any(mask))
        radius[sq<=1.e-25]=np.inf
        h=np.unravel_index(np.argmin(radius),radius.shape)
        if radius[h]<ans:ans=float(radius[h]);win=[int(lo+h[0]),int(h[1])]
    return ans,win,collision

def point_cloud(X,T,e,N,u,pole,axis_waist):
    # Upper rows stop strictly before the one material pole; append it once.
    reflect=np.array([1.,1.,-1.])
    P=X.reshape(-1,3);S=N.reshape(-1,3)
    waist=X[axis_waist].copy();waist[:,2]=0.
    wn=np.cross(e[axis_waist],np.array([0.,0.,1.]))
    wn/=np.maximum(norm(wn),1.e-12)[:,None]
    return np.vstack((P,P*reflect,waist,pole,pole*reflect)),np.vstack((S,S*reflect,wn,[0.,0.,1.],[0.,0.,-1.]))

def controls_read(c):
    return dict(angular_fields=2,radial_functions=NROW,angular_modes=MODES,
                shape_float_count=int(2*NROW*MODES),center_float_count=NROW,
                independently_shared_log_radius=c[-8:-3].tolist(),pole_height=float(c[-3]),
                pole_mean_shape=float(c[-2]),pole_anisotropy=float(c[-1]),
                pole_intrinsic_K=float(c[-2]**2-c[-1]**2),
                pole_horizontal_sin2_sin4=[float(-c[-2]*c[-1]/2),float(-c[-1]**2/4)],tail_length=TAIL)

def fit_layout(seed,nrad,nint,nobs):
    s=np.unique(np.r_[np.linspace(0,seed.B,max(9,nrad//3)),seed.A,seed.B,
                       np.linspace(seed.B,seed.total,nrad+1),seed.total-.028,seed.ts[[20,48,68,74,80]]])
    obj=View(seed,s,nint)
    return obj,np.arange(len(s)-1),pick_sites(nint,nobs)

def hard_pairs(P,N,num):
    # Fix all material indices for the next finite least-squares stage.
    allrows=[]
    for i in range(0,len(P),128):
        v=P[None,:,:]-P[i:i+128,None,:]
        sq=np.sum(v*v,axis=-1)
        proj=np.abs(np.einsum("ijk,ik->ij",v,N[i:i+128]))
        scores=np.where(sq>1e-16,2*proj/np.maximum(sq,1e-16),-1.)
        jj=np.argmax(scores,axis=1)
        allrows.extend((float(scores[k,j]),i+k,int(j)) for k,j in enumerate(jj))
    take=sorted(allrows,reverse=True)[:num]
    return np.array([[i,j] for score,i,j in take],int)

class Objective:
    def __init__(self,seed,grid,start):
        self.view,self.ix,self.ju=fit_layout(seed,*grid)
        d=self.view.values(start);g=geometry(d,self.ix,self.ju,self.view.t,seed.total)
        X,T,e,N=g[:4]
        P,ns=point_cloud(X,T,e,N,self.ju,np.array([0.,0.,start[-3]]),0)
        self.pairs=hard_pairs(P,ns,96)
        self.start=start
        self.anchor=[]
        for key in (20,48,68,74,80):
            t,tape,_=seed.targets[key];where=int(np.argmin(abs(self.view.t-t)))
            if abs(self.view.t[where]-t)>1e-13:raise ValueError("Missing true archived anchor")
            oldn=tape.shape[1];inds=np.rint(self.ju*oldn/self.view.n).astype(int)%oldn
            if np.any(abs(self.ju/self.view.n-inds/oldn)>1e-13):raise ValueError("Anchor material labels differ")
            self.anchor.append((where,inds,tape))
    def __call__(self,c):
        d=self.view.values(c);i=self.ix;j=self.ju;p=d["p"][0,i,None]
        X,T,e,N,area,E,F,G,k,eu=geometry(d,i,j,self.view.t,self.view.seed.total)
        sel=np.ix_(i,j);btt=dot(N,d["TT"][sel]);btu=dot(N,d["et"][sel]);buu=dot(N,eu)/p
        P,ns=point_cloud(X,T,e,N,j,np.array([0.,0.,c[-3]]),0)
        diam=2*np.max(norm(P));budget=10/max(2.76,diam)
        def cone(sign):
            A=budget*E+sign*btt;B=budget*F+sign*btu;C=budget*G+sign*buu
            return np.maximum(0.,np.hypot((A-C)/2,B)-(A+C)/2)
        a,b=self.pairs.T;delta=P[b]-P[a];dist2=dot(delta,delta)
        chord=np.maximum(0.,.2*diam*abs(dot(delta,ns[a]))/np.maximum(dist2,1.e-12)-1.)
        metric=np.r_[(E-1).ravel(),(np.sqrt(2)*F).ravel()]
        anchor=[]
        for row,inds,tape in self.anchor:
            anchor.extend([(d["X"][row,j]-tape[0,inds]).ravel(),(d["T"][row,j]-tape[1,inds]).ravel()])
        # Absolute curvature is imposed as a generalized two-form inequality.
        return np.r_[metric,.45*cone(1).ravel(),.45*cone(-1).ravel(),
                     2*np.maximum(0.,.65-area).ravel(),3*np.maximum(0.,norm(P)-1.545),
                     .35*chord,.45*np.concatenate(anchor),.0001*(c-self.start)]

def comparisons(seed,view,c):
    d=view.values(c);r={}
    for i,(t,ang,rad) in seed.targets.items():
        w=np.where(np.isclose(view.t,t,atol=5.e-15,rtol=0))[0]
        if not len(w):continue
        h=w[0];p,v,pp=d["p"][:,h]
        six=np.stack((d["X"][h],d["T"][h],p*d["e"][h],d["TT"][h],
                      v*d["e"][h]+p*d["et"][h],p*d["eu"][h]))
        nr=six.shape[1];u=view.u
        def old_at(a):
            # The actual archived uniform-grid trigonometric interpolant at
            # common rational labels, including the real even-grid Nyquist.
            oldn=a.shape[1]
            common=np.gcd(oldn,nr)
            return np.max(norm(six[:,::nr//common]-a[:,::oldn//common]),axis=1).tolist(),int(common)
        av,common=old_at(ang);rv,_=old_at(rad)
        r[str(i)]=dict(t=t,actual_common_labels=common,
                       six_difference_from_parent_angular=av,six_difference_from_parent_radial=rv)
    return r

def independent(seed,c,nint,order):
    targets=np.array([.022,.08,.16,seed.A-.0005,(seed.B+seed.A)/2,seed.B,
                      seed.B+.05,seed.B+.38,seed.B+.72,seed.B+1.13,seed.total-.033])
    # No expansion of old fields or derivative stencils over the numerical pole.
    h=4.e-5/order;sites=(targets[:,None]+h*np.arange(-2,3)).ravel()
    view=View(seed,sites,nint);d=view.values(c,full=False)
    x=d["X"].reshape(len(targets),5,nint,3);x0=x[:,2]
    xt=(x[:,0]-8*x[:,1]+8*x[:,3]-x[:,4])/(12*h)
    angle_step=2*np.pi/nint
    xu=(np.roll(x0,2,1)-8*np.roll(x0,1,1)+8*np.roll(x0,-1,1)-np.roll(x0,-2,1))/(12*angle_step)
    p=d["p"][0].reshape(len(targets),5)[:,2,None]
    e=xu/p[:,:,None];E=dot(xt,xt)-1;F=dot(xt,e);G=dot(e,e)-1
    exactT=d["T"].reshape(len(targets),5,nint,3)[:,2];given=d["e"].reshape(len(targets),5,nint,3)[:,2]
    return dict(positions_reread_count=len(targets)*5,radial_step=h,angular_step=angle_step,
                maxima_EFG=[float(np.max(abs(z))) for z in (E,F,G)],
                derivative_difference=[float(norm(xt-exactT).max()),float(norm(e-given).max())])

def held(seed,c,num,nint,nobs,out,index):
    t=np.unique(np.r_[np.linspace(0,seed.B,num//3+1),seed.ts,np.linspace(seed.B,seed.total,num+1),
                      seed.total-.02,seed.total-.004])
    view=View(seed,t,nint);d=view.values(c);i=np.arange(len(t)-1);j=pick_sites(nint,nobs)
    X,T,e,N,area,E,F,G,k,eu=geometry(d,i,j,t,seed.total)
    error=(abs(E+G-2)+np.hypot(E-G,2*F))/2
    wi,wu=np.unravel_index(np.argmax(error),error.shape)
    ki,ku=np.unravel_index(np.argmax(k),k.shape)
    actualD=2*max(norm(X).max(),abs(c[-3]))
    rim=X[0];mat=abs(norm(rim[0]-rim[nobs//2])-norm(rim[nobs//4]-rim[3*nobs//4]))/2
    # Sample ordered Federer pairs on both real caps, cylinder and the two poles.
    ri=np.unique(np.r_[np.arange(0,len(i),max(1,len(i)//39)),len(i)-1]);sj=np.arange(0,len(j),max(1,len(j)//48))
    small=np.ix_(ri,sj)
    pc,ns=point_cloud(X[small],T[small],e[small],N[small],j[sj],np.array([0.,0.,c[-3]]),0)
    rr,pair,collision=pair_radius(pc,ns)
    sel=np.ix_(i,j);pp=d["p"][0,i,None,None];pv=d["p"][1,i,None,None]
    data=save_npz(out/f"whole-wide-position-{index}.npz",t=t[i],u=view.u[j],
                  p=d["p"][:,i],z_center=d["z"][:,i],X=X,Xt=T,Xu=pp*e,Xtt=d["TT"][sel],
                  Xtu=pv*e+pp*d["et"][sel],Xuu=pp*eu,normal=N,pole=np.array([0.,0.,c[-3]]),
                  pole_signed_shape=np.array([-c[-2]-c[-1],-c[-2]+c[-1]]),controls=c)
    return dict(radial_rows=len(i),angular=nobs,primitive_nodes=nint,relative_Gram_operator=float(error.max()),
                EFG_max=[float(abs(E-1).max()),float(abs(F).max()),float(abs(G-1).max())],
                worst_material=[float(t[wi]),float(view.u[j[wu]])],
                worst_signed=[float(E[wi,wu]-1),float(F[wi,wu]),float(G[wi,wu]-1)],
                least_area_ratio=float(area.min()),true_max_principal=max(float(k.max()),abs(c[-2])+abs(c[-1])),
                worst_curvature_material_excluding_pole=[float(t[ki]),float(view.u[j[ku]])],
                exact_chord_pairs_in_cloud=len(pc)*(len(pc)-1),sample_Federer_radius=rr,
                sample_worst_pair=pair,sample_duplicate_points=collision,D_sample_lower=float(actualD),
                material_half_chord=float(mat),material_fraction_if_sample_D=float(mat/actualD),
                full_O3_RMS_sample=phase_witness(X),maximum_primitive_closure_residue=float(d["centroid_closure"].max()),
                normalized_flow_diagnostic_min_a2_minus_v2=float(np.min(dot(eu,eu)-d["p"][1,i,None]**2)),
                parent_interface=comparisons(seed,view,c),independent_X_derivative=independent(seed,c,nint,index+1),
                data=data,continuous_full_metric_verified=False,global_reach_verified=False,unlabeled_mark_modification_applied=False)

def main():
    pa=argparse.ArgumentParser()
    pa.add_argument("--input-dir",type=Path,required=True);pa.add_argument("--output",type=Path,required=True)
    pa.add_argument("--config",type=Path,required=True);args=pa.parse_args()
    cfg=json.loads(args.config.read_text());out=args.output;out.mkdir(parents=True,exist_ok=True)
    summary=out/"summary.json";start_ns=time.monotonic_ns()
    doc=dict(status="restoring two archived genuine flat entrances",old_PDE_calls=0,old_fits_repeated=0,
             seed_checkpoints=HASHES,coarse_reference=None,stages=[],held=[],
             construction="one closed position from the true wide waist to a nonumbilic regular pole")
    def save():
        doc["inner_elapsed_ns"]=time.monotonic_ns()-start_ns;as_json(summary,doc)
    save()
    try:
        sources=[args.input_dir/f"wide-retained-prefix-and-new-flat-collar-{i}.zip" for i in range(2)]
        seeds=[Seed(path,i) for i,path in enumerate(sources)]
        seed=seeds[1]
        if not np.array_equal(seeds[0].ts,seed.ts) or not np.array_equal(seeds[0].controls,seed.controls):
            raise ValueError("Material or restored time stations differ between the two parent archives")
        s0,se=seeds
        refs={}
        for i in sorted(se.targets):
            tt,a,b=se.targets[i];_,a0,b0=s0.targets[i]
            refs[str(i)]=dict(t=tt,angular_six=np.max(norm(a[:,::2]-a0),axis=1).tolist(),
                              radial_six=np.max(norm(b[:,::2]-b0),axis=1).tolist())
        doc.update(coarse_reference=refs,source_controls=seed.controls.tolist(),pB=seed.end_profile.tolist(),
                   source_B=float(seed.B),seed_modes=NSEED,retained_stations=len(seed.ts),
                   tail_material_formula="radius = remaining radius times exponential Hermite log-radius; five controls",
                   parent_summary_SHA256=cfg["parent_summary_SHA256"])
        c=initial();limits=bounds()
        for num,stage in enumerate(cfg["fits"]):
            obj=Objective(seed,stage["grid"],c);r0=obj(c)
            record=dict(index=num,grid=stage["grid"],real_start_rms=float(np.sqrt(np.mean(r0*r0))),
                        maximum_requested_evaluations=stage["max_evaluations"])
            doc["stages"].append(record);save()
            best=[float(np.mean(r0*r0)),c.copy()];calls=[0]
            def residual(x):
                y=obj(x);calls[0]+=1
                val=float(np.mean(y*y))
                if val<best[0]*(1-1.e-8):
                    best[:]=[val,x.copy()]
                    record["best_evaluated"]=save_npz(out/f"evaluated-stage-{num}.npz",
                                                      controls=x,objective=np.array(val),calls=np.array(calls[0]))
                return y
            sol=least_squares(residual,c,bounds=limits,method="trf",tr_solver="lsmr",x_scale="jac",
                              tr_options={"maxiter":70},max_nfev=int(stage["max_evaluations"]),
                              ftol=1.e-9,xtol=1.e-9,gtol=1.e-9)
            c=sol.x
            record.update(optimizer_status=int(sol.status),function_calls=calls[0],njev=int(sol.njev or 0),
                          nfev=int(sol.nfev),rms=float(np.sqrt(np.mean(obj(c)**2))),
                          checkpoint=save_npz(out/f"accepted-stage-{num}.npz",controls=c,pair_indices=obj.pairs))
            save();print("WIDE_CLOSED_FIT",num,record["nfev"],record["rms"],flush=True)
        doc["frozen_controls"]=save_npz(out/"one-wide-waist-candidate.npz",controls=c,
                original_material_controls=seed.controls,retained_clock=seed.ts,
                source_nested_sha=np.array(HASHES),tail_length=np.array(TAIL),
                mode_count=np.array([NSEED,NROW,MODES]))
        doc["frozen_parameters"]=controls_read(c);save()
        for index,settings in enumerate(cfg["validation"]):
            h=held(seed,c,*settings,out,index);doc["held"].append(h);save()
            print("WIDE_CLOSED_HELD",index,h["relative_Gram_operator"],h["true_max_principal"],
                  h["D_sample_lower"],h["sample_Federer_radius"],flush=True)
        doc["status"]="completed three fixed-map whole-sphere readings";save()
    except Exception as exc:
        doc["status"]="partial";doc["error"]=repr(exc);doc["traceback"]=traceback.format_exc();save()
        print(doc["traceback"],flush=True);raise

if __name__=="__main__":main()
