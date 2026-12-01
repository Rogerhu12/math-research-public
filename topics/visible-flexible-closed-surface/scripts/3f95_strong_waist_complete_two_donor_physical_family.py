"""One complete C2 six-chart physical family from two independently fitted moving-waist meridians."""
import argparse
from functools import lru_cache
import importlib.util
import json
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline,PchipInterpolator
from scipy.spatial import ConvexHull
from scipy.spatial.distance import cdist
from scipy.spatial.transform import Rotation

spec=importlib.util.spec_from_file_location('pair',Path(__file__).with_name('3f95_strong_waist_two_donor_physical_meridians.py'))
P=importlib.util.module_from_spec(spec);spec.loader.exec_module(P)
W=P.W


def transform(z,pose):
    a=z@Rotation.from_rotvec(pose[:3]).as_matrix().T
    a[0]+=pose[3:]
    return a


def weight(x):
    t=np.clip(x,0.,1.)
    return (1-t**3*(10-15*t+6*t*t),-30*t*t*(1-t)**2,-60*t*(1-t)*(1-2*t))


class Combined:
    def __init__(self,shoulder,outer,upper,lower):
        self.shoulder=Path(shoulder);self.outer=Path(outer)
        self.wave=W.load_family(self.shoulder)
        self.original=self.wave.original;self.m=self.wave.m;self.rb=self.wave.rb
        self.rf,self.flat,self.bs,self.width=self.m.rf,self.m.flat,self.m.bs,self.m.width
        self.groups=[];inputs=[]
        for top,files in ((True,upper),(False,lower)):
            rows=[];positions=[]
            for p in files:
                with np.load(p,allow_pickle=False) as z:
                    if (str(z['side'])!=('upper' if top else 'lower') or str(z['inner'])!=P.sha(self.shoulder) or
                            str(z['outer'])!=P.D2_ID or str(z['source'])!=P.sha(P.__file__)):
                        raise ValueError('different boundary fit or physical donor')
                    rows.append((float(z['fraction']),z['pose'],z['C'],int(z['spans']),int(z['modes'])))
                positions.append(P.sha(p))
            rows.sort(key=lambda v:v[0]);t=np.asarray([v[0] for v in rows])
            if len(t)<2 or not np.array_equal(t,np.linspace(0.,1.,len(t))) or len({r[3:] for r in rows})!=1:
                raise ValueError('incompatible whole phase or spatial basis')
            self.groups.append((np.stack([v[1] for v in rows]),np.stack([v[2] for v in rows]),*rows[0][3:]))
            inputs.append(positions)
        self.cut=float(json.loads((self.outer/'manifest.json').read_text())['cut'])
        self.identity=dict(target=self.original.metric_id,inner=self.wave.physical,inner_archive=P.sha(self.shoulder),
                           outer=P.D2_ID,upper_and_lower=inputs,source=P.sha(__file__),spatial=P.sha(P.__file__),
                           time_law='one polynomial per physical coefficient and rigid rotation vector, t=h/(pi/3)')
        self.physical=W.H.S.identity(self.identity)
        self.data=np.fromfile(self.outer/'physical.bin',dtype='<f8').reshape(217,3,3,41)
        self.knots=np.fromfile(self.outer/'knots.bin',dtype='<f8')
    @lru_cache(maxsize=24)
    def side(self,top,h):
        time=h/(np.pi/3)
        if not -1e-12<=time<=1+1e-12:raise ValueError('outside motion')
        time=float(np.clip(time,0.,1.))
        d=P.Donors(self.outer,self.shoulder,top,time)
        ps,cs,sp,md=self.groups[int(not top)]
        nodes=np.linspace(0.,1.,len(ps))
        coeff=np.asarray([np.prod((time-np.delete(nodes,i))/(nodes[i]-np.delete(nodes,i))) for i in range(len(ps))])
        d.placed=coeff@ps;C=np.tensordot(coeff,cs,axes=1)
        grid=np.linspace(d.rb,1.12,1025);v=np.unique(np.r_[np.linspace(0,d.cut,4097),.045])
        d.sflat=PchipInterpolator(grid,d.ss[:len(grid)])
        d.scurved=PchipInterpolator(v,d.ss[len(grid)-1:])
        return d,C,sp,md
    def exact_outer(self,j,x,u,h):
        top=j==0;v=1-x if top else x
        if np.min(v)<self.cut-1e-12 or np.max(v)>1+1e-12:raise ValueError('outside genuine equatorial archive')
        idx=np.clip(np.searchsorted(-self.knots,-v,side='right')-1,0,len(self.knots)-2)
        steps=self.knots[idx+1]-self.knots[idx];t=(v-self.knots[idx])/steps
        n=len(v);k=np.arange(41);phase=1.5*h;rawphase=(u[:,None]-phase)*k;co,si=np.cos(phase),np.sin(phase)
        endpoint=np.concatenate((self.data[idx],self.data[idx+1]),axis=2)
        out=[];sign=np.where(k%2,1.,-1.) if top else np.ones(41)
        for a,b in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)):
            poly=np.polynomial.polynomial.polyder(P.HERMITE,m=a,axis=0)
            w=np.polynomial.polynomial.polyval(t,poly)*steps[None,:]**(np.tile(np.arange(3),2)[:,None]-a)
            vco=np.einsum('kt,tqkd->tqd',w,endpoint)
            arr=[];C=np.cos(rawphase+b*np.pi/2)*(k**b)*sign;S=np.sin(rawphase+b*np.pi/2)*(k**b)*sign
            X,Y,Z=vco[:,0]@C.T,vco[:,1]@S.T,vco[:,2]@C.T
            out.append(((-1)**a if top else 1)*np.stack((co*X-si*Y,si*X+co*Y,Z),axis=-1))
        return np.stack(out)
    def six(self,j,x,u,h=0.):
        h=float(h);x=np.atleast_1d(np.asarray(x,float));u=np.atleast_1d(np.asarray(u,float));top=j<3
        d,C,sp,md=self.side(top,h)
        if j in (2,3):
            z=self.wave.six(j,x,u,h)
            change=transform(z.copy(),d.placed)-z
            inner_coord=x if top else 1-x
            w,dw,ddw=weight(inner_coord);dw*=1 if top else -1
            return z+W.H.S.multiply(change,np.stack((w,dw,ddw)))
        flat=j in (1,4);v=(1.12-.12*x if top else 1+.12*x) if flat else (1-x if top else x)
        # The formulas agree through the two-jet on the exact boundary values.
        retained=v<=self.rb if flat else v>=self.cut
        out=np.empty((6,len(x),len(u),3))
        if retained.any():
            out[:,retained]=(transform(self.wave.six(j,x[retained],u,h),d.placed) if flat else
                             self.exact_outer(j,x[retained],u,h))
        if (~retained).any():
            loc=x[~retained];v=v[~retained]
            s=d.sflat(v) if flat else d.scurved(v)
            target,gamma,_=self.original.geometry(j,loc,np.array([.124]))
            rate=(-1 if top else 1)*np.sqrt(target[:,0,0,0])
            # The physical definition uses the true arc integral of sqrt(g_xx).
            # The sampled high-order monotone map evaluates only its argument.
            acc=rate*gamma[:,0,0,0]
            z=d.baseline(s,u)
            knots=np.r_[np.zeros(5),np.linspace(0,d.length,sp+1),np.full(5,d.length)]
            spline=BSpline(knots,np.eye(sp+5)[:,3:-3],5)
            freq=np.arange(1,md+1);ph=u[:,None]*freq
            real=C.reshape(sp-1,2*md+1,3)
            for i,(a,b) in enumerate(((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))):
                ang=np.column_stack((np.ones(len(u)) if b==0 else np.zeros(len(u)),
                                     np.cos(ph+b*np.pi/2)*freq**b,np.sin(ph+b*np.pi/2)*freq**b))
                z[i]+=np.einsum('si,ijc,uj->suc',spline(s,a),real,ang,optimize=True)
            out[:,~retained]=W.H.S.apply_radial(z,rate,acc)
        return out


