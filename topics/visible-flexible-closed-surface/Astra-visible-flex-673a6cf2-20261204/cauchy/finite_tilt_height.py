"""Fixed-tilt Darboux solve and two-ended Cartesian development on the run125 flux-gate annulus."""
import argparse
from dataclasses import dataclass
from pathlib import Path
import hashlib
import subprocess
import tempfile
import importlib.util
import numpy as np
from scipy.interpolate import BSpline
from scipy.integrate import cumulative_simpson
from scipy.linalg import lstsq

A, B = 1.0, 1.9


def seed_module():
    origin = ("topics/visible-flex-larger-amplitude/scripts/resume_20261129/"
              "r1028_registered_two_height_annulus.py")
    source = subprocess.check_output(["git", "show", "HEAD:" + origin],
                                     cwd=Path(__file__).resolve().parents[4])
    with tempfile.TemporaryDirectory() as directory:
        f = Path(directory) / "seed.py"
        f.write_bytes(source)
        spec = importlib.util.spec_from_file_location("run125_donor", f)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
    return module, hashlib.sha256(source).hexdigest()


def smoothstep(s):
    s = np.clip(s, 0., 1.)
    return s**3*(10-15*s+6*s*s), 30*s*s*(1-s)**2, 60*s*(1-s)*(1-2*s)


@dataclass
class Surface:
    theta: float
    spans: int
    modes: int
    donor: object
    arch_height: float | None = None

    def __post_init__(self):
        br = np.linspace(A, B, self.spans+1)
        self.knots = np.r_[np.repeat(A, 5), br, np.repeat(B, 5)]
        n = len(self.knots)-6
        self.basis = BSpline(self.knots, np.eye(n)[:, 3:-3], 5)
        self.n = (n-6)*(self.modes+1) + 1

    def prepared(self, r, u, compact=False):
        if self.arch_height is None:
            tilt, deriv, second = (self.theta*v for v in self.donor.clock(r, .22))
            H, V, K = self.donor.arch(r)
        else:
            x=(r-A)/(B-A); q,dq,ddq=smoothstep(x)
            tilt=self.theta*(1-q); deriv=-self.theta*dq/(B-A); second=-self.theta*ddq/(B-A)**2
            y=x*(1-x);dy=1-2*x
            f=64*self.arch_height
            H=f*y**3;V=3*f*y*y*dy/(B-A);K=f*(6*y*dy**2-6*y*y)/(B-A)**2
        s, c = np.sin(tilt), np.cos(tilt)
        core = r*s
        core_r = s+r*c*deriv
        core_rr = 2*c*deriv+r*(c*second-s*deriv**2)
        cos, sin = np.cos(u)[None,:], np.sin(u)[None,:]
        mode = np.arange(self.modes+1)
        phase = u[:,None]*mode
        jets = [(core, H), (core_r, V), (core, H), (core_rr,K), (core_r,V), (core,H)]
        orders = [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]
        w, dw, ddw = smoothstep((r-A)/(B-A))
        release = (1-w, -dw/(B-A), -ddw/(B-A)**2)
        tensors, start = [], []
        for (d, k), (first, radial) in zip(orders, jets):
            angular = (-sin if k == 1 else -cos if k == 2 else cos)
            z = first[:,None]*angular
            if k == 0:
                z = z + np.cos(self.theta/2)*radial[:,None]
            start.append(z)
            spline = self.basis(r, nu=d)
            harmonics = np.cos(phase + k*np.pi/2) * mode**k
            extra = release[d][:,None] if k == 0 else np.zeros((len(r),1))
            if compact:
                tensors.append((spline,harmonics,extra))
            else:
                cols=(spline[:,None,:,None]*harmonics[None,:,None,:]).reshape(len(r),len(u),-1)
                tensors.append(np.concatenate([cols,np.broadcast_to(extra,z.shape)[:,:,None]],axis=2))
        E = 1+V*V+.5*(r*deriv)**2
        Er = 2*V*K + r*deriv**2+r*r*deriv*second
        return r[:,None], E[:,None], (Er/(2*E))[:,None], start, tensors


def state(data, coef):
    r, E, L, start, basis = data
    if isinstance(basis[0],tuple):
        radii,ang,_=basis[0]
        table=coef[:-1].reshape(radii.shape[1],ang.shape[1])
        vals=[x+(R@table)@H.T+S*coef[-1] for x,(R,H,S) in zip(start,basis)]
    else:
        vals=[x+b@coef for x,b in zip(start,basis)]
    z,zr,zu,zrr,zru,zuu=vals
    e2 = r*r - zu*zu
    B2 = E-r*r*zr*zr/e2
    return (z,zr,zu,zrr,zru,zuu),e2,B2


