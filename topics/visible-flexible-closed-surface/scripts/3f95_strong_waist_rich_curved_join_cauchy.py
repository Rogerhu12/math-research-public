"""Build two true physical bands from a shared non-axisymmetric trace at the curved/flat join.

Both saved meridians use signed fitted arclength. Copying the shared literal
trace fixes the exact C2 seam of the finite numerical position.
"""
import argparse
import importlib.util
import json
from pathlib import Path
import numpy as np

sp=importlib.util.spec_from_file_location('ring',Path(__file__).with_name('3f95_strong_waist_rich_curved_nonaxis_cauchy.py'))
R=importlib.util.module_from_spec(sp);sp.loader.exec_module(R)
F=R.F


class Branch:
    def __init__(self,waist,chart):
        self.w=waist;self.j=chart
        n=2*max(4,int(max(waist.reference[0].ks)))+5
        self.u=2*np.pi*np.arange(n)/n
        self.dx={0:-1.,5:1.,1:1/waist.m.flat,4:-1/waist.m.flat}[chart]

    def jets(self,t):
        x=(1. if self.j in (0,4) else 0.)+self.dx*np.asarray(t)
        Y=self.w._jets(self.j,x,self.u,0.,self.w.reference,False)
        _,V,U,A,M,D=np.moveaxis(Y,-2,0)
        mean=lambda a: a.mean(axis=1)
        E=mean(F.dot(V,V));G=mean(F.dot(U,U))
        Ex=2*mean(F.dot(V,A));Gx=2*mean(F.dot(U,M))
        Gxx=2*mean(F.dot(M,M)-F.dot(A,D))
        rad=np.sqrt(G)
        fs=np.sign(self.dx)*Gx/(2*rad*np.sqrt(E))
        K=(Ex*Gx/E+Gx**2/G-2*Gxx)/(4*E*G)
        return np.stack((E*self.dx**2,Ex*self.dx**3,rad,fs,K),axis=-1)

    def length(self,t):
        t=np.atleast_1d(t)
        edges=np.unique(np.r_[np.linspace(0,t.max(),max(2,int(t.max()*8192)+1)),t])
        l,r=edges[:-1],edges[1:]
        if len(r)==0:return np.zeros_like(t)
        a,w=np.polynomial.legendre.leggauss(6)
        g=((l+r)[:,None]+(r-l)[:,None]*a)/2
        v=np.concatenate([np.sqrt(self.jets(x)[:,0]) for x in np.array_split(g.ravel(),max(1,len(r)//10))])
        return np.r_[0.,np.cumsum((r-l)/2*(v.reshape(g.shape)@w))][np.searchsorted(edges,t)]


def solve(waist,side,settings,out):
    j=0 if side=='upper' else 5
    flat=1 if side=='upper' else 4
    u=2*np.pi*np.arange(settings.angles)/settings.angles
    g=Branch(waist,j);e,et,f,fs,K=g.jets([0.])[0]
    z0=waist.jets(j,[1. if j==0 else 0.],u,0.)[0,:,0,2].mean()
    gamma,direction,speed,mean=R.circle(settings.angles,f,settings.alpha,settings.frequency,-1 if j==0 else 1,z0)
    print(json.dumps(dict(side=side,metric=waist.metric_id,f=f,f_s=fs,K=K,
            spherical_speed=speed,closure=mean,latitude_curvature_squared=(speed**2-fs**2)/f**2)),flush=True)
    trace=None
    for chart,sgn,distances in ((flat,-1,[settings.inward]),(j,1,settings.outward)):
        metric=Branch(waist,chart)
        for end in distances:
            t=np.linspace(0,end,max(10,int(np.ceil(end/settings.spacing)))+1)
            try:
                field=F.Front(metric,gamma,sgn*direction,settings.angles,settings.modes,end)
                co=field.solve(t,settings.step)
            except (ValueError,ArithmeticError) as error:
                print(json.dumps(dict(side=side,chart=chart,end=end,failed=str(error))),flush=True);break
            E,Et=metric.jets(t)[:,:2].T
            co[:,2]=co[:,2]/E[:,None,None]-co[:,1]*(Et/(2*E**2))[:,None,None]
            co[:,1]/=np.sqrt(E)[:,None,None]
            signs=np.array([1.,sgn,1.])[:,None,None]
            if trace is None:trace=co[0].copy()*signs
            gap=np.max(np.abs(co[0]*signs-trace))
            if gap>2e-8:raise ArithmeticError(('incompatible meridian arclength trace',chart,float(gap)))
            co[0]=signs*trace
            length=metric.length(t);path=out/f'{side}-chart-{chart}-m{settings.modes}-{end:.4f}.npz'
            np.savez(path,coordinate='positive fitted arclength from r=1.12',t=t,arclength=length,
                     coefficient=co,chart=chart,angular_frequency=settings.frequency,alpha=settings.alpha,
                     metric=waist.metric_id,reference_archive=F.sha(settings.reference))
            band=F.Band(length,co,metric)
            observe=F.observe(band,metric,np.unique(np.r_[t,(t[:-1]+t[1:])/2]),
                    2*np.pi*(np.arange(2*settings.angles+7)+.287)/(2*settings.angles+7))
            z=band.jets(np.linspace(0,end,41),u)
            v,w,a,b,c=[z[:,:,k] for k in range(1,6)]
            N=np.cross(v,w);N/=np.linalg.norm(N,axis=-1)[...,None]
            l,m,n=F.dot(N,a),F.dot(N,b),F.dot(N,c)
            print(json.dumps(dict(side=side,end=end,chart=chart,modes=settings.modes,archive=F.sha(path),
                raw_seam_difference=float(gap),signed_trace_identical=np.array_equal(signs*co[0],trace),
                minimum_c_oriented=float(np.min(n/F.dot(w,w)*sgn*(-1 if j==0 else 1))),
                positive_det_fraction=float(np.mean(l*n-m*m>0)),**observe)),flush=True)

def main():
    p=argparse.ArgumentParser()
    p.add_argument('reference',type=Path);p.add_argument('out',type=Path)
    p.add_argument('--alpha',type=float,default=.075);p.add_argument('--frequency',type=int,default=2)
    p.add_argument('--modes',type=int,default=48);p.add_argument('--angles',type=int,default=196)
    p.add_argument('--inward',type=float,default=.06);p.add_argument('--outward',type=float,nargs='+',default=[.08,.15,.23])
    p.add_argument('--spacing',type=float,default=.0013);p.add_argument('--step',type=float,default=.0005)
    o=p.parse_args()
    if (o.frequency<2 or o.angles<3*o.modes+5 or not 0<o.inward<=.1 or
            any(not 0<d<1 for d in o.outward)):raise ValueError('invalid material domain')
    o.out.mkdir(parents=True,exist_ok=True);w=F.W.Waist(o.reference,o.reference)
    for side in ('upper','lower'):solve(w,side,o,o.out)


if __name__=='__main__':main()
