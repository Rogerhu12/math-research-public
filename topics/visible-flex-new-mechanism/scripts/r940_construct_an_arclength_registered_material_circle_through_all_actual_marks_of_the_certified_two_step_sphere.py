"""Construct and reprice an embedded material circle through every true witness point."""
from pathlib import Path
from types import SimpleNamespace
import json,sys
import numpy as np
from scipy.spatial.transform import Rotation
from scipy.integrate import cumulative_simpson,quad
from scipy.interpolate import RectBivariateSpline
import r940_couple_positive_axial_latitude_changes_to_true_fold_motion_of_the_released_two_endpoint_sphere as lat

def marked_base(points):
    candidates=lat.loop.joint.sphere(2)[0]@Rotation.from_rotvec([.127,.218,-.311]).as_matrix()
    options=[]
    for n in candidates:
        e=lat.loop.core.frames(n[None])[0]
        v=points@e;z=points@n;phi=np.arctan2(v[:,1],v[:,0])%(2*np.pi)
        ids=np.argsort(phi);g=np.diff(np.r_[phi[ids],phi[ids[0]]+2*np.pi]);h=np.arcsin(np.clip(z,-1,1))
        val=min(g.min(),(.5*np.pi-abs(h)).min())
        options.append((val,n,e,ids,phi[ids],g,h[ids]))
    best=max(options,key=lambda x:x[0]);assert best[0]>1e-9
    return best

def profile(x,N):
    l=np.exp(-1/np.maximum(x,1e-100));r=np.exp(-1/np.maximum(1-x,1e-100));s=l/(l+r)
    sp=s*(1-s)*(x**-2+(1-x)**-2)
    xx=(x-.5)/.34;d=1-xx**2;win=np.zeros_like(x);der=np.zeros_like(x);ok=d>0
    win[ok]=np.exp(1-1/d[ok]);der[ok]=-2*xx[ok]*win[ok]/(.34*d[ok]**2)
    a=2*np.pi*N*x;return s,sp,win*np.sin(a),der*np.sin(a)+2*np.pi*N*win*np.cos(a)

def quadrature(N,panels_per_wave,order):
    xs,ws=np.polynomial.legendre.leggauss(order);count=N*panels_per_wave
    return ((np.arange(count)[:,None]+(xs+1)/2)/count).ravel(),np.tile(ws/(2*count),count)

class Actual:
    def __init__(self,root,cfg):
        frozen=np.load(next(root.rglob('frozen-full-tensor-parallel-physical-and-material-movie.npz')))
        candidates=[]
        for x in (root/'changed-normal-world').rglob('*.npz'):
            w=np.load(x)
            if 'physical' in w and w['physical'].shape==frozen['physical'].shape:candidates.append(w['physical'])
        assert candidates and all(np.array_equal(candidates[0],a) for a in candidates)
        self.P=candidates[0];assert np.array_equal(self.P[0],frozen['physical'][0])
        self.model=lat.loop.Sphere(root,cfg['order'])
        _,self.weights=lat.loop.joint.quad(cfg['order']);self.sections={}
        use=np.any(frozen['weights']!=0,axis=0);self.mark_ids=np.where(use)[0]
        pts=frozen['marked'][use];self.marks=lat.unit(pts)
        assert len(np.unique(np.round(self.marks,13),axis=0))==len(self.marks)
    def get(self,t):
        if t not in self.sections:
            c=lat.loop.clock(float(t))@self.P
            sec,mm=lat.prior.moment(self.model.rawB@c,self.weights,self.model.target,self.model.offset)
            self.sections[t]=(c,sec)
        return self.sections[t]
    def density(self,t,P,chunk):
        c,s=self.get(t);out=[]
        for i in range(0,len(P),chunk):
            p=P[i:i+chunk];b,n,j=self.model.site(float(t),p)
            _,_,D,_,_=lat.prior.base.surface(SimpleNamespace(B=(b.B@c)[:,:,None]),n,s)
            H=D@j;out.append(np.linalg.norm(np.cross(H[:,:,0],H[:,:,1]),axis=1))
        return np.concatenate(out)
    def speed(self,t,P,E,chunk):
        c,s=self.get(t);out=[]
        for i in range(0,len(P),chunk):
            p=P[i:i+chunk];v=E[i:i+chunk]
            b,n,j=self.model.site(float(t),p);raw=b.B@c
            _,_,D,_,_=lat.prior.base.surface(SimpleNamespace(B=raw[:,:,None]),n,s)
            tang=np.einsum('nij,ni->nj',lat.loop.core.frames(p),v)
            out.append(np.linalg.norm(np.einsum('nij,nj->ni',D@j,tang),axis=1))
        return np.concatenate(out)

