"""Two physical XYZ bands across the curved/flat seams of a moving nonplanar equator.

The material coordinate is the analytic radius of the undeformed meridian.
Controls act in world XYZ on both sides of each seam. The fixed first form
is whitened pointwise, including its mixed component.
"""
import argparse
from importlib import import_module
from pathlib import Path
import json
import numpy as np
from scipy.interpolate import BSpline, CubicSpline
from scipy.sparse import csr_matrix, kron, vstack

C = import_module('3f95_strong_waist_cauchy_return_contacts')
S, R = C.S, C.R
Native = import_module('3f95_short_waist_complete_metric_jets')
O = import_module('3f95_strong_waist_foot_closed_observer')


class Band:
    def __init__(self, spans, modes, lower, upper):
        self.native = Native.Waist()
        self.m = modes
        self.lo, self.hi = lower, upper
        knots = np.r_[np.zeros(5), np.linspace(0,1,spans+1), np.ones(5)]
        self.bs = BSpline(knots, np.eye(spans+5)[:,3:-3], 5)
        self.n = (spans-1)*(2*modes+1)

    def radius(self,j,x):
        vals = self.native._data(j,np.asarray(x))
        return vals[0], vals[4], vals[8]

    def matrices(self,j,x,u):
        r,rx,rxx = self.radius(j,x)
        t = (r-self.lo)/(self.hi-self.lo)
        tx = rx/(self.hi-self.lo)
        txx = rxx/(self.hi-self.lo)
        use = (t>0)&(t<1)
        t = np.clip(t,0,1)
        b,bx,bxx=[self.bs(t,k) for k in range(3)]
        rad = [b,bx*tx[:,None],bxx*tx[:,None]**2+bx*txx[:,None]]
        ang = [csr_matrix(S.azimuth(u,self.m,k)) for k in range(3)]
        return [kron(csr_matrix(rad[i]*use[:,None]),ang[k],format='csr')
                for i,k in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]


def transform(q,a,b,c,combine):
    p,v,u,A,B,D = q
    return [p,combine((a,v)),combine((b,v),(c,u)),combine((a*a,A)),
            combine((a*b,A),(a*c,B)),combine((b*b,A),(2*b*c,B),(c*c,D))]


class Grid(S.Grid):
    def __init__(self,body,band,side,h,nr,nu,off):
        self.nu = nu
        self.d = band
        joints = (0,1) if side==0 else (4,5)
        jet,mat,metric = [],[],[]
        u = 2*np.pi*(np.arange(nu)+off)/nu
        for j in joints:
            nodes = np.unique(np.r_[np.linspace(0,1,nr),(np.arange(nr-1)+off)/(nr-1),
                                   .021,.05,.061,.125,.129,.436,.526,.8616,.9142,.979])
            radius = band.radius(j,nodes)[0]
            x = nodes[(radius>=band.lo)&(radius<=band.hi)]
            z = np.concatenate([body.six(j,x[t:t+3],u,h) for t in range(0,len(x),3)],axis=1)
            gram = body.original.geometry(j,x,u)[0].reshape(-1,2,2)
            n = len(x)*len(u)
            jet.append(z.reshape(6,n,3))
            mat.append(band.matrices(j,x,u)); metric.append(gram)
        g = np.concatenate(metric)
        a = 1/np.sqrt(g[:,0,0])
        c = 1/np.sqrt(g[:,1,1]-(g[:,0,1]*a)**2)
        b = -g[:,0,1]*a*a*c
        raw = np.concatenate(jet,axis=1)
        self.z = np.stack(transform(raw,a,b,c,lambda *pairs:sum(k[:,None]*v for k,v in pairs)))
        ops = [vstack(q,format='csr') for q in zip(*mat)]
        self.A = transform(ops,a,b,c,lambda *pairs:sum(v.multiply(k[:,None]) for k,v in pairs).tocsr())
        self.e = np.ones(len(g));self.f=np.ones(len(g))