def residual(data, coef, need_jac=False):
    r,E,L,_,basis = data
    (z,zr,zu,zrr,zru,zuu),e2,B2 = state(data,coef)
    b = zru-zu/r
    c = zuu+r*zr/E
    f = zrr*c-b*b-L*(r+zr*zuu-zu*zu/r)
    if not need_jac:
        return f, min(np.min(e2/r**2),np.min(B2))
    factors = (0, zrr*r/E-L*zuu, 2*b/r+2*L*zu/r, c, -2*b, zrr-L*zr)
    jac = sum(v[:,:,None]*basis[j] for j,v in enumerate(factors[1:],1))
    return f.ravel(),jac.reshape(-1,len(coef))


def integrate(y,r):
    return cumulative_simpson(y,x=r,axis=0,initial=0.)


def physical_grid(shape,nr,nu):
    # Make all meridional breakpoints endpoints of a uniform Simpson block.
    marks=np.sort(np.r_[shape.donor.physical_breaks(),shape.knots])
    marks=marks[np.r_[True,np.diff(marks)>1e-13]]
    pieces=[]
    for a,b in zip(marks,marks[1:]):
        count=2*max(1, round(.5*(nr-1)*(b-a)/(B-A)))
        pieces.append(np.linspace(a,b,count+1)[:-1])
    r=np.r_[np.concatenate(pieces),B]
    u=2*np.pi*np.arange(nu)/nu
    return r,u