def load_family(shoulder,equator_directory,*fits):
    if not len(fits) or len(fits)%2:raise ValueError('all upper phase files followed by all lower phase files')
    return Combined(shoulder,equator_directory,fits[:len(fits)//2],fits[len(fits)//2:])


def stats(f,rad,angles,phases):
    observations=W.H.phase_score(f,rad,angles,phases)
    joins=W.H.H.checks(f)
    timechecks={}
    for t in (0.,.25,.5,.75,1.):
        h=t*np.pi/3;q=[]
        for j in range(6):
            X=f.six(j,np.linspace(0,1,rad),np.arange(angles)*2*np.pi/angles,h)[0]
            q.append(X.reshape(-1,3))
        X=np.concatenate(q);hull=X[ConvexHull(X).vertices]
        diameter=max(float(cdist(hull[n:n+128],hull).max()) for n in range(0,len(hull),128))
        timechecks[str(t)]=dict(sampled_diameter=diameter,vertices=len(hull))
    print(json.dumps(dict(stage='complete-two-donor-family',physical=f.physical,identity=f.identity,
                          full=observations,joins=joins,diameters=timechecks)),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('shoulder',type=Path);p.add_argument('outer',type=Path);p.add_argument('fits',type=Path,nargs='+')
    p.add_argument('--rad',type=int,default=35);p.add_argument('--angles',type=int,default=79)
    p.add_argument('--phases',type=int,default=9)
    a=p.parse_args();stats(load_family(a.shoulder,a.outer,*a.fits),a.rad,a.angles,a.phases)
