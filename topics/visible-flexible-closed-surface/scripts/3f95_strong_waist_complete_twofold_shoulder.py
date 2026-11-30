"""An R395 six-chart physical family combining the D2 full shoulder with a D3 equator."""
import argparse
import hashlib
from pathlib import Path
import json
import importlib.util
import numpy as np

def module(n):
    spec=importlib.util.spec_from_file_location(n,Path(__file__).with_name(n+'.py'))
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m

R=module('3f95_strong_waist_complete_rolled_shoulder')
D=module('3f95_r262_waist_twofold_shoulder')
FILES={
    'a153061f8a4a3527e28ed5817e23179ac20a4f6efccb8c49578b57fd682b5845':36,
    '3b91a9cb2bbf2be9a69935ecf221b12317b273b2ac0d0a98f1b49ebfe311944f':72,
}

class Outer(R.Outer):
    def __init__(self,archive,inside=.48,outside=.83,flip=-1,relative=0.,lift=0.):
        R.S.Outer.__init__(self)
        self.archive=hashlib.sha256(Path(archive).read_bytes()).hexdigest()
        m=FILES[self.archive]
        self.shoulder=D.Shoulder(archive)
        assert self.shoulder.co.shape[2]==m+1
        inverse=self.shoulder.roll.xi
        def xi(ang):
            if ang%(2*np.pi)>2*np.pi-1e-12:return -inverse(-float(ang))
            return inverse(ang)
        self.shoulder.roll.xi=xi
        self.ra,self.rb=self.shoulder.radii[[0,-1]]
        assert self.ra==1.02 and self.rb==self.rf
        if not .45<inside<1 or not 0<outside<1:raise ValueError('transition endpoints')
        self.inside,self.outside=inside,self.rb+.05
        self.return_end=outside
        self.flip,self.relative,self.lift=flip,relative,lift

    def six(self,j,t,u,theta=0.,mark=True):
        if j not in (0,5):return super().six(j,t,u,theta,mark)
        t=np.atleast_1d(np.asarray(t,float));u=np.atleast_1d(np.asarray(u,float))
        z=R.S.Outer.six(self,j,t,u,theta,mark)
        sign=1 if j==5 else -1;v=t if j==5 else 1-t
        use=v<=self.return_end
        if not np.any(use):return z
        edges=self.tables(np.asarray(u-theta,dtype='<f8').tobytes())[1][-1]
        # The native radial first derivative at the flat rim is 3 sqrt(2)/4,
        # the first height derivative and the second meridian derivatives vanish.
        ds=3*np.sqrt(2)/4
        scale=ds*self.return_end
        x=v[use]/self.return_end
        weights=[R.hermite(x,scale,i) for i in range(3)]
        c,s=np.cos(theta),np.sin(theta)
        for k,(i,b) in enumerate(R.ORDERS):
            row=np.einsum('mt,muc->tuc',weights[i],edges[:,b],optimize=False)*(ds*sign)**i
            a,y,h=np.moveaxis(row,-1,0)
            z[k][use]+=np.stack([c*a-s*y,s*a+c*y,h if j==0 else -h],axis=-1)
        return z

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('archive');p.add_argument('--inside',type=float,default=.48)
    p.add_argument('--outside',type=float,default=.83);p.add_argument('--flip',type=int,default=-1,choices=(-1,1))
    p.add_argument('--relative',type=float,default=0.);p.add_argument('--lift',type=float,default=0.)
    p.add_argument('--radial',type=int,default=32);p.add_argument('--angles',type=int,default=60);p.add_argument('--phases',type=int,default=5)
    a=p.parse_args();model=Outer(a.archive,a.inside,a.outside,a.flip,a.relative,a.lift)
    print(json.dumps(dict(archive=model.archive,**R.checks(model))),flush=True)
    print(json.dumps(R.observe(model,a.radial,a.angles,a.phases)),flush=True)