def physical(shape,coef,nr,nu,cached=None,full=False,geometry=False):
    # All donor curvature breaks are included. Validate on successively finer integration grids.
    r,u=physical_grid(shape,nr,nu)
    # Chunk angular/radial large tensor formation to save memory.
    blocks=[]
    prepared=[shape.prepared(r,u,compact=True)] if cached is None else cached
    for data in prepared:
        zz,e2,B2=state(data,coef)
        blocks.append((*zz,e2,B2,data[1],data[2]))
    z,zr,zu,zrr,zru,zuu,e2,B2,E,L=[np.concatenate(x,axis=0) for x in zip(*blocks)]
    rr=r[:,None]; e=np.sqrt(e2); b=np.sqrt(B2)
    a=-zu*zr/e
    eu=-zu*zuu/e
    bu=(-rr**2*zr*zru/e2+rr**2*zr**2*eu/e**3)/b
    wu=(rr/e+rr**2*zr*zuu/e**3)/b
    wr=(a*wu-bu)/e
    change=integrate(wr,r)
    angle0=np.arctan2(np.cos(shape.theta)*np.sin(u),np.cos(u))
    left=angle0[None,:]+change
    right=u[None,:]+change-change[-1]
    vl=(b+1j*a)*np.exp(1j*left);vr=(b+1j*a)*np.exp(1j*right)
    pl=np.cos(shape.theta)*A*np.cos(u)+1j*A*np.sin(u)+integrate(vl.real,r)+1j*integrate(vl.imag,r)
    ir=integrate(vr.real,r)+1j*integrate(vr.imag,r)
    pr=B*np.exp(1j*u)+ir-ir[-1]
    middle=np.argmin(abs(r-np.sqrt(A*B)))
    pl += np.mean(pr[middle]-pl[middle])
    w,dw,ddw=smoothstep((r-1.15)/.55)
    d=np.clip((r-1.15)/.55,0.,1.)
    dw=np.where((d>0)&(d<1),dw/.55,0.)
    p=(1-w[:,None])*pl+w[:,None]*pr
    py=(1-w[:,None])*vl+w[:,None]*vr+dw[:,None]*(pr-pl)
    k=np.fft.fftfreq(nu,1/nu)
    pu=np.fft.ifft(np.fft.fft(p,axis=1)*(1j*k),axis=1)
    err0=(abs(py)**2+zr**2)/E-1
    err1=(np.real(py*np.conj(pu))+zr*zu)/(np.sqrt(E)*rr)
    err2=(abs(pu)**2+zu**2)/rr**2-1
    spectral=(abs(err0+err2)+np.hypot(err0-err2,2*err1))/2
    dk=np.exp(1j*left[middle])-np.exp(1j*right[middle])
    gram_rows=np.stack((err0,np.sqrt(2)*err1,err2),axis=-1).ravel()
    if full and not geometry:
        return gram_rows
    obs=[float(np.max(spectral)),float(np.max(abs(pl[middle]-pr[middle]))),float(np.max(abs(dk)))]
    if geometry:
        er=(rr-zu*zru)/e
        ar=-(zru*zr+zu*zrr)/e-a*er/e
        br=(L*E-rr*zr*zr/e2-rr**2*zr*zrr/e2+rr**2*zr*zr*er/e**3)/b
        base=br+1j*ar+1j*wr*(b+1j*a)
        prr=((1-w[:,None])*np.exp(1j*left)+w[:,None]*np.exp(1j*right))*base
        prr+=2*dw[:,None]*(vr-vl)+(ddw/.55**2)[:,None]*(pr-pl)
        pru=np.fft.ifft(np.fft.fft(py,axis=1)*(1j*k),axis=1)
        puu=np.fft.ifft(np.fft.fft(p,axis=1)*(-k*k),axis=1)
        def vec(h,v):return np.stack([h.real,h.imag,v],axis=-1)
        yr,yu=vec(py,zr),vec(pu,zu)
        if geometry=="jets":
            return r,u,E,[vec(p,z),yr,yu,vec(prr,zrr),vec(pru,zru),vec(puu,zuu)]
        n=np.cross(yr,yu);det=np.sum(n*n,axis=-1);n/=np.sqrt(det)[:,:,None]
        dot=lambda x,y:np.sum(x*y,axis=-1)
        ee,ff,gg=dot(yr,yr),dot(yr,yu),dot(yu,yu)
        ll,mm,nn=[dot(n,vec(h,v)) for h,v in ((prr,zrr),(pru,zru),(puu,zuu))]
        tr=(ee*nn-2*ff*mm+gg*ll)/det
        gauss=(ll*nn-mm*mm)/det
        cur=(abs(tr)+np.sqrt(np.maximum(tr*tr-4*gauss,0.)))/2
        if full:
            return gram_rows,cur.ravel()
        idx=np.unravel_index(np.argmax(cur),cur.shape)
        obs.extend([float(cur[idx]),float(r[idx[0]]),float(u[idx[1]]),float(np.min(b))])
    return obs


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--angle",type=float,default=.148)
    p.add_argument("--spans",type=int,default=8);p.add_argument("--modes",type=int,default=6)
    p.add_argument("--steps",type=int,default=8)
    p.add_argument("--output",type=Path)
    args=p.parse_args()
    donor,digest=seed_module();shape=Surface(args.angle,args.spans,args.modes,donor)
    coeff=np.zeros(shape.n)
    train_r=np.unique(np.r_[np.linspace(A,B,5*args.spans+1),donor.physical_breaks()])
    train=shape.prepared(train_r,2*np.pi*np.arange(4*args.modes+5)/(4*args.modes+5))
    test=shape.prepared(A+(B-A)*(np.arange(7*args.spans)+.37)/(7*args.spans),
                        2*np.pi*(np.arange(5*args.modes+4)+.23)/(5*args.modes+4))
    print("donor",digest,"fixed pose",args.angle,"coefficients",shape.n,flush=True)
    for it in range(args.steps+1):
        f,j=residual(train,coeff,True);ind,margin=residual(test,coeff)
        print(it,"Darboux RMS / independent sup / graph margin",np.sqrt(np.mean(f*f)),np.max(abs(ind)),margin,
              "Cartesian Gram / cut position / cut normal-plane angle chord",physical(shape,coeff,181,65),flush=True)
        if it==args.steps:break
        weights=(1+(abs(f)/(np.sqrt(np.mean(f*f))+1e-12))**2)**.12
        a=j*weights[:,None];s=np.sqrt(np.sum(a*a,axis=0)).clip(1e-7)
        model=np.vstack([a/s,.03*np.eye(shape.n)])
        delta=lstsq(model,np.r_[-f*weights,np.zeros(shape.n)],lapack_driver="gelsy")[0]/s
        for step in (1.,.5,.25,.125,.0625,.03125):
            trial=coeff+step*delta
            r,m=residual(train,trial)
            if m>.2 and np.mean(r*r)<np.mean(f*f):
                coeff=trial;break
        else:break
    print("final physical refinement", [physical(shape,coeff,nn,aa) for nn,aa in [(181,65),(361,97),(721,129)]],flush=True)
    if args.output is not None:
        np.save(args.output,coeff)


if __name__=="__main__":
    main()