def bump(x):
    v=np.asarray(x);ok=abs(v)<1.;d=1-v*v
    w=np.zeros_like(v,dtype=float);wp=np.zeros_like(w)
    w[ok]=np.exp(1-1/d[ok]);wp[ok]=-2*v[ok]*w[ok]/d[ok]**2
    return w,wp

class AreaChart:
    def __init__(self,model,base,t,nz,nphi,chunk):
        _,self.axis,self.E,_,self.angles,self.gaps,heights=base;self.t=t
        self.beta=np.linspace(-np.pi/2,np.pi/2,nz);az=2*np.pi*np.arange(nphi)/nphi;step=2*np.pi/nphi
        eq=np.cos(az)[:,None]*self.E[:,0]+np.sin(az)[:,None]*self.E[:,1]
        P=eq[:,None,:]*np.cos(self.beta)[None,:,None]+self.axis*np.sin(self.beta)[None,:,None]
        density=model.density(t,P.reshape(-1,3),chunk).reshape(nphi,nz)
        self.minimum_density=density.min()
        cum=cumulative_simpson(density*np.cos(self.beta),x=self.beta,axis=1,initial=0.)
        assert np.diff(cum,axis=1).min()>0
        self.sp=RectBivariateSpline(np.arange(-4,nphi+5)*step,self.beta,np.concatenate((cum[-4:],cum,cum[:5]),axis=0))
        m=lambda a:self.sp.ev(np.mod(a,2*np.pi),np.pi/2)
        self.total=quad(lambda a:float(m(a)),0,2*np.pi,epsabs=2e-9,limit=250)[0]
        self.s=self.sp.ev(self.angles,heights)/m(self.angles)
        self.width=.105*np.minimum(self.gaps,np.roll(self.gaps,1))
        weights=np.array([w*quad(lambda z:float(m(c+w*z))*float(bump(np.array([z]))[0][0]),-1,1,epsabs=1e-10)[0] for c,w in zip(self.angles,self.width)])
        self.center=(.5*self.total-weights@self.s)/(self.total-weights.sum())
        assert .22<self.center<.78
        self.minimum_column=min(m(az))
    def coordinate(self,x,N):
        angle=(self.angles[:,None]+self.gaps[:,None]*x)% (2*np.pi)
        sh=angle.shape;v=angle.ravel();m=self.sp.ev(v,np.pi/2);mp=self.sp.ev(v,np.pi/2,dx=1)
        f=np.full(len(v),self.center);fp=np.zeros(len(v))
        for c,w,si in zip(self.angles,self.width,self.s):
            relative=((v-c+np.pi)%(2*np.pi)-np.pi)/w;z,dz=bump(relative)
            f+=(si-self.center)*z;fp+=(si-self.center)*dz/w
        wave=profile(x,N)
        return angle,(m*f).reshape(sh),((mp*f+m*fp).reshape(sh)*self.gaps[:,None]),m.reshape(sh),wave[2],wave[3]
    def locations(self,chart,amp):
        a,Y,DY,M,wave,wp=chart;sh=a.shape;v=a.ravel()
        y=(Y+amp[:,None]*wave).ravel();m=M.ravel()
        assert np.all(y>0) and np.all(y<m)
        beta=np.arcsin(np.clip(2*y/m-1,-1,1));lo=np.full(len(v),-np.pi/2);hi=-lo
        for _ in range(16):
            err=self.sp.ev(v,beta)-y
            if max(abs(err)/m)<2e-13:break
            d=self.sp.ev(v,beta,dy=1);left=err<0
            lo=np.where(left,beta,lo);hi=np.where(left,hi,beta)
            nxt=beta-err/np.maximum(1e-14,d);valid=(nxt>lo)&(nxt<hi)
            beta=np.where(abs(err)/m<2e-13,beta,np.where(valid,nxt,(lo+hi)/2))
        assert max(abs(self.sp.ev(v,beta)-y)/m)<4e-8
        bp=((DY+amp[:,None]*wp)-self.sp.ev(v,beta,dx=1).reshape(sh)*self.gaps[:,None])/self.sp.ev(v,beta,dy=1).reshape(sh)
        be=beta.reshape(sh);cc=np.cos(a);ss=np.sin(a)
        e=cc[:,:,None]*self.E[:,0]+ss[:,:,None]*self.E[:,1]
        e1=cc[:,:,None]*self.E[:,1]-ss[:,:,None]*self.E[:,0]
        cb=np.cos(be);sb=np.sin(be);n=cb[:,:,None]*e+sb[:,:,None]*self.axis
        vel=(cb*self.gaps[:,None])[:,:,None]*e1+bp[:,:,None]*(cb[:,:,None]*self.axis-sb[:,:,None]*e)
        return n,vel,be