class Family:
    def __init__(self,parent,archive):
        self.parent=parent
        self.original,self.m=parent.original,parent.m
        with np.load(archive,allow_pickle=False) as z:
            if str(z['parent'])!=parent.physical or str(z['metric'])!=self.original.metric_id or str(z['source'])!=S.P.C.D.C.sha(__file__):
                raise ValueError('field identity mismatch')
            self.design=Band(int(z['spans']),int(z['modes']),float(z['lower']),float(z['upper']))
            self.times=z['time'];coeff=z['c']
        self.cs=[CubicSpline(self.times,np.stack([S.Family.phase_c(self,c,h) for c,h in zip(rows,self.times)])) for rows in coeff]
        self.identity=dict(parent=parent.identity,source=S.P.C.D.C.sha(__file__),archive=S.P.C.D.C.sha(archive),metric=self.original.metric_id)
        self.physical=S.P.C.D.S.identity(self.identity)

    def six(self,j,x,u,h=0.):
        x,u=np.atleast_1d(x),np.atleast_1d(u)
        z=self.parent.six(j,x,u,h)
        if j not in (0,1,4,5):return z
        ds=self.design.matrices(j,x,u)
        c=S.Family.phase_c(self,self.cs[int(j>=4)](h),-h)
        z+=np.stack([(a@c).reshape(len(x),len(u),3) for a in ds])
        return z


def solve(parent,o):
    time=np.linspace(0,np.pi/3,o.times)
    band=Band(o.spans,o.modes,o.lower,o.upper)
    folder=Path(str(o.output)+'.pieces');folder.mkdir(parents=True,exist_ok=True)
    m=(2,len(time),band.n,3); coeff=np.zeros(m)
    key=dict(parent=parent.physical,source=S.P.C.D.C.sha(__file__),contacts=S.P.C.D.C.sha(C.__file__),
             spans=o.spans,modes=o.modes,lower=o.lower,upper=o.upper,grid=[o.radial,o.angles],
             times=o.times,steps=o.steps,reg=o.reg,kcap=o.kcap)
    for side in (0,1):
        for k,h in enumerate(time):
            name=folder/f'side-{side}-time-{k}.npz'
            ident=json.dumps(dict(key=key,side=side,h=float(h)),sort_keys=True)
            if name.exists():
                with np.load(name,allow_pickle=False) as z:
                    if str(z['identity'])!=ident:raise ValueError('checkpoint mismatch')
                    coeff[side,k]=z['c']
                continue
            grids=[Grid(parent,band,side,float(h),o.radial+i,o.angles+j,a) for i,j,a in ((0,0,.313),(4,6,.719))]
            c=coeff[side,k];start=np.max([g.value(c) for g in grids],axis=0);history=[]
            if side==0 and k==0:C.validate_rays(grids[0],c)
            for _ in range(o.steps):
                old,best=C.exchanged(grids,c,o.reg,o.kcap,2)
                if best is None:break
                val,c,trust,alpha,itr=best;history.append([*val.tolist(),float(trust),float(alpha),int(itr)])
            coeff[side,k]=c
            temp=name.with_suffix('.tmp.npz')
            np.savez_compressed(temp,identity=ident,c=c,start=start,steps=np.asarray(history));temp.replace(name)
            print(json.dumps(dict(side=side,h=float(h),initial=start.tolist(),steps=history)),flush=True)
    np.savez_compressed(o.output,source=S.P.C.D.C.sha(__file__),parent=parent.physical,metric=parent.original.metric_id,
                        spans=o.spans,modes=o.modes,lower=o.lower,upper=o.upper,time=time,c=coeff)
    f=Family(parent,o.output)
    print(json.dumps(dict(stage='complete-physical-position',archive=f.identity['archive'],physical=f.physical)),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('field',type=Path);p.add_argument('output',type=Path);p.add_argument('inputs',type=Path,nargs=5)
    p.add_argument('--spans',type=int,default=12);p.add_argument('--modes',type=int,default=8)
    p.add_argument('--radial',type=int,default=25);p.add_argument('--angles',type=int,default=39)
    p.add_argument('--times',type=int,default=9);p.add_argument('--steps',type=int,default=3)
    p.add_argument('--lower',type=float,default=1.025);p.add_argument('--upper',type=float,default=1.56)
    p.add_argument('--reg',type=float,default=4e-8);p.add_argument('--kcap',type=float,default=2.69)
    o=p.parse_args()
    f=S.Family(R.build('reaction',o.inputs),o.field)
    solve(f,o)