def lengths(model,geo,chart,w,amp,chunk):
    p,v,beta=geo.locations(chart,amp)
    return model.speed(geo.t,p.reshape(-1,3),v.reshape(-1,3),chunk).reshape(len(amp),len(w))@w

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    model=Actual(root,cfg);base=marked_base(model.marks);clear,n,E,idx,angles,gaps,h=base
    print('TRUE MARKS IN ONE LONGITUDE GRAPH',len(idx),clear,float(gaps.min()),flush=True)
    ts=np.linspace(0,1,cfg['times']);chunk=cfg['chunk']
    geos=[AreaChart(model,base,t,cfg['latitude_nodes'],cfg['azimuth_nodes'],chunk) for t in ts]
    # Oscillations are on the middle of each subarc, where the mark bump is identically zero.
    amax=np.full(len(idx),.19*min(z.minimum_column for z in geos));amin=.08*amax
    history=[];answer=None
    for N in cfg['waves']:
        x,w=quadrature(N,cfg['panels_per_wave'],cfg['quad_order'])
        charts=[z.coordinate(x,N) for z in geos]
        lo=np.array([lengths(model,z,ch,w,amin,chunk) for z,ch in zip(geos,charts)])
        hi=np.array([lengths(model,z,ch,w,amax,chunk) for z,ch in zip(geos,charts)])
        Llo=lo.max(axis=0);Lhi=hi.min(axis=0)
        print('ACTUAL ALL-MARK HALF-AREA SUBARC LENGTH INTERSECTION',N,float((Lhi-Llo).min()),flush=True)
        history.append([N,float((Lhi-Llo).min())])
        if not np.all(Lhi>Llo+2e-5):continue
        target=Llo+.12*(Lhi-Llo);amps=[];errs=[]
        for it,(geo,ch) in enumerate(zip(geos,charts)):
            a,b=amin.copy(),amax.copy()
            for j in range(cfg['bisection']):
                mid=(a+b)/2;L=lengths(model,geo,ch,w,mid,chunk);low=L<target
                a=np.where(low,mid,a);b=np.where(low,b,mid)
            amps.append((a+b)/2);errs.append(lengths(model,geo,ch,w,amps[-1],chunk)-target)
        xa,wa=quadrature(N,cfg['audit_panels_per_wave'],cfg['audit_quad_order']);fine=[];areas=[]
        for geo,amp in zip(geos,amps):
            cha=geo.coordinate(xa,N);fine.append(lengths(model,geo,cha,wa,amp,chunk))
            finegeo=AreaChart(model,base,geo.t,cfg['audit_latitude_nodes'],cfg['audit_azimuth_nodes'],chunk)
            _,_,beta=geo.locations(cha,amp);val=finegeo.sp.ev(cha[0].ravel(),beta.ravel()).reshape(beta.shape)
            areas.append(np.sum(geo.gaps*(val@wa))-finegeo.total/2)
        answer=(N,np.array(amps),target,np.array(errs),np.asarray(fine),np.asarray(areas));break
    assert answer is not None,('sampled length apertures did not intersect',history)
    N,amp,target,err,fine,areas=answer
    reconstructed=np.cos(angles)[:,None]*np.cos(h)[:,None]*E[:,0]+np.sin(angles)[:,None]*np.cos(h)[:,None]*E[:,1]+np.sin(h)[:,None]*n
    error=float(np.max(abs(reconstructed-model.marks[idx])));assert error<3e-12
    print('REGISTERED TRUE SUBARCS THROUGH ALL SIGNED MACRO LABELS',N,len(idx),target.sum(),abs(err).max(),abs(fine-target).max(),abs(areas).max(),error,flush=True)
    np.savez_compressed(out/'actual-marked-material-circle-and-its-equal-arclength-amplitude-controls.npz',indices=model.mark_ids[idx],axis=n,frame=E,angles=angles,latitude=h,gaps=gaps,waves=N,times=ts,amplitudes=amp,target=target,work_residual=err,independent_lengths=fine,independent_lower_half_area_errors=areas,base_area_fractions=np.array([z.center for z in geos]))
    (out/'true-geometry-subarc-intersections-and-independent-lengths.json').write_text(json.dumps(dict(waves=N,history=history,labels=len(idx),longitude_clearance=clear,
        total_length=target.sum(),smallest_length=target.min(),largest_length=target.max(),work_error=abs(err).max(),independent_error=abs(fine-target).max(),independent_half_area_error=abs(areas).max(),marked_recovery=error)))
if __name__=='__main__':main()
